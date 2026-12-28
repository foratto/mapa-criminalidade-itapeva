"""SPDadosCriminais_{ano}.xlsx (SSP-SP) -> site/ocorrencias.csv + site/meta.json, só Itapeva e Nova Campina.
Uso: etl.py extrai arquivo.xlsx saida.parquet | etl.py junta a.parquet b.parquet ..."""
import sys,json,re,unicodedata,os,datetime as dt
import pandas as pd
from bairros_iguais import mapa
from area import CIDADES,X0,Y0,GENERICOS
CID={c.upper():i for i,c in enumerate(CIDADES)}
MIN_VED=10   # bairro com menos registros que isso não aparece em registro com endereço vedado pela SSP
def sem(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
def lim(s):
    s=re.sub(r'\s+',' ',str(s if s is not None else '')).strip()
    return '' if s.upper() in('','NULL','NAN','NONE','-','.','0','VEDAÇÃO DA DIVULGAÇÃO DOS DADOS RELATIVOS') else s
def extrai(src,dst):
    from python_calamine import CalamineWorkbook
    wb=CalamineWorkbook.from_path(src);out=[];rel={'arquivo':os.path.basename(src),'abas':{}}
    for ab in wb.sheet_names:
        if 'CAMPO' in ab.upper(): continue
        it=(r for r in wb.get_sheet_by_name(ab).iter_rows() if any(x not in ('',None) for x in r))   # linha a linha: gasta bem menos memória
        h=[str(x).strip().upper() for x in next(it)]
        if 'NATUREZA_APURADA' not in h: print('pulei aba',ab,h[:4]);continue
        circ=next((i for i,c in enumerate(h) if re.fullmatch(r'NOME_MUNICIPIO_CIRCUNS?CRICAO',sem(c))),None)   # a SSP grafa de 3 jeitos conforme o ano
        if circ is None: print('AVISO: sem município da circunscrição em',ab)
        reg=next(h.index(c) for c in('NOME_MUNICIPIO','CIDADE') if c in h)
        n=0;k=circ if circ is not None else reg
        for r in it:
            n+=1
            if sem(str(r[k])).upper().strip() in CID or (circ is not None and not lim(r[circ]) and sem(str(r[reg])).upper().strip() in CID):
                out.append({c:(v if v is None or isinstance(v,str) else str(v)) for c,v in zip(h,r)})
        rel['abas'][ab]=n
    d=pd.DataFrame(out);d.to_parquet(dst);print(rel,len(d),list(d.columns))
GR={'Patrimônio':['FURTO','ROUBO','LATROC','EXTORS','RECEPT','ESTELIONATO'],'Trânsito':['TRANSITO'],'Drogas e armas':['ENTORPEC','ARMA'],'Crimes sexuais':['ESTUPRO'],'Vida e integridade':['HOMIC','LESAO','FEMINIC','MORTE']}
def grupo(t):
    u=sem(t).upper()
    for g in('Crimes sexuais','Trânsito','Drogas e armas','Patrimônio','Vida e integridade'):
        if any(k in u for k in GR[g]): return g
    return 'Outros'
def categoria(t):
    """Categoria com cor própria no mapa. A privacidade dos crimes sexuais usa grupo(), não esta."""
    u=sem(t).upper()
    if 'ESTUPRO' in u: return 'Crimes sexuais'
    if 'TRANSITO' in u: return 'Trânsito'
    if 'VEICULO' in u: return 'Furto e roubo de veículo'
    if any(k in u for k in('ROUBO','LATROC','EXTORS')): return 'Roubo'
    if 'FURTO' in u: return 'Furto'
    if any(k in u for k in('ENTORPEC','ARMA')): return 'Drogas e armas'
    if any(k in u for k in('HOMIC','LESAO','FEMINIC','MORTE')): return 'Lesão e homicídio'
    return 'Outros'
ABR={'JD':'JARDIM','JD.':'JARDIM','JDIM':'JARDIM','PQ':'PARQUE','PQ.':'PARQUE','PRQ':'PARQUE','VL':'VILA','VL.':'VILA','V.':'VILA','RES':'RESIDENCIAL','RES.':'RESIDENCIAL','RESID':'RESIDENCIAL','CJ':'CONJUNTO','CONJ':'CONJUNTO','CONJ.':'CONJUNTO','HAB':'HABITACIONAL','HAB.':'HABITACIONAL','CH':'CHACARA','CHAC':'CHACARA','STA':'SANTA','STO':'SANTO','DIC':'DIC'}
def nome(s,rua=False):
    s=sem(lim(s)).upper()
    if not s: return ''
    s=re.sub(r'\s*\(.*?\)\s*',' ',s)
    if not rua: s=' '.join(ABR.get(w,w) for w in s.split())
    else:
        s=re.sub(r'^(R|R\.) ','RUA ',s);s=re.sub(r'^(AV|AV\.) ','AVENIDA ',s);s=re.sub(r'^(ROD|ROD\.) ','RODOVIA ',s)
    s=s.strip(' .,-')
    return ' '.join(w.lower() if w in('DE','DA','DO','DAS','DOS','E') else w if re.fullmatch(r'[IVX]+|DIC|SP|[A-Z]?\d+\w*',w) else w.capitalize() for w in s.split())
ALIAS={'13':'TREZE','JS':'JARDIM','JR':'JARDIM','JARIM':'JARDIM','FAZ':'FAZENDA','SRA':'SENHORA','NSA':'NOSSA SENHORA','SEN':'SENADOR','DR':'DOUTOR','PROF':'PROFESSOR','CEL':'CORONEL','GAL':'GENERAL','GEN':'GENERAL','ENG':'ENGENHEIRO','PREF':'PREFEITO','PE':'PADRE','CON':'CONEGO','BR':'BARAO','CONTINUACAO':''}
# a mesma via com dois nomes nos boletins
RUAS={'Rodovia SP 258':'Rodovia Francisco Alves Negrão','SP 258':'Rodovia Francisco Alves Negrão','Avenida Higino Marques':'Rua Higino Marques','Avenida Paulina de Morais':'Avenida Dona Paulina de Moraes'}
def unifica(col,rua):
    """Junta grafias do mesmo lugar: abreviações, letras dobradas, Y/I, Z/S. Fica o nome mais frequente."""
    def limpo(s):
        if rua: s=re.sub(r',.*$|\s+(KM|N|Nº)\s*\d.*$|(?<!SP)(?<!BR)\s+\d{2,}$','',s,flags=re.I)
        w=' '.join(ALIAS.get(x.strip('.'),x.strip('.')) for x in s.upper().split());w=re.sub(r'\s+',' ',w).strip()
        return w
    def chave(w):
        w=re.sub(r'\b(DOUTOR|DE|DA|DO|DAS|DOS|E)\b',' ',w).replace('Y','I').replace('Z','S').replace('PH','F').replace('TH','T')
        return re.sub(r'([A-Z])\1+',r'\1',re.sub(r'(?<![IVX])[^A-Z0-9]+|[^A-Z0-9]+(?![IVX]+$)','',re.sub(r' ([IVX]+)$',r'#\1',w.strip()).replace('#','9')))
    v=col[col!=''].value_counts();g={};L={k:limpo(k) for k in v.index}
    for k,c in v.items(): g.setdefault(chave(L[k]),{}).setdefault(L[k],0);g[chave(L[k])][L[k]]+=c
    m={k:acento(nome(max(g[chave(L[k])],key=g[chave(L[k])].get),rua)) if L[k] else '' for k in v.index}
    return col.map(m).fillna('')
AC={}
def acento(s): return ' '.join(AC.get(w.upper(),w) for w in s.split())
def carrega_acentos():
    for n,_,_ in json.load(open('site/base.json'))['bairros']:
        for w in n.split():
            if sem(w)!=w and w[0].isupper(): AC.setdefault(sem(w).upper(),w)
    for w in 'Glicério José Júlio João São Barão Antônio Conceição Abolição Sebastião Osório Império Cônego Irmã Feijó Proença Lúcia Mônica Joaquim Inácio Cândida Cândido Paraíso Fátima Tietê Mário Luís Antônia Estância Vitória Glória União América Otávio Amélia Goiás Pará Ceará Paraná Araújo Magalhães Simão Damião Assunção Consolação Estação Constituição Independência Residência Chácara Chácaras Área Ermírio Negrão Píres Epitácio Calçadão Praça Itapeva Maringá Virgínia Grajaú Cimentolândia Capão Espiridião Lúcio Acácio Higino Brasília Lôbo Sguário Vitória Míriam Sônia Califórnia Esperança Viário Expedicionários Lázaro Queirós Crescêncio Sinhô Júnior Júlia Gastão Condomínio Loteamento'.split(): AC.setdefault(sem(w).upper(),w)
    AC['PIRES']='Pires'
def dentro(lo,la,c):
    """Ponto a até cerca de 1 km dos limites da cidade do registro."""
    import shapely,numpy as np
    r=pd.Series(False,index=lo.index)
    for i,l in enumerate(json.load(open('site/base.json'))['limite']):
        P=shapely.Polygon(np.cumsum(np.array(l).reshape(-1,2),0)/1e5+[X0,Y0]).buffer(.01);k=c==i;r[k]=shapely.contains_xy(P,lo[k],la[k])
    return r
def junta(fs):
    carrega_acentos()
    L=[pd.read_parquet(f) for f in fs]
    for x in L: x.columns=[sem(c).replace('CIRCUNCRICAO','CIRCUNSCRICAO') for c in x.columns]
    d=pd.concat(L,ignore_index=True)
    num=lambda c:pd.to_numeric(d[c].astype(str).str.replace(',','.'),errors='coerce')
    n0=len(d);d['nat']=d.NATUREZA_APURADA.map(lim);d=d[d.nat!='']
    d['ano']=num('ANO_ESTATISTICA');d['mes']=num('MES_ESTATISTICA');d=d.dropna(subset=['ano','mes'])
    bo=d.NUM_BO.astype(str)+'/'+d.ANO_BO.astype(str)+'/'+d.NOME_DELEGACIA.astype(str)
    dup=pd.DataFrame({'bo':bo,'n':d.nat}).duplicated();ndup=int(dup.sum());d=d[~dup];bo=bo[~dup]
    A0=int(d.ano.min());d['m']=((d.ano-A0)*12+d.mes-1).astype(int)
    dia=pd.to_datetime(d.DATA_OCORRENCIA_BO,errors='coerce');d['w']=dia.dt.weekday
    def hora(s):
        s=lim(s);m=re.match(r'^(?:\d{4}-\d\d-\d\d[ T])?(\d{1,2}):(\d\d)',s)
        if m: return int(m[1])
        try: f=float(s);return int(round(f*1440)//60)%24 if 0<=f<1 else None
        except ValueError: return None
    d['h']=d.HORA_OCORRENCIA_BO.map(hora)
    P=['Madrugada','Manhã','Tarde','Noite','Não informado']
    pc='DESC_PERIODO' if 'DESC_PERIODO' in d else 'DESCR_PERIODO'
    def per(h,p):
        if h==h and h is not None: return int(h)//6
        p=sem(lim(p)).upper()
        return 0 if 'MADRUG' in p else 1 if 'MANH' in p else 2 if 'TARDE' in p else 3 if 'NOITE' in p else 4
    d['p']=[per(h,p) for h,p in zip(d.h,d[pc])]
    d['c']=[CID[sem(lim(a) or lim(b)).upper()] for a,b in zip(d.NOME_MUNICIPIO_CIRCUNSCRICAO,d.NOME_MUNICIPIO)]
    d['b']=d.BAIRRO.map(nome);d['s']=d.LOGRADOURO.map(lambda s:nome(s,True))
    print('nomes antes',d.b.nunique(),d.s.nunique());MP=mapa(sem)
    for i,c in enumerate(CIDADES):   # cada cidade tem seus bairros e ruas, mesmo com nome igual
        k=d.c==i;d.loc[k,'b']=unifica(d.b[k],False).map(lambda v:MP[c].get(sem(v).upper(),v));d.loc[k,'s']=unifica(d.s[k],True).replace(RUAS)
    comuns=set(d.s[d.c==0])&set(d.s[d.c==1])-{''}
    for i,c in enumerate(CIDADES[1:],1):   # o nome da cidade menor entra em todos os bairros dela e nas ruas que existem nas duas
        k=(d.c==i)&(d.b!='')&~d.b.str.contains(c);d.loc[k,'b']+=f' ({c})';k=(d.c==i)&d.s.isin(comuns);d.loc[k,'s']+=f' ({c})'
    print('nomes depois',d.b.nunique(),d.s.nunique())
    tp,sb=(d[c].map(lambda s:lim(s).capitalize()) for c in('DESCR_TIPOLOCAL','DESCR_SUBTIPOLOCAL'))
    par=pd.DataFrame({'t':tp,'s':sb})[(tp!='')&(sb!='')].groupby('s').t.agg(lambda v:v.mode()[0])   # 2024 só traz o subtipo: deduz o tipo pelos outros anos
    d['l']=tp.where(tp!='',sb.map(par).fillna('')).str.replace('Area','Área')
    la,lo=num('LATITUDE'),num('LONGITUDE');ok=la.lt(-1)
    gen=ok&pd.concat([(la.round(4)==a)&(lo.round(4)==b) for a,b in GENERICOS],axis=1).any(axis=1)
    fora=ok&~gen&~dentro(lo,la,d.c);ok&=~gen&~fora;print('ponto genérico',int(gen.sum()),'fora da cidade',int(fora.sum()))
    # privacidade: os estupros ficam só com mês e tipo. As duas cidades são pequenas, e cidade, bairro, local, dia ou hora poderiam identificar a vítima
    sex=d.nat.map(lambda t:grupo(t)=='Crimes sexuais')
    ved=d.LOGRADOURO.astype(str).str.contains('VEDA');print('vedados com ponto',int((ved&ok).sum()),'de',int(ved.sum()))
    ok&=~sex&~ved;d.loc[sex,['s','b','l']]='';d.loc[sex,['w','h','c']]=None;d.loc[sex,'p']=4
    nb=d.b[~sex].value_counts();ap=ved&~sex&(d.b!='')&(d.b.map(nb)<MIN_VED);d.loc[ap,'b']='';print('bairro pequeno retirado de vedados',int(ap.sum()))
    d['x']=((lo-X0)*1e4).round().where(ok);d['y']=((la-Y0)*1e4).round().where(ok)
    def idx(c):
        v=d[c][d[c]!=''].value_counts();return list(v.index),d[c].map({k:i for i,k in enumerate(v.index)})
    T,d['t']=idx('nat');B,d['bi']=idx('b');S,d['si']=idx('s');L,d['li']=idx('l')
    o=d[['c','m','w','h','p','t','bi','si','li','x','y']].astype('Int64').sort_values(['m','t','x','y'])
    o.columns=['cidade','mes','dia_semana','hora','periodo','tipo','bairro','rua','local','x','y'];o.to_csv('site/ocorrencias.csv',index=False)
    tit=lambda t:(t[:1]+t[1:].lower()) if t.isupper() else t
    meta=dict(ano0=A0,meses=int(d.m.max())+1,tipos=[tit(t) for t in T],grupos=[categoria(t) for t in T],bairros=B,cb=[int(d.c[d.bi==i].iloc[0]) for i in range(len(B))],ruas=S,locais=L,periodos=P,linhas=len(o),bos=int(bo.nunique()),duplicadas=ndup,sem_ponto=int((~ok).sum()),genericos=int(gen.sum()),sem_hora=int((d.h.isna()&~sex).sum()),bairro_oculto=int(ap.sum()),sexuais=int(sex.sum()),vedados=int(ved.sum()),sem_bairro=int(((d.b=='')&~sex&~ap).sum()),por_cidade=[int((d.c==i).sum()) for i in range(len(CIDADES))])
    json.dump(meta,open('site/meta.json','w'),ensure_ascii=False,separators=(',',':'))
    print(n0,{k:v for k,v in meta.items() if not isinstance(v,list)});print(d.groupby('nat').size().sort_values(ascending=False).to_string());print('hora 0:',(d.h==0).mean());print(B[:40],S[:15],L[:15]);print(d.groupby('ano').size(),d.groupby(['ano','mes']).size().tail(13))
if __name__=='__main__': extrai(*sys.argv[2:]) if sys.argv[1]=='extrai' else junta(sys.argv[2:])

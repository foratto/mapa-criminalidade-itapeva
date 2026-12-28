"""Atualização mensal do portal. Trabalha numa cópia em TRAB: nada do que está no ar muda até a etapa "copia".
Uso, nesta ordem (cada etapa imprime o que achou; código de saída 1 = parar e manter a versão no ar):
  atualiza.py baixa     confere se a SSP publicou algo novo; baixa as planilhas (pode repetir: retoma)
  atualiza.py gera      refaz todos os arquivos do site na cópia
  atualiza.py confere   compara com a versão no ar; só com "TUDO CERTO" pode seguir
  atualiza.py copia     leva a cópia para a pasta do projeto (depois disso, republicar)
  atualiza.py registra  só depois de republicar: anota quais planilhas já entraram"""
import sys,os,json,re,shutil,subprocess,zipfile,datetime as dt,time,filecmp
from concurrent.futures import ThreadPoolExecutor
PROJ=os.path.dirname(os.path.abspath(__file__));TRAB=os.environ.get('TRAB',os.path.expanduser('~/atualiza-itapeva'))
COD,DAD=TRAB+'/portal',TRAB+'/dados';SITE=COD+'/site';NOAR=PROJ+'/site'
URL='https://www.ssp.sp.gov.br/assets/estatistica/transparencia/spDados/SPDadosCriminais_%d.xlsx'
ANO0=2024;ESTADO=PROJ+'/estado.json';PLANO=TRAB+'/plano.json'
ler=lambda f,p=None:json.load(open(f)) if os.path.exists(f) else p
def grava(f,o): json.dump(o,open(f,'w'),ensure_ascii=False,indent=1)
def roda(*c,cwd=None,t=560):
    r=subprocess.run(c,cwd=cwd,capture_output=True,text=True,timeout=t);return r.returncode,r.stdout+r.stderr
def cabeca(ano):
    for k in range(3):
        _,s=roda('curl','-sI','-m','40',URL%ano);st=re.findall(r'^HTTP/\S+ (\d+)(?! Connection)',s,re.M);st=st[-1] if st else ''
        if st=='404': return None
        if st=='200': g=lambda c:(re.findall(rf'^{c}: *(.*?)\r?$',s,re.M|re.I) or [''])[-1];return dict(etag=g('etag'),tam=int(g('content-length')),data=g('last-modified'))
        time.sleep(4)
    sys.exit(f'PARAR: o site da SSP não respondeu sobre a planilha de {ano} (última resposta: {st or "nenhuma"}).')
def baixa():
    hoje=dt.date.today();os.makedirs(DAD,exist_ok=True);est=ler(ESTADO,{'arquivos':{}})
    arq={a:cabeca(a) for a in range(ANO0,hoje.year+1)}
    falta=[a for a,h in arq.items() if h is None]
    if [a for a in falta if a!=hoje.year]: sys.exit(f'PARAR: a SSP tirou do ar a planilha de {falta}.')
    if falta and (hoje.month,hoje.day)>(3,5): print(f'AVISO: ainda não existe planilha de {hoje.year}.')
    arq={str(a):h for a,h in arq.items() if h};novo=arq!=est['arquivos']
    for a,h in arq.items(): print(a,h['data'],'mudou' if h!=est['arquivos'].get(a) else 'igual')
    pl=dict(novo=novo,arquivos=arq,dia=str(hoje));grava(PLANO,pl)
    if not novo: print('NADA NOVO: a SSP ainda não publicou outro mês.');return
    def um(a):
        f,p=f'{DAD}/{a}.xlsx',f'{DAD}/{a}.parquet';h=arq[a];m=f'{DAD}/{a}.etag'
        if not(os.path.exists(m) and open(m).read()==h['etag']):
            for x in(f,p): os.path.exists(x) and os.remove(x)
            open(m,'w').write(h['etag'])
        for k in range(5):   # o download costuma vir cortado: retoma
            if os.path.exists(f) and os.path.getsize(f)>=h['tam']: break
            roda('curl','-s','-f','-C','-','-m','400','-o',f,URL%int(a))
        if not os.path.exists(f) or os.path.getsize(f)!=h['tam'] or not zipfile.is_zipfile(f) or zipfile.ZipFile(f).testzip(): os.path.exists(f) and os.remove(f);return f'planilha de {a} veio incompleta'
        if not os.path.exists(p):
            c,s=roda(sys.executable,'etl.py','extrai',f,p+'.tmp',cwd=PROJ)
            if c or 'AVISO' in s: return f'planilha de {a} mudou de formato: '+s[-600:]
            os.rename(p+'.tmp',p);print(a,'extraída:',s.strip()[:220])
    with ThreadPoolExecutor(3) as e: er=[x for x in e.map(um,arq) if x]
    grava(PLANO,pl)
    if er: sys.exit('PARAR: '+' | '.join(er))
    print('BAIXADO')
def gera():
    pl=ler(PLANO);shutil.rmtree(COD,ignore_errors=True);shutil.copytree(PROJ,COD,ignore=shutil.ignore_patterns('__pycache__','sat','.git','docs','imagens'));os.makedirs(SITE,exist_ok=True)
    def ok(*c):
        k,s=roda(*c,cwd=COD);open(f'{TRAB}/{os.path.basename(c[1])}.log','w').write(s)
        if k: sys.exit(f'PARAR: {c[1]} falhou: {s[-900:]}')
        return s
    if pl['novo']:
        import pandas as pd
        ps=[f'{DAD}/{a}.parquet' for a in sorted(pl['arquivos'])];vz=[p for p in ps if not len(pd.read_parquet(p))]
        if vz: print('AVISO: planilha ainda sem registros das duas cidades:',vz);ps=[p for p in ps if p not in vz]
        ok(sys.executable,'etl.py','junta',*ps)
        with ThreadPoolExecutor(3) as e: [f.result() for f in[e.submit(ok,sys.executable,'trechos.py'),e.submit(ok,'node','comparacao.cjs'),e.submit(ok,sys.executable,'alerta.py',*ps)]]
    print('GERADO')
def tab(d):
    import pandas as pd
    m=ler(d+'/meta.json');o=pd.read_csv(d+'/ocorrencias.csv');o['t']=o.tipo.map(dict(enumerate(m['tipos'])));o['m']=o.mes+(m['ano0']-ANO0)*12;return m,o
def mes_estranho(o,k):
    """O que há de estranho no mês k, comparado com os 12 anteriores."""
    import pandas as pd
    p=[];c=o.groupby('m').size();a=c.reindex(range(k-12,k)).fillna(0);n=int(c.get(k,0));md=a.median()
    if not .5*md<=n<=1.8*md: p.append(f'{n} registros no mês, contra {md:.0f} num mês comum')
    x=pd.crosstab(o.t,o.m)
    for t in x.index:
        q=x.loc[t].reindex(range(k-12,k)).fillna(0).median();v=int(x.loc[t].get(k,0))
        if q>=30 and not .3*q<=v<=2.5*q: p.append(f'{t}: {v} no mês, contra {q:.0f} num mês comum')
    for c,nm in(('hora','sem hora'),('x','sem ponto'),('bairro','sem bairro')):
        f=lambda z:z[c].isna().mean()*100
        u,v=f(o[(o.m>=k-12)&(o.m<k)]),f(o[o.m==k])
        if abs(v-u)>20: p.append(f'{v:.0f}% {nm} no mês, contra {u:.0f}%')
    return p
def confere():
    if os.path.exists(TRAB+'/conferido.json'): os.remove(TRAB+'/conferido.json')   # a aprovação anterior deixa de valer
    pl=ler(PLANO);P=[];A=[];(m0,a),(m1,b)=tab(NOAR),tab(SITE);k0,k1=int(a.m.max()),int(b.m.max());ro=lambda k:f'{k%12+1:02d}/{ANO0+k//12}'
    s=b[b.t.str.contains('stupro')];ruim=int(s[['cidade','bairro','rua','local','dia_semana','hora','x','y']].notna().any(axis=1).sum())
    if ruim: P.append(f'PRIVACIDADE: {ruim} crimes sexuais com cidade, lugar ou horário')
    if len(b)!=m1['linhas']: P.append('ocorrencias.csv e meta.json não batem')
    if sum(1 for _ in open(SITE+'/vias.csv'))!=sum(1 for _ in open(SITE+'/ocorrencias.csv')): P.append('vias.csv e ocorrencias.csv não batem')
    if m1['ano0']!=m0['ano0'] or m1['meses']!=k1+1: P.append('período mudou de início')
    if pl['novo']:
        if k1<k0: P.append(f'faltam meses: ia até {ro(k0)}, agora até {ro(k1)}')
        if k1>k0+1: A.append(f'entraram {k1-k0} meses de uma vez')
        c0,c1=a.groupby('m').size(),b.groupby('m').size()
        if len(c1)!=k1+1: P.append('há mês sem nenhum registro')
        for k in range(k0+1):
            u,v=int(c0.get(k,0)),int(c1.get(k,0))
            if abs(v-u)>max(15,.1*u): P.append(f'{ro(k)} mudou de {u} para {v}')
        if int(c1[c1.index<=k0].sum())<.99*len(a): P.append('sumiram registros antigos')
        for k in range(k0+1,k1+1): P+=[ro(k)+': '+x for x in mes_estranho(b,k)]
        nt=set(m1['tipos'])-set(m0['tipos']);nt and A.append(f'tipos novos, sem explicação na página até alguém escrever em XT: {sorted(nt)}')
        novos=[x for x in m1['bairros'][:60] if x not in m0['bairros']];novos and A.append(f'bairros novos entre os 60 maiores: {novos}')
        if len(set(m0['bairros'][:15])-set(m1['bairros'][:40])): P.append('bairros grandes mudaram de nome: '+str(set(m0['bairros'][:15])-set(m1['bairros'][:40])))
        al=ler(SITE+'/alerta.json')
        if al['total']!=len(s): A.append(f"alerta com {al['total']} e tabela com {len(s)} estupros")
    al=ler(SITE+'/alerta.json');rec=[v for k in('lugar','periodo','demora','cidade') for v in(al.get(k) or []) if v is not None]+[r['n'] for r in al['regioes'] if r['n'] is not None]
    if set(al)-{'total','vulneravel','anos','ate','base','lugar','periodo','demora','cidade','regioes'} or any(v<10 or v%5 for v in rec) or (al['ate']+1)%6 or len(al['regioes'])!=7 or any(set(r)!={'nome','ex','n'} for r in al['regioes']): P.append('PRIVACIDADE: alerta.json com campo, número ou período que não deveria ter')
    q=b[b.x.notna()].groupby(['x','y']).rua.nunique();q=q[q>=12]
    if len(q): P.append(f'possível ponto genérico novo da SSP (muitas ruas no mesmo ponto): {q.to_dict()}; ver GENERICOS em area.py')
    c,t=roda('node','prova_site.cjs',SITE,TRAB,cwd=COD);print(t.strip())
    if c: P.append('a página não passou no teste')
    print(f'no ar: {len(a)} registros até {ro(k0)} | nova: {len(b)} até {ro(k1)}');print('por mês, últimos 6:',b.groupby('m').size().tail(6).rename(ro).to_dict())
    for x in A: print('AVISO:',x)
    if P: print('\n'.join('PROBLEMA: '+x for x in P));sys.exit('PARAR: manter a versão no ar.')
    grava(TRAB+'/conferido.json',dict(linhas=len(b),plano=pl));print('TUDO CERTO')
def copia():
    c=ler(TRAB+'/conferido.json')
    if not c or c['plano']!=ler(PLANO) or c['linhas']!=ler(SITE+'/meta.json')['linhas']: sys.exit('PARAR: rode "confere" antes.')
    mud=[f for f in sorted(os.listdir(SITE)) if os.path.isfile(f'{SITE}/{f}') and not(os.path.exists(f'{NOAR}/{f}') and filecmp.cmp(f'{SITE}/{f}',f'{NOAR}/{f}',False))]   # sat/ (satelite.py) fica fora: não muda todo mês
    for f in mud: shutil.copyfile(f'{SITE}/{f}',f'{NOAR}/{f}')
    time.sleep(10);r=[f for f in mud if not filecmp.cmp(f'{SITE}/{f}',f'{NOAR}/{f}',False)]
    if r: sys.exit(f'PARAR: não copiou direito: {r}')
    print('COPIADO; republicar estes arquivos de',NOAR,mud)
def registra():
    pl=ler(PLANO);grava(ESTADO,dict(arquivos=pl['arquivos'],atualizado=pl['dia']));print('registrado')
if __name__=='__main__': os.makedirs(TRAB,exist_ok=True);{f.__name__:f for f in(baixa,gera,confere,copia,registra)}[sys.argv[1]]()

"""Estupros registrados -> site/alerta.json. Só totais somados de vários meses, nunca um cruzamento entre eles.
As cidades são pequenas. Por isso os recortes (cidade, região, tipo de lugar, período do dia, demora até o registro):
  - param no último semestre completo, para que a comparação de um mês com o outro não revele um caso;
  - são arredondados de 5 em 5, para que não dê para achar um número pequeno por subtração;
  - ficam sem número quando têm menos de MIN casos.
Bairro, rua, ponto, dia e hora nunca são gravados. Uso: alerta.py a.parquet b.parquet ..."""
import sys,json,re
import pandas as pd
from etl import sem,lim,nome,unifica,carrega_acentos,CID,CIDADES
from bairros_iguais import mapa
from regioes import REGIOES
MIN=10
PT={'Via Publica','Terminal/Estacao','Rodovia/Estrada','Area nao Ocupada'}
PS={'Via Publica','Rodoviario','Passarela','Praca','Parque/Bosque/Horto/Reserva','Onibus/Lotacao/Trolebus','Interior de Transporte Coletivo','Transeunte','De Frente a Residencia da Vitima','Terreno Baldio','Estacionamento'}
CT={'Residencia','Condominio Residencial'};CS={'Casa','Casas','Apartamento','Apartamentos','Moradia','Area Comum'}
L=[]
for f in sys.argv[1:]:
    d=pd.read_parquet(f);d.columns=[sem(c).replace('CIRCUNCRICAO','CIRCUNSCRICAO') for c in d.columns];L.append(d)
d=pd.concat(L,ignore_index=True);num=lambda c:pd.to_numeric(d[c]).astype(int)
ano0=int(num('ANO_ESTATISTICA').min());d['m']=(num('ANO_ESTATISTICA')-ano0)*12+num('MES_ESTATISTICA')-1
ate=(int(d.m.max())+1)//6*6-1   # último mês do último semestre completo
d['c']=[CID[sem(lim(a) or lim(b)).upper()] for a,b in zip(d.NOME_MUNICIPIO_CIRCUNSCRICAO,d.NOME_MUNICIPIO)]
# região de Itapeva: os nomes que são o mesmo bairro são juntados antes, como no etl.py
carrega_acentos();MP=mapa(sem)['Itapeva'];RG={sem(b).upper():r for r,v in REGIOES.items() for b in v.split('|')}
k=d.c==0;d.loc[k,'r']=unifica(d.BAIRRO[k].map(nome),False).map(lambda v:RG.get(sem(MP.get(sem(v).upper(),v)).upper()))
t=d[d.NATUREZA_APURADA.astype(str).str.upper().str.contains('ESTUPRO')];s=t[t.m<=ate]
def red(n): n=int(n);return 5*round(n/5) if n>=MIN else None
def periodo(h,p):
    m=re.match(r'^(?:\d{4}-\d\d-\d\d[ T])?(\d{1,2}):\d\d',lim(h));p=sem(lim(p)).upper()
    return int(m[1])//6 if m else 0 if 'MADRUG' in p else 1 if 'MANH' in p else 2 if 'TARDE' in p else 3 if 'NOITE' in p else 4
T,S=(s[c].map(lambda v:sem(lim(v))) for c in('DESCR_TIPOLOCAL','DESCR_SUBTIPOLOCAL'))
pub=T.isin(PT)|S.isin(PS);casa=~pub&(T.isin(CT)|((T=='')&S.isin(CS)))
p=pd.Series([periodo(a,b) for a,b in zip(s.HORA_OCORRENCIA_BO,s.DESC_PERIODO)],dtype=int)
dia=lambda k:pd.to_datetime(s[k],errors='coerce').dt.normalize();z=(dia('DATA_REGISTRO')-dia('DATA_OCORRENCIA_BO')).dt.days
cid=[red((s.c==i).sum()) for i in range(len(CIDADES))]
o=dict(total=len(t),vulneravel=int(t.NATUREZA_APURADA.str.upper().str.contains('VULNER').sum()),anos=[int(v) for v in (t.m//12).value_counts().reindex(range(int(d.m.max())//12+1),fill_value=0)],
    ate=ate,base=len(s),lugar=[red(casa.sum()),red(pub.sum()),red((~casa&~pub).sum())],periodo=[red((p==i).sum()) for i in range(5)],
    demora=[red(z.between(0,3).sum()),red(z.between(4,30).sum()),red((z>30).sum())],cidade=None if None in cid else cid,
    regioes=[dict(nome=r,ex=v.split('|')[:4],n=red((s.r==r).sum())) for r,v in REGIOES.items()])
sr=int(((s.c==0)&s.r.isna()).sum());sr>=.1*len(s) and print(f'AVISO: {sr} registros de Itapeva sem região; ver regioes.py')
json.dump(o,open('site/alerta.json','w'),separators=(',',':'));print(o)

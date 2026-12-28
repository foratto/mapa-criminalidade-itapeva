"""Estupros registrados -> site/alerta.json. Só totais das duas cidades juntas, por tipo de lugar.
Nunca grava cidade, bairro, rua, ponto, dia ou hora: as cidades são pequenas e o cruzamento poderia identificar a vítima. Uso: alerta.py a.parquet b.parquet ..."""
import sys,json
import pandas as pd
from etl import sem,lim
MIN=10   # grupo com menos casos que isso entra em "outros"
PT={'Via Publica','Terminal/Estacao','Rodovia/Estrada','Area nao Ocupada'}
PS={'Via Publica','Rodoviario','Passarela','Praca','Parque/Bosque/Horto/Reserva','Onibus/Lotacao/Trolebus','Interior de Transporte Coletivo','Transeunte','De Frente a Residencia da Vitima','Terreno Baldio','Estacionamento'}
CT={'Residencia','Condominio Residencial'};CS={'Casa','Casas','Apartamento','Apartamentos','Moradia','Area Comum'}
L=[]
for f in sys.argv[1:]:
    d=pd.read_parquet(f);d.columns=[sem(c) for c in d.columns];L.append(d[['NATUREZA_APURADA','DESCR_TIPOLOCAL','DESCR_SUBTIPOLOCAL']])
s=pd.concat(L,ignore_index=True);s=s[s.NATUREZA_APURADA.astype(str).str.upper().str.contains('ESTUPRO')]
T,S=(s[c].map(lambda v:sem(lim(v))) for c in('DESCR_TIPOLOCAL','DESCR_SUBTIPOLOCAL'))
pub=T.isin(PT)|S.isin(PS);casa=~pub&(T.isin(CT)|((T=='')&S.isin(CS)))
v=int(s.NATUREZA_APURADA.str.upper().str.contains('VULNER').sum());p,c=int(pub.sum()),int(casa.sum())
if p<MIN: p=0
o=dict(total=len(s),vulneravel=v,casa=c,publicos=p,outros=len(s)-c-p)
json.dump(o,open('site/alerta.json','w'),separators=(',',':'));print(o)

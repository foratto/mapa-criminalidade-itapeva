"""Baixa do Overture Maps o recorte de Itapeva e Nova Campina: geo/{area,div,water,roads,places,addr}.parquet. Uso: geo.py PASTA"""
import pyarrow.fs as fs, pyarrow.dataset as ds, pyarrow.compute as pc, pyarrow.parquet as pq, os,time,sys
from concurrent.futures import ThreadPoolExecutor
kw=dict(anonymous=True,region='us-west-2')
if os.environ.get('HTTPS_PROXY'): kw['proxy_options']=os.environ['HTTPS_PROXY']
try: s3=fs.S3FileSystem(tls_ca_file_path=os.path.expanduser('~/.ccr/ca-bundle.crt'),**kw)
except TypeError: s3=fs.S3FileSystem(**kw)
f=pc.field
flt=(f('bbox','xmin')<-48.45)&(f('bbox','xmax')>-49.35)&(f('bbox','ymin')<-23.55)&(f('bbox','ymax')>-24.45)
R="overturemaps-us-west-2/release/2026-12-16.0/"
def um(q):
  n,t,cols=q;t0=time.time();d=ds.dataset(R+t,filesystem=s3,format='parquet')
  tb=d.to_table(columns=cols,filter=flt);pq.write_table(tb,f'{sys.argv[1]}/{n}.parquet');print(n,tb.num_rows,round(time.time()-t0),flush=True)
L=[("area","theme=divisions/type=division_area",['id','subtype','class','names','geometry']),
 ("div","theme=divisions/type=division",['id','subtype','names','geometry']),
 ("water","theme=base/type=water",['id','subtype','class','names','geometry']),
 ("roads","theme=transportation/type=segment",['id','subtype','class','subclass','names','geometry','connectors','access_restrictions']),
 ("places","theme=places/type=place",['id','names','basic_category','addresses','phones','geometry']),
 ("addr","theme=addresses/type=address",['street','number','geometry'])]
with ThreadPoolExecutor(6) as e: list(e.map(um,L))

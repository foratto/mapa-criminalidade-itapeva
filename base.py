"""Gera site/base.json (limites, vias principais, água, bairros, enquadramentos) e site/ruas.json (ruas locais). Uso: base.py PASTA (de geo.py)"""
import pyarrow.parquet as pq, shapely, json, os, sys
from shapely.ops import linemerge
from area import CIDADES,X0,Y0,QUADROS
G=sys.argv[1]+'/'
wk=lambda t: shapely.from_wkb(t['geometry'].to_numpy(zero_copy_only=False))
a=pq.read_table(G+'area.parquet').to_pylist()
CS=[max((shapely.from_wkb(r['geometry']) for r in a if (r['names'] or {}).get('primary')==c and r['subtype']=='locality'),key=lambda g:g.area) for c in CIDADES]
C=shapely.union_all(CS);shapely.prepare(C)
def enc(ls):   # delta em 1e-5 grau
    out=[];px=py=0
    for x,y in ls.coords:
        X=round((x-X0)*1e5);Y=round((y-Y0)*1e5);out+=[X-px,Y-py];px,py=X,Y
    return out
def lines(g,tol):
    ps=[p for p in shapely.get_parts(shapely.multilinestrings(g)) ] if len(g) else []
    m=linemerge(ps); ps=list(m.geoms) if m.geom_type=='MultiLineString' else [m]
    return [enc(l.simplify(tol)) for l in ps if l.length>0]
r=pq.read_table(G+'roads.parquet');g=wk(r);cl=r['class'].to_pylist();inn=shapely.intersects(C,g)
def pick(cs,inside=True): return [x for x,c,i in zip(g,cl,inn) if c in cs and (i or not inside) and x.geom_type=='LineString']
w=pq.read_table(G+'water.parquet');gw=wk(w);iw=shapely.intersects(C,gw)
lake=[enc(z.simplify(5e-5).exterior) for z,s,i in zip(gw,w['class'].to_pylist(),iw) if i and z.geom_type=='Polygon' and s!='swimming_pool' and z.area>8e-7]
river=[z for z,s,i in zip(gw,w['class'].to_pylist(),iw) if i and s=='river' and z.geom_type=='LineString']
lab=[]
for x in pq.read_table(G+'div.parquet').to_pylist():
    p=shapely.from_wkb(x['geometry'])
    if C.contains(p): lab.append([x['names']['primary'],round((p.x-X0)*1e5),round((p.y-Y0)*1e5)])
quad=[[round((a-X0)*1e4),round((b-Y0)*1e4),round((c-X0)*1e4),round((d-Y0)*1e4)] for a,b,c,d in QUADROS]
base=dict(cidades=CIDADES,quadros=quad,limite=[enc(c.simplify(1e-4).exterior) for c in CS],rodovias=lines(pick({'motorway','trunk','primary'},False),8e-5),avenidas=lines(pick({'secondary'}),5e-5),vias=lines(pick({'tertiary'}),4e-5),rios=lines(river,8e-5),lagos=lake,bairros=lab)
json.dump(base,open('site/base.json','w'),separators=(',',':'),ensure_ascii=False)
json.dump(lines(pick({'residential','unclassified','living_street'}),3e-5),open('site/ruas.json','w'),separators=(',',':'))
print({k:len(v) for k,v in base.items()},[os.path.getsize('site/'+f)//1024 for f in('base.json','ruas.json')])

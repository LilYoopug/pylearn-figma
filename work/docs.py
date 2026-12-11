import sys;sys.path.insert(0,'.')
from lib import *
F=sys.argv[1]
x=run([{"command":"component.list","params":{}}],F,save=False)[0];l=x if isinstance(x,list) else x['components']
d=load(F);N=d['nodes']
use={c['id']:c['instances'] for c in l}
out=['# PyLearn — Komponen (dibuat otomatis dari file; work/docs.py)','','Variabel warna: koleksi "PyLearn Theme" (mode Dark, Light) dari src/index.css.','']
cat=None
for i in sorted(N[str(d['pages'][1])]['children'],key=lambda i:N[str(i)].get('name','')):
    n=N[str(i)]
    if n.get('type') not in('component','componentSet'): continue
    nm=n['name'];c=nm.split('/')[0]
    if c!=cat: cat=c;out+=['',f'## {c}','','| komponen | varian | instance | properti |','|---|---|---|---|']
    vs=n['children'] if n['type']=='componentSet' else [i]
    p=run([{"command":"component.properties","params":{"id":i}}],F,save=False)[0]
    p=p.get('properties',p) if isinstance(p,dict) else p
    if isinstance(p,list) and p and isinstance(p[0],dict) and 'properties' in p[0]: p=p[0]['properties']
    names=[q['name'] for q in p] if isinstance(p,list) else list(p)
    out.append(f"| {nm} | {len(vs)} | {sum(use.get(v,0) for v in vs)} | {', '.join(map(str,names))} |")
open(sys.argv[2],'w').write('\n'.join(out)+'\n');print(len(out),'lines');print('\n'.join(out[5:14]))

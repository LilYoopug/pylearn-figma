import sys,shutil,json,collections;sys.path.insert(0,'.')
from lib import *;from swap import swap
SRC,F=sys.argv[1],sys.argv[2];shutil.copy(SRC,F)
def C(c,**p): return {"command":c,"params":p}
d=load(F);N=d['nodes'];CP=d['pages'][1];T=lambda i:N[str(i)]
from gen import mk
g=open('gen.py').read().replace("n=N[str(i)];t=n['type']","n=N[str(i)]\n        if 'type' not in n: cache[i]=('I',n.get('name'),n.get('source'));return cache[i]\n        t=n['type']")
ns={};exec(g,ns);_s=ns['mk'](N)
sig=lambda i:_s(i)[2:]
comps={}
for n in list(N.values()):
    if n.get('type')=='component' and n.get('children'): comps.setdefault(sig(n['id']),n['id'])
jobs=[]
def w(i,depth):
    n=T(i)
    if 'type' not in n: return
    if depth>0 and n['type']=='frame' and n.get('children') and not n.get('runs'):
        m=comps.get(sig(i))
        if m: jobs.append((i,m,None));return
    for c in n.get('children') or []: w(c,depth+1)
for c in T(CP)['children']:
    if T(c).get('type') in('component','componentSet'):
        for v in (T(c)['children'] if T(c)['type']=='componentSet' else [c]):
            for k in T(v).get('children') or []: w(k,1)
jobs=[j for j in jobs if not T(j[0])['name'].startswith(('wide go','lab-mk-tab','mat-foot-btn'))]
print('jobs',len(jobs),collections.Counter(T(j[0])['name'] for j in jobs))
if jobs:
    names=[T(j[0])['name'] for j in jobs]
    pos=[None if T(T(j[0])['parent']).get('layout') else tuple((T(j[0]).get('transform') or [1,0,0,1,0,0])[4:6]) for j in jobs]
    _,ids=swap(F,jobs)
    run([C('node.set',id=i,props=dict({'name':nm},**({'x':p[0],'y':p[1]} if p else {}))) for i,nm,p in zip(ids,names,pos)],F)
exec(open('restore.py').read())

import sys,json;sys.path.insert(0,'.')
from lib import *;from gen import *
F=sys.argv[1];d=load(F);N=d['nodes'];sig=mk(N)
sub=[]
def w(i):
    sub.append(i)
    for c in N[str(i)].get('children',[]) or []: w(c)
w(d['pages'][0]);S=set(sub)
# components page nodes = not in screens page
pages=d['pages']
print('pages',pages, [N[str(p)]['name'] for p in pages])
comps=[n for n in N.values() if n.get('type')=='component']
def rs(t):return t[2:]
cs={rs(sig(c['id'])) for c in comps}
top=set(N[str(pages[0])]['children'])
un={}
def hasruns(i):
    n=N[str(i)];return bool(n.get('runs')) or any(hasruns(c) for c in n.get('children') or [])
def walk(i):
    n=N[str(i)]
    if n.get('kind')=='instance' or 'type' not in n: return
    if i not in top and n.get('type')=='frame':
        if hasruns(i): un.setdefault(n['name'],[0,set(),'runs'])[0]+=1;return
        if rs(sig(i)) in cs: return
        e=un.setdefault(n['name'],[0,set(),''])
        e[0]+=1;e[1].add((round(n['width']),round(n['height'])))
    for c in n.get('children') or []: walk(c)
for t in top: walk(t)
for k,v in sorted(un.items(),key=lambda x:-x[1][0]): print(v[0],k,sorted(v[1])[:4],v[2])
print(len(un),'names',sum(v[0] for v in un.values()))
# comps by name
import collections
cn=collections.defaultdict(list)
for c in comps:
    p=N[str(c['parent'])];cn[(p['name'] if p['type']=='componentSet' else c['name'])].append((c['name'],round(c['width']),round(c['height'])))
json.dump({k:v for k,v in cn.items()},open('/tmp/cn.json','w'))

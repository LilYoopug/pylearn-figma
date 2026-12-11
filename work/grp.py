import sys,json,re,collections;sys.path.insert(0,'.')
from lib import *;from gen import *
d=load('/tmp/base.figcraft');N=d['nodes'];sig=mk(N)
pages=d['pages'];top=set(N[str(pages[0])]['children'])
comps=[n for n in N.values() if n.get('type')=='component']
def fam(c):
    p=N[str(c['parent'])];nm=p['name'] if p.get('type')=='componentSet' else c['name']
    return nm
fams=collections.defaultdict(list)
for c in comps: fams[fam(c).split('/')[-1]].append(c)
rs=lambda t:t[2:]
cs={rs(sig(c['id'])) for c in comps}
def hasruns(i):
    n=N[str(i)];return bool(n.get('runs')) or any(hasruns(c) for c in n.get('children') or [])
groups=collections.defaultdict(list);nofam=collections.Counter()
def walk(i):
    n=N[str(i)]
    if i not in top and n.get('type')=='frame' and not hasruns(i):
        if rs(sig(i)) in cs: return
        if n['name'] in fams: groups[(n['name'],rs(sig(i)))].append(i)
        else: nofam[n['name']]+=1
    for c in n.get('children') or []: walk(c)
for t in top: walk(t)
bf=collections.Counter();[bf.update({k[0]:1}) for k in groups]
print(len(groups),'sig groups;',sum(len(v) for v in groups.values()),'frames')
for k,v in sorted(bf.items(),key=lambda x:-x[1]): print(k,v,'groups',sum(len(g) for kk,g in groups.items() if kk[0]==k),'frames; comps:',[(c['name'],round(c['width']),round(c['height'])) for c in fams[k]][:3])
print('NOFAM',dict(nofam.most_common(60)))

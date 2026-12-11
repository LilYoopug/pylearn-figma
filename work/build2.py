import sys,shutil,json;sys.path.insert(0,'.')
from swap import *;from gen import *
BASE='/tmp/base.figcraft';F=sys.argv[1];shutil.copy(BASE,F)
def ctx():
    d=load(F);N=d['nodes'];sub=[]
    def w(i):
        sub.append(i)
        for c in N[str(i)].get('children',[]) or []: w(c)
    w(d['pages'][0]);return d,N,sub
d,N,sub=ctx();subset=set(sub)
# --- 1 jump accent variants
tile=[n for n in N.values() if n['name']=='PATH NODE/Tile'][0]
jv=[N[str(c)] for c in tile['children'] if N[str(c)]['name']=='State=Jump'][0]
acc={}
for n in N.values():
    if n['id'] in subset and n['name']=='tile jump' and n['type']=='frame': acc.setdefault(hx(n['strokes'][0]['color']),n)
bh=hx(jv['strokes'][0]['color']);NAMES=['Teal','Pink','Orange','Indigo','Purple']
for hexc,sn in acc.items():
    if hexc==bh: continue
    r=run([{"command":"component.addVariant","params":{"id":jv['id'],"property":"State","value":'Jump '+NAMES.pop(0)}}],F);nid=r[0].get('id')
    N2=load(F)['nodes'];root=N2[str(nid)];ic=N2[str(N2[str(root['children'][0])]['children'][0])]
    run([{"command":"node.set","params":{"id":root['id'],"props":{"stroke":hexc,"effects":[{"type":"dropShadow","color":hx(sn['effects'][0]['color']),"offset":[0,5],"radius":0,"spread":0}]}}},
         {"command":"node.set","params":{"id":ic['id'],"props":{"fill":hexc}}}],F)
# --- 2 text props on every component (set-level shared names t1..tn)
d,N,sub=ctx();subset=set(sub);sig=mk(N)
steps=[]
setp={}
for s in [n for n in N.values() if n['type']=='componentSet']:
    vs=[N[str(c)] for c in s['children']]
    tl=[texts(N,v['id']) for v in vs]
    mx=max(map(len,tl)) if tl else 0
    if not mx: continue
    j=max(range(len(vs)),key=lambda k:len(tl[k]))  # variant w/ most texts defines props
    for k,l in enumerate(tl[j]): steps.append({"command":"component.addProperty","params":{"id":l,"name":f"t{k+1}","type":"text"}})
    for vi,v in enumerate(vs):
        if vi==j: continue
        for k,l in enumerate(tl[vi]): steps.append({"command":"component.bindProperty","params":{"layer":l,"property":f"t{k+1}","field":"characters"}})
for c in [n for n in N.values() if n['type']=='component' and N[str(n['parent'])]['type']!='componentSet']:
    for k,l in enumerate(texts(N,c['id'])): steps.append({"command":"component.addProperty","params":{"id":l,"name":f"t{k+1}","type":"text"}})
print(len(steps),'prop steps');run(steps,F)
# --- 3 match + swap
d,N,sub=ctx();subset=set(sub);sig=mk(N)
comps={}
def rs(t): return t[2:]
for n in N.values():
    if n['type']=='component': comps.setdefault(rs(sig(n['id'])),n['id'])
top=set(N[str(d['pages'][0])]['children'])
jobs=[];stat={}
def hasruns(i):
    n=N[str(i)]
    return bool(n.get('runs')) or any(hasruns(c) for c in n.get('children') or [])
def walk(i):
    n=N[str(i)]
    if i not in top and n['type']=='frame' and not hasruns(i):
        cid=comps.get(rs(sig(i)))
        if cid:
            tx=texts(N,i);ct=texts(N,cid);props={f"t{k+1}":N[str(t)]['characters'] for k,t in enumerate(tx) if N[str(ct[k])]['characters']!=N[str(t)]['characters']}
            jobs.append((i,cid,props or None));stat[n['name']]=stat.get(n['name'],0)+1;return
    for c in n.get('children') or []: walk(c)
for t in top: walk(t)
print(len(jobs),'jobs',stat)
json.dump(stat,open('/tmp/stat.json','w'))
BATCH=150
for b in range(0,len(jobs),BATCH): swap(F,jobs[b:b+BATCH]);print('batch',b,flush=True)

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
# --- 1b auto-variants from unmatched screen frames (outermost, family components)
import collections,re
d,N,sub=ctx();subset=set(sub);sig=mk(N)
comps_=[n for n in N.values() if n.get('type')=='component']
def famname(c):
    p=N[str(c['parent'])];return p['name'] if p.get('type')=='componentSet' else c['name']
fams=collections.defaultdict(list)
for c in comps_: fams[famname(c).split('/')[-1]].append(c)
rs0=lambda t:t[2:]
csig={rs0(sig(c['id'])):c for c in comps_}
top=set(N[str(d['pages'][0])]['children'])
def hr(i):
    n=N[str(i)];return bool(n.get('runs')) or any(hr(c) for c in n.get('children') or [])
alias={}
def w1(i):
    n=N[str(i)]
    if i not in top and n.get('type')=='frame' and not hr(i):
        c=csig.get(rs0(sig(i)))
        if c: alias.setdefault(n['name'],famname(c).split('/')[-1]);return
    for c in n.get('children') or []: w1(c)
for t in top: w1(t)
groups=collections.OrderedDict()
def w2(i):
    n=N[str(i)]
    if i not in top and n.get('type')=='frame' and not hr(i):
        if rs0(sig(i)) in csig: return
        f=alias.get(n['name'],n['name'] if n['name'] in fams else None)
        if f in fams: groups.setdefault((f,rs0(sig(i))),i);return
    for c in n.get('children') or []: w2(c)
for t in top: w2(t)
print(len(groups),'new variants')
byf=collections.OrderedDict()
for (f,_),i in groups.items(): byf.setdefault(f,[]).append(i)
r=run([{"command":"edit.duplicate","params":{"ids":[i]}} for l in byf.values() for i in l],F)
dup=iter([x['ids'][0] for x in r]);newc={}
for f,l in byf.items(): newc[f]=[next(dup) for _ in l]
# container + names
steps=[];lab={}
for f,l in byf.items():
    c0=fams[f][0];isset=N[str(c0['parent'])].get('type')=='componentSet'
    cont=N[str(c0['parent'])]['parent'] if isset else c0['parent']
    if isset:
        pn=re.match(r'([^=,]+)=',c0['name']).group(1)
        rest=c0['name'].split(',',1)[1] if ',' in c0['name'] else ''
    else: pn='Size';rest=''
    seen=set()
    for k,i in enumerate(l):
        n=N[str(i)];v=f"{round(n['width'])}x{round(n['height'])}"+('' if not isset else '')
        v0=v;q=2
        while v in seen: v=f"{v0} v{q}";q+=1
        seen.add(v);lab[newc[f][k]]=(pn+'='+v+(','+rest if rest else ''))
    for nid in newc[f]:
        steps+= [{"command":"node.reparent","params":{"ids":[nid],"parent":cont}},{"command":"component.create","params":{"ids":[nid]}},{"command":"node.set","params":{"id":nid,"props":{"name":lab[nid]}}}]
run(steps,F)
# standalone families -> combine
st=[f for f in byf if N[str(fams[f][0]['parent'])].get('type')!='componentSet']
if st:
    s1=[]
    for f in st:
        c0=fams[f][0];run([{"command":"node.set","params":{"id":c0['id'],"props":{"name":"Size=Base"}}}],F)
        s1.append({"command":"component.combineVariants","params":{"ids":[c0['id'],newc[f][0]]}})
    r=run(s1,F);sid={f:x['id'] for f,x in zip(st,r)}
    s2=[]
    for f in st:
        c0=fams[f][0];s2.append({"command":"node.set","params":{"id":sid[f],"props":{"name":famname(c0)}}})
        for nid in newc[f][1:]: s2.append({"command":"node.reparent","params":{"ids":[nid],"parent":sid[f]}})
    run(s2,F)
# existing sets: reparent
s3=[]
for f in byf:
    c0=fams[f][0]
    if N[str(c0['parent'])].get('type')=='componentSet':
        for nid in newc[f]: s3.append({"command":"node.reparent","params":{"ids":[nid],"parent":c0['parent']}})
if s3: run(s3,F)
# layout: regrid all variants of touched sets, stack sets in a fresh area below the Components page
d2=load(F);N2=d2['nodes'];s4=[];sets=[]
for f in byf:
    sidn=N2[str(newc[f][0])]['parent']
    if sidn not in sets: sets.append(sidn)
cp=[p for p in d2['pages'] if N2[str(p)]['name']=='Components'][0]
def bot(i):
    n=N2[str(i)];t=n.get('transform') or [1,0,0,1,0,0];return t[5]+n['height']
base_y=max(bot(c) for c in N2[str(cp)]['children'] if c not in sets)+200
cy=base_y
for sidn in sets:
    S=N2[str(sidn)];x=20;y=20;rowh=0;
    for c in S['children']:
        cn=N2[str(c)]
        if x+cn['width']>1400: x=20;y+=rowh+20;rowh=0
        s4.append({"command":"node.set","params":{"id":c,"props":{"x":x,"y":y}}});x+=cn['width']+20;rowh=max(rowh,cn['height'])
    s4.append({"command":"node.set","params":{"id":sidn,"props":{"x":40,"y":cy}}})
    s4.append({"command":"object.resizeToFit","params":{"ids":[sidn]}})
    tot=y+rowh+20;cy+=tot+80
run(s4,F)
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

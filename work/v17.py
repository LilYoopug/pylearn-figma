import sys,shutil,json,collections;sys.path.insert(0,'.')
from lib import *;from swap import swap
SRC,F=sys.argv[1],sys.argv[2];shutil.copy(SRC,F)
def C(c,**p): return {"command":c,"params":p}
d=load(F);N=d['nodes'];CP=d['pages'][1]
def get(): 
    global d,N; d=load(F);N=d['nodes']
def T(i): return N[str(i)]
def isinst(n): return 'type' not in n
def sig(i,root=True):
    n=T(i);x={k:v for k,v in n.items() if k not in('id','parent','children','child_layout','mirror')}
    if root: x.pop('name',None);x.pop('transform',None)
    return json.dumps(x,sort_keys=True,default=str)+'['+','.join(sig(c,False) for c in n.get('children') or [])+']'
ICONS=['Alert','Arrow','Book','Check','Close','FastForward','Heart','Heart dim','Lock','ModuleIcon','NavHome','NavSettings','Play','Speaker','Star','Target','Trophy','arrow icon']
old=[c for c in T(CP)['children'] if T(c).get('name','').startswith('ICON/') and T(c)['name']!='ICON/Trophy']
if old: run([C('edit.delete',ids=old)],F);get()
def find(names,types=('frame',)):
    out=[]
    def w(i,depth):
        n=T(i)
        if isinst(n): return
        if depth>1 and n.get('type') in types and n.get('name') in names: out.append(i);return
        for c in n.get('children') or []: w(c,depth+1)
    for p in d['pages']: w(p,0)
    return out
def family(names,setname,types=('frame',),label=None,textprops=False):
    """make mains from unique occurrences, replace every occurrence with an instance"""
    get();occ=find(names,types)
    if not occ: return
    g=collections.OrderedDict()
    for i in occ: g.setdefault(sig(i),[]).append(i)
    reps=[l[0] for l in g.values()]
    r=run([C('edit.duplicate',ids=[i]) for i in reps],F);dup=[x['ids'][0] for x in r]
    s=[C('node.reparent',ids=[x],parent=CP) for x in dup]
    r=run(s+[C('component.create',ids=[x]) for x in dup],F)
    mains=[x.get('id',dup[k]) if isinstance(x,dict) else dup[k] for k,x in enumerate(r[len(s):])]
    get();seen=collections.Counter();vn=[]
    for k,m in enumerate(mains):
        v=label(T(reps[k])) if label else str(k+1);seen[v]+=1
        vn.append(v+(f' v{seen[v]}' if seen[v]>1 else ''))
    if len(mains)>1:
        run([C('node.set',id=m,props={'name':'Variant='+v}) for m,v in zip(mains,vn)],F)
        sid=run([C('component.combineVariants',ids=mains)],F)[0]['id']
        run([C('node.set',id=sid,props={'name':setname})],F)
    else:
        s=[C('node.set',id=mains[0],props={'name':setname})]
        run(s,F)
        if textprops:
            get();tx=[]
            def w(i):
                n=T(i)
                if isinst(n): return
                if n.get('type')=='text' and not n.get('runs'): tx.append(i)
                for c in n.get('children') or []: w(c)
            w(mains[0])
            if tx: run([C('component.addProperty',id=t,name=f't{k+1}',type='text') for k,t in enumerate(tx)],F)
    get()
    if types==('rectangle',): run([C('node.set',id=m,props={'clip':False}) for m in mains],F);get()
    names_={i:T(i)['name'] for i in occ}
    orig={i:T(i) for i in occ}
    free={i:(None if T(T(i)['parent']).get('layout') else tuple((T(i).get('transform') or [1,0,0,1,0,0])[4:6])) for i in occ}
    jobs=[(i,m,None) for m,l in zip(mains,g.values()) for i in l]
    for b in range(0,len(jobs),100):
        get();part=jobs[b:b+100];_,ids=swap(F,part)
        st=[]
        for n,j in zip(ids,part):
            o=orig[j[0]];pr={'name':names_[j[0]]}
            if not free[j[0]] is None: pr['x'],pr['y']=free[j[0]]
            st.append(C('node.set',id=n,props=pr))
        run(st,F)
    print(setname,len(mains),'mains',len(occ),'instances',flush=True)
# 1 icons (screens + inside components)
for nm in ICONS:
    family([nm],'ICON/'+nm,label=lambda n:f"{round(n['width'])}")
# 2 connector + remaining component-like frames
family(['path line'],'PATH NODE/Connector',types=('rectangle',),label=lambda n:'Horizontal' if n['width']>n['height'] else 'Vertical')
for nm,sn in [('mat-pitfall','CARD/MatPitfall'),('widget mat-sec','CARD/MatSection'),('lab-editor','INPUT/LabEditor'),('mat-topic open','CARD/MatTopicOpen'),('.line','INPUT/ArrangeLine')]:
    family([nm],sn,textprops=True)
family(['lab-term-card','lab-term-card bad'],'CODE/TermCard',label=lambda n:'Bad' if n['name'].endswith('bad') else 'Idle')
# 3 instance-swap properties for nested icons
get()
iconmain=set()
for c in T(CP)['children']:
    n=T(c)
    if n.get('name','').startswith('ICON/'): iconmain.add(c);iconmain.update(n.get('children') or [])
def nested(i,acc):
    for c in T(i).get('children') or []:
        n=T(c)
        if isinst(n):
            if n.get('source') in iconmain or (isinstance(n.get('source'),dict) and set(n['source'].values())&iconmain): acc.append(c)
        else: nested(c,acc)
    return acc
print('source sample',next((n.get('source') for n in N.values() if isinst(n)),None))
tot=0
for c in T(CP)['children']:
    n=T(c)
    if c in iconmain or n.get('type') not in('component','componentSet'): continue
    vs=n['children'] if n['type']=='componentSet' else [c]
    g=collections.OrderedDict()
    for v in vs:
        for x in nested(v,[]): g.setdefault(T(x)['source'],[]).append(x)
    if not g: continue
    s=[];used=collections.Counter()
    for src,l in g.items():
        m=T(src);p=T(m['parent']);base=(p['name'] if p.get('type')=='componentSet' else m['name']).replace('ICON/','icon ')
        used[base]+=1;nm=base+(f' {used[base]}' if used[base]>1 else '')
        s.append(C('component.addProperty',id=l[0],name=nm,type='instanceSwap'))
        s+=[C('component.bindProperty',layer=x,property=nm,field='mainComponent') for x in l[1:]]
    run(s,F);tot+=len(s)
print('swap bindings',tot)

# 4 restore screen text overrides lost when a layer inside a main was replaced
def texts_of(f):
    ids=run([C('node.find',root=1,type='text',limit=10000)],f,save=False)[0]['ids']
    return run([C('node.get',id=i) for i in ids],f,save=False)
a,b=texts_of(SRC),texts_of(F);assert len(a)==len(b),(len(a),len(b))
k=lambda n:next(v for q,v in n.items() if q in('characters','text'))
pos=lambda n:(round(n['absoluteBounds']['x']),round(n['absoluteBounds']['y']))
A={pos(x):k(x) for x in a}
fx=[(y['id'],A[pos(y)]) for y in b if pos(y) in A and A[pos(y)]!=k(y)]
print('text restore',len(fx))
if fx: run([C('node.set',id=i,props={'text':t}) for i,t in fx],F)

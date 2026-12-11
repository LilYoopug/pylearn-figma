import sys,collections;sys.path.insert(0,'.')
from lib import *
F=sys.argv[1];d=load(F);N=d['nodes'];C=lambda c,**p:{"command":c,"params":p}
sets=[n for n in N.values() if n.get('type')=='componentSet' and n['name'] in('INPUT/LabEditor','INPUT/ArrangeLine','CODE/TermCard')]
for s in sets:
    have={p['name'] for p in (lambda r:(r[0] if isinstance(r,list) else r).get('properties',[]))(run([C('component.properties',id=s['id'])],F,save=False)[0])} if True else set()
    by=collections.defaultdict(list)
    def w(i):
        for c in N[str(i)].get('children') or []:
            n=N[str(c)]
            if n.get('type')=='text' and not n.get('runs') and not n.get('prop_refs'): by[n['name']].append(c)
            elif n.get('type'): w(c)
    rep=set()
    for v in s['children']:
        b0={k:len(x) for k,x in by.items()};w(v)
        rep|={k for k,x in by.items() if len(x)-b0.get(k,0)>1}
    for k in rep: by.pop(k,None)
    st=[]
    for nm,ids in by.items():
        if len(ids)<1 or nm in have: continue
        st.append(C('component.addProperty',id=s['id'],name=nm,type='text',layer=ids[0]))
        st+= [C('component.bindProperty',layer=i,property=nm,field='characters') for i in ids[1:]]
    print(s['name'],len(by),'props',[k for k in by][:8])
    if st:
        try: run(st,F)
        except SystemExit: print('fail',s['name'])

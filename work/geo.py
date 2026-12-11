import sys;sys.path.insert(0,'.')
from lib import *
def tree(F,name):
    d=load(F);N=d['nodes']
    top=[c for c in N[str(d['pages'][0])]['children'] if N[str(c)]['name'].startswith(name)][0]
    G={};todo=[top]
    while todo:
        r=run([{"command":"node.get","params":{"id":i}} for i in todo],F,save=False);nx=[]
        for i,n in zip(todo,r):
            G[i]=n;nx+=[c['id'] if isinstance(c,dict) else c for c in n.get('children') or []]
        todo=nx
    out=[]
    def w(i,path):
        n=G[i];b=n.get('absoluteBounds') or {}
        out.append((path,n.get('type'),tuple(b.get(k,0) for k in('x','y','width','height')),n.get('clip'),n))
        for c in n.get('children') or []:
            j=c['id'] if isinstance(c,dict) else c
            w(j,path+'/'+G[j].get('name','')[:14])
    w(top,'');return out
for s in ['20 ','24 ']:
    a=tree('/tmp/base.figcraft',s);b=tree(sys.argv[1],s)
    print(s,len(a),len(b))
    if len(a)==len(b):
        m=[(x,y) for x,y in zip(a,b) if any(abs(p-q)>1e-7 for p,q in zip(x[2],y[2])) or (bool(x[3])!=bool(y[3]))]
        print(len(m))
        for x,y in m[:8]: print(x[0],x[1],x[2],x[3],'->',y[1],y[2],y[3])
print('--attrs')
import collections
skip={'id','children','mainComponent','mainComponentName','overrides','type','boundVariables','variables','componentProperties','componentPropertyReferences','absoluteBounds','name'}
for s in ['20 ','24 ']:
    a=tree('/tmp/base.figcraft',s);b=tree(sys.argv[1],s);c=collections.Counter();ex={}
    for x,y in zip(a,b):
        for k in (set(x[4])|set(y[4]))-skip:
            if x[4].get(k)!=y[4].get(k): c[k]+=1;ex.setdefault(k,(x[0],x[4].get(k),y[4].get(k)))
    print(s,c);[print(k,str(v)[:300]) for k,v in ex.items()]

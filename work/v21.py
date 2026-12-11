import sys,shutil;sys.path.insert(0,'.')
from lib import *;from swap import swap
SRC,F=sys.argv[1],sys.argv[2];shutil.copy(SRC,F)
def C(c,**p): return {"command":c,"params":p}
d=load(F);N=d['nodes'];T=lambda i:N[str(i)]
M={'wide go':3307,'lab-mk-tab on':3237,'lab-mk-tab':3233,'mat-foot-btn pri':3248,'mat-foot-btn sec':3252,'mat-foot-btn sec disabled':3256}
def txt(i):
    n=T(i)
    if n.get('type')=='text': return [n.get('characters') or n.get('text')]
    return sum((txt(c) for c in n.get('children') or [] if 'type' in T(c)),[])
jobs=[];tx=[]
for n in list(N.values()):
    if n.get('type')=='frame' and n.get('name') in M and T(n['parent']).get('type')=='component':
        jobs.append((n['id'],M[n['name']],None));tx.append((n['name'],txt(n['id']),tuple((n.get('transform') or [1,0,0,1,0,0])[4:6]),T(n['parent']).get('layout')))
print('jobs',len(jobs))
_,ids=swap(F,jobs)
st=[]
for iid,(nm,t,p,lay) in zip(ids,tx):
    st.append(C('node.set',id=iid,props=dict({'name':nm},**({} if lay else {'x':p[0],'y':p[1]}))))
    tids=run([C('node.find',root=iid,type='text',limit=50)],F,save=False)[0]['ids']
    for a,b in zip(tids,t):
        if b is not None: st.append(C('node.set',id=a,props={'text':b}))
run(st,F)
exec(open('restore.py').read())

import sys,shutil;sys.path.insert(0,'.')
from lib import *
def C(c,**p): return {"command":c,"params":p}
def texts_all(f):
    ids=run([C('node.find',root=1,type='text',limit=10000)],f,save=False)[0]['ids']
    return run([C('node.get',id=i) for i in ids],f,save=False)
def restore(SRC,F):
    a,b=texts_all(SRC),texts_all(F)
    k=lambda n:next(v for q,v in n.items() if q in('characters','text'))
    pos=lambda n:(round(n['absoluteBounds']['x']),round(n['absoluteBounds']['y']))
    A={pos(x):k(x) for x in a}
    fx=[(y['id'],A[pos(y)]) for y in b if pos(y) in A and A[pos(y)]!=k(y)]
    if fx: run([C('node.set',id=i,props={'text':t}) for i,t in fx],F)
    return len(fx)
def merge(F,keep,drop,newname=None):
    d=load(F);N=d['nodes']
    inst=[n['id'] for n in N.values() if 'type' not in n and n.get('source') in drop]
    if inst: run([C('instance.swap',ids=inst,component=keep)],F)
    run([C('edit.delete',ids=list(drop))]+([C('node.set',id=keep,props={'name':newname})] if newname else []),F)
    return len(inst)
if __name__=='__main__':
    S,F=sys.argv[1],sys.argv[2];shutil.copy(S,F)
    d=load(F);N=d['nodes'];s=N['5664']['children'];keep=s[1]
    print('swapped',merge(F,keep,s[2:],'Usage=Tip'),'restored',restore(S,F))
    tt=run([C('node.find',root=keep,type='text',limit=3)],F,save=False)[0]['ids']
    print(run([C('component.properties',id=5664)],F,save=False))

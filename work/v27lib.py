import sys,json;sys.path.insert(0,'.')
from lib import *
F='/tmp/v27.figcraft'
def dup(src,x,y,name):
    r=run([{"command":"edit.duplicate","params":{"ids":[src],"map":True}}],F)
    m=r[0].get('map') or {}
    new=m[str(src)] if str(src) in m else r[0]['ids'][0]
    run([{"command":"node.set","params":{"id":new,"props":{"name":name,"x":x,"y":y}}}],F)
    return new,m
def setp(i,props): return {"command":"instance.setProperties","params":{"ids":[i],"properties":props}}
def finds(N,root,pred,dep=0):
    out=[]
    def w(i):
        n=N[str(i)]
        if pred(n): out.append(i)
        for c in n.get('children') or []: w(c)
    w(root);return out
def is_slot(N):
    return lambda n: n.get('source') in (3328,4269) or (n.get('source') and str(n['source']) in N and N[str(n['source'])].get('source') in (3328,4269))
def foot_of(N,fr): return [c for c in N[str(fr)]['children'] if N[str(c)].get('name')=='BAR/Footer'][0]
def build_arrange(src,name,x,y,variant,picked,bank,foot,detach_id=None,ftxt=None):
    new,m=dup(src,x,y,name)
    if detach_id: run([{"command":"component.detach","params":{"ids":[m[str(detach_id)]]}}],F)
    d=load(F);N=d['nodes']
    line=finds(N,new,lambda n:n.get('source') in (11388,11390))[0]
    run([setp(line,{"Variant":variant})],F)
    d=load(F);N=d['nodes']
    for t in picked: run([{"command":"instance.slotInsert","params":{"id":line,"slot":"chips","component":3373}}],F)
    d=load(F);N=d['nodes']
    slotf=N[str(line)]['children'][0]
    chips=N[str(slotf)]['children'][::-1] if False else N[str(slotf)]['children']
    st=[]
    for c,t in zip(chips,picked): st+= [setp(c,{"t1":t}),{"command":"node.set","params":{"ids":[c],"props":{"sizingH":"hug"}}}]
    run(st,F)
    d=load(F);N=d['nodes']
    rows=finds(N,new,lambda n:n.get('name')=='bank row')
    old=[c for r in rows for c in N[str(r)]['children']]
    run([{"command":"edit.delete","params":{"ids":old}}]+([{"command":"edit.delete","params":{"ids":rows[1:]}}] if len(rows)>1 else []),F)
    if bank:
        for t in bank: run([{"command":"instance.create","params":{"component":3373,"parent":rows[0]}}],F)
        d=load(F);N=d['nodes'];nc=N[str(rows[0])]['children']
        run(sum([[setp(c,{"t1":t}),{"command":"node.set","params":{"ids":[c],"props":{"sizingH":"hug"}}}] for c,t in zip(nc,bank)],[]),F)
    else:
        bk=[c for c in finds(N,new,lambda n:n.get('name')=='bank')]
        run([{"command":"edit.delete","params":{"ids":bk}}],F)
    d=load(F);N=d['nodes']
    run([setp(foot_of(N,new),{"Verdict":foot})] if foot_of_ok(N,new) else [],F)
    return new
def foot_of_ok(N,fr): return any(N[str(c)].get('name')=='BAR/Footer' for c in N[str(fr)]['children'])

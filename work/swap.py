import sys;sys.path.insert(0,'.')
from lib import *
def swap(F,jobs):
    """jobs: list of (node_id, component_id, props dict|None). Replaces node with instance preserving parent/index/pos/sizing."""
    d=load(F);N=d['nodes']
    s1=[];meta=[]
    for nid,cid,props in jobs:
        n=N[str(nid)];p=N[str(n['parent'])]
        s1.append({"command":"instance.create","params":{"component":cid,"parent":p['id'],"x":(n.get('transform') or [1,0,0,1,0,0])[4],"y":(n.get('transform') or [1,0,0,1,0,0])[5]}})
        meta.append((n,p))
    r=run(s1,F)
    ids=[x['id'] if isinstance(x,dict) and 'id' in x else (x.get('ids') or [None])[0] for x in r]
    s2=[]
    byp={}
    for (n,p),iid,(nid,cid,props) in zip(meta,ids,jobs):
        cl=n.get('child_layout') or {}
        if props: s2.append({"command":"instance.setProperties","params":{"ids":[iid],"properties":props}})
        sp={}
        if cl.get('sizing_h') in('fill','hug','fixed'): sp['sizingH']=cl['sizing_h']
        if cl.get('sizing_v') in('fill','hug','fixed'): sp['sizingV']=cl['sizing_v']
        if sp: s2.append({"command":"node.set","params":{"ids":[iid],"props":sp}})
        s2.append({"command":"node.set","params":{"id":iid,"props":{"name":n['name']}}}) if False else None
        s2.append({"command":"edit.delete","params":{"ids":[n['id']]}})
        byp.setdefault(p['id'],[]).append((p['children'].index(n['id']),iid))
    s2=[s for s in s2 if s]
    for pid,l in byp.items():
        for idx,iid in sorted(l): s2.append({"command":"node.reorder","params":{"id":iid,"index":idx}})
    return run(s2,F),ids

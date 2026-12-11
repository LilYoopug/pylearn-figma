import sys,shutil;sys.path.insert(0,'.')
from lib import *
S,F=sys.argv[1],sys.argv[2];shutil.copy(S,F)
d=load(F);N=d['nodes'];CP=d['pages'][1]
def setname(i):
    n=N[str(i)];p=N.get(str(n.get('parent')))
    return p['name'] if p and p.get('type')=='componentSet' else n.get('name','')
mains=set()
for c in N[str(CP)]['children']:
    n=N[str(c)]
    if n.get('type')=='componentSet': mains|=set(n['children'])
    elif n.get('type')=='component': mains.add(c)
ids=[]
def w(i,top):
    for c in N[str(i)].get('children') or []:
        n=N[str(c)]
        if 'type' not in n:
            if not setname(n.get('source')).startswith(('ICON','PATH NODE')) and N[str(i)].get('id') is not None: ids.append(c)
            continue
        w(c,top)
for m in mains: w(m,m)
print('expose',len(ids))
ok=0
for i in ids:
    try: run([{"command":"component.exposeInstance","params":{"id":i}}],F);ok+=1
    except SystemExit: pass
print('ok',ok)

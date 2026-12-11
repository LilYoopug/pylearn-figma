import sys,collections;sys.path.insert(0,'.')
from lib import *
F=sys.argv[1]
def C(c,**p): return {"command":c,"params":p}
d=load(F);N=d['nodes'];CP=d['pages'][1]
T=lambda i:N[str(i)]
top=[T(i) for i in T(CP)['children']]
mains=[n for n in top if n.get('type') in('component','componentSet')]
other=[n for n in top if n not in mains]
def deep(n): return n.get('type') in('component','componentSet') or any(deep(T(c)) for c in n.get('children') or [])
print('other top:',collections.Counter((n.get('type'),deep(n)) for n in other))
nested=[n for n in other if deep(n)]
assert not nested,[n['name'] for n in nested]
s=[]
if other: s.append(C('edit.delete',ids=[n['id'] for n in other]))
size={}
for n in mains:
    if n['type']=='componentSet':
        x=y=20;rh=mw=0
        for c in n['children']:
            v=T(c)
            if x+v['width']>900 and x>20: x=20;y+=rh+24;rh=0
            s.append(C('node.set',id=c,props={'x':x,'y':y}));x+=v['width']+24;rh=max(rh,v['height']);mw=max(mw,x)
        s.append(C('object.resizeToFit',ids=[n['id']]));size[n['id']]=(mw,y+rh+20)
    else: size[n['id']]=(n['width'],n['height'])
cats=collections.defaultdict(list)
for n in sorted(mains,key=lambda n:n['name']): cats[n['name'].split('/')[0]].append(n)
X=0
for cat,l in cats.items():
    y=80;W=max(240,max(size[n['id']][0] for n in l))
    s.append(C('node.create',type='text',parent=CP,x=X,y=0,name='label '+cat,text=cat,props={'fontFamily':'Inter','fontSize':32,'fontWeight':700,'fill':'#ffffff'}))
    for n in l:
        s.append(C('node.create',type='text',parent=CP,x=X,y=y,name='label '+n['name'],text=n['name'],props={'fontFamily':'Inter','fontSize':14,'fill':'#9aa7ad'}))
        s.append(C('node.set',id=n['id'],props={'x':X,'y':y+28}))
        y+=28+size[n['id']][1]+56
    X+=W+160
run(s,F);print(len(mains),'mains/sets;',len(cats),'columns')
run([C('page.setBackground',id=CP,color='#0f171b')],F)

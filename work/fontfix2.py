import sys,shutil;sys.path.insert(0,'.')
from lib import *
S,F=sys.argv[1],sys.argv[2];shutil.copy(S,F)
d=load(F);N=d['nodes'];ids=[]
for n in N.values():
    t=n.get('characters') or n.get('text') or ''
    if n.get('type')!='text' or '\n' in t or n.get('auto_resize')!='height': continue
    s=n.get('style') or {};fs=s.get('font_size') or 0;lh=s.get('line_height') or {}
    one=fs*(lh['value']/100 if lh.get('unit')=='percent' else 1.3)
    if (n.get('child_layout') or {}).get('sizing_h')=='fill': continue
    if (n.get('prop_refs') or {}).get('characters') and n.get('width',0)>=200: continue
    if n.get('height',99)<=one*1.3: ids.append(n['id'])
print('fix',len(ids))
r=run([{"command":"node.get","params":{"id":i}} for i in ids],F,save=False)
st=[]
for i,g in zip(ids,r):
    al=g.get('textAlign','left');p=N[str(N[str(i)]['parent'])];free=not p.get('layout')
    st.append({"command":"node.set","params":{"id":i,"props":{"textAutoResize":"widthAndHeight"}}})
    st.append(("adj",i,al,g['width'],free))
s2=[x for x in st if isinstance(x,dict)];run(s2,F)
r2=run([{"command":"node.get","params":{"id":x[1]}} for x in st if isinstance(x,tuple)],F,save=False)
s3=[];w0_={x[1]:x[3]*1.15+4 for x in st if isinstance(x,tuple)}
for (_,i,al,w0,free),g in zip([x for x in st if isinstance(x,tuple)],r2):
    if g['width']<=w0_.get(i,1e9) and free and al in('center','right'):
        dx=(g['width']-w0)*(0.5 if al=='center' else 1)
        if abs(dx)>0.01: s3.append({"command":"node.set","params":{"id":i,"props":{"x":g['x']-dx}}})
rv=[x[1] for x,g in zip([x for x in st if isinstance(x,tuple)],r2) if g['width']>x[3]*1.15+4]
w0={x[1]:x[3] for x in st if isinstance(x,tuple)}
for i in rv: s3.append({"command":"node.set","params":{"id":i,"props":{"textAutoResize":"height","width":w0[i]}}})
print('revert',len(rv))
print('shift',len(s3));s3 and run(s3,F)

import sys,shutil;sys.path.insert(0,'.')
from lib import *
S,F=sys.argv[1],sys.argv[2];shutil.copy(S,F)
d=load(F);N=d['nodes'];st=[]
for n in N.values():
    if n.get('type')!='text' or '\n' in (n.get('characters') or n.get('text') or ''): continue
    s=n.get('style') or {};fs=s.get('font_size') or 0;lh=(s.get('line_height') or {})
    h=n.get('height') or 0;one=fs*(lh.get('value',120)/100 if lh.get('unit')=='percent' else 1.3)
    if n.get('width') and h and h<=one*1.3:
        st.append({"command":"node.set","params":{"id":n['id'],"props":{"width":n['width']+3}}})
print('fix',len(st))
for i in range(0,len(st),800): run(st[i:i+800],F)

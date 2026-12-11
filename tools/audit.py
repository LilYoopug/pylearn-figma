import sys,json,collections;sys.path.insert(0,'/home/claude/w/handoff/work')
import os;os.chdir('/home/claude/w/handoff/work')
from lib import *
d=load(sys.argv[1]);N=d['nodes']
c=collections.Counter();raw=collections.Counter();inst=0;keys=None
def isinst(n): return n.get('kind')=='instance' or 'type' not in n
def sz(n): return (round(n.get('width',0)),round(n.get('height',0)))
def hr(n): return bool(n.get('runs')) or any(hr(N[str(x)]) for x in n.get('children') or [] )
def w(i,top=False,depth=0):
    global inst,keys
    n=N[str(i)]
    if isinst(n): inst+=1;keys=keys or sorted(n.keys());return
    t=n['type']
    if depth>1: raw[(t,n['name'] if t!='text' else '(text)')]+=1
    for x in n.get('children') or []: w(x,False,depth+1)
w(d['pages'][0])
print('instances',inst,'raw',sum(raw.values()),collections.Counter(k[0] for k in raw.elements()))
print('instkeys',keys)
for k,v in raw.most_common():
    if k[0]!='text': print(k[0],k[1],v,end='; ')
allc=collections.Counter(n.get('type',n.get('kind')) for n in N.values());print('\n',allc)

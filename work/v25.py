import sys,shutil,re,collections;sys.path.insert(0,'.')
from lib import *
S,F=sys.argv[1],sys.argv[2];shutil.copy(S,F)
d=load(F);N=d['nodes'];SP=d['pages'][0]
scr={}
def mark(i,top):
    n=N[str(i)]
    if 'type' not in n and n.get('source'): scr.setdefault(n['source'],[]).append(top)
    for c in n.get('children') or []: mark(c,top)
for c in N[str(SP)]['children']: mark(c,re.sub(r'^\d+[_ ]*','',N[str(c)].get('name',''))[:22])
st=[];cnt=0
for n in N.values():
    if n.get('type')!='componentSet': continue
    vs=n['children'];names=[N[str(v)]['name'] for v in vs]
    if not any(re.search(r'\d+x\d+',x) for x in names): continue
    used=collections.Counter()
    for v,nm in zip(vs,names):
        if not re.search(r'\d+x\d+',nm): continue
        s=scr.get(v) or ['unused'];base=re.sub(r'[=,]',' ',collections.Counter(s).most_common(1)[0][0]).strip() or 'screen'
        used[base]+=1;lab=base if used[base]==1 else f'{base} {used[base]}'
        new=re.sub(r'Size=\d+(\.\d+)?x\d+(\.\d+)?( v\d+)?', 'Usage='+lab, nm)
        if new==nm: new='Usage='+lab
        st.append({"command":"node.set","params":{"id":v,"props":{"name":new}}});cnt+=1
print('rename',cnt)
run(st,F)
print([N[str(v)]['name'] for v in []])

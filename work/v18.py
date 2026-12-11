import sys,shutil,re,collections;sys.path.insert(0,'.')
from lib import *;from gen import hx
SRC,F=sys.argv[1],sys.argv[2];shutil.copy(SRC,F)
def C(c,**p): return {"command":c,"params":p}
css=open('/home/claude/w/repo/src/index.css').read()
def block(sel):
    b=css[css.index(sel):];b=b[:b.index('}')]
    return dict(re.findall(r'--([\w-]+):(#[0-9a-fA-F]+)',b))
dark=block(':root{');light=block(':root[data-theme="light"]')
def full(h): return ('#'+''.join(c*2 for c in h[1:])) if len(h)==4 else h.lower()
r=run([C('variable.createCollection',name='PyLearn Theme',modes=['Dark','Light'])],F)[0]
col=r.get('id',r.get('collection'))
run([C('variable.create',collection=col,name=k,type='color',values={'Dark':full(v),'Light':full(light.get(k,v))}) for k,v in dark.items() if len(v) in(4,7)],F)
tok={}
for k,v in dark.items():
    if len(v) in(4,7): tok.setdefault(full(v),[]).append(k)
d=load(F);N=d['nodes'];s=[];skip=0
ACC={full(dark[k]) for k in('green','green-d','blue','blue-d','pink','pink-d','gold','orange','red','red-d')}
def onacc(n):
    p=n.get('parent')
    while p is not None and str(p) in N:
        m=N[str(p)]
        f=[x for x in m.get('fills') or [] if x['type']=='solid' and x.get('visible',True)]
        if f and f[0].get('opacity',1)>.5: return hx(f[0]['color']) in ACC
        p=m.get('parent')
    return False
def pick(h,n,code):
    l=tok.get(h)
    if not l: return None
    pref=[k for k in l if k.startswith('code-')==code] or l
    if 'lock' in n.get('name','') and 'lock' in pref: return 'lock'
    return pref[0]
def walk(i,code):
    global skip
    n=N[str(i)];nm=n.get('name','').lower();code=code or nm.startswith('code') or 'snippet' in nm or 'editor' in nm or 'term' in nm
    if 'type' in n and not n.get('mirror') and not n.get('runs'):
        for key,field in(('fills','fills'),('strokes','strokes')):
            for j,p in enumerate(n.get(key) or []):
                if p['type']!='solid' or p['color'].get('a',1)<.999 or p.get('opacity',1)<.999: continue
                h=hx(p['color'])
                if h=='#ffffff' and onacc(n): skip+=1;continue
                k=pick(h,n,code)
                if k: s.append(C('variable.bind',ids=[i],field=f'{field}/{j}/color',variable=k))
    for c in n.get('children') or []: walk(c,code)
for p in d['pages']:
    for c in N[str(p)]['children']:
        if not N[str(c)].get('name','').startswith('label '): walk(c,False)
print('bind',len(s),'white-on-accent kept literal',skip)
for b in range(0,len(s),500): run(s[b:b+500],F)
# icon variant names: Size, Color
d=load(F);N=d['nodes']
def color(i):
    n=N[str(i)]
    for p in (n.get('fills') or [])+(n.get('strokes') or []):
        if n.get('type') in('vector','ellipse','rectangle') and p['type']=='solid':
            h=hx(p['color']);return tok.get(h,[h[1:]])[0]
    for c in n.get('children') or []:
        x=color(c)
        if x: return x
s=[]
for c in N[str(d['pages'][1])]['children']:
    n=N[str(c)]
    if n.get('type')=='componentSet' and n['name'].startswith('ICON/'):
        seen=collections.Counter()
        for v in n['children']:
            k=(round(N[str(v)]['width']),color(v) or 'none');seen[k]+=1
            s.append(C('node.set',id=v,props={'name':f'Size={k[0]}, Color={k[1]}'+(f' {seen[k]}' if seen[k]>1 else '')}))
if s: run(s,F)
print('icon variants renamed',len(s))

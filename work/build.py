# Rebuild pipeline: base figcraft -> components w/ props/variants -> screens swapped to instances. Usage: python3 build.py OUT.figcraft
import sys,shutil;sys.path.insert(0,'.')
from swap import *
BASE='/tmp/base.figcraft';F=sys.argv[1];shutil.copy(BASE,F)
def hx(c): return '#%02x%02x%02x'%tuple(round(c[k]*255) for k in'rgb')
def ctx():
    d=load(F);N=d['nodes'];sub=set()
    def w(i):
        sub.add(i)
        for c in N[str(i)].get('children',[]) or []: w(c)
    w(d['pages'][0]);return N,sub
N,sub=ctx()
sets={n['name']:n for n in N.values() if n['type']=='componentSet'}
# 1 MatTopic text props (Locked variant)
mt=sets['CARD/MatTopic'];v=N[str(mt['children'][0])]
inf=[N[str(c)] for c in N[str(v['children'][0])]['children'] if N[str(c)]['name']=='mat-topic-info'][0]
t=[c for c in inf['children'] if N[str(c)]['type']=='text']
run([{"command":"component.addProperty","params":{"id":t[0],"name":"title","type":"text"}},{"command":"component.addProperty","params":{"id":t[1],"name":"sub","type":"text"}}],F)
# 2 Tile Jump accent variants
N,sub=ctx();tile=[n for n in N.values() if n['name']=='PATH NODE/Tile'][0]
jv=[N[str(c)] for c in tile['children'] if N[str(c)]['name']=='State=Jump'][0]
jumps=[n for n in N.values() if n['id'] in sub and n['name']=='tile jump' and n['type']=='frame']
acc={}  # stroke hex -> screen node
for n in jumps: acc.setdefault(hx(n['strokes'][0]['color']),n)
base_hex=hx(jv['strokes'][0]['color']);vmap={base_hex:jv['id']}
NAMES=['Teal','Pink','Orange','Indigo','Purple']
for hexc,sn in acc.items():
    if hexc==base_hex: continue
    nm='Jump '+NAMES.pop(0)
    r=run([{"command":"component.addVariant","params":{"id":jv['id'],"property":"State","value":nm}}],F)
    nid=r[0].get('id') or r[0].get('ids',[None])[0]
    N2=load(F)['nodes'];root=N2[str(nid)];ic=N2[str(N2[str(root['children'][0])]['children'][0])]
    sh=sn['effects'][0]['color']
    run([{"command":"node.set","params":{"id":root['id'],"props":{"stroke":hexc,"effects":[{"type":"dropShadow","color":hx(sh),"offset":[0,5],"radius":0,"spread":0}]}}},
         {"command":"node.set","params":{"id":ic['id'],"props":{"fill":hexc}}}],F)
    vmap[hexc]=nid
# 3 swap
N,sub=ctx()
tv={n['name'].split('=')[1]:n['id'] for n in N.values() if n['type']=='component' and N[str(n['parent'])]['name']=='PATH NODE/Tile'}
mtv=[N[str(c)]['id'] for c in [n for n in N.values() if n['name']=='CARD/MatTopic' and n['type']=='componentSet'][0]['children']][0]
M={'tile cur':'Current','tile locked':'Locked','tile locked exam':'ExamLocked'}
jobs=[]
for n in N.values():
    if n['id'] not in sub or n['type']!='frame': continue
    if n['name'] in M: jobs.append((n['id'],tv[M[n['name']]],None))
    elif n['name']=='tile jump': jobs.append((n['id'],vmap[hx(n['strokes'][0]['color'])],None))
    elif n['name']=='mat-topic locked':
        inf=N[str(N[str(n['children'][0])]['children'][1])];tx=[N[str(c)]['characters'] for c in inf['children']]
        jobs.append((n['id'],mtv,{"title":tx[0],"sub":tx[1]}))
print(len(jobs),'jobs');swap(F,jobs)

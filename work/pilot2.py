import sys;sys.path.insert(0,'.')
from swap import *
F=sys.argv[1]
d=load(F);N=d['nodes']
scr=N[str(d['pages'][0])]
sub=set()
def w(i):
    sub.add(i)
    for c in N[str(i)].get('children',[]) or []: w(c)
w(scr['id'])
tv={n['name'].split('=')[1]:n['id'] for n in N.values() if n['type']=='component' and N[str(n['parent'])]['name']=='PATH NODE/Tile'}
mtset=[n for n in N.values() if n['name']=='CARD/MatTopic' and n['type']=='componentSet'][0]
M={'tile cur':'Current','tile locked':'Locked','tile jump':'Jump','tile locked exam':'ExamLocked'}
jobs=[]
for n in N.values():
    if n['id'] not in sub or n['type']!='frame': continue
    if n['name'] in M: jobs.append((n['id'],tv[M[n['name']]],None))
    if n['name']=='mat-topic locked':
        inf=N[str(N[str(n['children'][0])]['children'][1])]
        t=[N[str(c)]['characters'] for c in inf['children']]
        jobs.append((n['id'],mtset['children'][0],{"title":t[0],"sub":t[1]}))
print(len(jobs))
r,ids=swap(F,jobs);print(len(r),ids[:3])

import sys,glob
from diff import *
# usage: vc.py out.png n:y0:y1 [n:y0:y1 ...]  (ref|mine pairs side by side)
out=sys.argv[1];pairs=[]
for a in sys.argv[2:]:
    n,y0,y1=map(int,a.split(':'))
    ref=Image.open(glob.glob(f'refs/{n:02d}_*.png')[0]).convert('RGB').crop((0,y0,390,y1))
    m=mine(n-1).crop((0,y0,390,y1))
    p=Image.new('RGB',(800,y1-y0),'white');p.paste(ref,(0,0));p.paste(m,(410,0));pairs.append(p)
W=sum(p.size[0] for p in pairs)+20*(len(pairs)-1);Hh=max(p.size[1] for p in pairs)
c=Image.new('RGB',(W,Hh),'#888');x=0
for p in pairs: c.paste(p,(x,0));x+=p.size[0]+20
c.save(out)

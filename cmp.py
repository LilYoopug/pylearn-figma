import sys,glob
from PIL import Image
# usage: cmp.py NN idx   (idx = index of the frame in the run list)
COLS=[0,470,940,1410,1880,2350,2820]
pg=Image.open('v2/page.png')
def crop(idx,heights):
    col=idx%7;rowtop=0;rowmax=0
    for i,h in enumerate(heights):
        c=i%7
        if c==0 and i>0: rowtop+=rowmax+80;rowmax=0
        rowmax=max(rowmax,h)
        if i==idx: return pg.crop((COLS[col],rowtop,COLS[col]+390,rowtop+h))
for a in sys.argv[1:]:
    n,idx,*hs=a.split(',');n=int(n);idx=int(idx)
    ref=Image.open(glob.glob(f'refs/{n:02d}_*.png')[0]).convert('RGB')
    heights=[int(h) for h in hs]
    c=crop(idx,heights).convert('RGB');H=min(ref.size[1],1000)
    out=Image.new('RGB',(800,H),'white');out.paste(ref.crop((0,0,390,H)),(0,0));out.paste(c.crop((0,0,390,H)),(410,0));out.save(f'v2/cmp_{n:02d}.png')

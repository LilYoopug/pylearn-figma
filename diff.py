import glob,sys
import numpy as np
from PIL import Image
H=[int(x) for x in open('/tmp/hs.txt').read().split(',')]
COLS=[0,470,940,1410,1880,2350,2820]
pg=Image.open('v2/page.png').convert('RGB')
tops=[];rt=0;rm=0
for i,h in enumerate(H):
    if i%7==0 and i>0: rt+=rm+80;rm=0
    tops.append(rt);rm=max(rm,h)
def mine(i): return pg.crop((COLS[i%7],tops[i],COLS[i%7]+390,tops[i]+H[i]))
if __name__=='__main__':
    for i in range(35):
        n=i+1
        ref=Image.open(glob.glob(f'refs/{n:02d}_*.png')[0]).convert('RGB')
        m=mine(i);h=min(ref.size[1],m.size[1])
        a=np.asarray(ref.crop((0,0,390,h)),dtype=int);b=np.asarray(m.crop((0,0,390,h)),dtype=int)
        d=np.abs(a-b).mean(2)
        # worst 100px band
        bands=[d[y:y+100].mean() for y in range(0,h-99,50)] or [d.mean()]
        wy=int(np.argmax(bands))*50
        print(f"{n:02d} refH={ref.size[1]} myH={H[i]} mean={d.mean():.2f} worstband y={wy} ({max(bands):.1f})")

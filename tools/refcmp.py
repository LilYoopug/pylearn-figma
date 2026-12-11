import sys,glob,numpy as np;from PIL import Image;Image.MAX_IMAGE_PIXELS=None
R=sorted(glob.glob('refs/*.png'));P=Image.open(sys.argv[1]).convert('RGB');A=np.asarray(P,int)
# find screen tops: scan each column for first non-bg row after previous screen
bg=A[-1,-1];t=0;rm=0;out=[]
for i,f in enumerate(R):
    r=np.asarray(Image.open(f).convert('RGB'),int);h=r.shape[0]
    if i%7==0 and i: t+=rm+80;rm=0
    rm=max(rm,h);x=[0,470,940,1410,1880,2350,2820][i%7]
    s=A[t:t+h,x:x+390];m=np.abs(s-r[:s.shape[0]]).max(2)>40 if s.shape==r.shape else None
    out.append((i+1,f.split('/')[-1][:28],h,None if m is None else round(m.mean()*100,2)))
for o in out: print(*o)

import sys,glob;from PIL import Image;Image.MAX_IMAGE_PIXELS=None
R=sorted(glob.glob('refs/*.png'));P=Image.open(sys.argv[1]);H=[Image.open(f).size[1] for f in R]
def pos(i):
    t=0;rm=0
    for k in range(i+1):
        if k%7==0 and k: t+=rm+80;rm=0
        rm=max(rm,H[k])
    return [0,470,940,1410,1880,2350,2820][i%7],t
ims=[]
for s in sys.argv[2].split(','):
    i=int(s)-1;x,y=pos(i);y0,y1=[int(v) for v in sys.argv[3].split(':')] if len(sys.argv)>3 else (0,H[i])
    ims+= [Image.open(R[i]).crop((0,y0,390,y1)),P.crop((x,y+y0,x+390,y+y1))]
W=Image.new('RGB',(400*len(ims),max(i.size[1] for i in ims)),'white')
for k,im in enumerate(ims): W.paste(im,(k*400,0))
W.save('/tmp/s.png')

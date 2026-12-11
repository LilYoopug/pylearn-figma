import json,subprocess,glob,time,copy,numpy as np
from PIL import Image
C="fc/figcraft-0.20.0-linux-x86_64/bin/figcraft-cli"
import sys
steps=json.load(open('v2/applied.json'))
def score(f):
    g=dict(f,x=0,y=0)
    json.dump([{"command":"node.create","params":g}],open('/tmp/t.json','w'))
    subprocess.run([C,"run","00_init.json","--out","/tmp/t.figcraft"],capture_output=True)
    subprocess.run([C,"run","/tmp/t.json","--in","/tmp/t.figcraft","--out","/tmp/t.figcraft","--in-place"],capture_output=True)
    subprocess.run([C,"render","/tmp/t.figcraft","-o","/tmp/t.png","--scale","1"],capture_output=True)
    a=np.asarray(Image.open('/tmp/t.png').convert('RGB'),dtype=int);b=np.asarray(Image.open(glob.glob(f'refs/{n:02d}_*.png')[0]).convert('RGB'),dtype=int)
    h=min(len(a),len(b));return np.abs(a[:h,:390]-b[:h,:390]).mean()
def node(f,path):
    for i in path: f=f["children"][i]
    return f
def knobs(f,path=()):
    p=f.get("props",{})
    if f.get("children") and p.get("layout"):
        if p["layout"]=="vertical":
            yield path,"top";yield path,"bot"
            if len(f["children"])>1: yield path,"gap"
    for i,c in enumerate(f.get("children",[])): yield from knobs(c,path+(i,))
def apply(f,path,k,d):
    p=node(f,path)["props"]
    if k=="gap": v=(p.get("gap") or 0)+d; p["gap"]=v
    else:
        q=p.get("padding") or 0; q=[q]*4 if not isinstance(q,list) else list(q)
        i=0 if k=="top" else 2; v=q[i]+d; q[i]=v; p["padding"]=q
    return v>=0
T=time.time()
ov=json.load(open('overrides.json')) if glob.glob('overrides.json') else {}
for n in map(int,sys.argv[1:]):
    f=steps[n-1]["params"];best=score(f);start=best;ks=list(knobs(f));done=ov.setdefault(str(n),[]);lim=time.time()+(280/len(sys.argv[1:]))
    for path,k in ks:
        if time.time()>lim: break
        for d in (1,-1,3,-3):
            g=copy.deepcopy(f)
            if not apply(g,path,k,d): continue
            s=score(g)
            if s<best-0.05: f,best=g,s;done.append([list(path),k,d]);break
    print(n,round(start,2),'->',round(best,2),len(done),len(ks))
    json.dump(ov,open('overrides.json','w'))


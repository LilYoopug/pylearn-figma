import json,subprocess,copy,lorem
C="fc/figcraft-0.20.0-linux-x86_64/bin/figcraft-cli";F="v2/out.figcraft"
src=open('comp_list.py').read();ns={}
exec(src[:src.index('def texts')],ns)
S,CAT,cat=ns['S'],ns['CAT'],ns['cat']
def run(st,save=True):
    json.dump(st,open('/tmp/c.json','w'))
    r=subprocess.run([C,"run","/tmp/c.json","--in",F]+(["--out",F,"--in-place"] if save else []),capture_output=True,text=True)
    o=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
    if r.returncode: print(r.stdout[-600:],r.stderr[:600]);raise SystemExit(1)
    return o
pick={}
def w(n,root=False):
    nm=n.get("name","")
    if not root and (n.get("type")!="text" or nm=="ob-input"):
        c=cat(nm)
        if c: pick.setdefault((c,nm),n)
    for k in n.get("children",[]): w(k)
for s in S: w(s["params"],True)
keys=list(pick)
found=run([{"command":"node.find","params":{"name":k[1]}} for k in keys],False)
cand=[f["result"]["ids"][:60] for f in found]
allg=iter(run([{"command":"node.get","params":{"id":i}} for l in cand for i in l],False))
got=[]
for k,l in zip(keys,cand):
    gs=[next(allg) for _ in l]
    ex=[g for g in gs if g["result"].get("node",g["result"]).get("name")==k[1]]
    if not ex: print("inexact",k[1])
    got.append((ex or gs)[0])
def size(o,k):
    r=o["result"]; r=r.get("node",r)
    if k in r: return r[k]
    for key in("bounds","size","rect"):
        if key in r: return r[key][k]
    raise SystemExit("no size: "+json.dumps(r)[:600])
def title(t,x,y,s):
    return {"command":"node.create","params":{"type":"text","text":t,"name":"title "+t,"x":x,"y":y,"props":{"fill":"#ffffff","fontFamily":"DINNextRoundedLTW04-Bold","fontSize":s,"textAutoResize":"widthAndHeight"}}}
SKIP={'scrim','.line'}
steps=[{"command":"page.add","params":{"name":"Components"}},title("PyLearn Components",0,0,40)]
steps[1]["params"]["props"]["fill"]="#141f24"
made=[];icons=[];W,PAD,GAP=1200,32,32
cols=[90,90,90]
for c in CAT:
    items=[(k,size(g,"width"),size(g,"height")) for k,g in zip(keys,got) if k[0]==c and k[1] not in SKIP]
    if not items: continue
    if c=="ICON": items=[(k,32,32) for k,_,_ in items]
    items.sort(key=lambda t:(0 if t[2]<70 else 1 if t[2]<180 else 2,t[0][1]))
    pos=[];x=0;y=0;rm=0
    for k,wd,ht in items:
        cell=max(wd+24,len(k[1])*8,96)
        if x and x+cell>W-2*PAD: x=0;y+=rm+GAP;rm=0
        pos.append((k,wd,ht,x,y));x+=cell+GAP;rm=max(rm,ht+50)
    ph=y+rm+PAD*2+48
    col=cols.index(min(cols));px=col*(W+48);py=cols[col];cols[col]+=ph+48
    steps.append({"command":"node.create","params":{"type":"rectangle","name":"section "+c,"x":px,"y":py,"width":W,"height":ph,"props":{"fill":"#e8ebf2","stroke":"#b9c0d0","strokeWeight":2,"cornerRadius":20}}})
    h=title(c,px+PAD,py+PAD-8,26);h["params"]["props"]["fill"]="#141f24";steps.append(h)
    for k,wd,ht,x,y in pos:
        X,Y=px+PAD+x,py+PAD+48+y
        n=copy.deepcopy(pick[k]);n.setdefault("type","frame")
        n.update(x=X,y=Y+26,width=wd,height=ht,name=f"{c}/{k[1]}")
        p=n.setdefault("props",{});lorem.apply(n);n["x"]=X+12;n["y"]=Y+38
        steps.append({"command":"node.create","params":{"type":"rectangle","name":"preview bg","x":X,"y":Y+26,"width":wd+24,"height":ht+24,"props":{"fill":"#141f24","cornerRadius":12}}})
        if n["type"]!="vector": p["sizingH"]="fixed";p["sizingV"]="fixed"
        t=title(k[1],X,Y,13);t["params"]["props"]["fill"]="#4a5568";steps.append(t)
        if c=="ICON":
            child=dict(n,x=24,y=24,name="glyph");o=pick[k]
            child.pop("width",None);child.pop("height",None)
            if "width" in o: child["width"],child["height"]=o["width"],o["height"]
            if o.get("type")!="vector": child["props"]={a:b for a,b in p.items() if a not in("sizingH","sizingV")}
            n={"type":"frame","name":f"{c}/{k[1]}","x":X+12,"y":Y+38,"width":96,"height":96,"props":{"fill":"none"},"children":[child]}
            icons.append(len(steps))
        made.append(len(steps));steps.append({"command":"node.create","params":n})
out=run(steps)
def nid(o):
    r=o["result"];return r.get("id") or r.get("ids",[None])[0]
mids=[nid(out[i]) for i in made]
pg={"command":"page.select","params":{"index":1}}
import io,base64
from PIL import Image
wr=[nid(out[i]) for i in icons];ch=[out[i]["result"]["children"][0]["id"] for i in icons]
info=run([pg]+[{"command":"node.get","params":{"id":i}} for i in ch],False)[1:]
ex=run([pg]+[{"command":"file.export","params":{"ids":[i],"format":"png","scale":4,"includeBoundingBox":True}} for i in wr],False)[1:]
fix=[pg]
for w_,c_,g,e in zip(wr,ch,info,ex):
    r=e["result"];d=r.get("data") or r["files"][0]["data"]
    im=Image.open(io.BytesIO(base64.b64decode(d))).convert("RGBA")
    assert im.size==(384,384),im.size
    bx=[v/4 for v in im.getchannel("A").point(lambda a:255 if a>20 else 0).getbbox()]
    g=g["result"].get("node",g["result"]);cx,cy=g["x"],g["y"]
    bw,bh=bx[2]-bx[0],bx[3]-bx[1];f=28/max(bw,bh)
    fix+=[{"command":"transform.scale","params":{"ids":[c_],"factor":f}},
      {"command":"node.set","params":{"id":w_,"props":{"width":32,"height":32}}},
      {"command":"node.set","params":{"id":c_,"props":{"x":16-((bx[0]-cx)*f+bw*f/2),"y":16-((bx[1]-cy)*f+bh*f/2)}}}]
run(fix+[{"command":"page.select","params":{"index":0}}])
run([pg]+[{"command":"component.create","params":{"ids":[i]}} for i in mids]+[{"command":"page.setBackground","params":{"color":"#c9cedb"}},{"command":"page.select","params":{"index":0}}])
a=run([pg,{"command":"node.find","params":{"name":"pitfall text","type":"text"}},{"command":"node.find","params":{"name":"t-com","type":"text"}}],False)
fx=[{"command":"text.style","params":{"id":i,"start":0,"end":10,"textFills":[{"type":"solid","color":"#f5a632"}]}} for i in a[1]["result"]["ids"]]
fx+=[{"command":"text.style","params":{"id":i,"fontFamily":"JetBrains Mono","fontStyle":"Bold Italic"}} for i in a[2]["result"]["ids"]]
if fx: run([pg]+fx+[{"command":"page.select","params":{"index":0}}])
run([pg]) if False else None
json.dump([pg,{"command":"component.list","params":{}}],open('/tmp/c.json','w'))
l=run([pg,{"command":"component.list","params":{}}],False)[1]["result"]
print("picked",len(keys),"components",len(l))

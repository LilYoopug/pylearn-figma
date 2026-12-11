from comp import *
import json
from b06_07 import footnav,pagehead
from b05 import unit_head,star,shd,U
from b22 import lock_icon
GX=58;TL=62;GY=54;X0=(390-(3*TL+2*GX))//2   # 44
def at(d,x,y): d["x"]=x;d["y"]=y; return d
def ff_icon(s,c):
    k=s/32; return vec(scale_path("M5 7.5v17L16.5 16zM16.5 7.5v17L28 16z",k),s,c,0,"FastForward",fill=c)
def tile(kind,hue,shade,exam=False):
    if kind=="cur": ic=star(28); fill,stk,sh=hue,None,shade
    elif kind=="jump": ic=ff_icon(26,hue); fill,stk,sh=PANEL2,hue,shade
    else: ic=lock_icon(24,MUTE); fill,stk,sh=PANEL2,LINE,LOCKD
    t=Hh([ic],w=302 if exam else TL,h=56 if exam else TL,r=18,fill=fill,stroke=stk,main="center",cross="center",name="tile "+kind+(" exam" if exam else ""))
    t["props"]["sizingH"]="fixed"; t["props"]["sizingV"]="fixed"
    if sh: t["props"]["effects"]=shd(sh,5)
    return t
def tip(label,hue,shade,cx,top):
    t=Hh([tx(label,11.84,hue,700,lh="100%",ls="4%",name="tip text")],pad=[4,10,4,10],fill=BG,stroke=hue,r=10,cross="center",name="tile-tip")
    t["props"]["effects"]=shd(shade,3); t["_cx"]=cx; t["_top"]=top
    return t
def unit_frame(ui,u,y,pressed=False):
    first=ui==0; last=ui==len(U)-1
    off=0 if first else 47.6
    H=off+20+404+(4 if last else 8)+(0 if last else 12)
    kids=[]
    if not first:
        sb=Hh([rect(10,2,LINE,name="line",fillw=True),tx(f"Unit {ui+1} · {u['title']}",14.4,DIM,700,lh="150%",ls="3%",name="sbreak text"),rect(10,2,LINE,name="line",fillw=True)],gap=14,cross="center",w=358,name="sbreak")
        sb["props"]["sizingH"]="fixed"; kids.append(at(sb,16,18))
    hue,shade=u["hue"],u["shade"]
    pos=[]
    for i in range(10):
        if i==9: pos.append((X0,off+20+3*(TL+GY),"exam",True)); continue
        row,p=divmod(i,3); rev=row%2==1; col=2-p if rev else p
        d="down" if p==2 else ("left" if rev else "right")
        pos.append((X0+col*(TL+GX),off+20+row*(TL+GY),d,False))
    # lines first (under tiles)
    for x,yy,d,ex in pos:
        if d=="right": kids.append(at(rect(GX,4,LINE,name="path line"),x+TL,yy+TL/2-2))
        elif d=="left": kids.append(at(rect(GX,4,LINE,name="path line"),x-GX,yy+TL/2-2))
        elif d=="down": kids.append(at(rect(4,GY-5,LINE,name="path line"),x+TL/2-2,yy+TL+5))
    for i,(x,yy,d,ex) in enumerate(pos):
        l=u["lessons"][i]
        kind="cur" if (ui==0 and i==0) else ("jump" if (ui>0 and i==0) else "locked")
        py=5 if (pressed and kind=="cur") else 0
        if kind=="cur":
            ring=rect(TL+14,TL+14,None,hue,2.5,23,"pulse ring",dashes=[6,4]); kids.append(at(ring,x-7,yy-7+py))
        kids.append(at(tile(kind,hue,shade,ex) if not py else _pressed(hue),x,yy+py))
        if kind in("cur","jump"):
            tp=tip("MULAI" if kind=="cur" else "LOMPAT KE SINI?",hue,shade,x+TL/2,yy-26)
            kids.append(tp)
    return F(kids,w=390,h=H,name=f"unit {ui+1}"),H
def _pressed(hue):
    t=tile("cur",hue,hue); t["props"].pop("effects",None); return t
def fixtips(fr):
    # center tips: text width unknown -> use fixed widths measured from ref (MULAI 60, LOMPAT 121)
    for k in fr["children"]:
        if k.get("name")=="tile-tip":
            w=60 if k["children"][0]["text"]=="MULAI" else 121
            k["props"]["sizingH"]="fixed"; k["width"]=w; k["props"]["mainAlign"]="center"
            k["x"]=round(k.pop("_cx")-w/2,2); k["y"]=round(k.pop("_top"),2)
def build(name,pop):
    kids=[];y=167.6
    for ui,u in enumerate(U):
        f,H=unit_frame(ui,u,y,pressed=pop); fixtips(f); kids.append(at(f,0,round(y,2))); y+=H
    hd=V([pagehead("Belajar"),V([unit_head(0,U[0])],pad=[16,16,12,16],fillw=True,fill=BG,name="banner wrap")],w=390,fill=BG,name="learn-sticky")
    kids.append(at(hd,0,0))
    if pop:
        u=U[0];hue,shade=u["hue"],u["shade"]
        b=tx(u["lessons"][0][1],18.4,TEXT,700,lh="115%",fillw=True,name="b")
        s=tx("Pelajaran 1 dari 10",15.2,"#ffffffe6",500,lh="150%",fillw=True,name="span")
        go=Hh([tx("MULAI +15 XP",15.2,shade,700,lh="100%",ls="4%",al="center",name="label")],fill="#ffffff",r=14,main="center",cross="center",fillw=True,h=48,name="wide go")
        go["props"]["effects"]=[{"type":"dropShadow","color":"#0003","offset":[0,4],"radius":0,"spread":0}]
        sp=V([s],pad=[0,0,10,0],fillw=True,name="span wrap")
        pv=V([b,sp,go],gap=4,pad=[14,16,16,16],fill=hue,r=16,w=272,name="popover pop-left")
        pv["props"]["effects"]=[{"type":"dropShadow","color":"#0007","offset":[0,12],"radius":26,"spread":0}]
        kids.append(at(pv,X0,261.6))
    kids.append(footnav("home"))
    return F(kids,w=390,h=H_of(3 if not pop else 4),fill=BG,clip=True,name=name)
FR=[build("03 learn home",False),build("04 learn lesson popover",True)]

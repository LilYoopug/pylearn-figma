from comp import *
import json
from b06_07 import footnav,pagehead,fixarc,explode
from b22 import lock_icon
U=json.load(open('v2/units.json'))
def shd(c,y=5): return [{"type":"dropShadow","color":c,"offset":[0,y],"radius":0,"spread":0}]
def P(d,s,col,sw,fill=None,nm="p"):
    v=vec(explode(fixarc(d)),s,col,sw,nm,fill=fill); v["x"]=0;v["y"]=0; return v
def modicon(uid,s=32):
    W="#ffffff"; K=[]
    def R(x,y,w,h,r,sw=2.9):
        e=rect(w,h,None,W,sw,r,"r"); e["x"]=x;e["y"]=y; return e
    def C(cx,cy,r):
        e=ell(2*r,2*r,W,None,0,"dot"); e["x"]=cx-r;e["y"]=cy-r; return e
    if uid=="u1":
        K=[R(4,6,24,20,4.5),P("M9.5 13l4 3-4 3M16.5 19h5.5",32,W,2.9)]
    elif uid=="u2":
        K=[P("M16 25.5v-10M16 15.5L7 6.5M7 12.5v-6h6M16 15.5L25 6.5M25 12.5v-6h-6",32,W,3.2)]
    elif uid=="u3":
        K=[C(7.5,9,2.2),C(7.5,16,2.2),C(7.5,23,2.2),P("M13 9h12.5M13 16h12.5M13 23h12.5",32,W,3.2)]
    elif uid=="u4":
        K=[P("M7.2 14.2A8.8 8.8 0 0123.3 10.2M24 6.3v4.4h-4.4M24.8 17.8A8.8 8.8 0 018.7 21.8M8 25.7v-4.4h4.4",32,W,3.1)]
    elif uid=="u5":
        K=[P("M7.2 10.5h3.6a3.3 3.3 0 114.8 0h3.6a2.5 2.5 0 012.5 2.5v3.1a3.3 3.3 0 110 4.8V24a2.5 2.5 0 01-2.5 2.5h-12a2.5 2.5 0 01-2.5-2.5V13a2.5 2.5 0 012.5-2.5z",32,W,2.9)]
    elif uid=="u6":
        K=[R(4.5,7.5,9,9,2.5),P("M13.5 13.5v4c0 3.6-2.2 5.8-6 6.8",32,W,2.9),R(18.5,7.5,9,9,2.5),P("M27.5 13.5v4c0 3.6-2.2 5.8-6 6.8",32,W,2.9)]
    else:
        e=ell(19,7.2,None,W,2.9,"ellipse"); e["x"]=6.5;e["y"]=4.9
        K=[e,P("M6.5 8.5v15c0 2 4.3 3.6 9.5 3.6s9.5-1.6 9.5-3.6v-15M6.5 16c0 2 4.3 3.6 9.5 3.6s9.5-1.6 9.5-3.6",32,W,2.9)]
    return F(K,w=s,h=s,name="ModuleIcon")
def unit_head(ui,u):
    t=V([tx(f"UNIT {ui+1}",13.12,"#ffffffd9",700,lh="150%",ls="4%",name="small"),tx(u["title"],20,TEXT,700,lh="120%",name="b")],pad=[8,18,8,18],main="center",fillw=True,name="ub-text")
    ic=Hh([modicon(u["id"])],w=72,main="center",cross="center",stroke="#00000033",sides=(0,0,0,2),name="ub-icon")
    ic["props"]["sizingV"]="fill"
    h=Hh([t,ic],fill=u["hue"],r=18,fillw=True,h=62,name="mat-unit-head")
    h["props"]["minHeight"]=62; h["props"]["effects"]=shd(u["shade"]); h["props"]["sizingV"]="hug"; ic["props"]["sizingV"]="fill"
    return h
def star(s=22,c="#fff"):
    k=s/32; return vec(scale_path("M16 3l3.6 7.6 8.4 1-6.2 5.8 1.7 8.3L16 21.5 8.5 25.7l1.7-8.3L4 11.6l8.4-1z",k),s,c,2*k,"Star",fill=c)
def chk(s=22,c="#fff"):
    k=s/24; return vec(f"M{5*k:.2f} {12.5*k:.2f} L{9.5*k:.2f} {17*k:.2f} L{19*k:.2f} {7.5*k:.2f}",s,c,3.2*k,"Check")
def arrow(up,s=18,c=DIM):
    k=s/24
    d="M12 20V5M5.5 11.5L12 5l6.5 6.5" if up else "M12 4v15M5.5 12.5L12 19l6.5-6.5"
    return vec(scale_path(d,k),s,c,3.4*k,"Arrow")
def topic(ui,li,u,l,state,openc=None):
    lid,title,exam=l
    hue,shade=u["hue"],u["shade"]
    if state=="lock": ic=Hh([lock_icon(20,"#6b7f88")],w=44,h=44,r=13,fill=LOCK,main="center",cross="center",name="mat-topic-ic lock")
    else: ic=Hh([chk(22) if state=="done" else star(22)],w=44,h=44,r=13,fill=hue,main="center",cross="center",name="mat-topic-ic "+state)
    ic["props"]["effects"]=shd(LOCKD if state=="lock" else shade,4)
    sm={"done":"Selesai · 2 bagian","cur":"Level saat ini · 2 bagian","lock":"Terkunci · Capai level ini untuk membuka"}[state]
    info=V([tx(f"{ui+1}.{li+1} {title}",17.28,TEXT,700,lh="120%",ls="-5%" if len(title)>=27 else None,fillw=True,name="b"),tx(sm,13.76,DIM,700,lh="150%",ls="-3%" if state=="lock" else None,fillw=True,name="small")],gap=2,fillw=True,name="mat-topic-info")
    row=[ic,info]
    if state!="lock": row.append(arrow(state=="cur"))
    btnrow=Hh(row,gap=14,pad=[12,14,12,14],cross="center",fillw=True,name="mat-topic-btn")
    kids=[btnrow]
    if state=="cur":
        syn=tx("Tampilkan teks dan angka dengan print(), pisahkan beberapa item dengan koma, serta dokumentasikan kode menggunakan komentar #.",15.68,DIM,500,lh="148%",fillw=True,name="lab-desc")
        def pill(t): return Hh([tx(t,13.12,ACC,700,lh="120%",ls="-4%")],pad=[4,10,4,10],fill=PANEL2,stroke=LINE,r=10,name="mat-tag-pill")
        tags=Hh([pill("print()"),pill("multi-argumen"),pill("komentar #")],gap=8,name="mat-tags")
        def b2(t,k):
            b=btn(t,k,True,True,name="btn "+k); b["props"]["minWidth"]=0
            b["children"][0]["props"]["fontSize"]=14.4; b["props"]["padding"]=[12,10,12,10]; b["props"]["sizingV"]="fixed"; b["props"]["height"]=48; return b
        acts=Hh([b2("BUKA MATERI","primary"),b2("MULAI KUIS","sec")],gap=10,fillw=True,name="mat-syn-actions")
        kids.append(V([syn,tags,acts],gap=12,pad=[14,16,16,16],fill=BG,stroke=LINE,sides=(2,0,0,0),fillw=True,name="mat-synopsis"))
    t=V(kids,fill=BG if state=="lock" else PANEL2,stroke=hue if state=="cur" else LINE,sides=(2,2,4,2),r=16,fillw=True,clip=True,opacity=.65 if state=="lock" else None,name="mat-topic"+(" locked" if state=="lock" else "")+(" open" if state=="cur" else ""))
    return t
def s05():
    units=[]
    for ui,u in enumerate(U):
        ts=[]
        for li,l in enumerate(u["lessons"]):
            st="cur" if (ui,li)==(0,0) else "lock"
            ts.append(topic(ui,li,u,l,st))
        units.append(V([unit_head(ui,u),V(ts,gap=10,fillw=True,name="mat-topics")],gap=12,fillw=True,name="mat-unit"))
    wrap=V(units,gap=16,pad=[16,16,16,16],fillw=True,name="padded mat-wrap")
    f=screen("05 materi list",[pagehead("Materi"),wrap],H_of(5))
    f["children"].append(footnav("book"))
    return f
FR=[s05()]

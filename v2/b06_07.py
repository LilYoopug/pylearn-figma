from comp import *
import re
ACCS10=[("#ff4c4b","#c43a39"),("#f5a632","#cc831a"),("#e09b00","#b37800"),("#58cc04","#4ba600"),("#14b8a6","#0f8f80"),
("#4bb0f6","#4099d6"),("#6366f1","#4b4ed1"),("#b47aff","#8e52db"),("#f886d0","#cc6ba7"),("#f43f5e","#c82342")]
def sh(d): return [{"type":"dropShadow","color":d,"offset":[0,4],"radius":0,"spread":0}]
def fixarc(d):
    return re.sub(r'([\d.]+ [\d.]+ \d+ )([01])([01])(?=[-\d.])',r'\1\2 \3 ',d)
def icon_home(s=30,c=DIM):
    k=s/32; return vec(scale_path(fixarc("M16 3.5L3.6 14.3a1.6 1.6 0 001 2.8H6V25a3 3 0 003 3h4.5v-7h5v7H23a3 3 0 003-3v-7.9h1.4a1.6 1.6 0 001-2.8z"),k),s,c,0.01,"NavHome",fill=c)
def icon_book(s=30,c=DIM):
    k=s/32; return vec(scale_path("M5 6c4-1.5 8-1 11 1.5C19 5 23 4.5 27 6v19c-4-1.5-8-1-11 1.5C13 24 9 23.5 5 25z",k),s,c,0.01,"Book",fill=c)
GEAR="M19.4 15a1.65 1.65 0 00.33 1.82l.06.06a2 2 0 01-2.83 2.83l-.06-.06a1.65 1.65 0 00-1.82-.33 1.65 1.65 0 00-1 1.51V21a2 2 0 01-4 0v-.09a1.65 1.65 0 00-1-1.51 1.65 1.65 0 00-1.82.33l-.06.06a2 2 0 01-2.83-2.83l.06-.06a1.65 1.65 0 00.33-1.82 1.65 1.65 0 00-1.51-1H3a2 2 0 010-4h.09a1.65 1.65 0 001.51-1 1.65 1.65 0 00-.33-1.82l-.06-.06a2 2 0 012.83-2.83l.06.06a1.65 1.65 0 001.82.33h.01a1.65 1.65 0 001-1.51V3a2 2 0 014 0v.09a1.65 1.65 0 001 1.51 1.65 1.65 0 001.82-.33l.06-.06a2 2 0 012.83 2.83l-.06.06a1.65 1.65 0 00-.33 1.82v.01a1.65 1.65 0 001.51 1H21a2 2 0 010 4h-.09a1.65 1.65 0 00-1.51 1z"
def explode(d):
    def f(m):
        n=m.group(2).split(); out=[]
        for i in range(0,len(n),7): out.append(m.group(1)+" "+" ".join(n[i:i+7]))
        return " ".join(out)+" "
    return re.sub(r'(a) ((?:[-\d.]+ ?)+)',f,d)
def icon_gear(s=30,c=DIM):
    k=s/24; v=vec(explode(scale_path(fixarc(GEAR),k))+" "+explode(scale_path(fixarc("M15.2 12a3.2 3.2 0 11-6.4 0 3.2 3.2 0 016.4 0z"),k)),s,c,2.3*k,"NavSettings"); return v
def footnav(active):
    items=[("home",icon_home),("book",icon_book),("set",icon_gear)]
    bs=[]
    for key,fn in items:
        on=key==active
        b=Hh([fn(30,ACC if on else DIM)],pad=[10,14,10,14],r=14,fill=ACCS if on else None,stroke=ACCD if on else None,cross="center",main="center",name="navbtn"+(" active" if on else ""))
        if not on: b["props"]["strokeWeight"]=0
        bs.append(b)
    n=Hh(bs,pad=[0,12,0,12],fill=BG,stroke=LINE,sides=(2,0,0,0),w=390,h=68,main="spaceAround",cross="center",name="footnav")
    n["x"]=0;n["y"]=776;n["props"]["absolute"]=True
    return n
def pagehead(t):
    return Hh([tx(t,24,TEXT,700,lh="115%",name="h1")],pad=[16,16,16,16],fill=BG,stroke=LINE,sides=(0,0,2,0),fillw=True,cross="center",name="pagehead")
def card(children,gap=12): return V(children,gap=gap,pad=[18,18,18,18],stroke=LINE,r=18,fill=BG,fillw=True,name="widget settings-card")
def s06():
    inp=Hh([tx("Budi",16,TEXT,700,fillw=True,name="input text")],pad=[11,14,11,14],fill=PANEL2,stroke=LINE,r=16,h=48,fillw=True,cross="center",name="ob-input")
    inp["props"]["minWidth"]=0
    save=btn("SIMPAN","primary",False,name="settings-save-btn"); save["props"]["minWidth"]=104
    c1=card([tx("Nama",20,TEXT,700,lh="115%",name="h2"),Hh([inp,save],gap=10,cross="center",fillw=True,name="settings-name-row")])
    def ch(l,on):
        t=tx(l,15.2,ACC if on else DIM,700,lh="100%",ls="2%",al="center",name="label")
        return Hh([t],pad=[12,14,12,14],r=14,fill=ACCS if on else PANEL2,stroke=ACC if on else LINE,sides=(2,2,4,2),h=48,fillw=True,main="center",cross="center",name="settings-choice"+(" on" if on else ""))
    c2=card([tx("Tema",20,TEXT,700,lh="115%",name="h2"),Hh([ch("Gelap",True),ch("Terang",False)],gap=10,fillw=True,name="settings-seg")])
    cw=(358-4-36-40)/5
    def sw(i,hexc,dk):
        on=i==5
        kids=[]
        if on:
            ring=rect(cw+10,58,None,hexc,3,19,"outline"); ring["x"]=-5;ring["y"]=-5
            kids.append(ring)
        s=F([vec(f"M{5*22/24:.2f} {12.5*22/24:.2f} L{9.5*22/24:.2f} {17*22/24:.2f} L{19*22/24:.2f} {7.5*22/24:.2f}",22,"#fff",2.9*22/24,"Check")] if on else [],w=cw,h=50,fill=hexc,stroke="#ffffff" if on else None,r=14,main="center",cross="center",name="swatch")
        if on:
            s["children"][0]["x"]=(cw-22)/2;s["children"][0]["y"]=14
        s["props"]["effects"]=sh(dk)
        kids.append(s)
        return F(kids,w=cw,h=50,name="settings-swatch-btn"+(" on" if on else ""))
    rows=[Hh([sw(i,*ACCS10[i]) for i in range(r*5,r*5+5)],gap=10,name="row") for r in (0,1)]
    c3=card([tx("Aksen",20,TEXT,700,lh="115%",name="h2"),V(rows,gap=10,name="settings-accents")])
    reset=Hh([tx("RESET PROGRES",15.2,RED,700,lh="100%",ls="4%",al="center",name="label")],h=48,fillw=True,r=14,fill=BG,stroke=LINE,main="center",cross="center",name="wide out")
    reset["props"]["effects"]=sh(LINE)
    c4=card([tx("Progres",20,TEXT,700,lh="115%",name="h2"),reset])
    pad=V([c1,c2,c3,c4],gap=16,pad=[16,16,16,16],fillw=True,name="padded settings-wrap")
    return V([pagehead("Pengaturan"),pad,footnav("set")],w=390,h=844,fill=BG,clip=True,name="06 Settings")
FR=[s06()]
from b22 import lock_icon
from b27_28_21_34_35 import center,pdim,h1c
def s07():
    b=btn("KEMBALI KE MATERI","primary",True); b["props"]["minWidth"]=220
    p=tx("Selesaikan level sebelumnya untuk membuka String & Tanda Kutip.",16,DIM,500,lh="150%",al="center",w=342,name="p")
    return screen("07 Materi reader locked",[center([F([lock_icon(56,MUTE)],w=56,h=56,name="mat-locked-hero"),h1c("Topik Terkunci"),p,b])],844)
FR=[s06(),s07()]

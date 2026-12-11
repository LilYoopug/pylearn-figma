import sys; sys.path.insert(0,'v2')
from comp import *
from b05 import modicon,U,P
from b09_13_20 import editor
from b27_28_21_34_35 import play_icon,run_chip
from b22 import lock_icon
HUE,SHADE="#58cc04","#59a700"
def head():
    back=Hh([arrow_left(20)],w=44,h=44,r=12,stroke=LINE,main="center",cross="center",name="back")
    crumb=V([tx("UNIT 1 · 1.1",12.16,DIM,700,lh="150%",ls="4%",name="small"),tx("print() & Komentar",17.28,TEXT,700,lh="120%",name="b")],fillw=True,name="mat-reader-crumb")
    return Hh([back,crumb],gap=12,pad=[12,16,12,16],fill=BG,stroke=LINE,sides=(0,0,2,0),fillw=True,cross="center",name="mat-reader-head")
def hero():
    r_=rect(15,12.5,None,HUE,1.8,2.8,"r");r_["x"]=2.5;r_["y"]=3.75
    ic=F([r_,P("M5.9 8.1l2.5 1.9-2.5 1.9M10.3 11.9h3.4",20,HUE,1.8)],w=20,h=20,name="ModuleIcon")
    badge=Hh([ic,tx("Unit 1: Dasar Python",14.72,HUE,700,name="badge text")],gap=8,cross="center",name="mat-hero-badge")
    def pill(t): return Hh([tx(t,13.12,ACC,700,lh="120%",ls="-4%")],pad=[4,10,4,10],fill=PANEL2,stroke=LINE,r=10,name="mat-tag-pill")
    tags=Hh([pill("print()"),pill("multi-argumen"),pill("komentar #")],gap=8,name="mat-tags")
    kids=[badge,tx("print() & Komentar",24,TEXT,700,lh="115%",fillw=True,name="h1"),
      tx("Tampilkan teks dan angka dengan print(), pisahkan beberapa item dengan koma, serta dokumentasikan kode menggunakan komentar #.",16.8,SUB,500,lh="150%",fillw=True,name="mat-hero-lead"),tags]
    return V(kids,gap=12,pad=[20,20,19,20],fill=PANEL2,stroke=HUE,sides=(2,2,4,2),r=18,fillw=True,name="mat-hero")
def h2(t): return V([tx(t,20,TEXT,700,lh="115%",fillw=True,name="h2")],pad=[0,0,6,0],fillw=True,name="h2 wrap")
def body_t(t): return tx(t,16,DIM,500,lh="155%",fillw=True,name="mat-sec-body")
def sec(title,body,code,pitfall=None):
    c=code_block(code); c["props"]["clip"]=True
    kids=[h2(title),body_t(body),V([c,run_chip()],gap=10,fillw=True,name="mat-sec-code")]
    if pitfall:
        t=Hh([tx("Perhatian:",15.04,ORANGE,700,lh="145%"),tx(" "+pitfall,15.04,TEXT,500,lh="145%")],name="x")
        # single wrapped text: use one text node (bold label color differs; approximate with 2 lines inline)
        t=V([tx("Perhatian: "+pitfall,15.04,TEXT,500,lh="145%",fillw=True,name="pitfall text")],fillw=True,name="x")
        kids.append(V([t],pad=[12,14,12,14],fill=WARNBG,stroke=GOLD,r=14,fillw=True,name="mat-pitfall"))
    return V(kids,gap=14,pad=[18,18,17,18],stroke=LINE,r=18,fill=BG,fillw=True,name="widget mat-sec")
def sandbox():
    left=V([tx("Sandbox Praktik",12.48,ACC,700,ls="6%",upper=True,name="lab-tag"),h2("Coba Sendiri")["children"][0]],gap=2,name="x")
    rst=Hh([tx("Reset",13.12,TEXT,700,ls="2%",name="chip text")],pad=[6,12,6,12],stroke=LINE,sides=(2,2,3,2),r=10,cross="center",main="center",h=34,name="chip reset")
    head_=Hh([left,rst],main="spaceBetween",cross="center",fillw=True,h=54,name="mat-ex-head")
    ed=editor('print("Halo,", "Dunia!")\nprint("Skor:", 100)',5)
    p=play_icon(16); p["props"]["fill"]="#fff";p["props"]["stroke"]="#fff"
    run=btn("JALANKAN KODE","primary",True,name="btn run")
    run["children"].insert(0,F([p],w=16,h=16,name="Play")); run["props"]["gap"]=8
    body=tx("Ubah kode di bawah dan jalankan untuk melihat cara kerja print() & Komentar secara langsung.",16,DIM,500,lh="155%",fillw=True,name="mat-sec-body")
    return V([head_,body,ed,Hh([run],name="lab-toolbar")],gap=14,pad=[18,18,18,18],stroke=LINE,r=18,fill=BG,fillw=True,name="widget mat-sec sandbox")
def fbtn(label,kind,en=True,lock=False):
    if kind=="pri": f,st,tc,sh=ACC,"none",TEXT,ACCD
    elif en: f,st,tc,sh=PANEL2,LINE,TEXT,LINE
    else: f,st,tc,sh=BG,LINE,MUTE,None
    kids=[]
    if lock: kids.append(lock_icon(14,tc))
    kids.append(tx(label,12.48,tc,700,lh="110%",ls="4%",upper=True,name="label"))
    b=Hh(kids,gap=5,pad=[10,8,10,8],fill=f,stroke=(None if st=="none" else st),r=14,main="center",cross="center",fillw=True,h=48,name="mat-foot-btn "+kind+("" if en else " disabled"))
    if sh: b["props"]["effects"]=[{"type":"dropShadow","color":sh,"offset":[0,4],"radius":0,"spread":0}]
    if not en: b["props"]["opacity"]=.65
    return b
def screen_(name,done):
    foot_=Hh([fbtn("Sebelumnya","sec"),fbtn("Latihan" if done else "Mulai Kuis","pri"),fbtn("Berikutnya","sec",done,lock=not done)],gap=10,pad=[8,0,0,0],fillw=True,name="mat-reader-foot")
    main=V([hero(),
      sec("1. Menampilkan\nOutput dengan print()","print() mengirim nilai ke terminal. Bungkus teks dengan tanda kutip, atau masukkan angka secara langsung.",'print("Hello, Python!")\nprint(42)'),
      sec("2. Komentar dengan #","Python mengabaikan semua yang ditulis setelah tanda # dalam satu baris. Gunakan komentar untuk meninggalkan catatan bagi manusia.",'# Diabaikan oleh Python\nprint("Berjalan!")  # Catatan sebaris',"Python hanya menggunakan # untuk komentar—bukan // atau /* */."),
      sandbox(),foot_],gap=16,pad=[16,16,24,16],fillw=True,name="mat-reader-body")
    return screen(name,[head(),main],H_of(8))
FR=[screen_("08 materi reader current",False),screen_("33 materi reader done",True)]

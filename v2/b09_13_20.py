import sys; sys.path.insert(0,'v2')
import re
from comp import *
from b27_28_21_34_35 import center,pdim,h1c,cbtn,play_icon

KW={"if","else","elif","for","in","while","def","return","import","from","and","or","not","True","False","None","pass","class","break","continue"}
BI={"print","len","range","int","float","str","bool","list","dict","sum","min","max","abs","round","enumerate","type","any","all","append","isdigit","isalpha","lower","upper","strip","split","join"}
TOK=re.compile(r'(f?"[^"]*"|f?\'[^\']*\'|#.*$|\b\d+(?:\.\d+)?\b|\b[A-Za-z_]\w*\b)')
def tokcolor(p):
    if re.match(r'^f?["\']',p): return GREEN
    if p[0]=="#": return CODEDIM
    if p[0].isdigit(): return GOLD
    if p in KW: return BLUE
    if p in BI: return PINK
    return TEXT
def editor(code,rows=7,size=15.2,visible_w=None,errline=None):
    """.lab-editor: gutter 36 + field; font 700 .95rem/1.65 mono, padding 14"""
    lh=size*1.65;cw=size*CW
    lines=code.split("\n")[:rows]
    lines+=[""]*(rows-len(lines))
    gut=[]
    for i in range(min(rows,len(code.split("\n")))):
        t=tx(str(i+1),size,RED if errline==i+1 else CODEDIM,700,font=MONO,lh=f"{lh:.2f}",al="right",name="ln");gut.append(t)
    gutter=V([Hh([g],pad=[0,8,0,8],main="max",fillw=True,name="ln row") for g in gut],pad=[14,0,14,0],fill=CODEBAR,stroke=LINE,sides=(0,2,0,0),w=36,fillh=True,name="lab-gutter")
    kids=[]
    if errline:
        er=rect(400,round(lh,2),"#ff4c4b2e",name="err line");er["x"]=0;er["y"]=round((errline-1)*lh,2);kids.append(er)
    for i,l in enumerate(lines):
        x=0.0
        for p in TOK.split(l):
            if not p: continue
            if p.strip():
                t=tx(p,size,tokcolor(p),700,font=MONO,name=("t-com" if p[0]=="#" else p[:10]));t["x"]=round(x,2);t["y"]=round(i*lh+(lh-size*1.17)/2,2);kids.append(t)
            x+=len(p)*cw
    fw=350-36-4-28
    field=F(kids,fillw=True,fillh=True,clip=True,name="lab-editor-field")
    ed=Hh([gutter,V([field],pad=[14,14,14,14],fillw=True,fillh=True,name="field pad")],fill=CODEBG,stroke=LINE,r=16,fillw=True,h=round(rows*lh+28+4,2),clip=True,name="lab-editor")
    return ed
def lab_chip(label,name="chip"):
    t=tx(label,13.12,TEXT,700,ls="2%",name="chip text")
    return Hh([t],pad=[6,12,6,12],stroke=LINE,sides=(2,2,3,2),r=10,cross="center",main="center",h=34,name=name)
def check_icon(s=14):
    k=s/24
    return vec(f"M{5*k:.2f} {12.5*k:.2f} L{10*k:.2f} {17.5*k:.2f} L{19*k:.2f} {7.5*k:.2f}",s,TEXT,3.2*k,"Check")
def term(hint,head=">_ Terminal"):
    h=Hh([tx(head,13.12,CODEDIM,700,name="term head")],pad=[8,14,8,14],fill=CODEBAR,stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-term-head")
    b=Hh([tx(hint,15.04,CODEDIM,500,lh="150%",fillw=True,name="hint")],pad=[12,14,12,14],fillw=True,name="lab-term-hint")
    return V([h,b],fill=CODEBG,stroke=LINE,r=14,fillw=True,clip=True,name="lab-term")
def trophy(s=68):
    k=s/32
    a={"type":"vector","path":scale_path("M9 4h14v8a7 7 0 0 1 -14 0z",k),"x":0,"y":0,"name":"cup","props":{"fill":GOLD,"stroke":"none"}}
    st=lambda d,w,n:{"type":"vector","path":scale_path(d,k),"x":0,"y":0,"name":n,"props":{"fill":"none","stroke":GOLD,"strokeWeight":w*k,"strokeCap":"round","strokeJoin":"round"}}
    return F([a,st("M9 7H4c0 5 2 7 5 7M23 7h5c0 5-2 7-5 7",2.5,"handles"),st("M16 19v5M10 28h12",3,"stem")],w=s,h=s,name="Trophy")
def statbox(b,s):
    return V([tx(b,18.4,TEXT,700,al="center",fillw=True,name="b"),tx(s,13.76,DIM,500,lh="150%",ls="-3%",al="center",fillw=True,name="span")],gap=2,pad=[12,14,12,14],fill=PANEL2,stroke=LINE,sides=(2,2,4,2),r=16,fillw=True,name="statbox")
def s09():
    tag=tx("UJIAN AKHIR MODUL",12.48,ACC,700,ls="6%",upper=True,name="lab-tag")
    grid=V([Hh([statbox("4 Kuis","Tanpa bantuan Materi"),statbox("1 Studi Kasus","Objektif + Kode")],gap=10,fillw=True,name="row"),
            Hh([statbox("03:00","Timer hitung mundur"),statbox("3 Nyawa","Batas kesalahan")],gap=10,fillw=True,name="row")],gap=10,fillw=True,name="ob-brief-grid")
    foot=Hh([cbtn("KEMBALI","sec"),cbtn("MULAI UJIAN","primary")],gap=12,fillw=True,name="rev-foot");foot["props"]["padding"]=[4,0,0,0]
    gw=V([grid],pad=[8,0,8,0],fillw=True,name="grid wrap")
    c=center([trophy(68),tag,h1c("Ujian Unit 1 · Dasar Python"),pdim("Selesaikan kuis berwaktu + studi kasus coding\nini untuk menguasai Unit 1 (Variabel,\nMatematika & Tipe Data)."),gw,foot])
    return screen("09 Exam intro",[lhead([x_btn(close_icon(22))]),c],914)
CASE='item = "Espresso"\nprice_text = "15"\ndiscount = 2\n\n# 1. Ubah price_text ke int lalu kurangi discount -> simpan ke final_price\n# 2. Cetak persis: Espresso: 13\n'
def obj_row(i,t,state="idle"):
    dot=Hh([tx(str(i),12.8,TEXT,700,name="n")],w=24,h=24,fill=PANEL,r=8,main="center",cross="center",name="ob-obj-dot")
    return Hh([dot,tx(t,15.04,TEXT,500,lh="150%",ls="-3%",fillw=True,name="obj label")],gap=10,pad=[10,12,10,12],fill=BG,stroke=LINE,r=12,fillw=True,cross="center",name="ob-obj-row "+state)
def s13():
    head=V([tx("UJIAN AKHIR BAGIAN 2 · STUDI KASUS",12.48,ACC,700,ls="6%",upper=True,fillw=True,name="lab-tag"),
            tx("Pemformat Struk Belanja",20.8,TEXT,700,lh="115%",fillw=True,name="h2"),
            tx("Sebuah kedai kopi menyimpan harga barang\nsebagai teks (str). Ubah menjadi int, kurangi\ndiskonnya, lalu cetak struk yang rapi.",15.68,DIM,500,lh="148%",fillw=True,name="lab-desc")],gap=4,fillw=True,name="ob-obj-head")
    lst=V([tx("OBJEKTIF",12.16,DIM,700,ls="8%",name="ob-obj-label"),
           obj_row(1,"Ubah price_text memakai int() dan isi\nfinal_price = 13"),obj_row(2,"Cetak output persis: Espresso: 13")],gap=8,fillw=True,name="ob-obj-list")
    objcard=V([head,lst],gap=14,pad=[22,18,15,18],fill=PANEL2,stroke=ACC,sides=(2,2,4,2),r=18,fillw=True,name="ob-obj-card")
    filebar=Hh([Hh([tx("ujian_case.py",14.4,ACC,700,name="tab")],pad=[5,12,5,12],fill=ACCS,stroke=ACCD,r=10,name="lab-filetab"),lab_chip("Reset")],main="spaceBetween",cross="center",pad=[0,0,10,0],stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-filebar")
    meta=tx("Baris 1, Kol 1",13.12,MUTE,700,name="lab-editor-meta")
    def ab(label,kind,ic):
        b=cbtn(label,kind);lab=b["children"][0]
        b["children"]=[ic,lab];b["props"]["gap"]=6;return b
    acts=Hh([ab("UJI COBA","blue",play_icon(14)),ab("KIRIM UJIAN","primary",check_icon(14))],gap=10,fillw=True,name="lab-mk-actions")
    card=V([filebar,V([editor(CASE,7)],pad=[0,0,3,0],fillw=True,name="ed wrap"),V([meta],pad=[1,0,6,0],fillw=True,name="meta wrap"),acts],gap=14,pad=[18,18,18,18],stroke=LINE,r=18,fillw=True,name="widget lab-card")
    tm=term("Tekan Uji Coba untuk memeriksa output kodemu terhadap objektif.")
    return screen("13 Exam case study",[exam_head(0.8,2,tm="02:50"),body([objcard,card,tm],gap=16,pad=(12,20,24,20))],977)
FR=[s09(),s13()]

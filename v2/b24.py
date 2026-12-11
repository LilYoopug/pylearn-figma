import sys; sys.path.insert(0,'v2')
from b20 import *
def hl_line(l):
    parts=[]
    for p in TOK.split(l):
        if not p: continue
        c=BLUE if p=="print" else (tokcolor(p) if p.strip() else TEXT)
        parts.append((p.replace(" ","\u00a0"),c))
    return parts
def csnip(title,lines,chip=True):
    r=[tx(title,13.12,CODEDIM,700,lh="150%",name="l")]
    if chip: r.append(lab_chip("Salin"))
    bar=Hh(r,main="spaceBetween",cross="center",pad=[6,12,6,12],fill=CODEBAR,stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-snippet-bar")
    rows=[Hh([tx(t,15.04,c,700,lh="24.06",font=MONO,name=t[:8]) for t,c in (hl_line(l) or [(" ",TEXT)])],name="ln") for l in lines]
    pre=V(rows,pad=[12,14,12,14],fillw=True,name="lab-snippet-pre")
    return V([bar,pre],fill=CODEBG,stroke=LINE,r=14,fillw=True,clip=True,name="lab-snippet-box")
def oterm(t):
    h=Hh([tx(">_ Output Kodemu",13.12,CODEDIM,700,name="th")],pad=[9,14,9,14],fill=CODEBAR,stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-term-head")
    b=V([tx(t,14.72,SUB,700,lh="150%",font=MONO,name="out")],pad=[12,14,12,14],fillw=True,name="lab-term-body")
    return V([h,b],fill=CODEBG,stroke=LINE,r=14,fillw=True,clip=True,name="lab-term")
def alert_icon(s=28):
    k=s/24
    o=ell(round(20*k,2),round(20*k,2),None,DIM,2.6*k,"ring");o["x"]=2*k;o["y"]=2*k
    ex=vec(f"M{12*k:.2f} {7*k:.2f} L{12*k:.2f} {13*k:.2f}",s,DIM,2.8*k,"bar")
    dot=ell(round(2.6*k,2),round(2.6*k,2),DIM,None,0,"dot");dot["x"]=round(10.7*k,2);dot["y"]=round(15.4*k,2)
    return F([o,ex,dot],w=s,h=s,name="Alert")
def s24():
    head=V([trophy2(64,GREEN),tx("Angka: int & float selesai",24,TEXT,700,lh="115%",al="center",name="h1"),
            tx("Mantap! Kode berhasil lulus di percobaan pertama\ntanpa error.",15.68,DIM,500,lh="150%",ls="-2%",al="center",name="rev-sub")],gap=8,cross="center",fillw=True,name="rev-head")
    rs=results([res(target_icon(30),"100%","Akurasi",GREEN,GREEN),res(x_icon(28),"0x","Percobaan salah",LINE,TEXT),res(alert_icon(28),"0","Riwayat error",LINE,TEXT)])
    code=["price = 9.50","count = 4","print(price * count)"]
    cmp_=V([tx("Perbandingan Kode",18.4,TEXT,700,name="h2"),csnip("Kode Kamu · script.py",code),oterm("38"),csnip("Solusi Referensi",code)],gap=12,fillw=True,name="rev-sec")
    ok=Hh([vec("M4.8 10.4 L9.5 15.1 L18.3 6.2",20,GREEN,2.8,"Check"),tx("Tidak ada error sebelumnya — kode\nlangsung benar saat dijalankan.",15.04,SUB,700,lh="150%",fillw=True,name="t")],gap=10,pad=[12,14,12,14],fill=PANEL2,stroke=LINE,r=14,cross="center",fillw=True,name="rev-empty-ok")
    hist=V([Hh([tx("Riwayat Salah & Error",18.4,TEXT,700,name="h2"),pill("0x salah","good")],main="spaceBetween",cross="center",fillw=True,name="rev-sec-head"),ok],gap=12,fillw=True,name="rev-sec")
    foot=Hh([cbtn("KEMBALI","sec"),cbtn("LANJUT","primary")],gap=12,fillw=True,name="rev-foot");foot["props"]["padding"]=[4,0,0,0]
    return screen("24 Studio completed",[V([head,rs,cmp_,hist,foot],gap=18,pad=[24,16,24,16],fillw=True,fillh=True,name="rev-page")],985)
FR=[s24()]

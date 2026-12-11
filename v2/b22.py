import sys; sys.path.insert(0,'v2')
from b24 import *
def lock_icon(s=18,color=DIM):
    k=s/24
    b=rect(round(14*k,2),round(9*k,2),color,r=round(2.5*k,2),name="lock body");b["x"]=round(5*k,2);b["y"]=round(11*k,2)
    a={"type":"vector","path":scale_path("M8 11 V8 a4 4 0 0 1 8 0 v3",k),"x":0,"y":0,"name":"lock arc","props":{"fill":"none","stroke":color,"strokeWeight":round(2.4*k,2),"strokeCap":"round","strokeJoin":"round"}}
    return F([a,b],w=s,h=s,name="Lock")
def check_c(s=18,color=GOLD):
    k=s/24
    return vec(f"M{5*k:.2f} {12.5*k:.2f} L{9.5*k:.2f} {17*k:.2f} L{19*k:.2f} {7.5*k:.2f}",s,color,2.4*k,"Check")
def book_icon(s=20):
    k=s/32
    return {"type":"vector","path":scale_path("M5 6c4-1.5 8-1 11 1.5C19 5 23 4.5 27 6v19c-4-1.5-8-1-11 1.5C13 24 9 23.5 5 25z",k),"x":3,"y":1,"name":"Book","props":{"fill":ACC,"stroke":"none","opacity":.9}}
def studio_head(p):
    snd=Hh([speaker(22)],pad=[6,8,6,8],fill=PANEL,r=10,cross="center",main="center",name=".snd")
    return lhead([x_btn(close_icon(22)),bar2(250,p),snd])
def tabs(on):
    def tab(t,a):
        h=Hh([tx(t,16,TEXT if a else DIM,700,lh="115%",name="tab")],pad=[10,12,10,12],main="center",cross="center",fill=ACC if a else None,r=11,fillw=True,name="lab-mk-tab"+(" on" if a else ""))
        if a: h["props"]["effects"]=[{"type":"dropShadow","color":ACCD,"offset":[0,3],"radius":0,"spread":0}]
        return h
    return Hh([tab("Materi",on=="m"),tab("Kode",on=="k")],gap=6,pad=[5,5,5,5],fill=PANEL2,stroke=LINE,r=16,fillw=True,name="lab-mk-switch")
def card(kids,name="widget lab-card",**k):
    return V(kids,gap=14,pad=[18,18,18,18],stroke=LINE,r=18,fillw=True,name=name,**k)
def pips(n,total):
    return Hh([rect(14,10,GOLD if i<n else BG,GOLD if i<n else LINE,2,4,"pip") for i in range(total)],gap=6,cross="center",name="lab-pips")
def helpcard(title,n,total,open_,sub,body=None):
    ic=check_c(18,GOLD) if open_ else lock_icon(18,DIM)
    head=Hh([Hh([ic,tx(title,16,TEXT,700,lh="150%",name="t")],gap=10,cross="center",name="lab-help-title"),pips(n,total)],main="spaceBetween",cross="center",fillw=True,name="lab-help-head")
    kids=[head,tx(sub,13.76,DIM,500,lh="140%",fillw=True,name="lab-help-sub")]
    if body: kids.append(body)
    return V(kids,gap=9 if open_ else 10,pad=[14,16,14,16],fill=WARNBG if open_ else PANEL2,stroke=GOLD if open_ else LINE,r=16,fillw=True,name="lab-help-card"+(" open" if open_ else ""))
def solpre(lines):
    rows=[Hh([tx(t,15.04,c,700,lh="160%",font=MONO,name=t[:8]) for t,c in (hl_line(l) or [(" ",TEXT)])],name="ln") for l in lines]
    return V(rows,pad=[12,14,12,14],fill=CODEBG,stroke=LINE,r=12,fillw=True,name="lab-sol-pre")
SOL=["price = 9.50","count = 4","print(price * count)"]
def materi(name,H,wrong):
    hint=wrong>=3; sol=wrong>=6
    head=Hh([book_icon(20),tx("Angka: int & float",20,TEXT,700,lh="115%",name="h2")],gap=10,cross="center",pad=[0,0,6,0],fillw=True,name="lab-mk-sec-head")
    p1=tx("Bilangan bulat seperti -5, 0, dan 42 bertipe\nint, sedangkan bilangan desimal seperti\n3.14 atau 4.0 bertipe float.",15.68,DIM,500,lh="148%",ls="-2%",fillw=True,name="lab-desc")
    p2=tx("Perhatikan bahwa pembagian standar (/) di\nPython SELALU menghasilkan float—bahkan\n8 / 2 menghasilkan 4.0.",15.68,DIM,500,lh="148%",ls="-2%",fillw=True,name="lab-desc")
    ex=csnip("Contoh · python",["qty = 3","unit_cost = 2.5","print(qty * unit_cost)  # 7.5"],chip=False)
    mis=V([tx("Misi",17.6,ACC,700,name="b"),
           tx("Buat price = 9.50 dan count = 4, lalu\ncetak hasil perkaliannya:",15.68,DIM,500,lh="148%",ls="-2%",fillw=True,name="lab-desc"),
           tx("Output Terminal yang diharapkan: 38",15.68,DIM,500,lh="148%",ls="-2%",fillw=True,name="lab-desc")],gap=12,pad=[16,16,16,16],fill=ACCS,stroke=ACCD,r=16,fillw=True,name="lab-mission")
    hc=helpcard("Petunjuk",min(wrong,3),3,hint,"Terbuka" if hint else f"{3-wrong} percobaan salah lagi untuk membuka",
        tx("Isi price = 9.50 dan count = 4 di baris 2 dan 3.",15.2,SUB,500,lh="150%",fillw=True,name="lab-help-body") if hint else None)
    sc=helpcard("Solusi",min(wrong,6),6,sol,"Terbuka" if sol else f"{6-wrong} percobaan salah lagi untuk membuka",solpre(SOL) if sol else None)
    wrap=V([V([tx("Bantuan & Petunjuk",12.48,ACC,700,ls="6%",upper=True,name="lab-tag")],pad=[0,0,2,0],fillw=True,name="tag wrap"),hc,sc],gap=10,fillw=True,name="lab-help-wrap")
    wrap=V([wrap],pad=[2,0,0,0],fillw=True,name="help pad")
    c=card([head,p1,p2,ex,mis,wrap],name="widget lab-card lab-mk-panel")
    return screen(name,[studio_head(0.25),body([tabs("m"),c],gap=16,pad=(12,20,24,20))],H)
def kode(name,H,err):
    code="# Isi price = 9.50 dan count = 4\nprice = \ncount = \nprint(price * count)"
    fb=Hh([Hh([tx("script.py",14.4,ACC,700,name="t")],pad=[5,12,5,12],fill=ACCS,stroke=ACCD,r=10,name="lab-filetab"),
           Hh([lab_chip("Salin"),lab_chip("Reset")],gap=8,name="lab-actions-sm")],main="spaceBetween",cross="center",pad=[0,0,10,0],stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-filebar")
    ed=editor(code,8,errline=2 if err else None)
    meta=V([tx("Baris 1, Kol 1 · 4 baris",13.12,MUTE,700,name="lab-editor-meta")],pad=[2,0,2,0] if err else [3,0,0,0],fillw=True,name="meta")
    jal=cbtn("▶ JALANKAN","blue");kir=cbtn("✓ KIRIM","primary")
    acts=Hh([jal,kir],gap=10,fillw=True,name="lab-mk-actions")
    c1=card([fb,V([ed],pad=[0,0,1 if err else 0,0],fillw=True,name="ed wrap"),meta,acts])
    if err: c1["props"]["padding"]=[18,18,23,18]
    th=Hh([tx(">_ Terminal",13.12,CODEDIM,700,name="th")],pad=[8,14,8,14],fill=CODEBAR,stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-term-head")
    if not err:
        emp=V([tx(">_",24,MUTE,700,font=MONO,name="ic"),tx("Tekan Jalankan untuk melihat output programmu.",15.2,CODEDIM,500,lh="150%",al="center",fillw=True,name="p")],gap=6,pad=[22,14,22,14],cross="center",fillw=True,name="lab-term-empty")
        t=V([th,emp],fill=CODEBG,stroke=LINE,r=18,fillw=True,clip=True,name="lab-term-card")
    else:
        msg="Baris 2: SyntaxError: unexpected character '='"
        body_=V([tx("Baris 2: SyntaxError: unexpected\ncharacter '='",14.72,RED,700,lh="150%",ls="-12%",font=MONO,fillw=True,name="err")],pad=[12,14,12,14],fillw=True,name="lab-term-body err")
        ex_=V([Hh([tx("Penyebab\u00a0Python\u00a0berhenti:",15.2,RED,700,lh="150%",ls="-2%",name="b"),tx("Periksa\u00a0baris",15.2,TEXT,700,lh="150%",ls="-2%",name="t0")],gap=5,name="l0")]+[tx(t,15.2,TEXT,700,lh="150%",ls="-2%",fillw=True,name="t") for t in ["yang ditandai untuk salah ketik, titik dua","yang hilang, atau tanda kutip/kurung yang","tidak berpasangan."]],pad=[10,14,10,14],fill=BADBG,stroke=REDD,r=12,fillw=True,name="lab-explain")
        vd=Hh([tx("Baris 2: SyntaxError: unexpected\ncharacter '='",15.2,RED,700,lh="150%",ls="-2%",fillw=True,name="t")],pad=[12,14,12,14],fill=BADBG,stroke=RED,r=14,fillw=True,name="lab-verdict bad")
        w1=V([ex_],pad=[0,14,14,14],fillw=True,name="m1");w2=V([vd],pad=[0,14,14,14],fillw=True,name="m2")
        t=V([th,body_,w1,w2],fill=CODEBG,stroke=RED,r=18,fillw=True,clip=True,name="lab-term-card bad")
    st=V([c1,t],gap=16,fillw=True,name="lab-stack")
    return screen(name,[studio_head(0.55),body([tabs("k"),st],gap=16,pad=(12,20,24,20))],H)
FR=[materi("22 Studio materi tab",944,0),kode("23 Studio code tab",844,False),kode("30 Studio incorrect",948,True),materi("31 Studio hint open",1000,3),materi("32 Studio solution open",1108,6)]

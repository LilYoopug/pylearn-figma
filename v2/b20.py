import sys; sys.path.insert(0,'v2')
from b09_13_20 import *
def trophy2(s,color):
    k=s/32
    a={"type":"vector","path":scale_path("M9 4h14v8a7 7 0 0 1 -14 0z",k),"x":0,"y":0,"name":"cup","props":{"fill":color,"stroke":"none"}}
    st=lambda d,w,n:{"type":"vector","path":scale_path(d,k),"x":0,"y":0,"name":n,"props":{"fill":"none","stroke":color,"strokeWeight":w*k,"strokeCap":"round","strokeJoin":"round"}}
    return F([a,st("M9 7H4c0 5 2 7 5 7M23 7h5c0 5-2 7-5 7",2.5,"handles"),st("M16 19v5M10 28h12",3,"stem")],w=s,h=s,name="Trophy")
def target_icon(s=30):
    k=s/40
    o=ell(round(30.9*k,2),round(30.9*k,2),"#ECFFDE",GREEN,3.86*k,"outer");o["x"]=round(2.9*k,2);o["y"]=round(10.2*k,2)
    i=ell(round(15.4*k,2),round(15.4*k,2),"#ECFFDE",GREEN,3.86*k,"inner");i["x"]=round(10.6*k,2);i["y"]=round(17.9*k,2)
    d=vec(f"M{20*k:.1f} {19*k:.1f} L{34*k:.1f} {5*k:.1f}",s,GREEND,3.2*k,"dart")
    return F([o,i,d],w=s,h=s,name="Target")
def x_icon(s=28):
    k=s/24
    return vec(f"M{6*k:.2f} {6*k:.2f} L{18*k:.2f} {18*k:.2f} M{18*k:.2f} {6*k:.2f} L{6*k:.2f} {18*k:.2f}",s,DIM,3.4*k,"Close")
def res(ic,b,label,col,bc):
    ic=F([ic],w=30,h=30,name="ic");return V([ic,tx(b,25.6,bc,700,al="center",name="b"),tx(label,12.48,DIM,500,al="center",ls="-3%",name="lbl")],gap=2,pad=[10,6,10,6],stroke=col,r=16,cross="center",fillw=True,name="res")
def results(items): return Hh(items,gap=10,fillw=True,name="results")
def pill(t="Benar",tone="good"):
    f,b,c={"good":(GOODBG,GREEND,GREEN),"bad":(BADBG,REDD,RED)}[tone]
    return Hh([tx(t,12.48,c,700,name="pill t")],pad=[3,10,3,10],fill=f,stroke=b,r=9,name="rev-pill "+tone)
def rrow(small,val,mono=False,tone=""):
    return V([tx(small,12.16,GREEN if tone=="good" else (RED if tone=="bad" else DIM),700,lh="120%",ls="4%",upper=True,name="small"),
              tx(val,14.72,TEXT,700,lh="150%",font=MONO if mono else SANS,fillw=True,name="rev-val")],gap=3,pad=[10,12,10,12],fill=BG,stroke=LINE,r=12,fillw=True,name="rev-row")
def snippet(code_parts,target):
    bar=Hh([tx("Kode Kamu",13.12,CODEDIM,700,name="l"),tx("Target output: "+target,13.12,CODEDIM,700,name="r")],main="spaceBetween",cross="center",pad=[8,12,7,12],fill=CODEBAR,stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-snippet-bar")
    pre=Hh([tx(t,15.04,c,700,font=MONO,name=t[:8]) for t,c in code_parts],pad=[14,14,14,14],fillw=True,name="lab-snippet-pre")
    return V([bar,pre],fill=CODEBG,stroke=LINE,r=14,fillw=True,clip=True,name="lab-snippet-box")
def rcard(i,q,rows,why,tone="good"):
    top=Hh([tx(f"{i}. {q}",16,TEXT,700,lh="135%",fillw=True,name="rev-q"),pill("Benar",tone)],gap=10,cross="min",fillw=True,name="rev-card-top")
    return V([top,V(rows,gap=8,fillw=True,name="rev-rows"),tx(why,14.4,DIM,500,lh="145%",fillw=True,name="rev-why")],gap=10,pad=[14,16,14,16],fill=PANEL2,stroke=LINE,sides=(2,2,4,2),r=16,fillw=True,name="rev-card")
def s20():
    head=V([trophy2(64,GREEN),tx("print() & Komentar selesai",24,TEXT,700,lh="115%",al="center",name="h1"),
            tx("Mantap! Semua pertanyaan berhasil dijawab tanpa\nkesalahan.",15.68,DIM,500,lh="150%",ls="-2%",al="center",name="rev-sub")],gap=8,cross="center",fillw=True,name="rev-head")
    rs=results([res(target_icon(30),"100%",  "Akurasi",GREEN,GREEN),res(vec("M5.8 14.5 L11.6 20.3 L22.1 8.7",28,DIM,3.4,"Check"),"4/4","Langsung benar",ACC,ACC),res(x_icon(28),"0","Percobaan salah",LINE,TEXT)])
    cards=V([rcard(1,"Apa hasil print dari kode ini?",[rrow("Jawaban kamu","Hello")],"print() menampilkan teks persis seperti yang tertulis di dalam tanda kutip."),
             rcard(2,"Isi bagian kosong untuk menampilkan teks di layar.",[rrow("Jawaban kamu","print",True)],"Fungsi output bawaan Python adalah print()."),
             rcard(3,"Susun baris yang mencetak 42.",[rrow("Jawaban kamu","print ( 42 )",True)],"Panggil print dengan tanda kurung mengapit 42."),
             rcard(4,"Cetak teks: Hello, Py!",[snippet([("print",BLUE),("(",TEXT),('"Hello, Py!"',GREEN),(")",TEXT)],"Hello, Py!")],'Tulis print("Hello, Py!") dengan tanda baca persis.')],gap=12,fillw=True,name="rev-list")
    sec=V([tx("Review Hasil Jawaban",18.4,TEXT,700,name="h2"),cards],gap=9,pad=[3,0,0,0],fillw=True,name="rev-sec")
    foot=Hh([cbtn("KEMBALI","sec"),cbtn("LANJUT","primary")],gap=12,fillw=True,name="rev-foot");foot["props"]["padding"]=[4,0,0,0]
    return screen("20 Classic summary",[V([head,rs,sec,foot],gap=18,pad=[24,16,24,16],fillw=True,fillh=True,name="rev-page")],1198)
FR=[s20()]

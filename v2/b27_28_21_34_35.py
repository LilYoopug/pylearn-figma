import sys; sys.path.insert(0,'v2')
from comp import *
def _blend(hexc):
    r,g,b=[int(hexc[i:i+2],16) for i in (1,3,5)]
    l=.299*r+.587*g+.114*b; bg=(0x14,0x1f,0x24)
    return "#%02x%02x%02x"%tuple(round(.55*l+.45*c) for c in bg)
def heart_dim(s=92): return F([vfill(d,s,32,_blend(c),"heart part") for d,c in HEART],w=s,h=s,name="Heart dim")
def center(kids,fixed=True):
    return V(kids,gap=14,pad=[24,24,24,24],main="center",cross="center",fillw=True,fillh=True,name=".center")
def pdim(t,w=342): return tx(t,16,DIM,500,lh="150%",al="center",w=w,name="p")
def h1c(t,w=342): return tx(t,24,TEXT,700,lh="115%",al="center",w=w,name="h1")
def cbtn(label,kind,**k):
    b=btn(label,kind,True,wide=True,**k); b["props"]["minWidth"]=0; return b
def s_fail(n,title):
    foot=Hh([cbtn("KEMBALI","sec"),cbtn("ULANGI UJIAN","primary")],gap=12,fillw=True,name="rev-foot")
    foot["props"]["padding"]=[4,0,0,0]
    c=center([heart_dim(92),h1c(title),pdim("Pelajari ulang topik di Materi atau ulangi Ujian\nUnit 1 · Dasar Python."),foot])
    return screen(f"{n} Exam failed {'hearts' if n=='27' else 'timeout'}",[lhead([x_btn(close_icon(22))]),c],914)
def s34(): return screen("34 Lesson not found",[center([pdim("Pelajaran tidak ditemukan.")])],844)
def s35():
    b=btn("KEMBALI KE MATERI","primary",True); b["props"]["minWidth"]=220
    return screen("35 Topic not found",[center([h1c("Topik tidak ditemukan"),pdim("Kembali ke Materi untuk memilih modul yang tersedia."),b])],844)
# ---- classic study slide (14) + exit dialog (21)
def play_icon(s=14):
    k=s/24
    return {"type":"vector","path":scale_path("M8 5.5v13l11-6.5z",k),"x":0,"y":0,"name":"Play","props":{"fill":TEXT,"stroke":TEXT,"strokeWeight":3.2*k,"strokeCap":"round","strokeJoin":"round"}}
def run_chip():
    ic=F([play_icon(14)],w=14,h=14,name="Play")
    t=tx("Jalankan Contoh",13.12,TEXT,700,ls="2%",name="chip text")
    return Hh([ic,t],gap=6,pad=[6,12,6,12],stroke=LINE,sides=(2,2,3,2),r=10,cross="center",main="center",h=34,name="chip run")
def classic_head(prog,hearts_n):
    snd=Hh([speaker(22)],pad=[6,8,6,8],fill=PANEL,r=10,cross="center",main="center",name=".snd")
    hs=Hh([heart(28),tx(str(hearts_n),19.2,RED,700,name="hearts n")],gap=6,cross="center",name=".hearts")
    return lhead([x_btn(close_icon(22)),bar2(190,prog),snd,hs])
def s14(name="14 Classic study runnable"):
    kids=[h1("Menampilkan Output\ndengan print()"),
          labdesc("print() mengirimkan teks atau angka langsung ke layar terminal. Selalu bungkus teks dengan tanda kutip."),
          code_block('print("Hello, Python!")\nprint(7)'),
          V([run_chip()],fillw=True,name="lab-study-run")]
    return screen(name,[classic_head(0.0,5),body(kids),foot([btn("PAHAM, LANJUT","blue",True,wide=True)])],844)
def s21():
    base=s14("base"); base["x"]=0;base["y"]=0
    scrim=rect(390,844,"#000000bb",name="scrim");scrim["x"]=0;scrim["y"]=0
    k=56/24
    alert=vec(scale_path("M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0M12 8.2L12 12.5M12 16.2L12.01 16.2",k),56,GOLD,3.2*k,"Alert")
    sheet=V([alert,tx("Tunggu! Progres pelajaran\nini akan hilang jika\nkamu keluar sekarang",24,TEXT,700,lh="115%",al="center",w=342,name="h2"),
             cbtn("LANJUT BELAJAR","blue"),cbtn("AKHIRI PELAJARAN","ghostred")],
            gap=14,pad=[28,24,29,24],fill=PANEL2,stroke=LINE,sides=(2,0,0,0),cross="center",w=390,name=".sheet")
    sheet["props"]["cornerRadius"]=22
    sheet["x"]=0;sheet["y"]=510
    return F([base,scrim,sheet],w=390,h=844,fill=BG,clip=True,name="21 Lesson exit dialog")
FR=[s_fail("27","Nyawa Habis"),s_fail("28","Waktu Habis!"),s21(),s34(),s35()]
FR2=[s14()]

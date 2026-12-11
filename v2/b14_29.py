import sys; sys.path.insert(0,'v2')
from b27_28_21_34_35 import *
def term(text):
    head=Hh([tx(">_ Output",13.12,CODEDIM,700,name="term head")],pad=[8,14,8,14],fill=CODEBAR,stroke=LINE,sides=(0,0,2,0),fillw=True,name="lab-term-head")
    lines=V([tx(l,14.72,SUB,700,lh="150%",font=MONO,name="out") for l in text.split("\n")],pad=[12,14,12,14],fillw=True,name="lab-term-body")
    return V([head,lines],fill=CODEBG,stroke=LINE,sw=2,r=14,fillw=True,clip=True,name="lab-term")
def s15():
    kids=[h1("Menampilkan Output\ndengan print()"),
          labdesc("print() mengirimkan teks atau angka langsung ke layar terminal. Selalu bungkus teks dengan tanda kutip."),
          code_block('print("Hello, Python!")\nprint(7)'),
          V([run_chip(),term("Hello, Python!\n7")],gap=10,fillw=True,name="lab-study-run")]
    return screen("15 Classic study runnable output",[classic_head(0.0,5),body(kids),foot([btn("PAHAM, LANJUT","blue",True,wide=True)])],844)
def cfoot(state,msg=None):
    if state=="idle": return fb_footer("idle")
    left=V([tx("Kurang tepat",22.4,RED,700,name="fb title"),tx(msg,15.2,RED,500,lh="150%",fillw=True,name="fb msg")],gap=2,fillw=True,name="fb")
    return foot([left,btn("LANJUT","danger",True)],"bad")
def cquiz(name,prog,prompt,code,body_el,fs="idle",msg=None):
    kids=[h1(prompt)]
    if code: kids.append(code_block(code))
    kids.append(body_el)
    return screen(name,[classic_head(prog,5 if fs=="idle" else 4),body(kids),cfoot(fs,msg)],844)
OPTS=["Hello","hello","print","Error"]
def opts(st=None): return V([opt(o,(st or {}).get(o,"")) for o in OPTS],gap=10,fillw=True,name="options")
def s16(): return cquiz("16 Classic choice",2/7,"Apa hasil print dari kode ini?",'print("Hello")',opts())
def s29(): return cquiz("29 Classic wrong answer",2/7,"Apa hasil print dari kode ini?",'print("Hello")',opts({"Hello":"right","hello":"wrong"}),"bad","Hello — print() menampilkan teks persis seperti yang tertulis di dalam tanda kutip.")
def s17(): return cquiz("17 Classic cloze",3/7,"Isi bagian kosong untuk menampilkan teks di layar.",'___("Hi there")',wrapper(["print","show","echo","say"],lambda s:""))
def s18():
    line=Hh([tx("Ketuk potongan sesuai urutan",14.4,MUTE,500,name="hint")],pad=[8,0,8,0],stroke=LINE,sides=(2,0,2,0),sw=2,fillw=True,h=64,cross="center",name=".line")
    el=V([line,wrapper([")","42","echo","(","print"],lambda s:"")],gap=22,fillw=True,name="arrange")
    return cquiz("18 Classic arrange",5/7,"Susun baris yang mencetak 42.",None,el)
FR=[s14(),s15(),s16(),s17(),s18(),s29()]

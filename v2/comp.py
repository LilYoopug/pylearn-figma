import re,sys
sys.path.insert(0,'.')
from fl import *
CW=0.6   # Liberation Mono advance (em)
def scale_path(d,k):
    """scale svg path data by k; arc flags (args 4,5 of A/a) untouched. Returns string with commands kept (relative ok)."""
    out=[];toks=re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?',d)
    cmd=None;idx=0
    # re-tokenize numbers like '.5.5' and '-0.1-0.2'
    toks=re.findall(r'[A-Za-z]|[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?',d)
    for t in toks:
        if t.isalpha():
            cmd=t;idx=0;out.append(t);continue
        v=float(t)
        if cmd in 'Aa' and idx%7 in (3,4): out.append(str(int(v)))
        elif cmd in 'Aa' and idx%7 in (2,): out.append(f"{v:.2f}")
        else: out.append(f"{v*k:.3f}")
        idx+=1
    return " ".join(out)
def vfill(d,s,viewbox,color,name):
    k=s/viewbox
    v={"type":"vector","path":scale_path(d,k),"x":0,"y":0,"name":name,"props":{"fill":color,"stroke":"none"}}
    return v
HEART=[('m5.99987 6.00001c4.66473-2.33238 8.50003.5 10.00003 2.5 1.5-2.00001 5.3352-4.83238 10-2.5 6 2.99998 4.4999 10.49999-.0001 14.99999-2.1957 2.1958-6.0627 6.0628-8.8911 8.2137-.6535.4969-1.5473.4747-2.1861-.0409-2.5927-2.0928-6.75769-6.0078-8.92273-8.1728-4.50001-4.5-5.99999684-12.00001 0-14.99999z','#f8312f'),
('m15.9998 8.49998v3.04922c1.2697-2.68419 4.4254-6.26869 9.658-5.71174-4.5096-2.03123-8.1948.71162-9.658 2.66252z','#ca0b4a'),
('m11.9456 5.53691c-1.6842-.58686-3.72061-.64946-5.94573.4631-5.99999684 2.99998-4.50001 10.49999 0 14.99999 2.16504 2.165 6.33003 6.08 8.92273 8.1728.6388.5156 1.5326.5378 2.1861.0409.2542-.1933.5168-.4005.7858-.6191-2.8547-2.1422-6.861-5.5184-9.03552-7.4621-4.9568-4.4305-6.60905-11.81462 0-14.76825 1.07381-.4799 2.10772-.73771 3.08662-.82734z','#ca0b4a')]
def heart(s=26): return F([vfill(d,s,32,c,"heart part") for d,c in HEART],w=s,h=s,name="Heart")
def close_icon(s=24):
    k=s/24
    return vec(f"M{6*k:.2f} {6*k:.2f} L{18*k:.2f} {18*k:.2f} M{18*k:.2f} {6*k:.2f} L{6*k:.2f} {18*k:.2f}",s,DIM,3.2*k,"Close")
def speaker(s=22):
    k=s/24
    body=scale_path("M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z",k)
    waves=scale_path("M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12",k)
    b={"type":"vector","path":body,"x":0,"y":0,"name":"spk body","props":{"fill":DIM,"stroke":DIM,"strokeWeight":3.2*k,"strokeCap":"round","strokeJoin":"round"}}
    w={"type":"vector","path":waves,"x":0,"y":0,"name":"spk waves","props":{"fill":"none","stroke":DIM,"strokeWeight":3.2*k,"strokeCap":"round","strokeJoin":"round"}}
    return F([b,w],w=s,h=s,name="Speaker")
def mono_line(line,y,cw=16.8*CW,size=16.8,blank=None,color_override=None):
    """highlighted python line -> list of absolutely positioned text nodes (x = char col*cw). returns (nodes,width)"""
    KW={"print","if","else","elif","for","in","range","def","return","True","False","None","pass","while","import"}
    parts=line.split("___");nodes=[];x=0.0
    tok=re.compile(r'("[^"]*"|\'[^\']*\'|#.*$|\b\d+(?:\.\d+)?\b|\b[A-Za-z_]\w*\b)')
    for j,p in enumerate(parts):
        for piece in tok.split(p):
            if not piece: continue
            col=TEXT;it=False
            if piece[0] in "\"'": col=GREEN
            elif piece[0]=="#": col=CODEDIM;it=True
            elif piece[0].isdigit(): col=GOLD
            elif piece in KW: col=BLUE
            if piece.strip():
                t=tx(piece,size,col,700,font=MONO,name=piece[:12]);t["x"]=round(x,2);t["y"]=y;nodes.append(t)
            x+=len(piece)*cw
        if j<len(parts)-1:
            sw=3*cw+12+4  # 3 nbsp + pad 12 + border 4
            if blank: sw=max(len(blank)*cw+16,3.2*cw+16)
            h=21.84+4
            slot=F([],w=round(sw,2),h=round(h,2),fill=(ACCS if blank else WARNBG),stroke=(ACC if blank else GOLD),sw=2,r=8,name="slot")
            if not blank: slot["props"]["dashes"]=[4,3]
            slot["x"]=round(x,2);slot["y"]=y+1.4;nodes.append(slot)
            if blank:
                t=tx(blank,size,TEXT,700,font=MONO,name="blank");t["x"]=round(x+8,2);t["y"]=y+2;nodes.append(t)
            x+=sw
    return nodes
def code_block(code,blank=None,size=16.8):
    lines=code.split("\n");lh=size*1.7;cw=size*CW
    kids=[]
    for i,l in enumerate(lines): kids+=mono_line(l,i*lh+(lh-size*1.17)/2-1,cw,size,blank)
    inner=F(kids,fillw=True,h=round(lh*len(lines),2),name="code lines")
    return V([inner],pad=[20,22,20,22],fill=CODEBG,stroke=LINE,sw=2,r=16,fillw=True,name="code")
def opt(label,state=""):
    c={"":(None,LINE,TEXT),"on":(ACCS,ACC,ACC),"right":(GOODBG,GREEN,GREEN),"wrong":(BADBG,RED,RED),"dis":(None,LINE,TEXT)}[state]
    return Hh([tx(label,17.6,c[2],700,lh="150%",name="opt text")],pad=[18,20,18,20],fill=c[0],stroke=c[1],sides=(2,2,5,2),r=16,fillw=True,cross="center",name="opt "+(state or "default"),opacity=None)
def chip(label,state="",mono=True):
    c={"":(None,LINE,TEXT),"on":(ACCS,ACC,ACC),"right":(GOODBG,GREEN,GREEN),"wrong":(BADBG,RED,RED)}[state]
    return Hh([tx(label,16.8,c[2],700,lh="150%",font=MONO if mono else SANS,name="chip text")],pad=[9,16,9,16],fill=c[0],stroke=c[1],sides=(2,2,5,2),r=14,cross="center",name="chip "+(state or "default"))
def bank(items,state_of=lambda s:""):
    return Hh([chip(i,state_of(i)) for i in items],gap=10,fillw=True,name="bank",wrap=True) if False else wrapper(items,state_of)
def wrapper(items,state_of):
    # CSS flex-wrap: emulate with explicit rows (figcraft wrap unsupported in DSL) -> compute rows by estimated width
    rows=[];cur=[];w=0;W=350
    for i in items:
        cw=len(i)*16.8*CW+32+4
        if cur and w+10+cw>W: rows.append(cur);cur=[];w=0
        w+= (10 if cur else 0)+cw;cur.append(i)
    if cur: rows.append(cur)
    return V([Hh([chip(i,state_of(i)) for i in r],gap=10,name="bank row") for r in rows],gap=10,fillw=True,name="bank")
def badge(t,kind="quiz"):
    c,b,f=(GREEN,"#59a700",GOODBG) if kind=="quiz" else (ACC,ACCD,ACCS)
    return Hh([tx(t,12.8,c,700,ls="5%",name="badge text")],pad=[5,12,5,12],fill=f,stroke=b,r=10,cross="center",name="lab-slide-badge "+kind)
def timer(t="⏱ 02:59",warn=False):
    return Hh([tx(t,15.2,RED if warn else GOLD,700,name="timer text")],pad=[4,10,4,10],fill=BADBG if warn else PANEL,stroke=RED if warn else LINE,sw=2,r=10,cross="center",name="ob-timer")
def exam_head(prog,hearts_n,warn=False,tm="02:59"):
    snd=Hh([speaker(22)],pad=[6,8,6,8],fill=PANEL,r=10,cross="center",main="center",name=".snd")
    hs=Hh([heart(26),tx(str(hearts_n),19.2,RED,700,name="hearts n")],gap=6,cross="center",name=".hearts")
    b=bar2(102,prog)
    return lhead([x_btn(close_icon(24)),b,timer("⏱ "+tm,warn),snd,hs])
def fb_footer(state,answer=None):
    if state=="idle": return foot([btn("PERIKSA","primary",False,wide=True)],"idle")
    if state=="bad":
        left=V([tx("Kurang tepat",22.4,RED,700,name="fb title"),tx("Jawaban: "+answer,15.2,TEXT,700,name="fb ans")],gap=2,name="fb")
        return foot([left,btn("LANJUT","danger",True)],"bad")
    left=V([tx("Benar!",22.4,GREEN,700,name="fb title")],name="fb")
    return foot([left,btn("LANJUT","primary",True)],"good")

def bar2(width,pct):
    fw=max(6,round(width*max(pct,0.06)))
    kids=[]
    if fw>16:
        sh=rect(fw-16,4,"#ffffff55",r=99,name="shine");sh["x"]=8;sh["y"]=4;kids.append(sh)
    fill=F(kids,w=fw,h=16,fill=ACC,r=99,name="bar fill");fill["x"]=0;fill["y"]=0
    return F([fill],w=width,h=16,fill=LINE,r=99,clip=True,name="bar")

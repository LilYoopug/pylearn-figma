# CSS-faithful figcraft node DSL (auto layout mirrors flex/grid).  Tokens from src/index.css :root
import glob
from PIL import Image
SANS="DINNextRoundedLTW04-Bold"; MONO="JetBrains Mono"
BG="#141f24";PANEL="#202f36";PANEL2="#121f25";LINE="#37464f";TEXT="#ffffff";SUB="#d0f0c1";MUTE="#52656d";DIM="#adaeae"
GREEN="#58cc04";GREEND="#59a700";BLUE="#4bb0f6";PINK="#f886d0";GOLD="#fec700";ORANGE="#f5a632";RED="#ff4c4b";REDD="#c43a39"
LOCK="#37464f";LOCKD="#2b383f";ACC="#4bb0f6";ACCD="#4099d6";ACCS="#1a2f3b";GOODBG="#1d3a14";BADBG="#3b1f20";WARNBG="#fec70014"
CODEBG="#121f25";CODEBAR="#0e181d";CODEDIM="#9fb2bc"
def H_of(n): return Image.open(glob.glob(f"refs/{n:02d}_*.png")[0]).size[1]

def box(kind,children=(),gap=0,pad=0,fill=None,stroke=None,sw=2,r=0,name="box",w=None,h=None,main=None,cross=None,
        sides=None,fillw=False,fillh=False,hugw=False,hugh=False,clip=False,opacity=None,shadow=None,x=None,y=None,absolute=False):
    p={"layout":None if kind=="f" else ("vertical" if kind=="v" else "horizontal"),"gap":gap,"padding":pad,"fill":fill or "none","stroke":stroke or "none","clip":clip}
    if stroke:
        p["strokeWeight"]=sw; p["strokeAlign"]="inside"
        if sides: p["strokeTopWeight"],p["strokeRightWeight"],p["strokeBottomWeight"],p["strokeLeftWeight"]=sides
    if r: p["cornerRadius"]=r
    if main: p["mainAlign"]=main
    if cross: p["crossAlign"]=cross
    if kind=="f":
        for k_ in ("layout","gap","padding"): p.pop(k_,None)
    p["sizingH"]="fill" if fillw else ("hug" if (hugw or w is None) else "fixed")
    p["sizingV"]="fill" if fillh else ("hug" if (hugh or h is None) else "fixed")
    if opacity is not None: p["opacity"]=opacity
    if absolute: p["absolute"]=True
    d={"type":"frame","name":name,"props":p,"children":list(children)}
    if w is not None: d["width"]=w
    if h is not None: d["height"]=h
    if x is not None: d["x"]=x
    if y is not None: d["y"]=y
    return d
def V(children=(),**k): return box("v",children,**k)
def Hh(children=(),**k): return box("h",children,**k)

def tx(t,size=16,color=TEXT,wt=700,lh=None,ls=None,al="left",font=SANS,fillw=False,w=None,name=None,upper=False,italic=False,opacity=None):
    wt=700 if wt>=400 else 300
    p={"fill":color,"fontFamily":font,"fontWeight":wt,"fontSize":size,"textAlign":al,
       "textAutoResize":"height" if (fillw or w) else "widthAndHeight","sizingH":"fill" if fillw else ("fixed" if w else "hug")}
    if lh: p["lineHeight"]=lh
    if ls and not (font in (SANS,MONO) and str(ls).startswith("-")): p["letterSpacing"]=ls
    if upper: p["textCase"]="upper"
    if opacity is not None: p["opacity"]=opacity
    d={"type":"text","text":t,"name":name or t[:24],"props":p}
    if w: d["width"]=w
    return d
def rect(w,h,fill=None,stroke=None,sw=2,r=0,name="rect",dashes=None,fillw=False):
    p={"fill":fill or "none","stroke":stroke or "none"}
    if stroke: p["strokeWeight"]=sw; p["strokeAlign"]="inside"
    if r: p["cornerRadius"]=r
    if dashes: p["dashes"]=dashes
    if fillw: p["sizingH"]="fill"
    return {"type":"rectangle","width":w,"height":h,"name":name,"props":p}
def ell(w,h,fill=None,stroke=None,sw=2,name="ellipse"):
    d=rect(w,h,fill,stroke,sw,0,name); d["type"]="ellipse"; return d

# ---- components (CSS: index.css) ----
def btn(label,kind="primary",en=True,wide=False,name=None):
    """.btn: min-height 48, padding 12/18, 2px border, radius 14, font 700 15.2/1.1 uppercase ls .04em, shadow 0 4px 0"""
    f,tc,st,sh=None,TEXT,None,None
    if not en: f,tc=LINE,MUTE
    elif kind in("primary","blue"): f,sh=ACC,ACCD
    elif kind=="danger": f,sh=RED,REDD
    elif kind=="sec": f,st,sh=PANEL2,LINE,LINE
    elif kind=="ghost": tc=ACC
    elif kind=="ghostred": tc="#ff4c4bb3"
    t=tx(label,15.2,tc,lh="110%",ls="4%",al="center",upper=True,name="label")
    b=Hh([t],pad=[12,18,12,18],fill=f,stroke=st,r=14,main="center",cross="center",w=None,h=48,hugw=not wide,fillw=wide,name=name or ("btn "+kind+("" if en else " disabled")))
    b["props"]["minWidth"]=124
    if sh: b["props"]["effects"]=[{"type":"dropShadow","color":sh,"offset":[0,4],"radius":0,"spread":0}]
    return b

def F(children=(),**k): return box("f",children,**k)

def bar(width,pct):
    """.bar height 16 radius 99 bg LINE; i = ACC with ::after highlight (left/right 8, top 4, h 4, #fff5)"""
    fw=max(16,round(width*pct))
    fill=F([rect(max(1,fw-16),4,"#ffffff55",r=99,name="shine")],w=fw,h=16,fill=ACC,r=99,name="bar fill")
    fill["children"][0]["x"]=8; fill["children"][0]["y"]=4
    fill["x"]=0; fill["y"]=0
    return F([fill],w=width,h=16,fill=LINE,r=99,clip=True,name="bar")

def vec(d,s,color,sw,name="icon",fill=None):
    p={"stroke":color,"strokeWeight":sw,"strokeCap":"round","strokeJoin":"round","fill":fill or "none"}
    v={"type":"vector","path":d,"x":0,"y":0,"name":name,"props":p}
    return F([v],w=s,h=s,name=name)

def x_btn(icon): return Hh([icon],pad=[6,6,6,6],cross="center",main="center",name=".x")

def arrow_left(s=22):
    k=s/24.0
    pts=lambda L:" ".join(("M" if i==0 else "L")+f"{x*k:.2f} {y*k:.2f}" for i,(x,y) in enumerate(L))
    d=pts([(20,12),(5,12)])+" "+pts([(11.5,5.5),(5,12),(11.5,18.5)])
    return vec(d,s,DIM,3.4*k,"arrow icon")

def lhead(children): return Hh(children,pad=[18,20,18,20],gap=14,cross="center",fillw=True,name="lhead")
def foot(inner,state="idle"):
    bg,bd={"idle":(BG,LINE),"good":(GOODBG,GREEN),"bad":(BADBG,RED)}[state]
    f=Hh(inner,pad=[20 if state=="bad" else 18,20,20 if state=="bad" else 18,20],gap=16,fill=bg,stroke=bd,sides=(2,0,0,0),fillw=True,cross="center",name="foot "+state)
    if state!="idle" and len(inner)==2: f["props"]["mainAlign"]="spaceBetween"
    return f
def screen(name,children,H=844):
    return V(children,w=390,h=H,fill=BG,name=name,clip=True)
def body(children,gap=22,pad=(12,20,160,20)):
    return V(children,gap=gap,pad=list(pad),fillw=True,fillh=True,name="body")
def h1(t): return tx(t,24,TEXT,700,lh="115%",fillw=True,name="h1 prompt")
def labdesc(t): return tx(t,15.68,DIM,500,lh="148%",fillw=True,name="lab-desc")
def ob_input(placeholder,value="",focus=True):
    t=tx(value or placeholder,17.6,TEXT if value else "#757575",700,fillw=True,name="input text")
    return Hh([t],pad=[14,16,14,16],fill=PANEL2,stroke=ACC if focus else LINE,r=16,fillw=True,cross="center",name="ob-input")
def tier_card(title,sub,on=False):
    return V([tx(title,19.2,ACC if on else TEXT,700,fillw=True,name="tier title"),tx(sub,15.2,DIM,500,lh="150%",fillw=True,name="tier sub")],
        gap=6,pad=[16,18,16,18],fill=ACCS if on else PANEL2,stroke=ACC if on else LINE,sides=(2,2,5,2),r=18,fillw=True,name="ob-tier-card"+(" on" if on else ""))

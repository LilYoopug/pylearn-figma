import sys,glob,importlib,os
sys.path.insert(0,'v2')
from fl import *
BATCHES=["b01_02","b10_26"]+[m for m in ["b27_28_21_34_35","b14_29","b09_13_20","b19","b20","b24","b22","b06_07","b05","b03_04","b08_33"] if os.path.exists(f"v2/{m}.py")]
got={}
for m in BATCHES:
    for f in importlib.import_module(m).FR: got[int(f["name"][:2])]=f
FR=[]
for n in range(1,36):
    if n in got: FR.append(got[n])
    else:
        nm=os.path.basename(glob.glob(f"refs/{n:02d}_*.png")[0])[:-4].replace("_"," ")
        FR.append(screen(f"{nm[:2]} {nm[3:]} (TODO)",[],H_of(n)))
HEIGHTS=[f["height"] for f in FR]

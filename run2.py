import sys,json,subprocess,importlib
sys.path.insert(0,'v2')
C="fc/figcraft-0.20.0-linux-x86_64/bin/figcraft-cli"
mods=sys.argv[1:]
frames=[]
for m in mods: frames+=importlib.import_module(m).FR
COLS=[0,470,940,1410,1880,2350,2820]
steps=[];rowtop=0;rowmax=0
for i,f in enumerate(frames):
    col=i%7
    if col==0 and i>0: rowtop+=rowmax+80; rowmax=0
    f["type"]="frame"; f["x"]=COLS[col]; f["y"]=rowtop
    rowmax=max(rowmax,f["height"]); steps.append({"command":"node.create","params":f})
json.dump(steps,open("v2/full.json","w"))
import os
if os.path.exists("overrides.json") and not os.environ.get("NOOV"):
    for n,l in json.load(open("overrides.json")).items():
        for path,k,d in l:
            f=steps[int(n)-1]["params"]
            for i in path: f=f["children"][i]
            p=f["props"]
            if k=="gap": p["gap"]=(p.get("gap") or 0)+d
            else:
                q=p.get("padding") or 0; q=[q]*4 if not isinstance(q,list) else list(q); q[0 if k=="top" else 2]+=d; p["padding"]=q
    json.dump(steps,open("v2/applied.json","w"))
subprocess.run([C,"run","00_init.json","--out","v2/out.figcraft"],capture_output=True)
r=subprocess.run([C,"run","v2/applied.json" if os.path.exists("v2/applied.json") and not os.environ.get("NOOV") else "v2/full.json","--in","v2/out.figcraft","--out","v2/out.figcraft","--in-place"],capture_output=True,text=True)
bad=[l for l in r.stdout.splitlines() if '"ok":false' in l]
print("exit",r.returncode,"errors",len(bad)); [print(b[:600]) for b in bad[:3]]; print(r.stderr[:600])
import post
subprocess.run([C,"render","v2/out.figcraft","-o","v2/page.png","--scale","1"],capture_output=True)

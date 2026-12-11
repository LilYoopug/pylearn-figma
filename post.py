import json,subprocess
C="fc/figcraft-0.20.0-linux-x86_64/bin/figcraft-cli"
F="v2/out.figcraft"
def run(steps,inplace=False):
    json.dump(steps,open('/tmp/p.json','w'))
    a=[C,"run","/tmp/p.json","--in",F]+(["--out",F,"--in-place"] if inplace else [])
    r=subprocess.run(a,capture_output=True,text=True)
    return [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
ids=run([{"command":"node.find","params":{"name":"pitfall text","type":"text"}}])[0]["result"]["ids"]
st=[{"command":"text.style","params":{"id":i,"start":0,"end":10,"textFills":[{"type":"solid","color":"#f5a632"}]}} for i in ids]
res=run(st,True)
print([ (x.get('ok'),str(x.get('error',''))[:200]) for x in res])

cid=run([{"command":"node.find","params":{"name":"t-com","type":"text"}}])[0]["result"]["ids"]
r2=run([{"command":"text.style","params":{"id":i,"fontFamily":"JetBrains Mono","fontStyle":"Bold Italic"}} for i in cid],True)
print(len(cid),[ (x.get('ok'),str(x.get('error',''))[:160]) for x in r2][:2])

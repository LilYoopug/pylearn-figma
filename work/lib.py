import json,subprocess,os
BIN=open('../env.sh').read().split('=',1)[1].strip()
def run(steps,F,save=True,out=None):
    json.dump(steps,open('/tmp/s.json','w'))
    cmd=[BIN,"run","/tmp/s.json","--in",F]+(["--out",out or F]+([] if out else ["--in-place"]) if save else [])
    r=subprocess.run(cmd,capture_output=True,text=True)
    res=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
    if r.returncode: print(r.stdout[-800:],r.stderr[:800]);raise SystemExit(1)
    return [x.get('result',x) for x in res]
def load(F):
    subprocess.run([BIN,"convert",F,"/tmp/f2.json"],capture_output=True)
    return json.load(open('/tmp/f2.json'))

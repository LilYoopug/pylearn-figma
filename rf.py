import sys,shutil;sys.path.insert(0,'.')
from v27lib import *
# usage: rf.py frameId out.png  -> render only that frame (temp copy, other top frames deleted)
fid=int(sys.argv[1]);out=sys.argv[2]
d=load(F);N=d['nodes']
tops=[i for i,n in N.items() if n.get('parent') in (None,) ] 
import subprocess
info=json.loads(subprocess.run([BIN,'info',F,'--json'],capture_output=True,text=True).stdout)
ids=[f['id'] for p in info['pages'] for f in p['frames'] if f['id']!=fid]
T='/tmp/one.figcraft';shutil.copy(F,T)
run([{"command":"edit.delete","params":{"ids":ids}}],T)
subprocess.run([BIN,'render',T,'--page','PyLearn Screens','-o',out,'--scale','1'],capture_output=True)

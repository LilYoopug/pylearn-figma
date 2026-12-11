import sys,shutil;sys.path.insert(0,'.')
from lib import *;from swap import swap
S,F=sys.argv[1],sys.argv[2];shutil.copy(S,F)
d=load(F);N=d['nodes']
J=[(4998,3328),(5008,3328),(5236,3219),(5276,3219),(5582,3219),(5603,3219)]
meta=[(N[str(a)]['name'],N[str(N[str(a)]['parent'])].get('layout'),(N[str(a)].get('transform') or [0]*6)[4:6]) for a,_ in J]
_,ids=swap(F,[(a,b,None) for a,b in J])
st=[]
for iid,(nm,lay,p),(a,b) in zip(ids,meta,J):
    st.append({"command":"node.set","params":{"id":iid,"props":dict({'name':nm},**({} if lay else {'x':p[0],'y':p[1]}))}})
    if b==3219:
        t=run([{"command":"node.find","params":{"root":iid,"type":"text","limit":5}}],F,save=False)[0]['ids']
        st.append({"command":"node.set","params":{"id":t[0],"props":{"text":"Salin"}}})
run(st,F)
run([{"command":"edit.delete","params":{"ids":[4315,4318,3638,3223]}}],F)
print('orphans',run([{"command":"node.find","params":{"orphaned":True,"limit":50}}],F,save=False)[0])

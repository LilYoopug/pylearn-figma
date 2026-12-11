import sys,shutil;sys.path.insert(0,'.')
SRC,F=sys.argv[1],sys.argv[2];shutil.copy(SRC,F)
exec(open('geo.py').read().split("for s in ['20 '")[0])
st=[]
for s in ['20 ','24 ']:
    for x,y in zip(tree('/tmp/base.figcraft',s),tree(F,s)):
        a,b=x[4],y[4];p={k:a[k] for k in('strokeWeight','cornerRadius','fontSize') if a.get(k)!=b.get(k)}
        if a.get('layout')!=b.get('layout') and a.get('layout'):
            print('layout diff',{k:(v,b['layout'].get(k)) for k,v in a['layout'].items() if v!=b['layout'].get(k)})
            p['gap']=a['layout']['gap'];p['padding']=a['layout']['padding']
        if p: st.append({"command":"node.set","params":{"id":b['id'],"props":p}})
print(len(st),'fixes');run(st,F)

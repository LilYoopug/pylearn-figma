# 4 restore screen text overrides lost when a layer inside a main was replaced
def texts_of(f):
    ids=run([C('node.find',root=1,type='text',limit=10000)],f,save=False)[0]['ids']
    return run([C('node.get',id=i) for i in ids],f,save=False)
a,b=texts_of(SRC),texts_of(F);assert len(a)==len(b),(len(a),len(b))
k=lambda n:next(v for q,v in n.items() if q in('characters','text'))
pos=lambda n:(round(n['absoluteBounds']['x']),round(n['absoluteBounds']['y']))
A={pos(x):k(x) for x in a}
fx=[(y['id'],A[pos(y)]) for y in b if pos(y) in A and A[pos(y)]!=k(y)]
print('text restore',len(fx))
if fx: run([C('node.set',id=i,props={'text':t}) for i,t in fx],F)

# generic: signature match screen frames -> components; text props; swap. Used by build2.py
import json
def hx(c): return '#%02x%02x%02x'%tuple(round(c[k]*255) for k in'rgb')
def mk(N):
    def pa(l): return [(p['type'],json.dumps(p.get('color'),sort_keys=True),p.get('opacity'),p.get('visible',True)) for p in (l or [])]
    cache={}
    def sig(i):
        if i in cache: return cache[i]
        n=N[str(i)];t=n['type']
        if t=='text':
            s=('T',n['name'],json.dumps(n.get('style'),sort_keys=True,default=str),json.dumps(pa(n.get('fills'))),n.get('auto_resize') and 0)
        else:
            ch=tuple(sig(c) for c in (n.get('children') or []))
            s=(t[0],n['name'],round(n['width'],1),round(n['height'],1),json.dumps(pa(n.get('fills'))),json.dumps(pa(n.get('strokes'))),json.dumps(n.get('stroke'),default=str,sort_keys=True),
               json.dumps(n.get('effects'),default=str,sort_keys=True),json.dumps(n.get('corners'),sort_keys=True),json.dumps(n.get('layout'),sort_keys=True,default=str),n.get('opacity'),str(n.get('vectorRef')),bool(n.get('clip')),ch)
        cache[i]=s;return s
    return sig
def texts(N,i,acc=None):
    acc=[] if acc is None else acc;n=N[str(i)]
    if n['type']=='text': acc.append(n['id'])
    for c in n.get('children') or []: texts(N,c,acc)
    return acc

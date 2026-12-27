# 2つ目の謎：案内にそって実際に操作して、間違いと正解の両方を確かめる
import sys;sys.path.insert(0,'/tmp/d')
from shot import *
JS=open('/tmp/h/qa.js').read()
with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:]:
        g=page(b,300,200,q='?m='+m+'&qz=1');start(g);J=g.evaluate;J("proto.setL(0)");J(JS+';0')
        for i in range(8):
            r=J("(i=>{try{return solveA(i)}catch(e){return{err:e.message+(e.stack||'').slice(0,300)}}})(%d)"%i)
            if 'err' in r:print(m,i,'NG',r['err'][:500]);continue
            if i==0:print('\n'.join(r['log']))
        print(m,'OK' if 'err' not in r else 'NG',r.get('res'));g.close()
    b.close()

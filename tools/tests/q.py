import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:] or ['kominkan','ryokan','hospital','school','aqua']:
        g=page(b,300,200,q='?m='+m+'&qz=0');start(g);J=g.evaluate;J("proto.setL(0)");J(open('/tmp/h/q.js').read()+';0')
        for i in range(12):
            r=J("(i=>{try{return solve(i)}catch(e){return{err:e.message}}})(%d)"%i)
            if 'err' in r:print(m,i,'NG',r['err'][:300]);continue
            if i==1 or r['bad']:print('\n'.join(r['log']))
        print(m,'最後の移動距離',r.get('dist'));g.close()
    b.close()

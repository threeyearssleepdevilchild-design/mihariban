# 運搬の謎：全種類を、間違いと正解の両方の操作で最後まで解く
import sys,os;sys.path.insert(0,'/tmp/d')
from shot import *
JS=open('/tmp/h/qa.js').read();N={'kominkan':3,'ryokan':2,'hospital':3,'school':3,'aqua':3,'depart':2,'ship':3,'yuen':3}
with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:] or N:
        for z in range(1,N[m]+1):
            g=page(b,300,200,q=f'?m={m}&qz={z}');start(g);J=g.evaluate;J("proto.setL(0)");J(JS+';window.CR='+os.environ.get('CR','1')+';0');ok=0
            for i in range(4):
                r=J("([i,z])=>{try{return solveA(i,z)}catch(e){return{err:e.message+(e.stack||'').slice(0,200)}}}",[i,z])
                if 'err' in r:print(m,z,i,'NG',r['err'][:420]);continue
                ok+=1
                if i==0:print('\n'.join('  '+l for l in r['log']))
            print(m,z,'OK %d/4'%ok);g.close()
    b.close()

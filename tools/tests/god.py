import sys;sys.path.insert(0,'/tmp/d')
from shot import *
N={'kominkan':4,'ryokan':4,'hospital':4,'school':4,'aqua':4,'depart':4,'ship':4,'yuen':4}
with sync_playwright() as p:
    b=launch(p)
    for m in (sys.argv[1].split(',') if len(sys.argv)>1 else N):
        for z in range(4):
            if z==0 and m in('ship','yuen'):continue
            g=page(b,200,150,q=f'?m={m}&qz={z}');start(g);r=[]
            for v in('god','cam','eye','walk'):
                r.append(g.evaluate("v=>{try{proto.setView(v);for(let i=0;i<8;i++)proto.step(3);proto.render();return v+'ok'}catch(e){return v+' ERR '+e.message}}",v))
            print(m,z,g.evaluate("proto.Q&&proto.Q.a"),r);g.close()
    b.close()

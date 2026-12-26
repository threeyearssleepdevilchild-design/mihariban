import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[]
    for m,x,z,y in(('kominkan',22,1.9,0),('hospital',10.3,-7.2,0),('kominkan',22,-16.1,0),('school',21.2,2.2,0)):
        g=page(b,390,700,q=f'?k=0&m={m}&o=0',has_touch=True,is_mobile=True);start(g);J=g.evaluate;J(f"proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.setView('walk');Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:0}});proto.step(3,.05)");g.wait_for_timeout(1200);J("proto.step(2,.05);proto.render()");f=f'/tmp/h/ds{len(fs)}.png';g.screenshot(path=f);fs.append(f);g.close()
    sheet(fs,'/tmp/h/ds.png',4,390,700,.9);b.close()

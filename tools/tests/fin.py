import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[]
    for m,x,z,y,lo in(('kominkan',4.2,1.9,-1.5,0),('hospital',10,-1,3.1,0),('school',14,1.5,1.6,0),('depart',8,3.9,-.5,0),('aqua',10,.2,-.2,0),('ryokan',12,-4,1.5,0),('kominkan',9.5,-1.4,.3,1),('depart',21,12,.1,1)):
        g=page(b,390,700,q=f'?k=0&m={m}&o=0',has_touch=True,is_mobile=True);start(g);J=g.evaluate;J(f"proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.setView('walk');Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:-.05}});proto.step(3,.05)");g.wait_for_timeout(2500)
        if lo:J("proto.setQ(false)")
        J("proto.step(3,.05);proto.render()");f=f'/tmp/h/fi{len(fs)}.png';g.screenshot(path=f);fs.append(f);g.close()
    sheet(fs,'/tmp/h/fin.png',8,390,700,.6);b.close()

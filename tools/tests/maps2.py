import sys;sys.path.insert(0,'/tmp/d')
from shot import *
V=[('ryokan',2.6,-23.4,1.7,-.12),('ryokan',.2,-24.2,1.2,-.05),('ryokan',13.4,-20.6,-.6,-.1),('kominkan',4.6,4.5,3.14,-.2),('depart',26.4,-33.1,.1,-.02),('depart',21,-20.5,3.14,-.1),('depart',8,-19.2,3.14,-.05),('depart',21,11.6,-1.9,0),('aqua',.4,-6.5,-1.57,0),('aqua',2.4,-6.6,-.5,-.02),('aqua',11,.2,0,.05),('hospital',4,1.3,-1.57,0)]
with sync_playwright() as p:
    b=launch(p);fs=[];cur=None
    for i,(m,x,z,y,pt) in enumerate(V):
        if m!=cur:
            if cur:g.close()
            cur=m;g=page(b,800,520,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate;J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.ngFirst=1e9;for(const i of ['msg','top','guide','hint','act','goal','lv'])document.getElementById(i).style.display='none';for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0})");g.wait_for_timeout(5000)
        if i==len(V)-1:J("(()=>{const P=proto,L=P.pl,E=P.ex;P.ex.on.hara=1;P.rigLoad('hara2')})()");g.wait_for_timeout(3000);J("(()=>{const P=proto;P.ex.on.hara=1;P.step(2)})()");g.wait_for_timeout(3000);J("(()=>{const P=proto,L=P.pl;for(let i=0;i<20;i++){Object.assign(L,{x:4,z:1.3,yaw:-1.57,pitch:0});P.me.scare={k:'hara',t:.3+i*.01};P.step(1,.02);}P.me.scare={k:'hara',t:.5};P.step(1,.001);P.render();})()")
        else:J(f"(()=>{{Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:{pt},hid:0}});proto.step(6,.05);proto.render();}})()")
        f=f'/tmp/h/mm_{i}.png';g.screenshot(path=f);fs.append(f)
    sheet(fs,'/tmp/h/maps2.png',3,800,520,.7);b.close()

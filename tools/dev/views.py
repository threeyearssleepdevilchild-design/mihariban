import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b,q='?u=1');start(g);J=g.evaluate;fs=[]
    def shot(n):J("proto.render()");f=f'/tmp/d/v_{n}.png';g.screenshot(path=f);fs.append(f)
    J("proto.TUNE.firstMove=9999;proto.TUNE.sight=0")
    J("Object.assign(proto.pl,{x:10.8,z:-18.7,yaw:.35});proto.step(20)");shot('lib')
    J("proto.setView('cam');Object.assign(proto.mo,{x:4.2,z:-3.4,mode:'roam',tx:4.3,tz:-3.4});document.querySelectorAll('#cams button')[3].click();proto.step(6)");shot('real')
    J("Object.assign(proto.dec,{i:6,x:17,z:-20,t:9});document.querySelectorAll('#cams button')[6].click();proto.step(6)");print('decoy',J("JSON.stringify(proto.dec)"));shot('fake')
    J("proto.dec.t=0;Object.assign(proto.pl,{x:6,z:1.3});Object.assign(proto.ut,{on:1,x:19,z:1.3,t:0,yaw:1.57});document.querySelectorAll('#cams button')[2].click();proto.step(1);proto.step(1,.001)");shot('ut')
    J("proto.time=485;proto.step(30)");shot('ph1')
    J("proto.setView('walk');Object.assign(proto.pl,{x:10,z:1.3,yaw:1.57});proto.step(3);proto.spookBy({n:1,w:'me',x:10,z:1.3});proto.step(11,.03)");shot('spook')
    J("proto.step(80);Object.assign(proto.pl,{x:1.8,z:5.2,yaw:1.57});proto.step(3)");print(J("proto.s.use"));J("proto.doUse();proto.step(30)");shot('hide')
    J("proto.doUse();Object.assign(proto.pl,{x:9.7,z:-2.2,yaw:1.57});proto.step(30)");J("proto.doUse();proto.kpKey('4');proto.step(3)");shot('kp')
    J("proto.kpKey('x');Object.assign(proto.pl,{x:9.9,z:-18.4,yaw:0,pitch:-.4});proto.step(3)");J("proto.doUse();proto.step(3)");shot('note')
    b.close();b=launch(p);g=page(b,390,780,has_touch=True,is_mobile=True);start(g);J=g.evaluate;ps=[]
    def ph(n):J("proto.render()");f=f'/tmp/d/p_{n}.png';g.screenshot(path=f);ps.append(f)
    J("proto.TUNE.sight=0;Object.assign(proto.pl,{x:10,z:1.3,yaw:1.57});proto.step(20)");ph('w')
    J("proto.setView('cam');document.querySelectorAll('#cams button')[7].click();proto.step(3)");ph('c');J("proto.setView('god');proto.step(3)");ph('g')
    J("proto.setView('walk');Object.assign(proto.pl,{x:9.7,z:-2.2,yaw:1.57});proto.step(30);proto.doUse();proto.step(3)");ph('k');b.close()
sheet(fs,'/tmp/d/views.png',3,s=.62);sheet(ps,'/tmp/d/phone.png',4,390,780)

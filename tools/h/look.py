import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate;fs=[]
    def shot(n):J("document.getElementById('msg').hidden=true;proto.render()");f=f'/tmp/h/k_{n}.png';g.screenshot(path=f);fs.append(f)
    J("proto.setL(2);proto.TUNE.firstMove=9999;proto.TUNE.sight=0;proto.TUNE.feel=0")
    J("Object.assign(proto.pl,{x:1.6,z:-23,yaw:.05});proto.step(20)");shot('gal');print(J("JSON.stringify(proto.info())"))
    J("Object.assign(proto.pl,{x:18.4,z:1.4,yaw:Math.PI/2});Object.assign(proto.mo,{x:14.2,z:1.3,mode:'search',tx:20,tz:1.3,t:0});proto.step(30)");shot('mon');print(J("JSON.stringify(proto.info())"))
    J("proto.setView('cam');document.querySelectorAll('#cams button')[3].click();Object.assign(proto.mo,{x:4,z:-3.4,mode:'roam',tx:4.3,tz:-3.4});proto.step(4)");shot('cam')
    J("proto.setView('walk');proto.TUNE.sight=9;Object.assign(proto.pl,{x:12,z:1.3,yaw:Math.PI/2});Object.assign(proto.mo,{x:11.2,z:1.3,mode:'chase',tx:12,tz:1.3});(()=>{let i=0;while(!proto.s.enc&&i++<300)proto.step(1);window.t=0;while(proto.s.enc&&(t+=.0165)<1.2)proto.step(1,.0165)})()");shot('enc')
    b.close();b=launch(p);g=page(b,390,780,has_touch=True,is_mobile=True,device_scale_factor=2);start(g);J=g.evaluate;J("proto.setL(2);Object.assign(proto.pl,{x:20.5,z:1.3,yaw:1.57});proto.step(20)");J("document.getElementById('msg').hidden=true;proto.render()");g.screenshot(path='/tmp/h/ph.png');b.close()
sheet(fs,'/tmp/h/look.png',2,s=.9)

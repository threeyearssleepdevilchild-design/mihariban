import sys,io;sys.path.insert(0,'/tmp/d')
from shot import *
from PIL import Image
import os
O='/home/claude/mihariban/img/';os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=launch(p);g=page(b,960,600);start(g);J=g.evaluate
    J("proto.setL(2);proto.NUM[3]=0;proto.setLay(0);proto.setView('walk');proto.TUNE.sight=0;proto.TUNE.feel=0;proto.TUNE.firstMove=9999;document.head.insertAdjacentHTML('beforeend','<style id=hh>body.x>*:not(#c):not(#grain):not(#scan):not(#note):not(#tags):not(#nz){visibility:hidden!important}</style>')")
    def s(n,hide=True):
        J(f"document.body.classList.toggle('x',{str(hide).lower()});proto.render()");Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(O+n+'.jpg',quality=86)
    J("Object.assign(proto.pl,{x:18.6,z:1.5,yaw:Math.PI/2+.03});Object.assign(proto.mo,{x:15.2,z:1.05,mode:'roam',tx:20,tz:1.05});proto.step(30)");s('walk')
    J("Object.assign(proto.mo,{x:4,z:-4.6,mode:'wait'});Object.assign(proto.pl,{x:10.2,z:-18.55,yaw:.45,pitch:-.25});proto.step(20)");J("Object.assign(proto.pl,{x:9.9,z:-18.35,yaw:0,pitch:-.45});proto.step(8);proto.doUse();proto.step(2)");s('note')
    J("proto.doUse();Object.assign(proto.pl,{x:21.4,z:5.6});proto.setView('cam');Object.assign(proto.mo,{x:3.6,z:-3.2,mode:'roam',tx:7,tz:-1,st:0});document.querySelectorAll('#cams button')[3].click();proto.step(3);document.getElementById('msg').hidden=true");s('cam',False)
    J("Object.assign(proto.pl,{x:10,z:1.3});Object.assign(proto.mo,{x:3,z:-16.7});proto.setView('god');proto.step(3)");g.set_viewport_size({'width':700,'height':900});g.wait_for_timeout(300);J("proto.mo.x=30;proto.step(2);const t=document.querySelectorAll('#tags *');for(const e of t)if(e.textContent.includes('ヒトミシリ'))e.style.visibility='hidden'");J("Object.assign(proto.mo,{x:3,z:-16.7})");s('god');b.close()
sheet([O+n+'.jpg' for n in('walk','note','cam','god')],'/tmp/h/is.png',2,600,400)

import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b,1280,800,q='?k=0&m=kominkan&o=0');start(g);J=g.evaluate
    J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.ngFirst=1e9;Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0});document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c):not(#grain):not(#scan):not(#nz){visibility:hidden!important}</style>')");g.wait_for_timeout(6000)
    print(J("JSON.stringify([[...document.querySelectorAll('#cams button')].map(b=>b.textContent),proto.M.cams])"))
    i=J("proto.M.cams.findIndex(c=>c.room==='corr')");c=J(f"proto.M.cams[{i}]");d=-1 if c['l'][0]<c['p'][0] else 1;x=c['p'][0]+d*4.4
    J(f"(()=>{{proto.setView('cam');document.querySelectorAll('#cams button')[{i}].click();proto.DOORS.forEach(q=>{{if(Math.abs(q.z-1.3)<2)q.open=true;}});for(let k=0;k<40;k++){{Object.assign(proto.pl,{{x:{x}+{d}*(40-k)*.04,z:1.45,yaw:{1.57 if d>0 else -1.57}}});proto.step(1,.033);}}proto.render();}})()");g.screenshot(path='/home/claude/mihariban/img/in/pm.jpg',type='jpeg',quality=84);b.close()

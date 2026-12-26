import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[];g=page(b,640,400,q='?k=0&m=aqua');start(g);J=g.evaluate
    J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0});proto.jpModel();for(const i of ['msg','top','guide','hint','act','goal','lv'])document.getElementById(i).style.display='none'");g.wait_for_function("proto.jpG.c.ok")
    print(J("""()=>{const P=proto,pl=P.pl;for(let i=0;i<20000;i++){const zz=P.ZONES[Math.random()*P.ZONES.length|0];if(P.ROOMS[zz.k].glass)continue;const z=zz.r;Object.assign(pl,{x:z[0]+.4+Math.random()*(z[2]-z[0]-.8),z:z[1]+.4+Math.random()*(z[3]-z[1]-.8),yaw:[0,1.5708,3.1416,-1.5708][Math.random()*4|0],pitch:0});const q=P.jpFind('glass');if(q&&Math.hypot(q.x-pl.x,q.z-pl.z)>1.5&&P.jpStart('glass'))return zz.k;}return 0;}"""));t=0
    for q in(.38,.5,.9,1.6):
        J(f"(()=>{{for(let i=0;i<{round((q-t)/.02)};i++)proto.step(1,.02);proto.render();}})()");t=q;f=f'/tmp/h/gl_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
    print(J("JSON.stringify(proto.info())"));sheet(fs,'/tmp/h/gl.png',2,640,400,1);b.close()

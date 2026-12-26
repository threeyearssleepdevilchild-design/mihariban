import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[];g=page(b,800,520,q='?k=0&m=aqua&o=0');start(g);J=g.evaluate;J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0})");
    for x,z,y in((11.6,.3,0),(12.3,0,.2),(16,-4,1.57)):
        J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:.02}});proto.step(4,.05)");g.wait_for_timeout(2500);J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:.02}});proto.step(4,.05);proto.render()");f=f'/tmp/h/tk{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        print(J("JSON.stringify([proto.rigs['onna#tank']&&proto.rigs['onna#tank'].ok,proto.rigs['onna#tank'].g.visible,proto.M.tankFx.fig[0].visible])"))
    g.close();g=page(b,800,520,q='?k=0&m=ryokan&o=0');start(g);J=g.evaluate;J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0})");g.wait_for_timeout(4000)
    print(J("""()=>{const P=proto,o=[];P.step(3);const t=P.targets?0:0;P.scene.traverse(m=>{if(m.geometry&&m.geometry.attributes.color&&m.isMesh&&!m.isSkinnedMesh&&!m.isInstancedMesh&&Math.abs(m.scale.x-.33)<1e-6){let v=1;for(let q=m;q;q=q.parent)if(!q.visible)v=0;m.updateWorldMatrix(true,false);o.push([v,...[12,13,14].map(i=>+m.matrixWorld.elements[i].toFixed(1))]);}});const q=o.find(a=>a[0]);if(q){Object.assign(P.pl,{x:q[1],z:q[3]+.9,yaw:0,pitch:-.6});P.step(3,.03);P.render();}return JSON.stringify(o);}"""));f='/tmp/h/tk3.png';g.screenshot(path=f);fs.append(f)
    sheet(fs,'/tmp/h/tank.png',2,800,520,.8);b.close()

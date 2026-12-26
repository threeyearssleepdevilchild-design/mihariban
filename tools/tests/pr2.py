import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[]
    for m in['hospital','aqua']:
        g=page(b,640,400,q=f'?k=0&m={m}');start(g);J=g.evaluate
        J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0});proto.jpModel();for(const i of ['msg','top','guide','hint','act','goal','lv'])document.getElementById(i).style.display='none'")
        g.wait_for_function("proto.jpG.c.ok")
        def snap():
            f=f'/tmp/h/pq_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        P="""k=>{const P=proto,pl=P.pl;for(let i=0;i<6000;i++){const z=P.ZONES[Math.random()*P.ZONES.length|0].r;Object.assign(pl,{x:z[0]+.5+Math.random()*(z[2]-z[0]-1),z:z[1]+.5+Math.random()*(z[3]-z[1]-1),yaw:[0,1.5708,3.1416,-1.5708][Math.random()*4|0],pitch:0,hid:0});P.FE.p=null;if(P.PRS[k]()&&(k!=='flick'||P.FE.p.g))return 1;}return 0;}"""
        for k,ts in(('stand',[.6]),('hand',[.1]),('flick',[1.6])):
            print(m,k,J(P,k));t=0
            if k=='hand':J('proto.pl.yaw+=3.14159;0')
            for q in ts:J(f"(()=>{{for(let i=0;i<{round((q-t)/.02)};i++)proto.step(1,.02);proto.render();}})()");t=q
            snap();J("proto.FE.p=null;proto.FE.lamp=1")
        J("proto.setView('cam');0");J("for(let i=0;i<20;i++)proto.step(1,.03);proto.FE.cam={t:0,i:proto.camI};0")
        for q in(1.0,1.9,2.35):
            J(f"(()=>{{const c=proto.FE.cam;for(let i=0;i<60&&proto.FE.cam&&proto.FE.cam.t<{q};i++)proto.step(1,.05);proto.render();}})()");print('cam',J("JSON.stringify([proto.FE.cam,proto.s.view])"));snap()
        g.close()
    sheet(fs,'/tmp/h/pq.png',3,640,400,.75);b.close()

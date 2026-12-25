import sys;sys.path.insert(0,'/tmp/d')
from shot import *
import os
os.makedirs('/tmp/h/in',exist_ok=True);O='/tmp/h/in/'
FIND="window.MON=null;Object.assign(proto.mo,{x:proto.pl.x+1.234,nx:proto.pl.x+1.234,z:proto.pl.z,nz:proto.pl.z,hold:9,mode:'roam'});proto.step(1);proto.scene.children.forEach(c=>{if(c.isGroup&&Math.abs(c.position.x-proto.mo.x)<.05&&Math.abs(c.position.z-proto.mo.z)<.05)window.MON=c});!!MON"
HIDE="document.querySelectorAll('#top,#guide,#msg,#act,#hint,#anB,#cams,#goal,#rule').forEach(e=>e.style.visibility='hidden');proto.setL(2);proto.TUNE.firstMove=1e9;proto.DOORS.forEach(d=>d.locked=false)"
SET="""([px,pz,yaw,pitch,mx,mz,st])=>{const S=proto,far=mx===null;if(far){mx=999;mz=0}for(let i=0;i<34;i++){Object.assign(S.pl,{x:px,z:pz,yaw,pitch,hid:0});Object.assign(S.mo,{x:mx,nx:mx,z:mz,nz:mz,tx:px,tz:pz,mode:'roam',hold:9,st,sus:st?.9:0});MON.rotation.y=Math.atan2(px-mx,pz-mz);S.step(1);}MON.rotation.y=Math.atan2(px-mx,pz-mz);S.hdFrame(.4,.4);S.render();}"""
only=sys.argv[1:]
with sync_playwright() as p:
    b=launch(p)
    if not only or 'feed' in only:
        g=page(b,1600,1000,q='?m=kominkan&k=0');start(g);J=g.evaluate;J(HIDE);print(J(FIND))
        for or_,w,h in(('w',1600,1000),('t',900,1500)):
            g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(500)
            for i,(d,st,pt) in enumerate(((None,0,.03),(6.6,0,.03),(4.2,0,.04),(2.5,0,.1),(1.45,1,.27))):
                J(SET,[22.4,1.35,1.57,pt,None if d is None else 22.4-d,1.3,st]);g.screenshot(path=f'{O}feed{i}{or_}.png')
        g.close()
    if not only or 'pair' in only:
        g=page(b,1280,800,q='?m=kominkan&k=0');start(g);J=g.evaluate;J(HIDE);J(FIND)
        J(SET,[19.6,1.3,-1.57,-.02,None,0,0]);g.screenshot(path=O+'pa.png')
        J("proto.setView('cam')");print(J("[proto.s.view,[...document.querySelectorAll('#cams button')].map(b=>b.textContent)]"));J("document.querySelectorAll('#cams button')[2].click();for(const i of['nz','nzt','cams','plan','bPlan','bLight','bShut','pwr','ops'])if(document.getElementById(i))document.getElementById(i).style.visibility='hidden'")
        for i,(mx) in enumerate((18.3,17.6)):J(SET,[20.3,1.55,-1.57,0,mx,1.2,0]);g.screenshot(path=f'{O}pm{i}.png')
        g.close()
    if not only or 'map' in only:
        V={'kominkan':(3,3.6,-2.6,2.6),'ryokan':(3.4,-23.9,1.75,4.3),'hospital':(8.4,-6.7,1.05,3.6),'school':(-4.8,1.7,1.95,4.6),'aqua':(3.9,-5.0,.75,2.4)}
        for m,(x,z,y,d) in V.items():
            g=page(b,1280,800,q='?k=0&m='+m);start(g);J=g.evaluate;J(HIDE);J(FIND)
            import math
            for k in(0,1):J(SET,[x,z,y,-.06,None if not k else x-math.sin(y)*d,z-math.cos(y)*d,0]);g.screenshot(path=f'{O}{m}{k}.png')
            g.close()
    b.close()
import glob
sheet([O+'feed4w.png',O+'pa.png',O+'pm0.png',O+'pm1.png',O+'ryokan1.png']+sorted(glob.glob(O+'feed*t.png'))[1:2],'/tmp/h/sh1.png',3,800,500,.6);sheet([O+m+k+'.png' for m in('kominkan','ryokan','hospital','school','aqua') for k in '01'],'/tmp/h/sh2.png',4,640,400,.8)

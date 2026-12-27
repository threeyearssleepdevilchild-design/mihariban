import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);n=[]
    for m in 'kominkan hospital depart ship yuen'.split():
        g=page(b,240,160,q='?m='+m);start(g);g.wait_for_timeout(1500);J=g.evaluate
        J("(()=>{const S=proto;S.ex.on={};S.TUNE.firstMove=1e9;S.jp.t=1e9;S.TUNE.boo=0;document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c):not(#hide){visibility:hidden!important}</style>')})()")
        for i in range(min(8,J("proto.HIDES.length"))):
            J("i=>{const S=proto,h=S.HIDES[i];Object.assign(S.pl,{hid:i+1,x:h.ix,z:h.iz,yaw:h.yaw,pitch:0});S.step(20);const k=i%4,D=[0,2.6,1.2,.45][k];if(k){Object.assign(S.mo,{x:h.x-Math.sin(h.yaw)*D,z:h.z-Math.cos(h.yaw)*D,nx:h.x,nz:h.z,mode:'wait',hold:9,tr:0,t:0});S.mon.rotation.y=h.yaw}else S.mo.x=-90;S.step(2);document.getElementById('hide').hidden=i<4;S.scene.traverse(o=>{if(o.isAmbientLight||o.isHemisphereLight)o.intensity=3});S.render()}",i)
            f=f'/tmp/h/hv{len(n)}.png';g.screenshot(path=f);n.append(f)
        while len(n)%8:n.append(n[-1])
        g.close()
    sheet(n,'/tmp/h/hv.png',8,240,160,.9);b.close()

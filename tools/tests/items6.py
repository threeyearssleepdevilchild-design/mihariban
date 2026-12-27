import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);n=[]
    for m,z in(('depart',1),('ship',1),('ship',3),('yuen',1),('yuen',3)):
        g=page(b,420,300,q=f'?m={m}&qz={z}');start(g);J=g.evaluate
        J("(()=>{const S=proto;S.newWorld('me,a,b,c,d,e,f,g'.split(','));Object.assign(S.TUNE,{firstMove:1e9});S.ex.on={};S.jp.t=1e9;S.setL(1);S.setView('walk');document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c){visibility:hidden!important}</style>')})()");g.wait_for_timeout(2500)
        for k in(4,5,'D4','D5'):
            if isinstance(k,str) and z==3 and k=='D5':continue
            if z==3 and k=='D4':J("(()=>{const S=proto,Q=S.Q;[...Q.m].map(Number).forEach((k,n)=>{Q.w[k]=n});Q.s='222222'})()")
            J("""k=>{const S=proto,Q=S.Q,E=S.QU.spots;let a=typeof k==='number'?(Q.d[k]||E.SRC[Q.p[k]]):E.DST[S.QU.mode==='order'?0:+k[1]];const nx=a[2]||0,nz=a[3]||1,R=typeof k==='number'?1.0:1.5;Object.assign(S.pl,{x:a[0]+nx*R+nz*.25,z:a[1]+nz*R+nx*.25,hid:0});S.pl.yaw=Math.atan2(S.pl.x-a[0],S.pl.z-a[1]);S.pl.pitch=typeof k==='number'?-.75:-.35;S.step(4,.02);S.scene.traverse(o=>{if(o.isAmbientLight||o.isHemisphereLight)o.intensity=2.2});S.render()}""",k)
            f=f'/tmp/h/i6_{len(n)}.png';g.screenshot(path=f);n.append(f)
        g.close()
    sheet(n,'/tmp/h/i6.png',5,420,300,.8);b.close()

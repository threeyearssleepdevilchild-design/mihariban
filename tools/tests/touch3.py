import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b,390,844,q='?m=ship&qz=3',has_touch=True,is_mobile=True);start(g)
    print(g.evaluate("""()=>{const S=proto,c=document.getElementById('c');S.TUNE.firstMove=1e9;S.ex.on={};S.jp.t=1e9;Object.assign(S.pl,{x:42,z:-1.2,yaw:1.57});const E=(t,id,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:id,pointerType:'touch',clientX:x,clientY:y,bubbles:true}));const d=()=>+S.pl.x.toFixed(2);const o=[d()];
    E('pointerdown',11,80,600);E('pointermove',11,80,550);S.step(10);o.push('歩く',d());E('pointerdown',12,300,400);E('pointermove',12,320,400);E('pointerup',12,320,400);S.step(10);o.push('見回す指を離した後',d());E('pointerup',11,80,550);S.step(12);const a=d();S.step(12);o.push('全部離した',a,d());E('pointerdown',13,80,600);E('pointermove',13,80,550);S.step(5);E('pointercancel',13,80,550);S.step(12);const q=d();S.step(12);o.push('途中で取り消し',q,d());return o}"""));b.close()

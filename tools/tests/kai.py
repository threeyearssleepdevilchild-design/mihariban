import sys;sys.path.insert(0,'/tmp/d')
from shot import *
JS="""()=>{const S=proto,m=S.mo,P=S.pl,out={};S.jp.t=1e9;S.TUNE.ngFirst=1e9;const reset=(o,p)=>{Object.assign(m,{hold:0,rg:0,rt:1e9,roar:0,st:0,tr:0,bang:0,ck:null,ckT:0,flee:0,fl:0,lt:0,sm:{},sus:0,lost:0,look:0,balk:0,t:0},o);Object.assign(P,Object.assign({pitch:0,hid:0,still:5},p));};
 const run=(n,f)=>{for(let i=0;i<n;i++){f&&f(i);S.step(1,.05);if(S.enc0||m.hold>0)return i*.05;}return -1;};
 return {S:0,kd:m.kd};}"""
with sync_playwright() as p:
    b=launch(p)
    for K in(1,2,3):
        g=page(b,300,200,q=f'?k=0&m=hospital&o={K}');start(g);J=g.evaluate
        J("""()=>{const S=proto;S.setL(0);S.jp.t=1e9;S.TUNE.ngFirst=1e9;S.TUNE.firstMove=0;S.TUNE.boo=0;window.T1=(o,p,n,keys,f)=>{const m=S.mo,P=S.pl;Object.assign(m,{hold:0,rg:0,rt:1e9,roar:0,st:0,tr:0,bang:0,ck:null,ckT:0,flee:0,fl:0,lt:0,sm:{},sus:0,lost:0,look:0,balk:0,t:0,mode:'roam',path:null},o);Object.assign(P,{pitch:0,hid:0,still:5},p);S.mon.rotation.y=o.ry||0;const c0=S.s.caught;const KE=t=>{for(const k of keys||[])for(const e of[document,window])e.dispatchEvent(new KeyboardEvent(t,{code:k,key:'w'}));};KE('keydown');let x0=m.x,mn=99,sp=0;for(let i=0;i<n;i++){const ox=m.x,oz=m.z;S.step(1,.05);sp+=Math.hypot(m.x-ox,m.z-oz);mn=Math.min(mn,Math.hypot(m.x-P.x,m.z-P.z));if(m.hold>0){KE('keyup');return{moved:+P.x.toFixed(1),caught:+(i*.05).toFixed(1),mn:+mn.toFixed(2)};}}KE('keyup');return{caught:-1,mn:+mn.toFixed(2),mode:m.mode,spd:+(sp/(n*.05)).toFixed(2),fl:+(m.fl||0).toFixed(1)};};}""")
        print(K,J("proto.mo.kd"))
        ry=-1.57
        if K==1:
            print(' 止まっている人の横を通る',[J("T1({x:12,z:1.0,tx:2,tz:1.0,ry:-1.57},{x:7,z:1.9,yaw:0},160)")for _ in range(4)])
            print(' 歩いている人',[J("T1({x:12,z:1.4,tx:2,tz:1.4,ry:-1.57},{x:6,z:1.4,yaw:-1.57},160,['KeyW'])")for _ in range(3)])
        if K==2:
            print(' 照らし続ける',[J("T1({x:12,z:1.4,tx:2,tz:1.4,mode:'chase',pid:'me',ry:-1.57},{x:6,z:1.4,yaw:-1.57},120)")for _ in range(3)])
            print(' 背を向ける',[J("T1({x:12,z:1.4,tx:2,tz:1.4,ry:-1.57},{x:7,z:1.4,yaw:1.57},160)")for _ in range(3)])
            print(' 怒り中に照らす',[J("T1({x:12,z:1.4,tx:2,tz:1.4,mode:'chase',rg:20,ry:-1.57},{x:6,z:1.4,yaw:-1.57},120)")for _ in range(2)])
        if K==3:
            print(' 映さない',J("T1({x:16,z:1.4,tx:4,tz:1.4,ry:-1.57},{x:7,z:-9,yaw:0},100)"))
            print(' 映す',J("""(()=>{proto.setView('cam');[...document.querySelectorAll('#cams button')].find(b=>/廊下|通路/.test(b.textContent)).click();const r=T1({x:16,z:1.4,tx:4,tz:1.4,ry:-1.57},{x:7,z:-9,yaw:0},60);r.xx=proto.mo.xx;return r})()"""))
        g.close()
    b.close()

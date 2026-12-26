import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[];g=page(b,800,520,q='?k=0&m=hospital&o=0');start(g);J=g.evaluate
    J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.ngFirst=1e9;for(const i of ['msg','top','guide','hint','act','goal','lv'])document.getElementById(i).style.display='none';Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0});['hibi','kabe','hara'].forEach(k=>{proto.ex.on[k]=1});['hibi2','hibi2#1','hibi2#2','hara2','onna#ut','aruki#0','aruki#1','aruki#2'].forEach(k=>proto.rigLoad(k));proto.step(3)");g.wait_for_function("['hibi','kabe','hara'].every(k=>proto.exG[k]&&proto.exG[k].ok)&&Object.values(proto.rigs).every(r=>r.ok)");g.wait_for_timeout(500)
    def snap():
        f=f'/tmp/h/nn_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
    H="const P=proto,L=P.pl,E=P.ex;Object.assign(P.mo,{x:-90,z:-90,mode:'wait',hold:0});E.hibi.x=E.hara.x=-90;E.kabe.p=0;P.me.scare=null;"
    J("()=>{"+H+"P.setNsc(null);Object.assign(L,{x:4.6,z:1.3,yaw:-1.57,pitch:-.05});for(let i=0;i<30;i++){P.showB([{i:0,id:'a',p:{x:6.4,z:1.0,yaw:-1.57+i*0}},{i:1,id:'b',p:{x:8-i*.04,z:1.9,yaw:1.57}},{i:2,id:'c',p:{x:6.9+i*.02,z:.5,yaw:-1.2}}],.03);}P.render();}");snap()
    J("()=>{"+H+"const i=P.KSPOT.findIndex(s=>s.f===0),s=P.KSPOT[i];const nx=s.ax==='z'?0:s.s,nz=s.ax==='z'?s.s:0;Object.assign(L,{x:s.x+nx*1.6+nz*.5,z:s.z+nz*1.6+nx*.5,pitch:-.12});L.yaw=Math.atan2(L.x-s.x,L.z-s.z);for(let k=0;k<3;k++){E.kabe.i=i;E.kabe.p=1;P.step(1,.01);}E.kabe.p=1;P.step(1,.001);P.render();}");snap()
    J("()=>{"+H+"for(let i=0;i<26;i++){Object.assign(L,{x:4,z:1.3,yaw:-1.57,pitch:-.05});Object.assign(E.hara,{x:5.6,z:1.3,yaw:-1.57,p:1});P.step(1,.03);}Object.assign(E.hara,{x:5.6,z:1.3,yaw:-1.57,p:1});P.step(1,.001);P.render();}");snap()
    for k in('hara','hibi'):
        J("()=>{"+H+"Object.assign(L,{x:4,z:1.3,yaw:-1.57,pitch:0});P.me.scare={k:'%s',t:0};for(let i=0;i<20;i++){P.me.scare={k:'%s',t:.3+i*.01};P.step(1,.02);}P.me.scare={k:'%s',t:.5};P.step(1,.001);P.render();P.me.scare=null;}"%(k,k,k));snap()
    J("()=>{"+H+"P.jp.shake=0;Object.assign(L,{x:8,z:1.3,yaw:1.57,pitch:.1});P.spookBy({w:P.ME(),x:L.x,z:L.z});for(let i=0;i<24;i++)P.step(1,.02);P.render();}");snap()
    J("()=>{"+H+"for(let i=0;i<200;i++)P.step(1,.03);P.setNsc({t:.5,x:8,z:1.3});Object.assign(L,{x:8,z:1.3,yaw:1.57,pitch:.04});for(let i=0;i<8;i++){Object.assign(L,{x:8,z:1.3});P.step(1,.02);}P.render();}");snap()

    sheet(fs,'/tmp/h/new2.png',2,800,520,1);b.close()

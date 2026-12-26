import sys;sys.path.insert(0,'/tmp/d')
from shot import *
OUT=sys.argv[1] if len(sys.argv)>1 else 'old'
with sync_playwright() as p:
    b=launch(p);fs=[];g=page(b,640,480,q='?k=0&m=hospital&o=0');start(g);J=g.evaluate
    J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.ngFirst=1e9;for(const i of ['msg','top','guide','hint','act','goal','lv'])document.getElementById(i).style.display='none';Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0});['hibi','kabe','hara'].forEach(k=>{proto.ex.on[k]=1});proto.step(3)");g.wait_for_function("['hibi','kabe','hara'].every(k=>proto.exG[k]&&proto.exG[k].ok)");g.wait_for_timeout(1500)
    def snap():
        f=f'/tmp/h/old_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
    H="const P=proto,L=P.pl,E=P.ex;Object.assign(P.mo,{x:-90,z:-90,mode:'wait',hold:0});E.hibi.x=E.hara.x=-90;E.kabe.p=0;"
    J('proto.rigLoad("hibi2");proto.rigLoad("hibi2#1");proto.rigLoad("hibi2#2");proto.rigLoad("hara2");proto.rigLoad("onna#ut");proto.rigLoad("aruki#0");0');g.wait_for_timeout(5000);print(J('JSON.stringify(Object.entries(proto.rigs).map(([k,r])=>k+r.ok))'));J("()=>{"+H+"Object.assign(L,{x:4,z:1.3,yaw:-1.57,pitch:-.05});for(let i=0;i<6;i++){Object.assign(E.hibi,{x:6,z:1.3,yaw:-1.57,go:1});P.step(1,.03);Object.assign(E.hibi,{x:6,z:1.3,yaw:-1.57,go:1});}Object.assign(L,{x:4,z:1.3,yaw:-1.57,pitch:-.05});P.step(1,.001);P.render();}");snap()
    for pp in(.05,1):
        J("()=>{"+H+"for(let i=0;i<6;i++){Object.assign(E.hara,{x:5.8,z:1.3,yaw:-1.57,p:%s});P.step(1,.03);}Object.assign(L,{x:4,z:1.3,yaw:-1.57,pitch:-.2});Object.assign(E.hara,{x:5.8,z:1.3,yaw:-1.57,p:%s});P.step(1,.001);P.render();}"%(pp,pp));snap()
    J("()=>{"+H+"const i=P.KSPOT.findIndex(s=>s.f===0),s=P.KSPOT[i];const nx=s.ax==='z'?0:s.s,nz=s.ax==='z'?s.s:0;Object.assign(L,{x:s.x+nx*1.7+nz*.7,z:s.z+nz*1.7+nx*.7});L.yaw=Math.atan2(L.x-s.x,L.z-s.z);for(let k=0;k<3;k++){E.kabe.i=i;E.kabe.p=1;P.step(1,.01);}E.kabe.p=1;P.step(1,.001);P.render();}");snap()
    J("()=>{"+H+"Object.assign(L,{x:8,z:1.3,yaw:1.57,pitch:.1});for(let k=0;k<3;k++){P.ng.w='x';P.ng.p=.8;P.ng.x=5.6;P.ng.z=1.3;P.step(1,.001);}P.render();}");snap()
    J("()=>{"+H+"P.ng.w=0;P.ng.p=0;Object.assign(L,{x:8,z:1.3,yaw:1.57,pitch:0});for(let k=0;k<3;k++){P.ut.on=1;P.ut.t=0;P.ut.x=6;P.ut.z=1.3;P.ut.yaw=1.57;P.step(1,.001);}P.render();}");snap()
    J("()=>{"+H+"P.ut.on=0;Object.assign(L,{x:18,z:1.3,yaw:1.57});P.setView('cam');document.querySelectorAll('#cams button')[2].click();for(let i=0;i<20;i++){L.x-=.05;P.step(1,.04);}P.render();}");snap()
    sheet(fs,f'/tmp/h/{OUT}.png',4,640,480,.6);b.close()

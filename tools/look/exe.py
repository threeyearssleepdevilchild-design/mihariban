import sys;sys.path.insert(0,'/tmp/d')
from shot import *
W,Hh=(390,640) if len(sys.argv)>1 else (640,400)
with sync_playwright() as p:
    b=launch(p);g=page(b,W,Hh,q='?m=kominkan&qz=1');start(g);J=g.evaluate;g.wait_for_timeout(2500);n=[]
    J("(()=>{const S=proto;S.ex.on={};S.TUNE.firstMove=1e9;S.setView('walk');S.W.wm=1;S.W.wf=[];S.W.xv=['me'];S.exBuild();S.W.xt=9.2;S.exeTick(.01);for(let i=0;i<12;i++)S.rigLoad&&S.rigLoad('aruki#0')})()");g.wait_for_timeout(3000)
    for i,t in enumerate([1.9,2.4,2.9,3.6,4.3,4.9,5.3,5.45,6.3,6.9,7.6,8.2]):
        J("t=>{const S=proto;if(!S.exe){S.W.xt=9.2;S.exeTick(.01)}S.exe.t=t-.05;S.exe.n=99;S.W.xt=5;S.step(1);S.render()}",t);f=f'/tmp/h/ex{i}.png';g.screenshot(path=f);n.append(f)
    sheet(n,'/tmp/h/ex.png',W=4,w=W*3//4,h=Hh*3//4);b.close()

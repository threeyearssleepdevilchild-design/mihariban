import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);n=[]
    for m in 'kominkan ryokan hospital school aqua depart ship yuen'.split():
        g=page(b,480,320,q='?m='+m);start(g);g.wait_for_timeout(2000);J=g.evaluate
        J("(()=>{const S=proto;S.ex.on={};S.TUNE.firstMove=1e9;S.jp.t=1e9;S.F.key=S.F.power=S.F.open=1;document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c){visibility:hidden!important}</style>');const[x,z]=S.M.exit;Object.assign(S.pl,{x:x-.5,z:z-3.2,yaw:Math.PI-.1,pitch:-.05});S.step(6);S.render()})()")
        f=f'/tmp/h/ex{len(n)}.png';g.screenshot(path=f);n.append(f);g.close()
    sheet(n,'/tmp/h/ex.png',4,480,320,.8);b.close()

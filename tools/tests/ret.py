import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m,z in [('ryokan',0),('depart',0),('kominkan',1),('depart',2)]:
        g=page(b,300,200,q=f'?m={m}&qz={z}');start(g)
        print(m,z,g.evaluate("""()=>{const S=proto;Object.assign(S.TUNE,{firstMove:1e9,ngFirst:1e9,hibi:0,hara:0,boo:0});S.ex.on={};S.W.wm=1;S.W.wf=[];const T=()=>S.targets().filter(t=>/を拾う$/.test(t.t)),t=T()[0],o=[t.t,t.x,t.z];Object.assign(S.pl,{x:t.x+.6,z:t.z});t.f();const n=document.getElementById('note');if(!n.hidden)S.doUse();const c=JSON.stringify(S.QU.carries());const q=T()[0];Object.assign(S.pl,{x:S.M.start[0][0],z:S.M.start[0][1]});const E=S.QU;for(let i=0;i<74;i++)E.tick(1);const mid=E.carries().length;for(let i=0;i<60;i++)E.tick(1);const u=T().find(t=>t.t===o[0]);return[o,c,'74秒後 持っている='+mid,'その後',u&&[u.x,u.z],u&&u.x===o[1]&&u.z===o[2]?'元の場所':'違う'].join(' ')}"""));g.close()
    b.close()

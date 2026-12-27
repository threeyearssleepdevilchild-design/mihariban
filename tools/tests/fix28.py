import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    g=page(b,390,844,q='?m=ship&qz=3',has_touch=True,is_mobile=True);start(g);J=g.evaluate
    print('猶予中の音',J("(()=>{const S=proto;S.step(20);const a=S.mo.mode;Object.assign(S.pl,{x:S.mo.x+2,z:S.mo.z});S.W.crew;(S.hearNoise||(()=>{}))(S.mo.x+2,S.mo.z,20);return[a,S.mo.mode,typeof S.hearNoise]})()"))
    print('順番違い',J("""(()=>{const S=proto;S.TUNE.firstMove=1e9;S.ex.on={};const Q=S.Q,out=[];const U=S.QS?S.QS[3]:null;const m=Q.m,w=+m[1];out.push(m,Q.s||Q.p);const T=[];const acts=[];S.act?acts.push('act'):0;return JSON.stringify([out,Object.keys(Q),typeof S.act,typeof S.doUse,!!U])})()"""))
    # 捕まって終わる画面
    J("(()=>{const S=proto;S.TUNE.firstMove=0;for(let i=0;i<9&&S.s.playing;i++){S.pl.hid=0;Object.assign(S.mo,{x:S.pl.x+1,z:S.pl.z,mode:'chase',tx:S.pl.x,tz:S.pl.z,hold:0,ct:1,tr:0});S.step(240)}})()");g.wait_for_timeout(900)
    print('結果',J("[proto.s.playing,document.getElementById('oT').textContent,document.getElementById('oB').textContent,document.getElementById('oC').textContent,document.getElementById('lv').hidden]"));g.screenshot(path='/tmp/h/f28.png')
    b.close()

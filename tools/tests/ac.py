import sys;sys.path.insert(0,'/tmp/d')
from shot import *
m=sys.argv[1];C=eval(sys.argv[2]) if len(sys.argv)>2 else None
with sync_playwright() as p:
    b=launch(p);g=page(b,640,400,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate;fs=[]
    J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;Object.assign(proto.MA,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});proto.setView('cam');document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c):not(#scan){visibility:hidden!important}</style>')");g.wait_for_timeout(1500)
    for i in range(J("proto.M.cams.length")):
        J(f"document.querySelectorAll('#cams button')[{i}].click();proto.step(3,.05);proto.render()");f=f'/tmp/h/ac_{i}.png';g.screenshot(path=f);fs.append(f)
    print(J("[...document.querySelectorAll('#cams button')].map(b=>b.textContent)"));sheet(fs,'/tmp/h/ac.png',4,640,400,.6);b.close()

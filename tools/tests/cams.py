import sys;sys.path.insert(0,'/tmp/d')
from shot import *
m=sys.argv[1]
with sync_playwright() as p:
    b=launch(p);g=page(b,480,320,q=f'?m={m}&o=0&qz=3');start(g);J=g.evaluate;g.wait_for_timeout(3500);n=[]
    J("(()=>{const S=proto;Object.assign(S.TUNE,{firstMove:1e9,ngFirst:1e9});S.ex.on={};S.jp.t=1e9;S.setView('walk');for(const i of ['msg','top','guide','hint','anB','act'])document.getElementById(i).style.display='none'})()")
    for q in eval(sys.argv[2]):
        J("q=>{const S=proto;Object.assign(S.pl,{x:q[0],z:q[1],yaw:Math.atan2(q[0]-q[2],q[1]-q[3]),pitch:q[4]||-.08,hid:0});S.step(12);S.render()}",q);f=f'/tmp/h/cm{len(n)}.png';g.screenshot(path=f);n.append(f)
    J("document.getElementById('msg').style.display='';proto.setView('cam')")
    for i in range(J("proto.M.cams.length")):
        J("i=>{document.querySelectorAll('#cams button')[i].click();proto.step(8);proto.render()}",i);f=f'/tmp/h/cm{len(n)}.png';g.screenshot(path=f);n.append(f)
    sheet(n,f'/tmp/h/cams_{m}.png',W=5,w=480,h=320,s=.8);b.close()

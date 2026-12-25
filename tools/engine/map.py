# どのマップでも使う検査：通しで解けるか、置き場所すべてに手が届くか、怪異が30分詰まらず歩くか、上から見た図
import sys,json;sys.path.insert(0,'/tmp/d')
from shot import *
m=sys.argv[1];V=json.loads(sys.argv[2]) if len(sys.argv)>2 else []
JS=open('/tmp/h/map.js').read()
with sync_playwright() as p:
    b=launch(p);g=page(b,q='?m='+m);start(g);J=g.evaluate;J(JS)
    if not V or '--t' in sys.argv:
        for k,v in J("check()").items():print(k,':',v)
    J("document.getElementById('go').click()");J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.TUNE.tEnd=1e9;proto.DOORS.forEach(d=>d.locked=false)")
    J("proto.setView('god');proto.step(3);proto.render()");J("document.getElementById('msg').hidden=true");g.set_viewport_size({'width':1300,'height':1000});J("proto.step(2);proto.render()");g.screenshot(path=f'/tmp/h/{m}_god.png')
    g.set_viewport_size({'width':800,'height':500});J("proto.setView('walk')");fs=[]
    for i,(x,z,y) in enumerate(V):
        J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:-.12,hid:0}});proto.step(25);proto.hdFrame(.4,.4);proto.render()");J("document.getElementById('msg').hidden=true;document.getElementById('top').hidden=true;document.getElementById('guide').hidden=true");f=f'/tmp/h/v_{i}.png';g.screenshot(path=f);fs.append(f)
    print(J("proto.info()"));b.close()
if V:sheet(fs,f'/tmp/h/{m}.png',3,s=.62)

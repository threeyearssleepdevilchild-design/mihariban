import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate;fs=[]
    def shot(n):J("document.getElementById('msg').hidden=true;proto.render()");f=f'/tmp/h/n_{n}.png';g.screenshot(path=f);fs.append(f)
    J("proto.setL(2);proto.TUNE.firstMove=9999;proto.time=100")
    J("Object.assign(proto.pl,{x:16,z:1.3,yaw:-Math.PI/2+Math.PI});proto.step(2)")
    print(J("(()=>{let t=0;while(!proto.ng.w&&t<60){proto.stepU(.05);t+=.05}return ['狙われるまで',t.toFixed(1),proto.ng.w]})()"))
    J("proto.step(110,.033)");print(J("[proto.ng.p,document.getElementById('msg').textContent]"));shot('come')
    J("proto.step(60,.033)");J("proto.setView('god')") if 0 else None;shot('near')
    print(J("(()=>{proto.pl.pitch=.18;proto.step(60,.033);return ['照らす',proto.ng.out,proto.ng.w,document.getElementById('msg').textContent]})()"))
    print(J("(()=>{let t=0;proto.ng.cool=0;proto.pl.pitch=-.5;proto.pl.yaw=-1.57;while(!proto.nsc&&t<90){proto.stepU(.05);t+=.05}return ['運ばれるまで',t.toFixed(1),!!proto.nsc]})()"))
    J("proto.step(30,.0165)");shot('grab');J("proto.step(45,.0165)");shot('lift')
    print(J("(()=>{proto.step(120,.033);return [proto.roomAt(proto.pl.x,proto.pl.z),proto.s.caught,proto.s.fade,document.getElementById('msg').textContent]})()"))
    J("Object.assign(proto.pl,{x:22.8,z:-20,yaw:-.2,pitch:0});proto.step(20)");shot('body')
    J("proto.ng.w='me';proto.ng.p=.8;proto.ng.x=10.5;proto.ng.z=-20.5;proto.setView('cam');document.querySelectorAll('#cams button')[5].click();proto.ng.w='me';proto.step(1,.001)");shot('cam');b.close()
sheet(fs,'/tmp/h/naga.png',2,s=.9)

import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[]
    for w,h,m,o in((390,844,'ryokan',0),(844,390,'hospital',1)):
        g=page(b,w,h,q=f'?k=0&m={m}&o={o}',has_touch=True,is_mobile=True);start(g);J=g.evaluate
        J(f"proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;Object.assign(proto.mo,{{x:-90,z:-90,mode:'wait',hold:0}});proto.jpModel();proto.rigLoad(proto.KD[{o}].k)");g.wait_for_function(f"proto.jpG.c.ok&&proto.rigs[proto.KD[{o}].k].ok")
        J("(()=>{for(let i=0;i<4000;i++){const z=proto.ZONES[Math.random()*proto.ZONES.length|0].r;Object.assign(proto.pl,{x:z[0]+.5+Math.random()*(z[2]-z[0]-1),z:z[1]+.5+Math.random()*(z[3]-z[1]-1),yaw:[0,1.57,3.14,-1.57][Math.random()*4|0]});if(proto.jpStart('blink'))return 1;}})()")
        def snap(t):
            f=f'/tmp/h/ph_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        J("(()=>{for(let i=0;i<200;i++)proto.step(1,.02);proto.render();})()");snap(0)
        J("(()=>{for(let i=0;i<200;i++)proto.step(1,.02);Object.assign(proto.pl,{x:12,z:1.4});proto.grabMe();for(let i=0;i<110;i++)proto.step(1,.02);proto.render();})()");snap(1);g.close()
    from PIL import Image
    S=Image.new('RGB',(780+844,844))
    for f,xy in zip(fs,((0,0),(390,0),(780,0),(780,400))):S.paste(Image.open(f).convert('RGB'),xy)
    S.save('/tmp/h/ph.png');b.close()

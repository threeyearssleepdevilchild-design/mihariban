import sys;sys.path.insert(0,'/tmp/d')
from shot import *
ks=[int(a) for a in sys.argv[1:]] or[1,2,3]
with sync_playwright() as p:
    b=launch(p)
    for K in ks:
        fs=[];g=page(b,800,520,q=f'?k=0&m=hospital&o={K}');start(g);J=g.evaluate;g.wait_for_timeout(2500)
        J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.rigLoad(proto.KD[%d].k);for(const i of ['msg','top','guide','hint','act','goal'])document.getElementById(i).style.display='none'"%K);g.wait_for_function(f'proto.rigs[proto.KD[{K}].k].ok')
        def snap(n):
            f=f'/tmp/h/k{K}_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        for md,rg,roar,d,xx,sp in(('roam',0,0,3,0,.03),('search',0,0,2.6,0,.02),('chase',0,0,2.6,0,.07),('roam',0,0,2.6,1,.001),('chase',20,0,2.8,0,.12),('search',9,9,2.8,0,0)):
            J("""([md,rg,roar,D,xx,sp])=>{const m=proto.mo;for(let i=0;i<46;i++){Object.assign(proto.pl,{x:4,z:1.4,yaw:-1.57,pitch:-.03,hid:0});Object.assign(m,{x:4+D+(45-i)*sp,z:1.4,mode:md,rg,roar:9,hold:0,tr:0,slow:1,t:0,sus:0});proto.roarT=roar;proto.mon.rotation.y=-1.57;m.nyaw=-1.57;m.xx=xx;proto.fxx=xx;proto.step(1,.033);}proto.snuffT=0;proto.step(1,.001);proto.render();}""",[md,rg,roar,d,xx,sp]);snap(md)
        J("proto.roarT=0;Object.assign(proto.mo,{rg:0,roar:0});Object.assign(proto.pl,{x:12,z:1.4,yaw:1.57});proto.grabMe();0");t=0
        for q in(.94,1.5,2.0,2.7,4.4,5.4):
            J(f"(()=>{{for(let i=0;i<{round((q-t)/.02)};i++)proto.step(1,.02);proto.render();}})()");t=q;snap('e')
        sheet(fs,f'/tmp/h/kd{K}.png',4,800,520,.5);g.close()
    b.close()

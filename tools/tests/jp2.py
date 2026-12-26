import sys;sys.path.insert(0,'/tmp/d')
from shot import *
ms=sys.argv[1:] or['kominkan','ryokan','hospital','school','aqua','depart']
PLACE="""(k)=>{const P=proto,pl=P.pl;for(let i=0;i<4000;i++){const z=P.ZONES[Math.random()*P.ZONES.length|0].r;Object.assign(pl,{x:z[0]+.4+Math.random()*(z[2]-z[0]-.8),z:z[1]+.4+Math.random()*(z[3]-z[1]-.8),yaw:[0,1.5708,3.1416,-1.5708][Math.random()*4|0]+(k==='weep'||k==='blink'?0:0),pitch:-.02,hid:0});if(!P.gline_ok(pl))continue;P.jp.on=null;if(k==='door'){const d=P.DOORS.find(d=>!d.open&&!d.locked&&P.flo(d.z)===P.flo(pl.z));if(!d)return 0;const Z=d.ax==='z';pl.x=d.x+(Z?0:1.1);pl.z=d.z+(Z?1.1:0);pl.yaw=Z?0:1.5708;if(!P.clear(pl.x,pl.z,d.x+(Z?0:.5),d.z+(Z?.5:0)))0;P.FE.door=9;P.doorFear(d);d.open=true;return P.jp.on?1:0;}if(P.jpStart(k))return 1;}return 0;}"""
SEQ=dict(blink=[.9,1.9,2.8,4.0],weep=[1,2.2,2.75,3.1],door=[.2,.45,.8],crawl=[1.0,1.5,1.75,2.1],drop=[1.0,1.62,1.9],behind=[.5,1.0],gurney=[1.0,1.5,1.8],jintai=[.9,1.2,1.35],ichi=[.6,1.2,1.5],glass=[.45,.9,1.4],daruma=[1.0,1.4,1.6])
with sync_playwright() as p:
    b=launch(p)
    for m in ms:
        fs=[];g=page(b,640,400,q=f'?k=0&m={m}');start(g);J=g.evaluate
        J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0});proto.gline_ok=pl=>proto.clear(pl.x,pl.z,pl.x+.3,pl.z)&&proto.clear(pl.x,pl.z,pl.x-.3,pl.z)&&proto.clear(pl.x,pl.z,pl.x,pl.z+.3)&&proto.clear(pl.x,pl.z,pl.x,pl.z-.3);proto.jpModel();for(const i of ['msg','top','guide','hint','act','goal','lv'])document.getElementById(i).style.display='none'")
        g.wait_for_function("proto.jpG.c.ok&&(!proto.jpG.r||proto.jpG.r.ok)")
        def snap(t):
            f=f'/tmp/h/jq_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        for k in J("proto.JPKS"):
            J("proto.dark0;for(let i=0;i<70;i++)proto.step(1,.033);proto.snuffT=0;")
            ok=J(f"({PLACE})('{k}')");
            if not ok:print(m,k,'NO PLACE');continue
            J("proto.wx={x:proto.pl.x,z:proto.pl.z,y:proto.pl.yaw}");t=0
            for q in SEQ[k]:
                n=round((q-t)/.02);t=q
                if k=='behind' and q==1.0:J("proto.pl.yaw+=3.1")
                if k=='weep' and q==2.2:J("(()=>{const o=proto.jp.on;if(!o)return;const d=Math.hypot(proto.pl.x-o.x,proto.pl.z-o.z);proto.pl.x=o.x+(proto.pl.x-o.x)/d*2.1;proto.pl.z=o.z+(proto.pl.z-o.z)/d*2.1;})()")
                J(f"(()=>{{for(let i=0;i<{n};i++)proto.step(1,.02);proto.render();}})()");snap(t)
            while len(fs)%4:fs.append(fs[-1])
        sheet(fs,f'/tmp/h/jq_{m}.png',4,640,400,.6);g.close();print(m,len(fs)//4,'rows')
    b.close()

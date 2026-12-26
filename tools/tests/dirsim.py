import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:] or['hospital','ryokan']:
        g=page(b,480,300,q=f'?k=0&m={m}');start(g);J=g.evaluate
        J("proto.setL(0);proto.TUNE.firstMove=1e9;proto.TUNE.tEnd=1e9;Object.assign(proto.mo,{x:-90,z:-90,mode:'wait',hold:0});proto.jpModel()");g.wait_for_function("proto.jpG.c.ok&&(!proto.jpG.r||proto.jpG.r.ok)")
        r=J("""()=>{const P=proto,L=[];let ph='',on=null,n=0,yaw=0,cnt={};P.fearReset();const hubs=P.ZONES;
          for(const k in P.PRS){const f=P.PRS[k];P.PRS[k]=()=>{const r=f();if(r)L.push(P.time.toFixed(0)+' 気配:'+k);return r;};}
          for(let i=0;i<900*20;i++){if(i%40===0){for(let q=0;q<60;q++){const z=hubs[Math.random()*hubs.length|0].r,x=z[0]+.5+Math.random()*(z[2]-z[0]-1),y=z[1]+.5+Math.random()*(z[3]-z[1]-1);if(P.clear(x,y,x+.3,y)&&P.clear(x,y,x,y+.3)){P.pl.x=x;P.pl.z=y;break;}}P.pl.yaw=[0,1.57,3.14,-1.57][Math.random()*4|0];if(Math.random()<.5){const d=P.DOORS.find(d=>!d.open&&!d.locked&&Math.hypot(d.x-P.pl.x,d.z-P.pl.z)<7);if(d&&P.FE.door>0){P.pl.x=d.x+(d.ax==='z'?0:.9);P.pl.z=d.z+(d.ax==='z'?.9:0);P.doorFear(d);}}}
           if(i%7===0)P.pl.yaw+=.12;Object.assign(P.mo,{x:-90,z:-90,mode:'wait',hold:0});P.step(1,.05);if(P.FE.ph!==ph){if(P.FE.ph==='turn')L.push(P.time.toFixed(0)+' 静けさ');ph=P.FE.ph;}const o=P.jp.on;if(o&&o!==on)L.push(P.time.toFixed(0)+' ★'+o.k);on=o;}return L;}""")
        print(m,len(r));print(' / '.join(r));g.close()
    b.close()

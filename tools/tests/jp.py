import sys;sys.path.insert(0,'/tmp/d')
from shot import *
S={'kominkan':None,'ryokan':None,'hospital':None,'school':None,'aqua':None,'depart':None};fs=[]
TT={'daruma':(1.4,1.62,1.8),'gurney':(1.5,1.85,2.02),'jintai':(1.4,1.65,1.8),'glass':(.2,.42,1.0),'ichi':(.3,1.1,1.5),'mane':(.5,.12,.5)}
with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:] or S:
        g=page(b,800,500,q=f'?k=0&m={m}');start(g);J=g.evaluate;g.wait_for_timeout(2500)
        J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.ngFirst=1e9;for(const i of ['msg','top','guide','hint','act','goal'])document.getElementById(i).style.display='none'")
        r=J("""()=>{const S=proto,K=S.JPK;let n=0,hit=0,first=null;for(let i=0;i<4000;i++){const z=S.ZONES[Math.random()*S.ZONES.length|0],r=z.r;const x=r[0]+.4+Math.random()*(r[2]-r[0]-.8),q=r[1]+.4+Math.random()*(r[3]-r[1]-.8);Object.assign(S.pl,{x,z:q,yaw:Math.random()*6.28,pitch:0,hid:0});n++;const f=S.jpFind();if(f){hit++;if(!first||K==='glass'&&Math.hypot(f.x-x,f.z-q)>1.4&&!first.g||(f.L||0)>(first.f.L||0))first={x,z:q,yaw:S.pl.yaw,f,g:1};}}
          if(!first)return[K,0];S.pl.x=first.x;S.pl.z=first.z;S.pl.yaw=first.f.L?first.f.yaw+0:K==='glass'?Math.atan2(-(first.f.x-first.x),-(first.f.z-first.z)):first.yaw;window.FF=first.f;S.step(4,.05);S.jpGo(first.f,true);return[K,+(hit/n).toFixed(3),first.f.L]}""")
        print(m,r)
        if not r[1]:g.close();continue
        g.wait_for_timeout(1500);J("proto.jp.on=null;proto.jpGo(FF,true)");t=0
        for i,q in enumerate(TT[r[0]]):
            if r[0]=='mane' and i==1:J("proto.pl.yaw=Math.atan2(-(proto.jp.on.x-proto.pl.x),-(proto.jp.on.z-proto.pl.z));0");t=0
            J(f"(()=>{{for(let i=0;i<{max(1,round((q-t)/.02))};i++)proto.step(1,.02);proto.render();}})()");t=q
            f=f'/tmp/h/j{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        g.close()
    b.close()
sheet(fs,'/tmp/h/jp.png',3,800,500,.6)

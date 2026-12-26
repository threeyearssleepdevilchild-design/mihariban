# 歩きを横から連続で撮り、足の滑りも測る   walk.py out 種類 モード
import sys;sys.path.insert(0,'/tmp/d')
from shot import *
out=sys.argv[1]
with sync_playwright() as p:
    b=launch(p);fs=[]
    for kd,mode in((0,'roam'),(1,'roam'),(2,'roam'),(3,'roam'),(0,'chase'),(0,'rage')):
        g=page(b,300,330,q=f'?k=0&m=kominkan&o={kd}');start(g);J=g.evaluate;g.wait_for_timeout(3500)
        J("""([kd,mode])=>{const P=proto;P.setL(1);P.TUNE.firstMove=1e9;P.jp.t=1e9;P.setView('walk');document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c){visibility:hidden!important}</style>');P.mo.kd=kd;}""",[kd,mode])
        sp={'roam':.75,'chase':1.95,'rage':3}[mode]
        J("([sp,mode])=>{window.X=6;window.stp=(dt)=>{const P=proto,m=P.mo;X+=sp*dt;m.x=X;m.z=1.3;m.mode=mode==='rage'?'chase':mode;m.rg=mode==='rage'?9:0;m.roar=0;m.hold=0;m.sus=0;P.mon.position.set(X,P.mon.position.y,1.3);P.mon.rotation.y=Math.PI/2;P.mon.visible=true;P.stat.hi.visible=P.stat.lo.visible=false;for(const d of P.DOORS)d.g.visible=false;P.scene.background=null;P.huntPose(dt,mode,0,0,0,sp*dt);};}",[sp,mode])
        J("proto.step(2,.02);for(let i=0;i<80;i++)stp(.025);")
        slip=J("""()=>{const G=proto.rigs[proto.KD[proto.mo.kd].k],r=[];let pr=null,mx=0,sum=0,n=0;for(let i=0;i<120;i++){stp(.02);const l=G.stp.l.map(q=>[q.x,q.z,q.t]);if(pr)l.forEach((q,k)=>{if(q[2]>=1&&pr[k][2]>=1){const d=Math.hypot(q[0]-pr[k][0],q[1]-pr[k][1]);mx=Math.max(mx,d);sum+=d;n++;}});pr=l;}return[+mx.toFixed(4),n];}""")
        print(kd,mode,'接地中のずれ',slip)
        for i in range(8):
            J(f"for(let i=0;i<{ {'roam':6,'chase':3,'rage':2}[mode]};i++)stp(.025);const P=proto,c=P.scene;P.scene.traverse(o=>{{if(o.isAmbientLight||o.isHemisphereLight)o.intensity=7;}});")
            f=f'/tmp/h/wk_{len(fs)}.png'
            J("()=>{const c=proto.camera;c.position.set(X+.35,1.05,3.55);c.up.set(0,1,0);c.lookAt(X+.35,.95,1.3);c.updateMatrixWorld();proto.render();}");g.screenshot(path=f);fs.append(f)
        g.close()
    sheet(fs,out,8,300,330,.8);b.close()

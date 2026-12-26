import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[]
    for m in'kominkan,ryokan,hospital,school,aqua,depart'.split(','):
        g=page(b,640,400,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate
        J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});proto.setView('walk')")
        for e in(0,1):
            J("""e=>{const l=proto.M.links[0],q=e?l.sb:l.sa,pl=proto.pl;pl.x=q[0]-q[2]*1.0;pl.z=q[1]-q[3]*1.0;pl.yaw=Math.atan2(-q[2],-q[3]);pl.pitch=-.1;}""",e);J("proto.step(2,.05);proto.render()")
            u=J("document.getElementById('use')?document.getElementById('use').textContent:''");
            g.keyboard.press('e')
            if m in('school','hospital'):
                for k in range(3):J("proto.step(3,.05);proto.render()");f=f'/tmp/h/su_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
            J("proto.step(25,.05);proto.render()")
            f=f'/tmp/h/su_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
            r=J("""e=>{const l=proto.M.links[0],q=e?l.sa:l.sb,pl=proto.pl;return[pl.x,pl.z,Math.hypot(pl.x-q[0]+q[2]*1,pl.z-q[1]+q[3]*1)<.05]}""",e)
            # 着いた先から歩き出せるか
            J("proto.pl.yaw+=.0");g.keyboard.down('w');J("proto.step(12,.05)");g.keyboard.up('w');w=J("[proto.pl.x,proto.pl.z]")
            print(m,e,u,r,'歩いた距離',round(((w[0]-r[0])**2+(w[1]-r[1])**2)**.5,2))
        if m in('kominkan','aqua'):
            J("proto.setView('god');proto.step(2,.05);proto.render()");f=f'/tmp/h/su_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        g.close()
    sheet(fs,'/tmp/h/stu.png',4,640,400,.6);b.close()

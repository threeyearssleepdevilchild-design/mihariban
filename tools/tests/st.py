import sys;sys.path.insert(0,'/tmp/d')
from shot import *
out=sys.argv[1];ms=(sys.argv[2] if len(sys.argv)>2 else 'kominkan,ryokan,hospital,school,aqua,depart').split(',')
with sync_playwright() as p:
    b=launch(p);fs=[]
    for m in ms:
        g=page(b,640,440,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate
        J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});proto.setView('walk');document.head.insertAdjacentHTML('beforeend','<style>#msg,#goal,#help,#hint{visibility:hidden}</style>')");g.wait_for_timeout(1500)
        for e,nr in((0,0),(1,0),(0,1),(1,1)):
            J(f'window.NEAR={nr}')
            # 部屋の入り口から階段を見る
            J("""e=>{const l=proto.M.links[0],s=e?[l.bx,l.bz]:[l.ax,l.az],D=proto.DOORS||[];let best=null;for(const d of D){const q=Math.hypot(d.x-s[0],d.z-s[1]);if(!best||q<best[0])best=[q,d];}
              const R=Object.values(proto.M.floors?{}:{}),d=best[1],k=Math.hypot(s[0]-d.x,s[1]-d.z);const pl=proto.pl;pl.x=d.x+(d.ax==='x'?Math.sign(s[0]-d.x)*.5:0);pl.z=d.z+(d.ax==='z'?Math.sign(s[1]-d.z)*.5:0);const o=(e?l.ob:l.oa);const q=e?l.sb:l.sa;const c=[q[0]+q[2]*1.2,q[1]+q[3]*1.2];if(window.NEAR){pl.x=q[0]-q[2]*.5;pl.z=q[1]-q[3]*.5;}pl.yaw=Math.atan2(-(c[0]-pl.x),-(c[1]-pl.z));pl.pitch=window.NEAR?(e===(proto.M.under?0:1)?-.55:.1):-.22;}""",e)
            J("proto.step(3,.05);proto.render()");f=f'/tmp/h/st_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        g.close()
    sheet(fs,out,4,640,440,.6);b.close()

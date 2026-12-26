# 全部屋を明るく撮る  room.py out map [暗さ]
import sys;sys.path.insert(0,'/tmp/d')
from shot import *
out,m=sys.argv[1:3];only=sys.argv[3].split(',') if len(sys.argv)>3 else None
with sync_playwright() as p:
    b=launch(p);g=page(b,480,320,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate;fs=[]
    J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});proto.setView('walk');document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c){visibility:hidden!important}</style>')");g.wait_for_timeout(2500)
    R=J("Object.entries(proto.ROOMS).map(([k,v])=>[k,v.n,v.rs[0]])")
    for k,n,r in R:
        if only and k not in only:continue
        for c in ((0,) if not only else (0,1)):
            J("""([r,c])=>{const P=proto.pl,s=c?-1:1,cx=(r[0]+r[2])/2,cz=(r[1]+r[3])/2;const x=c?r[2]-.45:r[0]+.45,z=c?r[1]+.45:r[3]-.45;P.x=x;P.z=z;P.hid=0;P.yaw=Math.atan2(-(cx-x),-(cz-z));P.pitch=-.12;proto.step(1,.02);proto.scene.traverse(o=>{if(o.isAmbientLight||o.isHemisphereLight)o.intensity=o.isAmbientLight?5:3;});proto.render();}""",[r,c])
            f=f'/tmp/h/rm_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
    print(m,[f'{i}:{k}' for i,(k,n,r) in enumerate(R)]);print(J("JSON.stringify(proto.info?proto.info():{})"))
    sheet(fs,out,5 if not only else 4,480,320,.8);b.close()

import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate
    print(J("""(()=>{const S=proto,L={safe:4,sw:4,card:3,lev:3,bat:4},T={safe:'金庫を調べる',sw:'スイッチ',card:'貸出カード',lev:'レバー',bat:'電池'},o={};let m=1;S.TUNE.firstMove=1e9;S.DOORS.forEach(d=>d.locked=false);
     for(const k in L){for(let i=0;i<L[k];i++){S.setLay(m*i);const q=S.LAY[k],x=q[0],z=k==='card'||k==='bat'?q[2]:q[1];let ok=0;for(let a=0;a<24;a++)for(const d of[.7,1,1.3]){const px=x+Math.cos(a/12*Math.PI)*d,pz=z+Math.sin(a/12*Math.PI)*d;if(S.solids[S.flo(pz)].some(b=>px>b[0]-.25&&px<b[2]+.25&&pz>b[1]-.25&&pz<b[3]+.25))continue;if(S.roomAt(px,pz)!==S.roomAt(x,z))continue;Object.assign(S.pl,{x:px,z:pz,yaw:Math.atan2(-(x-px),-(z-pz))});const u=S.findUse();if(u&&u.t.includes(T[k]))ok++;}o[k+i+' '+S.ROOMS[S.roomAt(x,z)].n]=ok;}m*=L[k];}return JSON.stringify(o)})()"""));b.close()

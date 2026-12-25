// ===== 毎回変わる配置：仕掛けの置き場所を、進行役が決めた番号から組み立てる =====
const SPOT={
 safe:[[8.45,-2.2,1],[7.55,-2.6,-1],[5.95,3.35,-1],[12.55,3.6,-1]],
 sw:[[13.9,-3.3,-1],[18.5,3.5,1],[.1,-4.7,1],[12.9,5.9,-1]],
 card:[[9.9,.765,ZO-1.2],[15.62,.752,ZO-2.72],[10,.49,ZO+5.6]],
 lev:[[19.88,ZO-2.2,-1],[13.88,ZO-3.9,-1],[7.12,ZO+3.3,1]],
 bat:[[17.8,.64,ZO+5.9],[4.1,.36,5.35],[22.05,.945,4.3],[1.1,.04,ZO-6.2]]};
const LK=Object.keys(SPOT),LAY={};let layN=-1;const safeBox=solids[0].find(b=>Math.abs(b[0]-8.1)<.01&&Math.abs(b[1]+2.5)<.01);
function setLay(n){if(n===layN)return;layN=n;let q=n;for(const k of LK){LAY[k]=SPOT[k][q%SPOT[k].length];q=Math.floor(q/SPOT[k].length);}
 {const[x,z,s]=LAY.safe;safeM.position.set(x,.4,z);dial.position.set(x+s*.37,.48,z);safeBox.splice(0,4,x-.35,z-.3,x+.35,z+.3);}
 {const[x,z,s]=LAY.sw;swM.position.set(x,1.35,z);swL.position.set(x+s*.04,1.4,z);}
 cardM.position.set(...LAY.card);{const[x,z,s]=LAY.lev;levB.position.set(x,1.2,z);levA.position.set(x+s*.13,1.3,z);levA.rotation.y=s>0?Math.PI:0;}batM.position.set(...LAY.bat);}
const layMax=LK.reduce((a,k)=>a*SPOT[k].length,1);

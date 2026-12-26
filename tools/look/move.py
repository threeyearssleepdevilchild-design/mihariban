# ---- 歩き方：足を地面に着けたまま体が進み、遅れた足を踏み出す
rp("function rigPose(G,D,o){const P=G.p;E3.set(o.lean,0,o.roll||0);","""const stA3=new THREE.Vector3(),stB3=new THREE.Vector3(),stM=new THREE.Matrix4(),EB=new THREE.Euler();
// 足（怒りのときは手も）の置き場。homes=[x,z,高さ] は体から見た「自然な位置」。返り値は体から見た今の位置
function stepLimbs(G,homes,dt,q){const g=G.g;g.updateWorldMatrix(true,false);stM.copy(g.matrixWorld).invert();const X=g.matrixWorld.elements[12],Z=g.matrixWorld.elements[14];let S=G.stp;
 if(!S||S.n!==homes.length||Math.hypot(X-S.x,Z-S.z)>.9){S=G.stp={n:homes.length,x:X,z:Z,vx:0,vz:0,l:homes.map(h=>{stA3.set(h[0],0,h[1]).applyMatrix4(g.matrixWorld);return{x:stA3.x,z:stA3.z,t:1,fx:stA3.x,fz:stA3.z};})};}
 const d=Math.max(dt,.004),e=1-Math.exp(-d*9);S.vx+=((X-S.x)/d-S.vx)*e;S.vz+=((Z-S.z)/d-S.vz)*e;S.x=X;S.z=Z;const v=Math.hypot(S.vx,S.vz),sw=clamp(q.sw-.12*v,.15,q.sw),ft=sw/2+q.ds,ux=v>.05?S.vx/v:0,uz=v>.05?S.vz/v:0;
 const need=homes.map((h,i)=>{const L=S.l[i];stA3.set(h[0],0,h[1]).applyMatrix4(g.matrixWorld);L.hx=stA3.x;L.hz=stA3.z;if(L.t<1)return-1;const ax=L.x-L.hx,az=L.z-L.hz,a=-(ax*ux+az*uz),b=Math.abs(ax*uz-az*ux);return v>.05?Math.max(a/(v*ft+.02),b/.17):Math.hypot(ax,az)/.12;});
 for(let k=0;k<homes.length;k+=2){const a=S.l[k],b=S.l[k+1],i=need[k]>=need[k+1]?k:k+1,o=i===k?b:a;if(need[i]>1&&(o.t>=1||need[i]>1.9&&o.t>.6)&&S.l[i].t>=1){const L=S.l[i];L.t=0;L.fx=L.x;L.fz=L.z;}}
 return S.l.map((L,i)=>{const lame=i===1?q.lame||1:1;let y=0;if(L.t<1){L.t=Math.min(1,L.t+d/(sw*lame));const w=L.t,u=q.snap?ease(clamp((w-.18)/.55,0,1)):w*w*(3-2*w),tx=L.hx+S.vx*(sw*lame*(1-w)+ft),tz=L.hz+S.vz*(sw*lame*(1-w)+ft);L.x=mix(L.fx,tx,u);L.z=mix(L.fz,tz,u);y=Math.sin(Math.PI*Math.min(1,w*1.08))*q.lift*(lame>1?.32:1)*clamp(.45+v*.7,.45,1);}
  stA3.set(L.x,0,L.z).applyMatrix4(stM);return[stA3.x,(homes[i][2]||0)+Math.max(0,y),stA3.z,L.t<1?Math.sin(Math.PI*L.t):0];});}
// 視線や首：なめらかに揺れ続けず、止まっては、すっと向き直る
const sak=(n,r)=>{const t=T*r+n*7.7,i=Math.floor(t),h=k=>{const s=Math.sin(k*127.1+n*311.7)*43758.5;return(s-Math.floor(s))*2-1;},f=t-i;return mix(h(i-1),h(i),ease(clamp(f/.16,0,1)));};
function rigPose(G,D,o){const P=G.p;let fp=null,tw=0,sx=0;if(o.step){const W=o.wide||1,z0=o.fz===undefined?o.H[2]*.45:o.fz,hm=[-1,1].map(q=>[q*D.px*1.25*W,z0,D.an||.055]);if(o.step.hands)for(const h of o.hands)hm.push([h[0],h[2],.1]);fp=stepLimbs(G,hm,o.step.dt,o.step);tw=clamp((fp[0][2]-fp[1][2])*.42,-.32,.32)*(o.step.tw??1);sx=(fp[0][3]-fp[1][3])*.035*(o.step.sway||1);const sp=Math.abs(fp[0][2]-fp[1][2]),dy=-.16*sp*sp+(fp[0][3]+fp[1][3])*.018;o=Object.assign({},o,{H:[o.H[0]+sx,o.H[1]+dy+.005*Math.sin(T*1.7),o.H[2]],roll:(o.roll||0)-sx*.9});if(o.step.hands)o.hands=[fp[2],fp[3]];else{const c=Math.cos(tw*1.2),s=Math.sin(tw*1.2);o.hands=o.hands.map(h=>[h[0]*c+h[2]*s+sx,h[1],h[2]*c-h[0]*s]);}}
 EB.set(o.lean,tw,o.roll||0,'YXZ');""")
rp("R1.set(0,D.nk,0).applyEuler(E3);const pv","R1.set(0,D.nk,0).applyEuler(EB);const pv")
rp("P.body.position.copy(pv);P.body.rotation.set(o.lean,0,o.roll||0);","P.body.position.copy(pv);P.body.rotation.set(o.lean,tw,o.roll||0,'YXZ');")
rp("h=o.hands[i];E3.set(o.lean,0,o.roll||0);const sh=","h=o.hands[i];const sh=")
rp("D.sh[2]).applyEuler(E3).add(pv)","D.sh[2]).applyEuler(EB).add(pv)")
rp("hp=rv().set(pv.x+q*D.px,pv.y,pv.z+(D.hz||0)),w=o.wide||1;ik2(P['th'+i],P['sh'+i],hp,o.feet?","hp=rv().set(pv.x+q*D.px,pv.y,pv.z+(D.hz||0)-q*tw*D.px*.6),w=o.wide||1;ik2(P['th'+i],P['sh'+i],hp,fp?R8.set(fp[i][0],fp[i][1],fp[i][2]):o.feet?")
rp(" sway.y=0;const s=(n,v)=>kspr(",""" // 気づいているあいだは、体の向きと関係なく、顔だけが相手を追う
 if(!E&&!dr&&st!=='roar'&&(mo.sus>.2||st==='notice'||st==='chase')){let b=null,bd=9;for(const o of arukis()){if(o.p.hid)continue;const d=Math.hypot(o.p.x-mo.x,o.p.z-mo.z);if(d<bd){bd=d;b=o.p;}}if(b&&clear(mo.x,mo.z,b.x,b.z)){const a=Math.atan2(b.x-mo.x,b.z-mo.z)-mon.rotation.y,y=Math.atan2(Math.sin(a),Math.cos(a));if(Math.abs(y)<1.9)hr=[hr[0],clamp(y,-1.35,1.35)+(st==='chase'?hr[1]*.6:0),hr[2]+clamp(y,-1,1)*.22];}}
 const WK=E||dr||free&&st!=='rage'?null:Object.assign({dt,ds:.05,lift,sway:1},st==='rage'?{sw:.24,hands:1,tw:.5,lift:.2,ds:.02}:[{sw:.4,lame:calmly?1.7:1,sway:1.3},{sw:.3,snap:1,lift:.11},{sw:.58,lift:.2,ds:.09,sway:1.5},{sw:.26,lift:.07,sway:1.8}][kd]);
 sway.y=0;const s=(n,v)=>kspr(""")
rp("ph:gp,mv:G.mv,str,lift,wide,free,hz,fz,pole});\n if(G.hm)","ph:gp,mv:G.mv,str,lift,wide,free,hz,fz,pole,step:WK});\n if(G.hm)")
# 頭の動き
for a,b in [("hr=[.34+.06*Math.sin(T*.4),Math.sin(T*.31)*.12,.12+q0*.5]","hr=[.34+.06*sak(1,.5),sak(2,.42)*.3,.12+q0*.5+sak(3,.31)*.12]"),
 ("hr=[.1,Math.sin(T*1.2)*.75,q0*.8]","hr=[.1+sak(1,.9)*.12,sak(2,1.05)*1.05,q0*.8+sak(3,.7)*.25]"),
 ("hr=[-.2+Math.sin(T*.7)*.12,Math.sin(T*.53)*.4,Math.sin(T*.37)*.55+q0*.6]","hr=[-.2+sak(1,.8)*.18,sak(2,.85)*.65,sak(3,.6)*.7+q0*.6]"),
 ("hr=[-.35,Math.sin(T*1.3)*.7,Math.sin(T*.9)*.8+q0]","hr=[-.35+sak(1,1.4)*.15,sak(2,1.5)*.95,sak(3,1.2)*.9+q0]"),
 ("hr=[.3,Math.sin(T*.4)*.35,Math.sin(T*.31)*.14]","hr=[.3+sak(1,.24)*.08,sak(2,.27)*.6,sak(3,.2)*.18]"),
 ("hr=[.15,Math.sin(T*1.1)*.7,q0*.5]","hr=[.15,sak(2,.6)*1.0,q0*.5+sak(3,.4)*.2]"),
 ("hr=[.05,Math.sin(T*1.2)*1.0,.3+q0*.5]","hr=[.05,sak(2,1.1)*1.25,.3+q0*.5]")]:rp(a,b)

rp("window.proto={setNsc","window.proto={get camera(){return camera},setNsc")

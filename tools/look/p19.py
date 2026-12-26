import re
P='/home/claude/mihariban/';p=P+'dev/index.html';s=open('/tmp/x/before19.html').read()
def rp(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
# ---- 素材
rp("['ceil2',LOOK.ceil2],...[...fl]","['ceil2',LOOK.ceil2],['wall3',LOOK.wall3],['wood','t_wood'],['metal','t_metal'],...[...fl]")
rp(" wood:pair(256,"," wood:IMG.wood||pair(256,");rp(" metal:pair(256,"," metal:IMG.metal||pair(256,")
rp("if(t.nrm){delete o.bumpScale;o.normalMap=t.nrm;o.roughnessMap=t.rgh;o.roughness=1;}else o.bumpMap=t.bump;}return std(o);}",
"if(t.nrm){delete o.bumpScale;o.normalMap=t.nrm;o.roughnessMap=t.rgh;o.roughness=1;}else o.bumpMap=t.bump;}const M2=std(o);if(t&&(t===TX.wood||t===TX.metal))M2.userData.wuv=1;return M2;}")
rp("if(k2==='gloss'){","if(k2==='flat'){o.roughness=.7;}else if(k2==='gloss'){")
rp("else{t=TX.wood;o.bumpScale=1;o.roughness=.62;o.color.multiplyScalar(1.25);}","else{const cGray=Math.max(lo.color.r,lo.color.g,lo.color.b)<1.9*Math.min(lo.color.r,lo.color.g,lo.color.b)+.004;if(cGray){o.map=dirtT;o.roughness=.85;}else{t=TX.wood;o.bumpScale=1;o.roughness=.62;o.color.multiplyScalar(1.25);}}")
# 描画のまとめ：木と金属は、大きさに合わせた寸法で模様を貼る
rp("const add=(mode,f,up,m,g,mat)=>{const k=[mode,f,up,mat.type,","const gr=new THREE.Vector3(),add=(mode,f,up,m,g,mat)=>{const W=mat.userData.wuv&&mode==='hi'?(g.parameters||g.userData.box||null):null;let sd=0;if(W!==undefined&&mat.userData.wuv&&mode==='hi'){sd=Math.abs(m.position.x*3.17+m.position.y*5.31+m.position.z*7.13);}const k=[mode,f,up,mat.userData.pk||'',mat.type,")
rp("b.u.push(U.getX(i),U.getY(i));}if(g.index)","if(sd){const nx=Math.abs(N.getX(i)),ny=Math.abs(N.getY(i)),nz=Math.abs(N.getZ(i)),x=P.getX(i)*m.scale.x,y=P.getY(i)*m.scale.y,z=P.getZ(i)*m.scale.z,B=g.boundingBox||(g.computeBoundingBox(),g.boundingBox),sx=B.max.x-B.min.x,sy=B.max.y-B.min.y,sz=B.max.z-B.min.z;let u,v;if(nx>=ny&&nx>=nz){u=z;v=y;if(sz>sy&&sz>1.3*sy){u=y;v=z;}}else if(ny>=nz){u=x;v=z;if(sx>sz){u=z;v=x;}}else{u=x;v=y;if(sx>1.3*sy){u=y;v=x;}}b.u.push(u+sd%1,v+sd*1.7%1);}else b.u.push(U.getX(i),U.getY(i));}if(g.index)")
rp("if(!decoC.has(c))decoC.set(c,std({color:m.material.color.clone().multiplyScalar(1.3),roughness:.72,map:dirtT}));o={hi:[m.geometry,decoC.get(c)]};}",
"const ck=c+(m.material.userData.k||'');if(!decoC.has(ck))decoC.set(ck,m.material.userData.k?hiMat0(m,''):std({color:m.material.color.clone().multiplyScalar(1.3),roughness:.72,map:dirtT}));o={hi:[m.geometry,decoC.get(ck)]};}")
# ---- 壁：部屋ごとの柄と色
rp("else W(s.c,a,s.c,b);};","else W(s.c,a,s.c,b);if(W===wallBox){const l=FL[s.f].children;l[l.length-1].userData.ws=[s.A,s.B,s.ax];}};")
rp(",.55,.79,.99,d*.37);q=d+.55;}",",.55,.79,.99,d*.37);{const l=FL[s.f].children;l[l.length-1].userData.ws=[s.A,s.B,s.ax];}q=d+.55;}")
rp("headUV(m,L/2,k%2?.98:.58,k%2?.98-.4*t/1.1:.58+.4*t/1.1);","headUV(m,L/2,k%2?.98:.58,k%2?.98-.4*t/1.1:.58+.4*t/1.1);m.userData.ws=[w.A,w.B,w.ax];")
rp("const hiC=new Map();function hiMat(","""// 部屋ごとの壁：下地の写真、上と下の色、柄（1縦じま 2織り柄 3タイル 4花柄 5塗り分け 6板張り）。汚れやはがれは下地の写真のまま残る
const paintC=new Map(),SPLIT={w_komin:.405,w_depa:.405,w_hosp:.515,w_school:.415,w_ryokan:.05,w_aqua:.07,w_conc:0};
function paintMat(m,rm){const base=hiMat(m,''),w=rm&&ROOMS[rm].w;if(!w)return base;const K=rm+(m.material===wallMs[1]&&wallMs[1]!==wallM?1:0);if(paintC.has(K))return paintC.get(K);
 const alt=w[0]&&(IMG.wall3||IMG.wall2),nm=w[0]?(LOOK.wall3||LOOK.wall2):(m.material===wallMs[1]&&LOOK.wall2)||LOOK.wall,q=std({color:base.color.clone(),roughness:1,map:alt?alt.map:base.map,normalMap:alt?alt.nrm:base.normalMap,roughnessMap:alt?alt.rgh:base.roughnessMap}),f=q.onBeforeCompile,C=h=>{const c=new THREE.Color(h===undefined?0xaaaaaa:h);c.multiplyScalar(1/.402);return c;},U={pU:{value:C(w[1])},pL:{value:C(w[2])},pS:{value:new THREE.Vector2(SPLIT[nm]??.4,w[3]||0)}};
 q.onBeforeCompile=sh=>{f(sh);Object.assign(sh.uniforms,U);sh.fragmentShader='uniform vec3 pU,pL;uniform vec2 pS;\\n'+sh.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
 {vec2 q=vec2(vMapUv.x*2.,vMapUv.y*2.6);float e=fwidth(q.y)*1.2+.002,up=smoothstep(pS.x*2.6,pS.x*2.6+.012,q.y);vec3 c=mix(pL,pU,up);float k=pS.y,a=1.;
 if(k>.5&&k<1.5){float x=fract(q.x/.24);a=mix(.74,1.,smoothstep(.0,.03,x)-smoothstep(.5,.53,x));a=mix(a,.6,smoothstep(.03,.0,abs(x-.75)));}
 else if(k<2.5&&k>1.5){vec2 g=q/vec2(.3,.42);g.x+=.5*mod(floor(g.y),2.);vec2 r=fract(g)-.5;float d=length(r*vec2(1.7,1.1)),an=atan(r.y,r.x);float s=smoothstep(.05,.0,abs(d-.3-.09*cos(an*4.))-.03)+smoothstep(.16,.1,d+.03*cos(an*8.));a=mix(1.,.66,clamp(s,0.,1.));}
 else if(k<3.5&&k>2.5){vec2 g=q/.15,r=abs(fract(g)-.5);float n=h2(floor(g)+3.);a=(1.-.62*smoothstep(.46,.49,max(r.x,r.y)))*(.88+.2*n);if(n>.985)a*=.45;}
 else if(k<4.5&&k>3.5){vec2 g=q/.26;g.x+=.5*mod(floor(g.y),2.);vec2 id=floor(g),r=fract(g)-.5+.16*(vec2(h2(id),h2(id+9.))-.5);float d=length(r),an=atan(r.y,r.x)+h2(id+4.)*6.;float pt=smoothstep(.02,-.02,d-.17-.07*cos(an*5.)),le=smoothstep(.02,-.02,length((r-vec2(.2,-.22))*vec2(1.,2.2))-.12);c=mix(c,c*vec3(1.05,.5,.48),pt*up);c=mix(c,c*vec3(.5,.72,.45),le*(1.-pt)*up);c=mix(c,c*vec3(1.2,1.,.4),smoothstep(.05,.03,d)*up);}
 else if(k<5.5&&k>4.5){float b=smoothstep(1.08,1.1,q.y);c=mix(pL,pU,b);a=mix(1.,.3,smoothstep(.025,.018,abs(q.y-1.1)));}
 else if(k>5.5){float x=q.x/.16,r=abs(fract(x)-.5),n=h2(vec2(floor(x),2.));a=(1.-.7*smoothstep(.455,.49,r))*(.72+.4*n)*(.86+.2*vn(vec2(q.x*46.,q.y*1.6+n*9.)));}
 diffuseColor.rgb*=c*mix(1.,a,k>4.5&&k<5.5?1.:k>5.5&&pS.x<.01?1.:k>2.5&&k<3.5&&pS.x<.06?1.:up);}`);};q.userData.pk='w'+K;paintC.set(K,q);return q;}
const wallSide=(g,ax,s)=>{const I=g.index.array,w=ax==='z'?(s>0?4:5):(s>0?0:1),l=s<0?[2,3,...(ax==='z'?[0,1]:[4,5])]:[],o=new THREE.BufferGeometry();for(const k of['position','normal','uv'])o.setAttribute(k,g.attributes[k]);const ix=[];for(const f of[w,...l])for(let i=0;i<6;i++)ix.push(I[f*6+i]);o.setIndex(ix);return o;};
const hiC=new Map();function hiMat(""")
rp("if(!hideHD.includes(m))add('hi',f,up,m,par!==ceils&&bevOK(o.hi[0])?bevel(o.hi[0]):o.hi[0],o.hi[1]);",
"const ws=m.userData.ws;if(ws&&sw.has(m)&&[ws[0],ws[1]].some(k=>k&&ROOMS[k].w)){const src={material:sw.get(m).lo[1]};for(const s of[-1,1]){const rm=s<0?ws[0]:ws[1];add('hi',f,up,m,wallSide(o.hi[0],ws[2],s),paintMat(src,rm));}}else if(!hideHD.includes(m))add('hi',f,up,m,par!==ceils&&bevOK(o.hi[0])?bevel(o.hi[0]):o.hi[0],o.hi[1]);")
rp("planeH(a,b,c,d,R0.h||H,1,q.f&&LOOK.ceil2?ceilT2:ceilT);","planeH(a,b,c,d,R0.h||H,1,q.f&&LOOK.ceil2?ceilT2:ceilT,R0.ct);")
exec(open('/tmp/k4/door.py').read())
exec(open('/tmp/k4/furn.py').read())
exec(open('/tmp/k4/move.py').read())
# BUMPFIX
s=s.replace('bumpMap:TX.metal.bump,bumpScale:1,','normalMap:TX.metal.nrm||null,')
open(p,'w').write(s)
exec(open('/tmp/k4/maps.py').read())

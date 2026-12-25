// ===== ナガクビ：同じ場所に立ち止まっていると、天井から顔が降りてくる =====
// 離れるか、見上げてライトで照らせば引っ込む。間に合わないと、離れた部屋へ運ばれる（捕まった回数には入らない）
const ng={w:'',x:0,z:0,p:0,out:0,cool:0,a:{},look:0,said:0};
const ngReset=()=>Object.assign(ng,{w:'',x:0,z:0,p:0,out:0,cool:0,a:{},look:0,said:0});
function naga(dt){if(time<TUNE.ngFirst||mo.hold>0){return;}
 const l=arukis().filter(o=>net||view==='walk');
 if(ng.w){const o=l.find(q=>q.id===ng.w);if(!o||o.p.hid||lights[roomAt(ng.x,ng.z)]||Math.hypot(o.p.x-ng.x,o.p.z-ng.z)>1.5)ng.out=1;if(ng.out){ng.p-=dt*1.1;if(ng.p<=0){ng.w='';ng.p=0;ng.out=0;ng.a={};ng.cool=TUNE.ngCool;}return;}ng.p+=dt/TUNE.ngCome;if(ng.p>=1){const here=roomAt(ng.x,ng.z),f=flo(ng.z),L=LAIR.filter(q=>q[0]!==here&&!DR[q[0]].locked),far=L.filter(q=>flo(q[2])!==f),q=(far.length?far:L)[R((far.length?far:L).length)];W.N={n:(W.N?W.N.n:0)+1,w:o.id,x:ng.x,z:ng.z,q:LAIR.indexOf(q)};hearNoise(ng.x,ng.z,12);ng.w='';ng.p=0;ng.a={};ng.cool=TUNE.ngCool;}return;}
 ng.cool-=dt;for(const o of l){const a=ng.a[o.id];if(!a||o.p.hid||Math.hypot(o.p.x-a.x,o.p.z-a.z)>1.1||lights[roomAt(o.p.x,o.p.z)]||/^st/.test(roomAt(o.p.x,o.p.z))){ng.a[o.id]={x:o.p.x,z:o.p.z,t:0};continue;}a.t+=dt;if(a.t>TUNE.ngWait&&ng.cool<=0){ng.w=o.id;ng.x=o.p.x;ng.z=o.p.z;ng.p=.001;ng.out=0;break;}}}
const ngG=new THREE.Group(),ngH=new THREE.Group();scene.add(ngG);ngG.add(ngH);ngG.visible=false;let ngNeck=null,ngSkin=null;
const ngHole=new THREE.Mesh(new THREE.CircleGeometry(.27,18).rotateX(Math.PI/2),new THREE.MeshBasicMaterial({color:0}));ngG.add(ngHole);
fetch('../mdl/naga.bin').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer();}).then(b=>{
 const part=(o,n,co,io,k)=>{const g=new THREE.BufferGeometry(),p=new Int16Array(b,o,n*3),f=new Float32Array(n*3);for(let i=0;i<n*3;i++)f[i]=p[i]/16000;g.setAttribute('position',new THREE.BufferAttribute(f,3));const uv=new Float32Array(n*2);for(let i=0;i<n;i++){uv[i*2]=f[i*3]*1.6+.5;uv[i*2+1]=f[i*3+1]*1.6+.5;}g.setAttribute('uv',new THREE.BufferAttribute(uv,2));if(co>=0){const c=new Uint8Array(b,co,n*3),cf=new Float32Array(n*3);for(let i=0;i<n*3;i++)cf[i]=(c[i]/255)**2;g.setAttribute('color',new THREE.BufferAttribute(cf,3));}g.setIndex(new THREE.BufferAttribute(new Uint16Array(b,io,k),1));g.computeVertexNormals();return g;};
 const add=(g,m)=>{const q=new THREE.Mesh(g,m);q.userData.keep=1;q.castShadow=true;ngH.add(q);return q;};
 ngSkin=std({vertexColors:true,color:0xd8d4cc,roughness:.42,bumpMap:TX.skin.bump,bumpScale:1.2});add(part(0,4502,27012,40520,27000),ngSkin);add(part(94520,1320,-1,102440,7800),std({color:0xa89468,roughness:.35}));add(part(118040,252,-1,119552,1500),new THREE.MeshBasicMaterial({color:0x080101,side:THREE.DoubleSide}));
 const et=tx(cv(128,(g)=>{g.fillStyle='#a39a86';g.fillRect(0,0,128,128);g.strokeStyle='rgba(120,20,14,.6)';for(let i=0;i<50;i++){const a=i/50*6.28,q=18+Math.random()*14;g.beginPath();g.moveTo(32+Math.cos(a)*50,64+Math.sin(a)*50);g.lineTo(32+Math.cos(a+.15)*q,64+Math.sin(a+.15)*q);g.stroke();}g.fillStyle='#74806f';g.beginPath();g.ellipse(32,64,8,15,0,0,7);g.fill();g.strokeStyle='#23271f';g.lineWidth=2;g.stroke();g.fillStyle='#000';g.beginPath();g.ellipse(32,64,2.4,4.6,0,0,7);g.fill();}),true);
 for(const q of[-1,1]){const e=add(new THREE.SphereGeometry(.058,22,16),std({map:et,roughness:.08}));e.position.set(q*.135,.012,.315);}
 // 髪：逆さの頭頂から床へ垂れる
 const pos=[],idx=[];for(let i=0;i<210;i++){const a=i/210*Math.PI*2+Math.sin(i*7.1)*.04,fz=Math.sin(a),cx=Math.cos(a);if(fz>.42&&Math.abs(cx)<.62)continue;const w=.017+.009*Math.sin(i*3.3),L=1.55+.6*Math.sin(i*5.7)*Math.sin(i*1.3),b0=pos.length/3;for(let j=0;j<=12;j++){const t=j/12,y=-.12+t*(L+.3),r=(y<.2?.385:mix(.385,.27,clamp((y-.2)/1.4,0,1)))+.025*Math.sin(i*9+t*7),s=y>.45||t>.3?1:1,x=cx*r*s,z=fz*r*1.12*s-.06;for(const k of[-1,1])pos.push(x-fz*w*k*(1.1-t*.8),y+.0,z+cx*w*k*(1.1-t*.8));if(j){const n=b0+j*2;idx.push(n-2,n-1,n,n-1,n+1,n);}}}
 const hg=new THREE.BufferGeometry();hg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));hg.setIndex(idx);hg.computeVertexNormals();const hm=std({color:0x070606,roughness:.38,side:THREE.DoubleSide});add(hg,hm);const cap=add(new THREE.SphereGeometry(.4,24,14,0,Math.PI*2,0,1.25),hm);cap.scale.set(.94,1.12,1.08);cap.position.set(0,.14,-.07);
 ngNeck=new THREE.Mesh(new THREE.BufferGeometry(),std({color:0x8d8172,roughness:.45,bumpMap:TX.skin.bump,bumpScale:1.6}));ngNeck.userData.keep=1;ngNeck.castShadow=true;ngNeck.frustumCulled=false;ngG.add(ngNeck);
}).catch(()=>{});
let nsc=null;const nv=[0,1,2,3,4].map(()=>new THREE.Vector3());
function drawNg(){const S1=nsc&&view==='walk',on=ngNeck&&playing&&(S1||ng.w&&ng.p>0);ngG.visible=!!on;if(!on)return;
 const X=S1?nsc.x:ng.x,Z=S1?nsc.z:ng.z,r=ROOMS[roomAt(X,Z)].r;let dx=(r[0]+r[2])/2-X,dz=(r[1]+r[3])/2-Z,l=Math.hypot(dx,dz);if(l<.3){dx=1;dz=0;l=1;}dx/=l;dz/=l;
 const s=.44;let hx,hy,hz,yaw;if(S1){const t=nsc.t,f=[-Math.sin(pl.yaw),-Math.cos(pl.yaw)],u=1-Math.pow(1-clamp(t/.28,0,1),3),d=mix(.75,.47,u)-.09*ease((t-1.1)/.5);hx=pl.x+f[0]*d;hz=pl.z+f[1]*d;hy=mix(2.5,1.56,u)+(calm?0:Math.sin(T*31)*.008)+ease((t-1.45)/.6)*.75;yaw=pl.yaw;dx=f[0];dz=f[1];}
 else{const p=ease(ng.p),d=.62;hx=X+dx*d;hz=Z+dz*d;hy=mix(3.05,1.78,p)+Math.sin(T*.8)*.015;yaw=Math.atan2(-dx,-dz);}
 ngH.position.set(hx,hy,hz);ngH.scale.setScalar(s);ngH.rotation.set(S1?.06:.12+.1*Math.sin(T*.6),yaw,Math.PI+(calm?0:.16*Math.sin(T*.9)+(S1?.05*Math.sin(T*27):0)),'YXZ');
 const ox=clamp(X+dx*1.45,r[0]+.3,r[2]-.3),oz=clamp(Z+dz*1.45,r[1]+.3,r[3]-.3);ngHole.position.set(ox,2.592,oz);
 const top=hy+.5*s;nv[0].set(ox,3.0,oz);nv[1].set(ox,Math.min(2.62,top+.7),oz);nv[2].set(mix(ox,hx,.45)+dz*.12*Math.sin(T*.7),Math.max(top+.16,2.36),mix(oz,hz,.45)-dx*.12*Math.sin(T*.7));nv[3].set(hx-dx*.02,top+.13,hz-dz*.02);nv[4].set(hx,top-.06,hz);
 ngNeck.geometry.dispose();const g=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(nv),30,.06,10),v=g.attributes.position,c=g.parameters.path;for(let i=0;i<=30;i++){const k=1+.13*Math.pow(Math.abs(Math.sin(i*1.05)),3);c.getPointAt(i/30,_o);for(let j=0;j<=10;j++){const n=i*11+j;v.setXYZ(n,_o.x+(v.getX(n)-_o.x)*k,_o.y+(v.getY(n)-_o.y)*k,_o.z+(v.getZ(n)-_o.z)*k);}}g.computeVertexNormals();ngNeck.geometry=g;
 if(S1){utL.position.set(pl.x,1.15,pl.z);utL.intensity=.3*(1-ease((nsc.t-1.7)/.4));}}
// 狙われた本人：きしむ音で気づき、見上げて照らせば追い払える
function ngFeel(dt){if(nsc){nsc.t+=dt;if(nsc.t>2.7)nsc=null;}if(ng.w!==ME()||view!=='walk'||enc||nsc||!playing){ng.look=0;if(ng.w!==ME())ng.said=0;return;}
 if(ng.said<1){ng.said=1;playS('creak'+(1+R(3)),.55,1);say('頭の上で、何かがきしんだ',3);}if(ng.said<2&&ng.p>.45){ng.said=2;playS('neck',.7);}
 const x=ngH.position.x-pl.x,y=ngH.position.y-1.5,z=ngH.position.z-pl.z,l=Math.hypot(x,y,z)||1,c=Math.cos(pl.pitch),d=(-Math.sin(pl.yaw)*c*x+Math.sin(pl.pitch)*y-Math.cos(pl.yaw)*c*z)/l;
 if(d>.82&&ng.p>.3&&!(dark>0)){ng.look+=dt;if(ng.look>.9){ng.look=-9;act('shoo',0);playS('cry_a',.25,5);say('照らすと、天井へ引っ込んでいった');}}else ng.look=Math.max(0,ng.look-dt*2);}
function carried(N){soundAt(N.x,N.z,1,'bang');if(N.w!==ME()){say(nameOf(N.w)+'が、天井へ引きずり込まれた');return;}
 closeKp();note();spin=0;stick=look=null;$('pad').hidden=true;pl.x=N.x;pl.z=N.z;pl.pitch=.04;nsc={t:0,x:N.x,z:N.z};playS('attack_c',.85)||sting();if(!calm&&navigator.vibrate)try{navigator.vibrate([200,80,300]);}catch(e){}
 const L=LAIR[N.q]||LAIR[0];fade=2.55;fadeF=()=>{pl.x=L[1];pl.z=L[2];pl.yaw=L[3];pl.pitch=0;pl.still=0;wake=1.7;say(ROOMS[L[0]].n+'まで運ばれた。仲間とはぐれてしまった',5);};}

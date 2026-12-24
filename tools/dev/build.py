s=open('/home/claude/mihariban/index.html').read();D='/tmp/d/'
rd=lambda f:open(D+f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
def sec(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
import re
i=s.index("const TUNE={");j=s.index("};",i)+2
s=s[:i]+"""const TUNE={stare:7,forget:.4,camDead:12,walk:2.1,run:3.5,roam:1.05,search:1.45,chase:1.95,sight:6.5,sightCos:0.5,feel:1.3,notice:1.25,stillSight:3,stillNotice:3,noiseRun:8,noiseDoor:2.5,noiseDoorRun:8,noisePower:22,noiseNg:11,noisePiano:14,doorBreak:1.4,catchDist:0.95,powerMax:100,powerMax2:150,lightUse:3,regen:1.2,regen2:2.2,shutCost:30,shutTime:20,maxLights:2,giveUp:3,firstMove:35,
 t1:480,t2:720,tEnd:900,slow1:.4,floorCh:.3,followCh:.6,breath:22,ut:.62,utFirst:60,utCool:45,dark:14,ringWait:35};"""+s[j:]
sec("// ===== マップ：x=東、z=南 =====","// ===== 光 =====",rd('map.js'))
r("const ceilT=tex(","const tatT=tex(32,32,(g,w,h)=>{g.fillStyle='#8a8558';g.fillRect(0,0,w,h);g.fillStyle='#2f3324';g.fillRect(0,0,2,32);g.fillRect(16,0,2,32);noise(g,w,h,.14);},1,1);\nconst ceilT=tex(")
sec("// ===== 状態 =====","// ===== 操作 =====",rd('state.js'))
sec("// ===== 調べる =====","// ===== 当たり判定と見通し =====",rd('use.js'))
sec("// ===== 当たり判定と見通し =====","// ===== 怪異のポーズ =====",rd('brain.js'))
# 入力
r("keys[e.code]=1;if(e.repeat)return;","if(kp){const n=/^(?:Digit|Numpad)(\\d)$/.exec(e.code);if(n)kpKey(n[1]);else if(e.code==='Backspace')kpKey('<');else if(e.code==='Escape'||e.code==='KeyE')kpKey('x');e.preventDefault();return;}keys[e.code]=1;if(e.repeat)return;")
r("/^Digit([1-4])$/","/^Digit([1-8])$/")
# 通信
r("const pack=()=>({","const pack=()=>({v:2,")
r("DOORS.map(d=>(d.open?1:0)+(d.locked?2:0)),f:[hasKey?1:0,power?1:0,sawExit?1:0],u:[CAMS.reduce((v,c,i)=>v+(lights[c.room]?1<<i:0),0),+shut.toFixed(1),+pw.toFixed(1),pwLock?1:0]","DOORS.reduce((v,d,i)=>v+((d.open?1:0)+(d.locked?2:0))*4**i,0),f:FK.reduce((v,k,i)=>v+(F[k]?1<<i:0),0),nu:NUM,u:[LITR.reduce((v,k,i)=>v+(lights[k]?1<<i:0),0),Math.ceil(shut[0]),Math.ceil(shut[1]),+pw.toFixed(1),pwLock?1:0],dc:dec.t>0?[dec.i,+dec.x.toFixed(1),+dec.z.toFixed(1)]:0,ut:ut.on?[+ut.x.toFixed(2),+ut.z.toFixed(2),+ut.yaw.toFixed(2),ut.t>0?0:1]:0,U:W.U,V:W.V,bt:W.bt,df:W.df||0")
r("camOff.t>0?camOff.i:-1,Math.ceil(camOff.t)]","camOff.t>0?camOff.i:-1,Math.ceil(camOff.t),mo.tr>0?1:0,mo.slow<1?1:0]")
r("w.d.forEach((v,i)=>{if(DOORS[i]){DOORS[i].open=!!(v&1);DOORS[i].locked=!!(v&2);}});hasKey=!!w.f[0];power=!!w.f[1];sawExit=!!w.f[2];","mo.tr=m[10]?1:0;mo.slow=m[11]?.4:1;{let q=num(w.d,0,0,1e12);for(const d of DOORS){d.open=!!(q&1);d.locked=!!(q%4>=2);q=Math.floor(q/4);}}F={};FK.forEach((k,i)=>{if(num(w.f,0)>>i&1)F[k]=1;});if(Array.isArray(w.nu))NUM=[0,1,2].map(i=>num(w.nu[i],0));if(Array.isArray(w.dc))dec={i:num(w.dc[0],-1),x:num(w.dc[1],0),z:num(w.dc[2],0),t:1};else dec={i:-1,x:0,z:0,t:0};if(Array.isArray(w.ut)){if(!ut.on){ut.x=num(w.ut[0],0);ut.z=num(w.ut[1],0);}ut.on=1;ut.nx=num(w.ut[0],0);ut.nz=num(w.ut[1],0);ut.nyaw=num(w.ut[2],0);ut.t=w.ut[3]?0:1;}else ut.on=0;")
r("lights={};CAMS.forEach((c,i)=>{if(w.u[0]>>i&1)lights[c.room]=1;});shut=num(w.u[1],0);pw=num(w.u[2],0);pwLock=!!w.u[3];","lights={};LITR.forEach((k,i)=>{if(w.u[0]>>i&1)lights[k]=1;});shut=[num(w.u[1],0),num(w.u[2],0)];pw=num(w.u[3],0);pwLock=!!w.u[4];")
r("end:w.end==='win'?'win':w.end?'lose':'',","df:DF[num(w.df,0)]?num(w.df,0):0,end:['win','late'].includes(w.end)?w.end:w.end?'lose':'',bt:o(w.bt),U:w.U&&typeof w.U==='object'?{n:num(w.U.n,0),w:String(w.U.w),x:num(w.U.x,10),z:num(w.U.z,5)}:null,V:w.V&&typeof w.V==='object'?{n:num(w.V.n,0),k:String(w.V.k),x:num(w.V.x,10),z:num(w.V.z,5)}:null,")
r("d:num(w.G.d,0)}","d:num(w.G.d,0),q:num(w.G.q,0)}")
r("rn:!!v[4],","rn:!!v[4],hid:num(v[5],0),")
r("running?1:0],a:net.a","running?1:0,pl.hid],a:net.a")
r("'rooms/mihari_'","'rooms/mihari2_'",2)
r("mo.sm={};mo.bang=0;mo.hold=fx?3.3-fx.t:0;","mo.sm={};mo.bang=0;mo.hold=fx?3.3-fx.t:0;if(mo.tr>0){mo.tr=0;const l=LINKS[0];mo.x=flo(mo.z)?l.bx:l.ax;mo.z=flo(mo.z)?l.bz:l.az;}decT=80;")
# 表示
r("Object.values(ROOMS).forEach((q,i)=>roomU.value[i].set(...q.r));","const RL=Object.values(ROOMS).map(q=>q.r);let aoT=0;")
r("CAMS.forEach((c,i)=>rectU.value[i].set(...ROOMS[c.room].r));","LITR.forEach((k,i)=>rectU.value[i].set(...ROOMS[k].r));")
r("shutY=0;","shutY=[0,0],ryS=null;")
r(" mon.position.set(mo.x+"," if(ryS!==null){mon.rotation.y=ryS;ryS=null;}mon.visible=!(mo.tr>0)&&playing;mon.position.set(mo.x+")
r("b.visible=!!o&&!(w&&o.id===ME());","b.visible=!!o&&!o.p.hid&&!(w&&o.id===ME());")
r("let k=20*(times(o.id)?0.5:1);","let k=o.p.hid?0:20*lampK(o.id);if(me&&dark>0)k*=dark>1?0:1-dark;if(me&&spook&&spook.t<.75)k=5;")
r(" CAMS.forEach((c,i)=>{const v=playing&&lights[c.room]?1:0;litU.value[i]+=(v-litU.value[i])*0.35;});shutY+=((shut>0&&playing?1:0)-shutY)*0.25;shutM.visible=shutY>0.02;shutM.position.y=H/2+H*(1-shutY);"," LITR.forEach((k,i)=>{const v=playing&&lights[k]?1:0;litU.value[i]+=(v-litU.value[i])*0.35;});shutM.forEach((m,f)=>{shutY[f]+=((shut[f]>0&&playing?1:0)-shutY[f])*0.25;m.visible=shutY[f]>0.02;m.position.y=H/2+H*(1-shutY[f]);});")
i=s.index(" else{const por=camera.aspect<1,t=Math.tan(25");j=s.index(" camera.updateMatrixWorld();\n}",i)
s=s[:i]+""" else{const t=Math.tan(25*Math.PI/180),h=H+Math.max(17,13.2/camera.aspect)/t*1.02,cz=-9;camera.up.set(0,0,-1);camera.position.set(12,h,cz+.1);camera.lookAt(12,0,cz);camera.updateMatrixWorld();for(const k in tagEls)tagEls[k].hidden=true;for(const k in ROOMS){const r=ROOMS[k].r;tag(k,ROOMS[k].n,(r[0]+r[2])/2,0,(r[1]+r[3])/2,'#a9a59c');}
  for(const o of list)tag('p'+o.i,nameOf(o.id)+(o.p.hid?'（隠れている）':''),o.p.x,2.9,o.p.z,CSS[o.i]);tag('mo','ヒトミシリ：'+(fx?'捕まえた':mo.tr>0?'階を移動中':frozen?(mo.st>.5?'見られるのに慣れてきた':'見られて固まっている'):mo.balk>0?'明かりかシャッターに阻まれている':mo.sus>0.45&&mo.mode!=='chase'?'気配に気づいた':{wait:'眠っている',roam:'見回り中',search:'音・見失った場所を調べている',chase:'追いかけている'}[mo.mode]),mo.x,2.9,mo.z,'#ff8a7c');if(ut.on)tag('ut','ウツシミ',ut.x,2.9,ut.z,'#c9a0ff');}
 const cf=view==='god'?-1:flo(camera.position.z);FL.forEach((g,f)=>g.visible=cf<0||cf===f);hdF.forEach((g,f)=>g.visible=cf<0||cf===f);
 // 近い部屋だけ、隅の暗がりを計算する
 if(cf>=0&&(aoT-=1)<=0){aoT=12;const x=camera.position.x,z=camera.position.z,d=q=>Math.hypot(Math.max(q[0]-x,0,x-q[2]),Math.max(q[1]-z,0,z-q[3]));RL.slice().sort((a,b)=>d(a)-d(b)).slice(0,6).forEach((q,i)=>roomU.value[i].set(...q));}
 // ニセモノは影がない
 const cr=view==='cam'?CAMS[camI].room:'',fake=dec.t>0&&dec.i===camI&&cr&&roomAt(mo.x,mo.z)!==cr;if(fake){ryS=mon.rotation.y;mon.visible=true;mon.position.set(dec.x,0,dec.z);mon.rotation.y=Math.atan2(camera.position.x-dec.x,camera.position.z-dec.z);}
 blob.visible=mon.visible&&!fake&&view!=='god';blob.position.set(mo.x,.012,mo.z);
 drawUt();
"""+s[j:]
r("let lastM='wait'","""// ===== ウツシミの姿 =====
const utG=new THREE.Group();scene.add(utG);utG.visible=false;const utHead=new THREE.Group();{
 const dress=new THREE.CylinderGeometry(.13,.36,1.25,40,14,true);dress.translate(0,.72,0);const v=dress.attributes.position;for(let i=0;i<v.count;i++){const x=v.getX(i),y=v.getY(i),z=v.getZ(i),a=Math.atan2(z,x),t=clamp((1.35-y)/1.25,0,1),f=1+.12*t*Math.sin(a*7+y*3)+.05*Math.sin(a*17);v.setXYZ(i,x*f,y+(y<.15?.07*Math.sin(a*9):0),z*f*.8);}dress.computeVertexNormals();
 const white=lam(0x8b8e88,{side:THREE.DoubleSide}),skinU=lam(0x6f7472),hair=lam(0x050505,{side:THREE.DoubleSide});const D1=new THREE.Mesh(dress,white);utG.add(D1);
 for(const q of[-1,1]){const a=new THREE.Mesh(new THREE.CapsuleGeometry(.035,.62,4,8),white);a.position.set(q*.2,1.02,.03);a.rotation.z=q*.13;utG.add(a);const h=new THREE.Mesh(new THREE.CapsuleGeometry(.022,.14,4,8),skinU);h.position.set(q*.255,.62,.04);utG.add(h);}
 const face=new THREE.Mesh(new THREE.SphereGeometry(.12,24,18),skinU);face.scale.set(.85,1.15,.9);utHead.add(face);const sock=new THREE.Mesh(new THREE.SphereGeometry(.036,16,12),new THREE.MeshBasicMaterial({color:0x0a0506}));sock.position.set(.036,.012,.088);sock.scale.set(1.15,.95,.6);utHead.add(sock);
 const et=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');g.fillStyle='#8d8674';g.fillRect(0,0,128,128);g.strokeStyle='rgba(110,16,12,.7)';for(let i=0;i<46;i++){const a=i/46*6.28,q=20+Math.random()*16;g.beginPath();g.moveTo(32+Math.cos(a)*50,64+Math.sin(a)*50);g.quadraticCurveTo(32+Math.cos(a+.2)*36,64+Math.sin(a+.2)*36,32+Math.cos(a)*q,64+Math.sin(a)*q);g.stroke();}const q=g.createRadialGradient(32,64,1,32,64,11);q.addColorStop(0,'#000');q.addColorStop(.35,'#000');q.addColorStop(.45,'#5d625c');q.addColorStop(.85,'#3d423e');q.addColorStop(1,'#0c0b0a');g.fillStyle=q;g.beginPath();g.ellipse(32,64,7,11,0,0,7);g.fill();const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;})();
 const eye=new THREE.Mesh(new THREE.SphereGeometry(.026,24,18),lam(0xffffff,{map:et,emissive:0x1a1814}));eye.position.set(.036,.008,.1);eye.scale.set(1.1,.62,.55);eye.rotation.set(.12,.05,0);utHead.add(eye);
 const mo2=new THREE.Mesh(new THREE.SphereGeometry(.026,14,10),new THREE.MeshBasicMaterial({color:0x040202}));mo2.position.set(0,-.075,.09);mo2.scale.set(.8,1.7,.5);utHead.add(mo2);utHead.userData.m=mo2;
 // 髪：細い束を何本も垂らす。顔は片目だけ見える
 const N=170,pos=[],idx=[];for(let i=0;i<N;i++){const a=i/N*Math.PI*2+Math.sin(i*7)*.05;const fz=Math.sin(a);if(fz>.55&&Math.cos(a)>.02&&Math.cos(a)<.62)continue;const w=.011+.006*Math.sin(i*3.3),L=.62+.22*Math.sin(i*5.7),b=pos.length/3;for(let j=0;j<=9;j++){const t=j/9,rr=.118+.03*Math.sin(Math.min(1,t*2.2)*1.57)+.01*Math.sin(i*9+t*6),y=.13-t*L+.02*Math.cos(t*3),o=t<.14?t/.14:1,x=Math.cos(a+.05*Math.sin(t*5+i))*rr*o,z=Math.sin(a+.05*Math.sin(t*5+i))*rr*o*(fz>0?1.02:1.05);for(const q of[-1,1])pos.push(x-Math.sin(a)*w*q*(1-t*.6),y,z+Math.cos(a)*w*q*(1-t*.6));if(j){const n=b+j*2;idx.push(n-2,n-1,n,n-1,n+1,n);}}}
 const hg=new THREE.BufferGeometry();hg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));hg.setIndex(idx);hg.computeVertexNormals();utHead.add(new THREE.Mesh(hg,hair));const cap=new THREE.Mesh(new THREE.SphereGeometry(.128,20,12,0,Math.PI*2,0,1.15),hair);cap.position.y=.012;utHead.add(cap);
 utHead.position.set(0,1.5,.04);utG.add(utHead);utG.traverse(m=>m.userData.keep=1);}
const utL=new THREE.PointLight(0xcfe0ff,0,2.2,1.4);scene.add(utL);
function drawUt(){utL.intensity=0;if(spook&&view==='walk'){const t=spook.t;utG.visible=t<.75;const f=[-Math.sin(pl.yaw),-Math.cos(pl.yaw)],d=mix(.75,.36,ease(t/.5));utG.position.set(pl.x+f[0]*d,-.02,pl.z+f[1]*d);utG.rotation.y=pl.yaw;utHead.rotation.set(-.05,0,calm?.2:.2+Math.sin(T*50)*.05);utHead.userData.m.scale.y=1.7+2.2*ease(t/.4);utL.position.set(pl.x+f[0]*.1,1.25,pl.z+f[1]*.1);utL.intensity=t<.75?.22:0;return;}
 utG.visible=playing&&!!ut.on&&!(ut.t>0)&&view!=='walk';if(!utG.visible)return;utG.position.set(ut.x,.05+Math.sin(T*1.1)*.02,ut.z);utG.rotation.y=ut.yaw;utHead.rotation.set(.35,0,.18+Math.sin(T*.7)*.06);utHead.userData.m.scale.y=1.7;}
const blob=new THREE.Mesh(new THREE.CircleGeometry(.62,28).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,map:(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,4,32,32,32);q.addColorStop(0,'rgba(0,0,0,.95)');q.addColorStop(.55,'rgba(0,0,0,.7)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,64,64);return new THREE.CanvasTexture(c);})()}));blob.userData.keep=1;scene.add(blob);
const hdF=[new THREE.Group(),new THREE.Group()];
let hT=0,uT=0,lastM='wait'""")
r("else if(wake>0){const u=ease(wake/1.7);","else if(pl.hid)camera.position.y=1.35;else if(wake>0){const u=ease(wake/1.7);")
r("$('blk').style.opacity=bl;}","if(fade>0)bl=Math.max(bl,1-Math.abs(fade-.45)/.45*.9,fade>.25&&fade<.65?1:0);if(spook)bl=Math.max(bl,ease((spook.t-.6)/.12)*(1-ease((spook.t-.9)/.7)));$('blk').style.opacity=bl;}")
# 更新
r("d.g.rotation.y=d.z===0?d.a:-d.a;","d.g.rotation.y=d.n?d.a:-d.a;")
r("if(auth())time+=dt;","time+=dt;")
r("time=num(w.t,time);","{const q=num(w.t,time);if(Math.abs(q-time)>1.6)time=q;}")
r(" if(fx&&(fx.t+=dt)>3.1)fx=null;",""" if(fx&&(fx.t+=dt)>3.1)fx=null;
 if(!auth()&&ut.on){const far=Math.hypot(ut.nx-ut.x,ut.nz-ut.z)>3;ut.x+=(ut.nx-ut.x)*(far?1:k);ut.z+=(ut.nz-ut.z)*(far?1:k);ut.yaw=ang(ut.yaw,ut.nyaw,k);}
 if(fade>0){const b=fade;fade-=dt;if(b>.45&&fade<=.45&&fadeF){fadeF();fadeF=null;}}
 if(dark>0)dark-=dt;if(spook&&(spook.t+=dt)>1.7)spook=null;if(ringT>0)ringT-=dt;
 if(noteAt&&(Math.hypot(pl.x-noteAt[0],pl.z-noteAt[1])>.7||view!=='walk'))note();
 if(!$('ring').hidden){const q=Math.ceil(ringT);$('ringT').textContent=q>0?'次に鳴らせるまで '+q+'秒':'電話を鳴らして、怪異をおびき寄せる';for(const b of $('ringB').children)b.disabled=q>0;}
 if((hT-=dt)<=0){hT=.5;goalUI();}""")
r("  if(spin>0){","  if(pl.hid){pl.still+=dt;pl.hidT+=dt;if(spin>0)spin=0;if(pl.hidT>TUNE.breath){pl.hidT-=6;act('gasp',0);say('息が続かない……音が漏れた');soundAt(pl.x,pl.z,.8,'step');}}else if(kp){pl.still+=dt;}else{\n  if(spin>0){")
r("soundAt(pl.x,pl.z,running?0.5:0.16,'step');}}\n }else pl.still+=dt;","soundAt(pl.x,pl.z,running?0.5:0.16,'step');}}}\n }else pl.still+=dt;")
r("if(shut>0)shut=Math.max(0,shut-dt);","shut=shut.map(v=>Math.max(0,v-dt));if(ringH>0)ringH-=dt;")
r("regen2:TUNE.regen)*dt;pw=","regen2:TUNE.regen)*dt;pw=") if "regen2:TUNE.regen)*dt;pw=" in s else None
r("(power?TUNE.regen2","(F.power?TUNE.regen2")
r("  think(dt);mo.knock=mo.bang>0;","  think(dt);decoy(dt);ghost(dt);mo.knock=mo.bang>0;")
r("  if(mo.hold<=0&&!arukis().length){W.play=0;W.end=Object.keys(W.esc).length?'win':'lose';","  if(mo.hold<=0&&!arukis().length||time>=TUNE.tEnd&&!enc){W.play=0;W.end=Object.keys(W.esc).length?'win':time>=TUNE.tEnd?'late':'lose';")
r("if(k==='piano'){","if(k==='gasp')hearNoise((id===ME()?pl:roster[id]).x,(id===ME()?pl:roster[id]).z,7);\n if(k==='piano'){")
r("$('hint').textContent=(touch?'':'E：')+use.t;","$('hint').textContent=(touch?'':'E：')+use.t;if(noteAt||kp)$('hint').hidden=true;ambience(dt);")
# 音
r("if(!far&&roomAt(x,z)!==roomAt(pl.x,pl.z))v*=0.6;","if(!far&&flo(z)!==flo(pl.z))v=vol*.16/(1+dx*dx*.02);else if(!far&&roomAt(x,z)!==roomAt(pl.x,pl.z))v*=0.6;")
r("bang:180}[kind]","bang:180,creak:320}[kind]")
r("kind==='door'?0.35:","kind==='door'||kind==='creak'?0.35:")
r("'attack_a','attack_b','attack_c','cry_a','cry_b','cry_c','neck'","'attack_b','attack_c','cry_a','neck','amb','creak1','creak2','creak3','ring','piano','chime','ng','unlock','lever','power','heart'")
r("fetch('snd/'+n","fetch('../snd/'+n")
r("'attack_'+(pick||'b')","'attack_b'");r("'cry_'+(pick||'a')","'cry_a'");
s=re.sub(r"const SND=\{\},pick=.*?;let sndT","const SND={};let sndT",s)
r("function attackSound(){",open(D+'snd.js').read()+"function attackSound(){")
# しっかり3Dの飾り
r("scene.add(hdOnly);\n{","scene.add(hdOnly);hdOnly.add(...hdF);\n{")
r("for(const d of DOORS)for(const sd of[-1,1]){const z=d.z+sd*.1;for(const x of[-.6,.6])box(.1,2.12,.06,d.x+x,1.06,z,frameM,false,hdOnly);box(1.3,.1,.06,d.x,2.1,z,frameM,false,hdOnly);}","for(const d of DOORS)for(const sd of[-1,1]){const z=d.z+sd*.1,G=hdF[flo(d.z)];for(const x of[-.6,.6])box(.1,2.12,.06,d.x+x,1.06,z,frameM,false,G);box(1.3,.1,.06,d.x,2.1,z,frameM,false,G);}")
i=s.index(" for(const[x1,x2,z]of[[0,3.4,.1]");j=s.index(" [[2,.092,0]",i)
s=s[:i]+""" // 幅木と廊下の配管
 for(const f of[0,1])for(const nz of[1,0]){const z=(f?ZO:0)+(nz?.1:2.5);let x=0;for(const d of DOORS.filter(d=>flo(d.z)===f&&d.n===!!nz).sort((a,b)=>a.x-b.x)){box(d.x-.6-x,.12,.03,(x+d.x-.6)/2,.06,z,frameM,false,hdF[f]);x=d.x+.6;}box(24-x,.12,.03,(x+24)/2,.06,z,frameM,false,hdF[f]);}
 for(const f of[0,1]){const pg=new THREE.CylinderGeometry(.05,.05,24,14);pg.rotateZ(Math.PI/2);const pm=new THREE.Mesh(pg,pipeM);pm.position.set(12,2.42,(f?ZO:0)+.2);hdF[f].add(pm);}
"""+s[j:]
r("[[2,.092,0],[7.4,.092,0],[13.8,.092,0],[8.2,2.508,1],[18.3,2.508,1]]","[[2,.092,0],[7.4,.092,0],[13.8,.092,0],[7.2,2.508,1],[18.1,2.508,1],[6.2,ZO+.092,0],[14.2,ZO+.092,0],[12.6,Z2-.092,1],[2.2,ZO+7.108,1],[4.8,ZO+7.108,1]]")
r("fillText(['料理教室','お知らせ','戸締り確認','避難経路','利用時間'][i]","fillText(['料理教室','お知らせ','戸締り確認','避難経路','利用時間','図書だより','合唱発表会','落とし物','音楽家１','音楽家２'][i]")
r("m.userData.keep=1;hdOnly.add(m);});}","m.userData.keep=1;hdF[flo(z)].add(m);});}")
r("B=(w,h,d,x,y,z,m)=>box(w,h,d,x,y,z,m,false,hdOnly)","B=(w,h,d,x,y,z,m)=>box(w,h,d,x,y,z,m,false,hdF[flo(z)])")
r("if(is(.45,.06,.45)){","if(is(.45,.06,.45)&&q.y>0){")
r("for(let j=0;j<(L?3:5);j++){if((i*7+j*5)%4===0)continue;","if(roomAt(q.x,q.z)==='lib'){const n=L?26:40;for(let j=0;j<n;j++){if(Math.sin(j*2.7+i*5+q.x)>.72)continue;const o=(j-(n-1)/2)*.072,h=.26+.09*Math.sin(j*5.3+i),b1=B(L?.055:.3,h,L?.3:.055,q.x+(L?o:0),y+.02+h/2,q.z+(L?0:o),bookM[(j*7+i*3)%5]);if(j%9===4)b1.rotation[L?'z':'x']=.16;}continue;}for(let j=0;j<(L?3:5);j++){if((i*7+j*5)%4===0)continue;")
r("const legG=[],","const bookM=[0x5a2f2a,0x2f4238,0x3a3f55,0x7a6a4a,0x4a3a2c].map(c=>lam(c)),legG=[],")
r("else if(lo.map===ceilT)","else if(lo.map===tatT){t=TX.tat;o.bumpScale=1;o.roughness=.8;}else if(lo.map===ceilT)")
r(" ceil:pair(TS,"," tat:pair(TS,(g,n,b)=>{g.fillStyle=b?'#888':'#9a9464';g.fillRect(0,0,n,n);g.globalAlpha=.35;for(let i=0;i<n;i+=3){g.fillStyle=b?(i%2?'#444':'#ccc'):(i%2?'#6f6a42':'#b5ae7c');g.fillRect(0,i,n,1.5);}g.globalAlpha=1;blot(g,n,b?[60,60,60]:[60,44,20],b?.2:.7,[4,11,40]);for(const x of[0,n/2]){g.fillStyle=b?'#555':'#23261a';g.fillRect(x,0,n*.035,n);g.fillRect(x+n*.465,0,n*.035,n);}g.fillStyle=b?'#000':'#14140c';for(const x of[0,n/2])g.fillRect(x-1,0,3,n);}),\n ceil:pair(TS,")
r("function hiMat(m,k){const lo=m.material;","const hiC=new Map();function hiMat(m,k){if(m.material.isMeshBasicMaterial||m===skull)return hiMat0(m,k);const q=m.material.uuid+k;if(!hiC.has(q))hiC.set(q,hiMat0(m,k));return hiC.get(q);}\nfunction hiMat0(m,k){const lo=m.material;")
i=s.index("const savedQ=");s=s[:i]+open(D+'merge.js').read()+s[i:]
r("hdOnly.visible=dust.visible=v;","hdOnly.visible=dust.visible=v;stat.lo.visible=!v;stat.hi.visible=v;")
r("FL.forEach((g,f)=>g.visible=cf<0||cf===f);","FL.forEach((g,f)=>g.visible=cf<0||cf===f);for(const m of stat.all)m.visible=(cf<0||cf===m.userData.f)&&!(m.userData.up&&cf<0);")
r("lo===grayM||","lo===grayM||lo.color.getHex()===0x7d8280||")
r('ac.decodeAudioData(b,ok,ng)','{const p=ac.decodeAudioData(b,ok,ng);p&&p.catch&&p.catch(()=>{});}')
r("if(net?role==='mihari':view==='cam')w.push({cam:camI,asp:camera.aspect});const rm","if(net?role==='mihari':view==='cam')w.push({cam:camI,asp:camera.aspect});if(fakeCam>=0)w.push({cam:fakeCam,asp:1.6});const rm")
r('let camOff={i:-1,t:0};','let camOff={i:-1,t:0},fakeCam=-1;')
r("mo.sm={};mo.bang=0;mo.hold=fx?","setDf(W.df||0);mo.sm={};mo.bang=0;mo.hold=fx?")
r("$('begin').hidden=!net.host&&!late();","$('dfRow').hidden=!net.host||late();$('begin').hidden=!net.host&&!late();")
r("setTimeout(()=>$('inv').textContent","setTimeout(()=>$('inv').textContent")
r("$('begin').onclick=()=>","const dfUI=()=>{document.querySelectorAll('[data-df]').forEach(b=>{b.setAttribute('aria-pressed',+b.dataset.df===df);});document.querySelectorAll('.dfT').forEach(e=>e.textContent=DF[df].d);};document.querySelectorAll('[data-df]').forEach(b=>b.onclick=()=>{df=+b.dataset.df;try{localStorage.setItem('mihari-df',df);}catch(e){}dfUI();});dfUI();\n$('begin').onclick=()=>")
DFH='<div class="row" role="group" aria-label="難しさ"><button data-df="0">やさしい</button><button data-df="1">ふつう</button><button data-df="2">こわい</button></div><p class="dfT"></p>'
r('<p id="wait"></p>','<div id="dfRow" hidden>'+DFH+'</div><p id="wait"></p>')
r('<button id="go" hidden>','<div id="dfSolo">'+DFH+'</div><button id="go" hidden>')
r("\n#lobby{","\n#dfRow,#dfSolo{display:flex;flex-direction:column;gap:6px}#dfRow button,#dfSolo button{flex:1 1 0}.dfT{font-size:13px}body.net #dfSolo{display:none}\n#lobby{")
r("$('oT').textContent='ロビー';","document.body.classList.add('net');$('oT').textContent='ロビー';")
i=s.index("// アルキの体（自分以外");j=s.index("let ac=null;",i);s=s[:i]+rd('body.js')+"\n"+s[j:]
r("b.position.set(o.p.x,0,o.p.z);b.rotation.y=o.p.yaw+Math.PI;","b.position.set(o.p.x,0,o.p.z);b.rotation.y=o.p.yaw+Math.PI;walkBody(b,o.p,dT);")
r("function draw(){","let dT=0;\nfunction draw(){")
r("function update(dt){\n","function update(dt){\n dT=dt;")
# 館内図
r("const say=(t,s=3)",rd('plan.js')+"const say=(t,s=3)")
r("$('cams').hidden=view!=='cam';","$('cams').hidden=view!=='cam';$('bPlan').hidden=view!=='cam';if(view!=='cam'){planEl.hidden=true;$('bPlan').setAttribute('aria-pressed','false');}")
r('感度：中</button><button data-q></button></div>','感度：中</button><button data-q></button><button id="bPlan" aria-pressed="false" hidden>館内図</button></div>')
r("if(view==='walk'&&time<5)say(","if(view==='cam'&&time<5)say('監視室。カメラで仲間を見守り、声で伝える。館内図は上のボタンから',7);if(view==='walk'&&time<5)say(")
# HTML
r('<div id="fps"></div>','<div id="fps"></div><div id="hide" hidden></div>')
r('amb.intensity=w?(enc?0.6:0.5)','amb.intensity=w?(enc?0.6:pl.hid?1.5:0.5)')
r('body.cam #scan{display:block}','body.cam #scan{display:block}body.cam #msg{top:44%}')
r('<div class="row" id="cams" role="group" aria-label="カメラ" hidden></div>','<div id="cams" role="group" aria-label="カメラ" hidden><div class="row" id="cam1"></div><div class="row" id="cam2"></div></div>')
r('<div id="ov">','<div id="ring" hidden><p id="ringT"></p><div class="row" id="ringB"></div></div>\n<div id="note" hidden><p id="nT"></p><b id="nB"></b><p id="nS"></p></div>\n<div id="kp" role="dialog" aria-label="番号を入れる" hidden><p id="kpT"></p><output id="kpD"></output><div id="kpB"></div></div>\n<div id="ov">')
r('<div id="kp" ','<div id="plan" hidden></div>\n<div id="kp" ')
r("\n#ov{","""
#plan{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:min(560px,94vw);max-height:92vh;overflow:auto;padding:12px 14px;border-radius:12px;background:rgba(12,18,14,.95);border:1px solid #3a4f40;cursor:pointer}#plan p{margin:2px 0;font-size:13px;color:#a9c7b2}#plan svg{display:block;width:100%;max-height:36vh}#plan rect{fill:#15251b;stroke:#7fb893;stroke-width:.09}#plan rect.no{fill:#0b0f0c;stroke-dasharray:.35 .25;stroke:#6d7a70}#plan rect.d{fill:#0c120e;stroke:#e8b04a;stroke-width:.07}#plan rect.sh{fill:#ff8a6b;stroke:none}#plan text{font-size:.92px;fill:#e0efe4;text-anchor:middle}#plan text.s{font-size:.72px;fill:#8fb09b}
#cams{display:flex;flex-direction:column;gap:6px}#cams button{min-height:40px;padding:0 10px;font-size:13px}
#hide{position:fixed;inset:0;pointer-events:none;background:linear-gradient(90deg,#050403 0 33%,rgba(5,4,3,.93) 41%,rgba(0,0,0,0) 47%,rgba(0,0,0,0) 53%,rgba(5,4,3,.93) 59%,#050403 67%)}
#note{position:fixed;left:50%;top:46%;transform:translate(-50%,-50%) rotate(-1.2deg);background:#d8ccaa;color:#1f1a12;padding:20px 30px;text-align:center;box-shadow:0 10px 40px #000;pointer-events:none;width:min(320px,82vw)}#note p{margin:0;font-size:14px;line-height:1.6}#nB{display:block;font-size:46px;line-height:1.35;letter-spacing:.06em;font-variant-numeric:tabular-nums;white-space:nowrap}
#kp{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:min(290px,86vw);padding:16px;border-radius:12px;background:#1a1d1b;border:1px solid #4a4f4a}#kpT{margin:0;font-size:14px;color:#cfcabf}#kpD{display:block;margin:6px 0 12px;padding:6px;border-radius:6px;background:#070907;color:#ffb648;font-size:34px;line-height:1.4;text-align:center;font-variant-numeric:tabular-nums}#kpB{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#kpB button{min-height:54px;font-size:20px;padding:0}#kpB button:nth-child(10),#kpB button:nth-child(12){font-size:14px}
#ring{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(16px + env(safe-area-inset-bottom));width:min(460px,calc(100vw - 24px));text-align:center}#ringT{margin:0 0 8px;font-size:14px;text-shadow:0 0 4px #000}#ring .row{justify-content:center}#ring button:disabled{opacity:.4}
#ov{""")
r("get cam(){return camOff},","get scene(){return scene},get stat(){return stat},gpath,clear,set fakeCam(v){fakeCam=v},info:()=>({calls:renderer.info.render.calls,tri:renderer.info.render.triangles,tex:renderer.info.memory.textures,prog:renderer.info.programs.length}),get cam(){return camOff},get F(){return F},get NUM(){return NUM},get ut(){return ut},get dec(){return dec},set time(v){time=v},get time(){return time},ROOMS,LINKS,HIDES,LAIR,route,flo,apply,kpKey,arukis,goal,roam,get noise(){return hearNoise},spookBy,solids,get enc(){return enc},")
r("hasKey,power,caught:","hasKey:!!F.key,power:!!F.power,hid:pl.hid,fade,dark,kp:!!kp,caught:")
r("lights:Object.keys(lights),shut,pw","lights:Object.keys(lights),shut:shut[0],shut2:shut[1],pw")
r("setView,doUse","setView,findUse,doUse")
s=s.replace("const keepQ","const keepQ")
open('/home/claude/mihariban/dev/index.html','w').write(s)
m=re.search(r'<script type="module">(.*?)</script>',s,re.S).group(1);open('/tmp/d/m.mjs','w').write(m)
for w in('hasKey','sawExit','DOORS[2]','keyM','shut>0','solids.concat',"'corr'"):
    for l in m.split('\n'):
        k=l.find(w)
        if k>=0:print(w,'|',l[max(0,k-60):k+90])

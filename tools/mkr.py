exec(open('/tmp/t/mkhd.py').read())
P='/tmp/t/hd_stage.html'
s=open(P).read()
def sec(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
r('<div id="grain"></div>','<div id="grain"></div><div id="blk"></div>')
r('\n#fps{','\n#blk{position:fixed;inset:0;background:#000;opacity:0;pointer-events:none}\n#fps{')
# ---------- sounds ----------
r('function soundAt(',r'''// 襲いかかる音：息を吸う間 → 叫び → つかまれる音 → 引きずられる音
let dist=null;function crunch(){if(!dist){dist=new Float32Array(1024);for(let i=0;i<1024;i++){const x=i/512-1;dist[i]=Math.tanh(x*5);}}const w=ac.createWaveShaper();w.curve=dist;return w;}
function nz(t,len,type,f0,f1,q,v,out){const n=ac.createBufferSource(),b=ac.createBuffer(1,ac.sampleRate*len|0,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;n.buffer=b;const f=ac.createBiquadFilter();f.type=type;f.Q.value=q;f.frequency.setValueAtTime(f0,t);f.frequency.exponentialRampToValueAtTime(f1,t+len);const g=ac.createGain();g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+len*.12);g.gain.exponentialRampToValueAtTime(.0001,t+len);n.connect(f).connect(g).connect(out);n.start(t);}
function scream(t,len,base,v,out){const g=ac.createGain(),c=crunch(),f=ac.createBiquadFilter();f.type='bandpass';f.Q.value=1.1;f.frequency.setValueAtTime(1100,t);f.frequency.linearRampToValueAtTime(2300,t+len*.25);f.frequency.linearRampToValueAtTime(700,t+len);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+.025);g.gain.setValueAtTime(v,t+len*.6);g.gain.exponentialRampToValueAtTime(.0001,t+len);
 for(const k of[1,1.06,1.49,2.03]){const o=ac.createOscillator();o.type='sawtooth';o.frequency.setValueAtTime(base*k,t);o.frequency.linearRampToValueAtTime(base*k*1.7,t+len*.2);o.frequency.exponentialRampToValueAtTime(base*k*.55,t+len);const l=ac.createOscillator(),lg=ac.createGain();l.frequency.value=23+k*9;lg.gain.value=base*k*.12;l.connect(lg).connect(o.frequency);o.connect(c);o.start(t);l.start(t);o.stop(t+len);l.stop(t+len);}c.connect(f).connect(g).connect(out);}
// 本物の鳴き声から作った音（snd/）。読めなかったときだけ、下の合成音を使う
const SND={},pick=(new URLSearchParams(location.search).get('snd')||'').match(/^[abc]$/)?.[0];let sndT=false;
function loadSnd(){if(!ac||sndT)return;sndT=true;for(const n of['attack_a','attack_b','attack_c','cry_a','cry_b','cry_c','neck'])fetch('snd/'+n+'.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer();}).then(b=>new Promise((ok,ng)=>ac.decodeAudioData(b,ok,ng))).then(b=>SND[n]=b).catch(()=>{});}
function playS(n,v,far=0){const b=SND[n];if(!b)return false;const q=ac.createBufferSource(),g=ac.createGain(),f=ac.createBiquadFilter();q.buffer=b;q.playbackRate.value=n[0]==='a'?1:.96+Math.random()*.08;f.type='lowpass';f.frequency.value=Math.max(700,16000*Math.exp(-far*.22));g.gain.value=v;q.connect(f).connect(g).connect(ac.destination);q.start();return true;}
function neck(x,z){if(!ac||view==='cam')return;const d=Math.hypot(x-pl.x,z-pl.z),v=(net&&view==='god'?.1:.9/(1+d*d*.06));if(v>.03)playS('neck',v,d);}
function attackSound(){if(!ac)return;if(playS('attack_'+(pick||'b'),.8))return;const t=ac.currentTime,m=ac.createDynamicsCompressor();m.threshold.value=-14;m.ratio.value=12;const g=ac.createGain();g.gain.value=.7;m.connect(g).connect(ac.destination);
 nz(t+.12,.46,'bandpass',500,2600,3,.10,m);const h=t+.62;scream(h,1.35,330,.5,m);nz(h,.5,'lowpass',2400,120,1,.9,m);nz(h,1.5,'bandpass',2800,900,2,.22,m);
 for(const[a,v]of[[.17,.8],[.25,.6],[.36,.7],[.9,.4],[1.22,.45]])nz(h+a,.1,'lowpass',700,120,1,v,m);for(let i=0;i<4;i++)nz(t+2.35+i*.17,.16,'lowpass',420,90,1,.35,m);}
function cry(x,z){if(!ac||view==='cam')return;const d=Math.hypot(x-pl.x,z-pl.z),v=(net&&view==='god'?.05:.32/(1+d*d*.05));if(v<.012)return;if(playS('cry_'+(pick||'a'),Math.min(.6,v*1.8),d))return;scream(ac.currentTime,.75,210,v,ac.destination);}
function soundAt(''')
# ---------- brain: still -> burst ----------
r("if(prey){const p=prey.o.p;mo.mode='chase';","if(prey){const p=prey.o.p;if(mo.mode!=='chase')mo.ct=0;mo.mode='chase';")
r("const m=Math.min((mo.flee?TUNE.chase:TUNE[mo.mode])*dt,L);","// 追いかけ始めは一瞬止まり、そのあとは「飛びつく・ためる」を繰り返す（平均の速さは同じ）\n mo.ct=(mo.ct||0)+dt;const beat=mo.mode!=='chase'||mo.flee?1:mo.ct<.45?0:Math.sin((mo.ct-.45)*8.5)>-.2?1.42:.45;\n const m=Math.min((mo.flee?TUNE.chase:TUNE[mo.mode])*beat*dt,L);")
# ---------- encounter ----------
r("const q=G.d+Math.PI-pl.yaw;enc={","attackSound();if(!calm&&navigator.vibrate)try{navigator.vibrate([40,540,90,40,260,60,160]);}catch(e){}const q=G.d+Math.PI-pl.yaw;enc={")
r("function encEnd(){enc=null;","let wake=0;function encEnd(){enc=null;resize();$('blk').style.opacity=0;")
r("pl.still=0;say('給湯室に","pl.still=0;wake=1.7;say('給湯室に")
r("pl.yaw=enc.from+enc.turn*(calm?1:ease(enc.t/0.42));pl.pitch=enc.pf*(1-ease(enc.t/0.42));if(!enc.hit&&enc.t>0.42){enc.hit=true;sting();}","{const u=clamp(enc.t/.2,0,1);pl.yaw=enc.from+enc.turn*(calm?1:1-Math.pow(1-u,3));pl.pitch=enc.pf*(1-u);}")
r("if(enc){k=22-18*ease(enc.t/0.45);if(!calm&&enc.t>0.45&&enc.t<0.58)k=0.4;}","if(enc){const t=enc.t;k=t<.3?18:t<.6?mix(18,9,(t-.3)/.3):mix(9,2,ease((t-.6)/.14));if(t>2.35)k*=1-ease((t-2.35)/.3);}else if(wake>0)k*=1-wake/1.9;")
# camera work
r(" else if(view==='cam'){const c=CAMS[camI];camera.position"," if(w){const e=enc?enc.t:-1;let bl=0;if(enc){const hit=calm?0:Math.exp(-Math.max(0,e-.62)*2.2)*(e>.62?1:0),grip=calm?0:(e>.8&&e<2.4?1:0),n=T*1;\n   camera.position.x+=(Math.sin(n*61)*.05+Math.sin(n*37)*.03)*hit+Math.sin(n*17)*.018*grip;camera.position.y+=Math.sin(n*53)*.05*hit+Math.sin(n*13)*.022*grip-(calm?0:.16*ease((e-.62)/.12)*(1-ease((e-1)/.8)))+(calm?0:.18*ease((e-1.8)/.6));\n   camera.rotation.z=Math.sin(n*43)*.07*hit+Math.sin(n*9)*.06*grip+(calm?0:.22*ease((e-1.8)/.6));camera.rotation.x+=Math.sin(n*31)*.05*hit+Math.sin(n*11)*.03*grip+(calm?0:.24*ease((e-.62)/.1)*(1-ease((e-.75)/.4)));\n   if(!calm){const b=innerWidth<innerHeight?82:72;camera.fov=b-12*ease((e-.25)/.35)+34*ease((e-.62)/.07)-20*ease((e-.75)/.5);camera.updateProjectionMatrix();}bl=ease((e-2.3)/.35);}\n  else if(wake>0){const u=ease(wake/1.7);camera.position.y=mix(1.5,.28,u);camera.rotation.z=.95*u;camera.rotation.x+=.25*u;bl=clamp((wake-1)/.6,0,1);}\n  $('blk').style.opacity=bl;}\n else if(view==='cam'){const c=CAMS[camI];camera.position")
r(" news();opsUI();pose(dt);"," if(wake>0)wake-=dt;if(mo.mode==='chase'&&lastM!=='chase')cry(mo.x,mo.z);lastM=mo.mode;const nk=mo.sus>.45&&mo.mode!=='chase'&&!fx&&!enc&&!(mo.hold>0);if(nk&&!lastN&&lastM!=='chase'&&!lastC)neck(mo.x,mo.z);lastN=nk;lastC=mo.mode==='chase';\n news();opsUI();pose(dt);")
r("let nT=0,","let lastM='wait',lastN=false,lastC=false,nT=0,")
r("mon.position.set(mo.x,0,mo.z);\n bodies","mon.position.set(mo.x+Math.sin(mon.rotation.y)*sway.f,sway.y,mo.z+Math.cos(mon.rotation.y)*sway.f);\n bodies")
# ---------- pose ----------
sec('// ===== 怪異のポーズ','// ===== Firebase の部屋',r'''// ===== 怪異のポーズ =====
// 考え方：①動く直前に止まる ②緩急をつける ③頭・胴・腕を別々のタイミングで動かす ④手は床をつかんだら離すまで動かさない
const mix=(a,b,t)=>a+(b-a)*t;
const torso=new THREE.Group();mon.add(torso);torso.position.y=.25;for(const m of[robe,yoke,apron]){m.position.y-=.25;torso.add(m);}
const sway={f:0,y:0},SP={};
function spr(n,t,k,c,dt){const o=SP[n]||(SP[n]={x:t,v:0});if(snap){o.x=t;o.v=0;}const m=Math.max(1,Math.ceil(dt/.01)),h=dt/m;for(let i=0;i<m;i++){o.v+=((t-o.x)*k-o.v*c)*h;o.x+=o.v*h;}return o.x;}
let jit=0,T=0,snap=true,ph=0,px=4,pz=-4.6,tw=0,twT=2,twV=0,scr=0;
const E3=new THREE.Euler(),Qh=new THREE.Quaternion(),_o=new THREE.Vector3(),_d2=new THREE.Vector3(),_a=new THREE.Vector3(),_b=new THREE.Vector3(),_c=new THREE.Vector3(),_w=new THREE.Vector3();
const xf=(v,ln,rl)=>{v.y-=.25;E3.set(ln,0,rl);v.applyEuler(E3);v.y+=.25;return v;};
const toW=(l,o)=>{const c=Math.cos(mon.rotation.y),q=Math.sin(mon.rotation.y);return o.set(mo.x+l.x*c+l.z*q,l.y,mo.z-l.x*q+l.z*c);},toL=(w,o)=>{const c=Math.cos(mon.rotation.y),q=Math.sin(mon.rotation.y),x=w.x-mo.x-q*sway.f,z=w.z-mo.z-c*sway.f;return o.set(x*c-z*q,w.y,x*q+z*c);};
const limbs=[];mon.traverse(m=>{if(m.isMesh)limbs.push(m);});
const planter=()=>({w:new THREE.Vector3(),a:new THREE.Vector3(),b:new THREE.Vector3(),t:1,wall:false,init:false});
const feet=[planter(),planter()],claws=arms.map(planter);
// つかむ場所が遠くなったら、次の場所へすばやく手を伸ばす。壁の近くでは壁をつかむ
function plant(f,l,thr,dur,lift,free,dt,vx,vz){toW(l,_w);const r=ROOMS[roomAt(mo.x,mo.z)].r;f.nw=false;if(l.wall){if(_w.x<r[0]+.14||_w.x>r[2]-.14||_w.z<r[1]+.14||_w.z>r[3]-.14){_w.x=clamp(_w.x,r[0]+.11,r[2]-.11);_w.z=clamp(_w.z,r[1]+.11,r[3]-.11);_w.y=.75+.35*Math.abs(Math.sin(l.z*9));f.nw=true;}}
 const d=f.w.distanceTo(_w);if(!f.init||snap||d>2.2){f.w.copy(_w);f.t=1;f.init=true;f.wall=f.nw;return false;}let hit=false;
 if(f.t>=1&&d>thr&&free){f.a.copy(f.w);f.b.copy(_w);f.b.x+=vx*dur;f.b.z+=vz*dur;f.t=0;f.wall=f.nw;}
 if(f.t<1){f.t=Math.min(1,f.t+dt/dur);const u=1-Math.pow(1-f.t,3);f.w.lerpVectors(f.a,f.b,u);f.w.y+=Math.sin(f.t*Math.PI)*lift;hit=f.t>=1;}return hit;}
function pose(dt){
 const E=enc||fx,e=E?E.t:0,st=E?'enc':mo.mode==='chase'?'chase':mo.sus>.45?'notice':mo.mode;
 if(frozen&&!E&&!snap)return;T+=dt;const dx=mo.x-px,dz=mo.z-pz,mv=Math.hypot(dx,dz);px=mo.x;pz=mo.z;const vx=dt?dx/dt:0,vz=dt?dz/dt:0,go=mv<1?mv:0;ph+=go*5.2;
 // ときどき首が「カクッ」と跳ねる
 twT-=dt;if(twT<=0){twV=twV?0:(Math.random()<.5?-1:1)*(.35+Math.random()*.55);twT=twV?.07+Math.random()*.16:st==='chase'?.25+Math.random()*.6:1.2+Math.random()*3.4;}
 let lean=.05,roll=Math.sin(ph)*.055,hx=.03+Math.sin(ph+.9)*.035,hy=2.2+Math.sin(ph*2)*.02,hz=.05,rx=.18,ry=Math.sin(T*.6)*.12,rz=-.22+twV,k=70,c=11,spread=.3,curl=.45,mo1=.6,ext=false,kh=95,ch=9;sway.y=0;let sf=Math.sin(ph*2)*.035;
 if(st==='wait'){roll=Math.sin(T*.8)*.02;rz=-.22+Math.sin(T*.5)*.04;sf=0;}
 if(st==='search'){lean=.3+Math.sin(ph)*.05;hx=Math.sin(T*1.3)*.24;hy=1.86;hz=.62;rx=.25;ry=Math.sin(T*1.3)*.85;rz=twV*1.2;spread=.7;curl=.2;mo1=1;ext=true;}
 if(st==='notice'){lean=.14;roll=0;hx=0;hy=2.05;hz=.42;rx=.3;ry=0;rz=1.45;kh=7;ch=5.2;k=20;c=9;spread=.95;curl=.12;mo1=1.15;ext=true;sf=0;}
 if(st==='chase'){lean=1.12;roll=Math.sin(ph*.8)*.13;hx=Math.sin(ph*.8)*.1;hy=1.12+Math.sin(ph*1.6)*.07;hz=1.5;rx=-.1;ry=-roll;rz=twV*1.5;k=130;c=13;spread=1;curl=.55;mo1=1.6+Math.sin(T*21)*.2;ext=true;sf=0;kh=150;ch=12;}
 // 襲いかかり：低く構えて静止 → 一瞬で飛びつく → つかんで揺さぶる
 const cr=E?ease(e/.25)*(1-ease((e-.6)/.1)):0,lu=E?1-Math.pow(1-clamp((e-.62)/.15,0,1),2):0,gr=E?ease((e-.72)/.16):0,camZ=2.5-lu*1.5;
 if(E){ext=true;const n=T;lean=mix(mix(.12,.62,cr),.24,lu);roll=lu*Math.sin(n*14)*.08;hx=lu*(Math.sin(n*23)*.025+Math.sin(n*7)*.03);hy=mix(mix(1.75,1.12,cr),1.5,lu)+lu*Math.sin(n*19)*.02;hz=mix(mix(.35,.75,cr),camZ-.47+.1*ease((e-1.7)/.5)+Math.sin(n*11)*.035*gr,lu);rx=mix(.1,.05,lu);ry=lu*Math.sin(n*15)*.12;rz=mix(mix(2.6,3.05,cr),.28+twV*.5+Math.sin(n*9)*.12,lu);k=420;c=34;kh=lu>0?620:120;ch=lu>0?36:16;spread=mix(1.05,.95,gr);curl=mix(.7,.42,gr);mo1=e<.6?.5:mix(1,2.05+Math.sin(n*26)*.16,ease((e-.6)/.12));sf=lu*1.5;}
 sway.f=E?sf:spr('sf',sf,120,16,dt);
 lean=spr('ln',lean,k,c,dt);roll=spr('rl',roll,k,c,dt);torso.rotation.set(lean,0,roll);
 head.position.set(spr('hx',hx,kh,ch,dt),spr('hy',hy,kh,ch,dt),spr('hz',hz,kh,ch,dt));E3.set(spr('rx',rx,kh,ch,dt),spr('ry',ry,kh,ch,dt),spr('rz',rz,kh*1.5,ch*1.1,dt),'YXZ');head.rotation.copy(E3);head.quaternion.setFromEuler(E3);
 // 首：胴から頭へ、たわみながらつながる
 xf(_a.set(0,1.6,0),lean,roll);_b.set(0,-.17,-.02).applyQuaternion(head.quaternion).add(head.position);_c.addVectors(_a,_b).multiplyScalar(.5);_c.y+=.05+.13*clamp(lean,0,1);_c.z-=.07;place(neck1,_a,_c);place(neck2,_c,_b);
 eyes.forEach(o=>o.e.visible=!o.extra||ext);const ms=spr('mo',mo1,200,18,dt);mouth.scale.set(1+Math.max(0,ms-1)*(hd?.95:.38),ms,1);mouth.position.y=-.12-Math.max(0,ms-1)*.012;
 const hh=.34*Math.tan(camera.fov*Math.PI/360),hw=hh*(enc?camera.aspect:1.1);
 arms.forEach((a,i)=>{const q=a.s,t=a.tier;let rate=[13,9.5,7][t];xf(_a.copy(a.sh),lean,roll);let fd=null;
  if(st==='chase'){const l=_o.set(q*[.5,.86,.72][t],.05,[1.45,.8,.12][t]);l.wall=true;const f=claws[i],odd=(i===0||i===3||i===4)===(Math.sin(ph*1.5)>0);if(plant(f,l,.3,.13,.2,odd,dt,vx,vz)&&t<2)soundAt(f.w.x,f.w.z,.35,'peta');toL(f.w,_b);a.cur.lerp(_b,snap?1:1-Math.exp(-dt*45));fd=f.wall?_d2.set(q*.15,.75,.6):_d2.set(q*.35,-.16,.9);a.el.addVectors(_a,a.cur).multiplyScalar(.5);a.el.x+=q*.34;a.el.y+=.42-t*.05;}
  else{claws[i].init=false;let tx,ty,tz;const H=head.position;
   if(st==='enc'){const y=[.78,.02,-.8][t],nar=enc&&camera.aspect<1;tx=mix(mix(q*[.3,.52,.4][t],q*[.85,1.05,.8][t],lu),q*Math.max(hw*.86+.035,[.25,.33,.25][t]),gr);ty=mix(mix([1.75,1.35,.95][t],[2.15,1.55,.85][t],lu),1.5+y*hh,gr);tz=mix(mix([.05,-.05,.1][t],1.0,lu),camZ-.33+.03*Math.sin(T*24+i),gr);rate=e<.6?12:42;if(gr>.3)fd=_d2.set(-q*(nar?.6:.86),nar?-y*.95:-y*.35,.22);}
   else if(st==='notice'){tx=q*[.36,.5,.42][t];ty=[1.72,1.4,1.05][t];tz=[.42,.34,.3][t];rate=2.6;}
   else if(st==='search'){tx=q*[.34,.42,.3][t]+Math.sin(T*2.1+i*1.9)*.09;ty=[1.5,1.25,1][t]+Math.sin(T*2.7+i*2.3)*.12;tz=[.98,.62,.4][t]+Math.sin(T*1.7+i)*.1;fd=_d2.set(q*.1,-.25+Math.sin(T*3+i)*.3,1);}
   else{const o=[[.07,.1,.12],[.12,-.02,.11],[.05,-.14,.13]][t];tx=H.x+q*o[0]+Math.sin(T*31+i*2)*.003;ty=H.y+o[1]+Math.sin(ph+i)*.012;tz=H.z+o[2];rate=16;}
   a.cur.lerp(_b.set(tx,ty,tz),snap?1:1-Math.exp(-dt*rate));
   a.el.addVectors(_a,a.cur).multiplyScalar(.5);if(st==='enc'){a.el.x+=q*mix(.38,.3,gr);a.el.y+=[.3,.1,-.12][t];a.el.z-=.12;}else{a.el.x+=q*(.26+t*.06);a.el.y+=st==='search'?.05:-.1;a.el.z+=st==='search'?-.1:.12;}}
  place(a.up,_a,a.el);place(a.fo,a.el,a.cur);a.hand.position.copy(a.cur);if(fd)_d2.normalize();else _d2.subVectors(a.cur,a.el).normalize();Qh.setFromUnitVectors(UP,_d2);if(snap)a.hand.quaternion.copy(Qh);else a.hand.quaternion.slerp(Qh,1-Math.exp(-dt*(st==='enc'?40:16)));
  // 指は1本ずつずれて動く
  a.hand.userData.f.forEach((f,j)=>{const w=Math.sin(T*(st==='enc'||st==='chase'?17:3.1)+j*1.3+i*2.1)*(st==='notice'?.04:.13);f.rotation.z=(j-2)*spread*.28;f.rotation.x=curl*.6+w;f.userData.j.rotation.x=curl+w*1.4;});});
 // 裾の下の手：交互に床をつかんで進む
 floorHands.forEach((h,i)=>{const q=i?1:-1,o=feet[1-i];_o.set(q*.17,.03,.2);_o.wall=false;plant(feet[i],_o,.2,st==='chase'?.12:.24,.07,o.t>=1,dt,vx,vz);if(E){h.position.set(q*.17,.03,.22);}else toL(feet[i].w,h.position);h.position.z=clamp(h.position.z,-.25,.6);shapeHand(h,.9,feet[i].t<1?.9:.35);});
 // 目玉は、近くの獲物を見ながら細かく震える
 for(const m of limbs)m.castShadow=hd&&!(enc&&e>.45);
 jit-=dt;if(jit<=0){jit=E?.05:.12+Math.random()*.4;eyes.forEach(o=>o.pu.position.set((Math.random()-.5)*(E?.005:.012),(Math.random()-.5)*(E?.004:.008),o.pu.position.z));}snap=false;
}

''')
# ---------- realism ----------
r('q.scale(1.05,.55,.85);return[q,','q.scale(.86,.4,.68);return[q,')
r("const mix=(a,b,t)=>a+(b-a)*t;\nfunction cv(","function cv(")
r("'sock'){o.color.set(0x1d0b0a);o.roughness=.3;}","'sock'){t=TX.skin;o.color.set(0x6b4340);o.bumpScale=2;o.roughness=.35;}")
s=s.replace("pair(512,","pair(TS,");r("const TX={","const TS=touch?512:1024;\nconst TX={")
r("const dustN=140","""// 家具を本物らしい形に置き換える
const hideHD=[],_dT=new THREE.Vector3();{
 const woodD=lam(0x6b4f35),iron=lam(0x7d8280),tag2=lam(0xc9c2a8),card=lam(0x9a7b52),dark=lam(0x2a2c2b),B=(w,h,d,x,y,z,m)=>box(w,h,d,x,y,z,m,false,hdOnly);
 const legG=[],leg=(x,y,z,h)=>legG.push([x,y,z,h]);
 scene.traverse(m=>{if(!m.isMesh||m.geometry.type!=='BoxGeometry')return;const p=m.geometry.parameters,q=m.position,is=(w,h,d)=>p.width===w&&p.height===h&&p.depth===d;
  if(is(.45,.06,.45)){for(const a of[-.19,.19])for(const b of[-.19,.19])leg(q.x+a,q.y/2,q.z+b,q.y);for(const a of[-.19,.19])leg(q.x+a,.72,q.z+.215,.5);}
  if(is(1.8,.75,.8)){hideHD.push(m);B(1.84,.04,.84,q.x,.74,q.z,woodD);B(.42,.68,.74,q.x-.66,.36,q.z,iron);B(.42,.68,.74,q.x+.66,.36,q.z,iron);B(.95,.4,.02,q.x,.5,q.z-.34,iron);for(const a of[-.66,.66])for(let i=0;i<3;i++){B(.38,.19,.02,q.x+a,.14+i*.215,q.z+.375,iron);B(.12,.02,.03,q.x+a,.17+i*.215,q.z+.395,dark);}B(.34,.3,.32,q.x-.45,.92,q.z-.12,dark);B(.36,.03,.16,q.x-.45,.77,q.z+.2,tag2);for(let i=0;i<4;i++){const s1=B(.21,.004,.3,q.x+.05+i*.13,.763+i*.003,q.z-.1+Math.sin(i*5)*.12,tag2);s1.rotation.y=Math.sin(i*7)*.6;}}
  if(is(.5,1.9,3)||is(2,1.9,.5)){hideHD.push(m);const L=p.width>1;for(const a of[-1,1])for(const b of[-1,1])B(.05,1.9,.05,q.x+a*(p.width/2-.03),.95,q.z+b*(p.depth/2-.03),iron);for(let i=0;i<4;i++){const y=.12+i*.56;B(p.width,.04,p.depth,q.x,y,q.z,woodD);for(let j=0;j<(L?3:5);j++){if((i*7+j*5)%4===0)continue;const o=(j-(L?1:2))*.56,h=.2+((i*3+j*7)%5)*.05,b1=B(.36,h,.34,q.x+(L?o:0),y+.02+h/2,q.z+(L?0:o),card);b1.rotation.y=Math.sin(i*3+j*5)*.25;}}}
 });
 const lg=new THREE.InstancedMesh(new THREE.CylinderGeometry(.013,.013,1,8),std({color:0x9a9d9a,roughness:.35,metalness:.8}),legG.length),mt=new THREE.Matrix4();legG.forEach(([x,y,z,h],i)=>lg.setMatrixAt(i,mt.makeScale(1,h,1).setPosition(x,y,z)));lg.castShadow=lg.receiveShadow=true;lg.userData.keep=1;lg.frustumCulled=false;hdOnly.add(lg);
}
// 口：奥が見えない穴と、不ぞろいな歯が二重に並ぶ
const oldMouth=[...mouth.children],mouthHD=new THREE.Group();mouth.add(mouthHD);{
 const zc=y=>.017-y*y*2.6,hole=new THREE.CircleGeometry(1,40),hp=hole.attributes.position,col=[];
 for(let i=0;i<hp.count;i++){const x=hp.getX(i)*.024,y=hp.getY(i)*.054,e=i?1:0;hp.setXYZ(i,x,y,zc(y));col.push(.055*e*e,.007*e,.006*e);}hole.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
 mouthHD.add(new THREE.Mesh(hole,new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide})));
 const pts=[];for(let i=0;i<48;i++){const a=i/48*Math.PI*2,k=1+.05*Math.sin(a*7)+.04*Math.sin(a*11+1),y=Math.sin(a)*.055*k;pts.push(new THREE.Vector3(Math.cos(a)*.025*k,y,zc(y)));}
 mouthHD.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts,true),96,.0042,8,true),std({color:0x3a1c1a,roughness:.55})));
 const N=46,tg=new THREE.ConeGeometry(1,1,6).translate(0,.5,0),tm=new THREE.InstancedMesh(tg,std({color:0xcfc3a0,roughness:.45}),N),o3=new THREE.Object3D();
 for(let i=0;i<N;i++){const inn=i>=26,n=inn?20:26,a=(inn?i-26:i)/n*Math.PI*2+Math.sin(i*5.3)*.05,f=inn?.74:.96,x=Math.cos(a)*.024*f,y=Math.sin(a)*.054*f,l=(inn?.008:.0115)*(1+.45*Math.sin(i*7.7));o3.position.set(x,y,zc(y)-(inn?.001:0));o3.up.set(0,1,0);_dT.set(-Math.cos(a),-Math.sin(a)*.8,.45+.2*Math.sin(i*3.1)).normalize();o3.quaternion.setFromUnitVectors(UP,_dT);o3.scale.set(.0023,l,.0019);o3.updateMatrix();tm.setMatrixAt(i,o3.matrix);}
 tm.frustumCulled=false;mouthHD.add(tm);mouthHD.traverse(m=>m.userData.keep=1);
}
// 光が当たった場所からの照り返し
const bounce=new THREE.PointLight(0xffd9a6,0,5,1.6);scene.add(bounce);
// 光の筋
const beam=new THREE.Mesh(new THREE.ConeGeometry(1.55,3.4,40,1,true).translate(0,-1.7,0).rotateX(Math.PI/2),new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{k:{value:0}},vertexShader:'varying float d;varying float f;void main(){d=-position.z/3.4;vec4 m=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);f=abs(dot(n,normalize(m.xyz)));gl_Position=projectionMatrix*m;}',fragmentShader:'uniform float k;varying float d;varying float f;void main(){gl_FragColor=vec4(vec3(1.,.86,.62)*k*pow(1.-d,2.)*pow(smoothstep(.05,1.,f),2.)*.07,1.);}'}));beam.frustumCulled=false;beam.userData.keep=1;scene.add(beam);
// 懐中電灯の光のムラ
const cookie=tx(cv(256,(g,n)=>{g.fillStyle='#000';g.fillRect(0,0,n,n);const q=g.createRadialGradient(n/2,n/2,0,n/2,n/2,n/2);q.addColorStop(0,'#fff');q.addColorStop(.18,'#fff');q.addColorStop(.3,'#c9c4b8');q.addColorStop(.55,'#a9a395');q.addColorStop(.72,'#bdb6a6');q.addColorStop(.9,'#3a372f');q.addColorStop(1,'#000');g.fillStyle=q;g.fillRect(0,0,n,n);g.globalAlpha=.045;for(let i=0;i<7;i++){g.strokeStyle=i%2?'#000':'#fff';g.lineWidth=4;g.beginPath();g.arc(n/2+3,n/2-2,18+i*15,0,7);g.stroke();}}),true,false);
const dustN=140""")
r("apron.visible=!v;","apron.visible=!v;mouthHD.visible=v;for(const m of oldMouth)m.visible=!v;for(const m of hideHD)m.visible=!v;beam.visible=v;for(const l of lamps)l.map=v?cookie:null;")
r("if(!hd)return;const v=dustG","bounce.intensity=0;beam.material.uniforms.k.value=0;if(!hd)return;const v=dustG")
r("l.intensity*=enc?1.15:1.5;}});","l.intensity*=enc?1.15:1.55;const I=l.intensity;let wd=.3;while(wd<5&&clear(pl.x,pl.z,pl.x-s1*wd,pl.z-c*wd))wd+=.3;const pit=Math.sin(pl.pitch);const bd=Math.max(.2,wd-1);bounce.position.set(pl.x-s1*bd,clamp(1.2+pit*bd,.4,2.2),pl.z-c*bd);bounce.intensity=I*.05;if(enc){const g=ease((enc.t-.55)/.15);bounce.position.set(pl.x-s1*.12,1.12,pl.z-c*.12);bounce.intensity=g*(.62+(calm?0:.1*Math.sin(T*19)));}beam.position.copy(l.position);beam.lookAt(l.target.position);beam.rotateY(Math.PI);beam.material.uniforms.k.value=enc?0:I/38;}});")
# corner darkening (fake AO) in every room
r("sh.uniforms.uRect=rectU;","sh.uniforms.uRect=rectU;sh.uniforms.uRoom=roomU;sh.uniforms.uAO=aoU;")
r("const rectU=","const roomU={value:[0,1,2,3,4,5].map(()=>new THREE.Vector4())},aoU={value:0},rectU=")
r("uniform vec4 uRect[4];uniform float uLit[4];","uniform vec4 uRect[4];uniform float uLit[4];uniform vec4 uRoom[6];uniform float uAO;float aoE(float d){return d<.095?1.:mix(.42,1.,smoothstep(0.,.62,d));}")
r("\\n#include <opaque_fragment>');};return m;}","for(int i=0;i<6;i++){vec4 q=uRoom[i];if(vWp.x>q.x&&vWp.x<q.z&&vWp.z>q.y&&vWp.z<q.w){float a=aoE(vWp.x-q.x)*aoE(q.z-vWp.x)*aoE(vWp.z-q.y)*aoE(q.w-vWp.z)*(vWp.y<.02?1.:mix(.45,1.,smoothstep(0.,.55,vWp.y)))*(vWp.y>2.58?1.:mix(.5,1.,smoothstep(0.,.5,2.6-vWp.y)));outgoingLight*=mix(1.,a,uAO);break;}}\\n#include <opaque_fragment>');};return m;}")
r("rectU.value[i].set(...ROOMS[c.room].r));","rectU.value[i].set(...ROOMS[c.room].r));Object.values(ROOMS).forEach((q,i)=>roomU.value[i].set(...q.r));")
r("renderer.shadowMap.enabled=v;","renderer.shadowMap.enabled=v;aoU.value=v?1:0;")
r("window.proto={setQ,","window.proto={setQ,setEnc(t){if(enc){enc.t=t;fx={t};}},get pose(){return{mode:mo.mode,sus:mo.sus}},")
r("if(ac.state==='suspended')ac.resume();","if(ac.state==='suspended')ac.resume();loadSnd();")
r('window.proto={setQ,','window.proto={SND,setQ,')
r("'レトロ（今の版）'","'レトロ（軽い）'")
r("setQ(!hd)","(setQ(!hd),keepQ())")
r("setQ(true)","setQ(savedQ())")
r("function setQ(v){","const savedQ=()=>{try{return localStorage.getItem('mihari_q')!=='lo';}catch(e){return true;}},keepQ=()=>{try{localStorage.setItem('mihari_q',hd?'hi':'lo');}catch(e){}};\nfunction setQ(v){")
if __import__('sys').argv[-1]!='fps':s=s.replace('\n#fps{','\nbody:not(.dbg) #fps{display:none}\n#fps{')
r("window.proto={","if(new URLSearchParams(location.search).has('fps'))document.body.classList.add('dbg');window.proto={")
open('/home/claude/mihariban/index.html','w').write(s)

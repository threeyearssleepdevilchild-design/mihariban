// ===== 驚かしと気配。進行役が「気配 → 静けさ → （空振り）→ 驚かし → 休み」の流れを作る =====
// 同じ驚かしは一晩に2度使わない。静けさのあとに何も起きないこともある
const CAST={kominkan:'onna',ryokan:'onna',hospital:'shitai',school:'jintai2',aqua:'onna',depart:'mane2'}[MAPID]||'onna',SIG={kominkan:'daruma',ryokan:'ichi',hospital:'gurney',school:'jintai',aqua:'glass',depart:'behind'}[MAPID]||'daruma',
 JPKS=[...new Set([SIG,'blink','weep','door',CAST==='onna'?'crawl':'drop','behind'])],JPI=['daruma','ichi','gurney','jintai','glass','behind','blink','weep','door','crawl','drop'],
 jp={t:0,n:0,on:null,seq:0,shake:0,seen:{}},FE={ph:'calm',t:30,k:0,n:0,used:[],hush:0,p:null,pl:[],door:0,ct:60,cn:0,cam:null,lamp:1,echo:0,late:0};
let old9=[];try{old9=JSON.parse(localStorage.getItem('mihari-jl')||'[]');}catch(e){}
function fearReset(){Object.assign(FE,{ph:'calm',t:26+Math.random()*16,k:0,n:0,used:[],hush:0,p:null,pl:[],door:0,ct:50+Math.random()*50,cn:0,cam:null,lamp:1,echo:0,late:0});jp.on=null;jp.shake=0;for(const m of prints)m.visible=false;setTimeout(()=>{if(playing)jpModel();},6000);}
const jpG={};
function jpModel(){if(jpG.ok!==undefined)return;jpG.ok=0;const M3=(g,m,x,y,z,p=jpG.g)=>{const q=new THREE.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;q.userData.keep=1;q.frustumCulled=false;p.add(q);return q;};jpG.g=new THREE.Group();jpG.g.visible=false;scene.add(jpG.g);
 DARUMA
 if(SIG==='gurney'){const st=std({color:0x868d8c,roughness:.35,metalness:.7}),cl=std({color:0x59544a,roughness:.95,bumpMap:TX.cloth.bump,bumpScale:1,side:THREE.DoubleSide}),bl=std({color:0x15100f,roughness:.5});for(const s of[-1,1]){M3(new THREE.CylinderGeometry(.018,.018,1.95,8),st,s*.33,.72,0).rotation.x=Math.PI/2;for(const z of[-.8,.8]){M3(new THREE.CylinderGeometry(.015,.015,.62,8),st,s*.3,.4,z);M3(new THREE.TorusGeometry(.055,.02,8,16),bl,s*.3,.07,z).rotation.y=Math.PI/2;}}M3(new THREE.BoxGeometry(.62,.07,1.9),cl,0,.76,0);}
 jpG.c=rigLoad(CAST);if(SIG==='jintai')jpG.r=rigLoad('jintai2');if(SIG==='ichi')jpG.r=rigLoad('ichi2');jpG.ok=1;}
AHEAD
const GLW=WBOX.filter(w=>[w.A,w.B].some(k=>k&&ROOMS[k].glass)),fwX=()=>-Math.sin(pl.yaw),fwZ=()=>-Math.cos(pl.yaw),dotTo=(x,z)=>{const a=x-pl.x,b=z-pl.z,d=Math.hypot(a,b)||.01;return(fwX()*a+fwZ()*b)/d;},faceMe=(x,z)=>Math.atan2(pl.x-x,pl.z-z);
const jpBack=()=>{const f=flo(pl.z);for(const a of[0,.4,-.4,.8,-.8]){const x=pl.x+Math.sin(pl.yaw+a)*1.35,z=pl.z+Math.cos(pl.yaw+a)*1.35;if(gline(f,pl.x,pl.z,x,z))return{x,z,yaw:faceMe(x,z),L:0};}return null;};
// 目の前、見通せる範囲のいちばん奥。min 以上あれば返す
const jpFront=(min,max)=>{const f=flo(pl.z);for(const a of[0,.18,-.18,.36,-.36]){const s=-Math.sin(pl.yaw+a),c=-Math.cos(pl.yaw+a);let L=0;for(let d=1;d<=max;d+=.4){const x=pl.x+s*d,z=pl.z+c*d;if(flo(z)!==f||!gline(f,pl.x,pl.z,x,z)||!clear(pl.x,pl.z,x,z))break;L=d;}if(L>=min)return{x:pl.x+s*L,z:pl.z+c*L,yaw:faceMe(pl.x+s*L,pl.z+c*L),L};}return null;};
const JPF={daruma:jpAhead,gurney:jpAhead,jintai:jpAhead,crawl:jpAhead,blink:()=>jpFront(3.4,7),weep:()=>jpFront(3.6,6.5),behind:jpBack,drop:()=>jpFront(1.4,2),door:()=>null,
 ichi(){for(const d of[3,2.5]){const q=jpFront(d,d+.2);if(q)return q;}return null;},
 glass(){const f=flo(pl.z);let b=null;for(const w of GLW){if(w.f!==f)continue;const Z=w.ax==='z',t=clamp(Z?pl.x:pl.z,w.a+.9,w.b-.9),x=Z?t:w.c,z=Z?w.c:t,d=Math.hypot(x-pl.x,z-pl.z);if(w.b-w.a<1.9||d>2.4||d<.4||dotTo(x,z)<.72)continue;b={x,z,yaw:Math.atan2(Z?0:pl.x-x,Z?pl.z-z:0),L:0};}return b;}};
const jpFind=k=>JPF[k]();
function jpGo(k,q,mine){jpModel();jp.on={k,x:q.x,z:q.z,yaw:q.yaw,L:q.L,t:0,mine,ph:0,w:0,px:pl.x,pz:pl.z};const s={daruma:['roll',1.6],gurney:['wheel',1.6],jintai:['run',1.6],crawl:['run',1.1],ichi:['giggle',1.1],weep:['sob',1.3],behind:['breath',.5]}[k];if(s)voiceAt(s[0],q.x,q.z,s[1]);
 if(mine&&{daruma:1,gurney:1,jintai:1,glass:1,crawl:1}[k]){jp.seq++;jp.pub=[jp.seq,+q.x.toFixed(2),+q.z.toFixed(2),+q.yaw.toFixed(2),q.L,JPI.indexOf(k)];}}
const jpStart=k=>{const q=jpFind(k);if(q)jpGo(k,q,true);return!!q;};
function jpHit(n,v,dk,sh=1){playS(n,v)||playS('jump',v)||sting();jp.shake=calm?0:sh;if(dk)dark=dk;act('jump',0);if(!calm&&navigator.vibrate)try{navigator.vibrate([240,60,200]);}catch(e){}}
const JPT={
 rush(o,dt){const k=o.k,v=k==='daruma'?6.2:k==='gurney'?5.6:k==='crawl'?6:6.8,T0=.55;if(o.t<T0)return;let p=(o.t-T0)*v;if(k==='crawl'){const c=.4,n=Math.floor((o.t-T0)/c),u=((o.t-T0)/c)%1;p=(n+Math.min(1,u/.62))*c*v*.86;}o.s=p;const x=o.x+Math.sin(o.yaw)*p,z=o.z+Math.cos(o.yaw)*p,e=Math.hypot(pl.x-x,pl.z-z);
  if(!o.hit&&o.near&&e<1.2&&!pl.hid){o.hit=1;o.ht=o.t;jpHit({daruma:'jump3',gurney:'jump',jintai:'jump2',crawl:'jump4'}[k],1,k==='crawl'?0:1.4,1);}
  if(k==='crawl'&&o.hit){o.s=Math.min(o.s,o.sh??(o.sh=p));if(o.t-o.ht>.85){dark=1.5;o.end=1;}return;}if(p>o.L+(o.hit?1.6:3.4))o.end=1;},
 glass(o){if(!o.h1&&o.t>.35){o.h1=1;voiceAt('slam',o.x,o.z,1.6);if(o.near&&o.d<4.5)jpHit('jump2',.7,0,.9);}if(o.t>2.8)o.end=1;},
 ichi(o){if(!o.h1&&o.t>1.25){if(!o.near){o.end=1;return;}o.h1=1;o.t=0;jpHit('jump4',1,0,1);}if(o.h1&&o.t>.95){dark=1.4;o.end=1;}},
 behind(o){if(!o.h1){if(o.d>1.9){const q=jpBack();if(q)Object.assign(o,q);}if(o.near&&dotTo(o.x,o.z)>.6){o.h1=1;o.t=0;jpHit(CAST==='mane2'?'jump2':'jump',1,0,1);if(CAST==='mane2')playS('clack',.9);}else if(o.t>16)o.end=1;}else if(o.t>1.05){dark=1.5;o.end=1;}},
 // 明かりが消えるたびに、近づいている
 blink(o){const S=[[.45,1.25,1],[1.6,2.25,.6],[2.6,3.1,.34],[3.7,9,0]];let on=0,st=-1;S.forEach((s,i)=>{if(o.t>=s[0])st=i;if(o.t>=s[0]&&o.t<s[1])on=1;});if(!o.h1)FE.lamp=on?1:.0;if(st!==o.st){o.st=st;if(st>=0&&st<3){const L=o.L*S[st][2]+(st?0:0),q=st?jpFront(Math.min(1.4,L),Math.max(1.5,L)):null;if(q){o.x=q.x;o.z=q.z;}o.yaw=faceMe(o.x,o.z);playS('thud',.25+.25*st);}if(st===3&&!o.h1){FE.lamp=1;if(!o.near){o.end=1;return;}o.h1=1;o.t0=o.t;jpHit('jump4',1,0,1);}}if(o.h1&&o.t-o.t0>1){FE.lamp=1;dark=1.5;o.end=1;}},
 // 背を向けて泣いている。近づくと振り返る。離れれば何も起きない
 weep(o,dt){if(!o.h1){o.sb=(o.sb||0)+dt;if(o.sb>3.7){o.sb=0;voiceAt('sob',o.x,o.z,1.3);}const see=o.near&&clear(pl.x,pl.z,o.x,o.z);o.lost=see?0:(o.lost||0)+dt;if(o.lost>4||o.d>10||o.t>28){if(o.near)FE.lamp=.05,setTimeout(()=>FE.lamp=1,350);o.end=1;return;}if(o.d<2.3&&see){o.h1=1;o.t0=o.t;playS('neck',.9);}}else{const u=o.t-o.t0;if(!o.h2&&u>.62){o.h2=1;jpHit('jump4',1,0,1);}if(u>1.65){dark=1.6;o.end=1;}}},
 door(o){if(!o.h1&&o.t>.28){o.h1=1;o.t0=o.t;if(!o.near||o.d>2.6){o.end=1;return;}jpHit('jump',1,0,1);}if(o.h1&&o.t-o.t0>.95){dark=1.4;o.end=1;}},
 drop(o){if(!o.h1){if(o.t>.05&&!o.c){o.c=1;playS('creak2',.6,1);}if(o.t>1.5){o.h1=1;o.t0=o.t;jpHit('jump3',1,0,1);}}else if(o.t-o.t0>1.05){dark=1.5;o.end=1;}}};
for(const k of['daruma','gurney','jintai','crawl'])JPT[k]=JPT.rush;
// --- 気配：驚かさない。あとで思い返すと変だ、と思うくらいのもの ---
const prints=[];let prT=null;
function printTex(){if(prT)return prT;const c=cv(256,(g,n)=>{g.clearRect(0,0,n,n);g.fillStyle=g.strokeStyle='#4a0705';g.lineCap='round';g.beginPath();g.ellipse(128,168,42,46,0,0,7);g.fill();for(const[x,y,a,l,w]of[[88,140,-.42,74,20],[108,124,-.14,92,21],[132,122,.05,98,21],[155,130,.24,84,19],[170,176,.95,58,22]]){g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.sin(a)*l,y-Math.cos(a)*l);g.stroke();}
  g.globalCompositeOperation='destination-out';for(let i=0;i<900;i++){g.globalAlpha=.25+.6*Math.random();g.beginPath();g.arc(Math.random()*n,Math.random()*n,Math.random()*3.6,0,7);g.fill();}g.globalAlpha=.8;g.beginPath();g.ellipse(128,170,17,20,0,0,7);g.fill();g.globalCompositeOperation='source-over';g.globalAlpha=.75;g.lineWidth=4;for(let i=0;i<7;i++){const x=80+i*15,y=170+Math.random()*30;g.beginPath();g.moveTo(x,y);g.lineTo(x+2,y+20+Math.random()*50);g.stroke();}});prT=tx(c,true);return prT;}
const rcR=new THREE.Raycaster();
function putPrint(ang,h,sc=1){rcR.set(new THREE.Vector3(pl.x,h,pl.z),new THREE.Vector3(Math.sin(ang),0,Math.cos(ang)));rcR.far=2.8;for(const q of rcR.intersectObjects(scene.children,true)){let o=q.object,sk=!q.face||!o.isMesh||o.material.transparent||o.isSkinnedMesh,v=true;for(let p=o;p;p=p.parent){if(!p.visible)v=false;if(p===mon||p.userData.rig)sk=true;}if(!v||sk)continue;const n=q.face.normal.clone().transformDirection(o.matrixWorld);if(Math.abs(n.y)>.25)return false;
  if(n.dot(rcR.ray.direction)>0)n.negate();let m=prints.find(m=>!m.visible);if(!m&&prints.length>=14){m=prints.shift();prints.push(m);}if(!m){m=new THREE.Mesh(new THREE.PlaneGeometry(.23,.23),std({map:printTex(),transparent:true,roughness:.35,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4}));m.userData.keep=1;scene.add(m);prints.push(m);}
  m.visible=true;m.position.copy(q.point).addScaledVector(n,.008);m.lookAt(m.position.clone().add(n));m.rotateZ((Math.random()-.5)*.7);m.scale.set(sc*(Math.random()<.5?-1:1),sc,1);m.material.side=THREE.DoubleSide;return true;}return false;}
function playP(n,v,pan,f=0){const b=SND[n];if(!b||!ac)return;const q=ac.createBufferSource(),g=ac.createGain();q.buffer=b;q.playbackRate.value=.94+Math.random()*.1;g.gain.value=v;let e=q.connect(g);if(ac.createStereoPanner){const p=ac.createStereoPanner();p.pan.value=pan;e=e.connect(p);}if(f){const l=ac.createBiquadFilter();l.type='lowpass';l.frequency.value=f;e=e.connect(l);}e.connect(dst(0));q.start();}
const PRS={
 stand(){const q=jpFront(6,11);if(!q)return 0;FE.p={k:'stand',x:q.x,z:q.z,yaw:q.yaw,t:0,see:0};return 1;},
 steps(){if(!moving)return 0;FE.echo=5+R(4);return 1;},
 breath(){playP('breath',.55,Math.random()<.5?-.9:.9);return 1;},
 knock(){playP('knock',.55,Math.random()*1.6-.8,1500);return 1;},
 hand(){const n=1+Math.min(3,FE.pl.length>>1);let ok=0;for(let i=0;i<n;i++)if(putPrint(pl.yaw+(Math.random()-.5)*2.2,1.05+.32*i+.1*Math.random(),1+.15*i))ok++;if(ok)setTimeout(()=>{if(playing)playP('clack',.12,0,900);},300);return ok;},
 flick(){FE.p={k:'flick',t:0,g:Math.random()<.45&&jpFront(2.6,3.4)};return 1;},
 far(){playP(['laugh','run','creak3','thud','cry_a'][R(5)],.16+.1*Math.random(),Math.random()*1.8-.9,650);return 1;},
 msg(){say(['……うしろ','誰か、いる','今、名前を呼ばれた','足音が、ひとつ多い'][R(4)],1.7);return 1;}};
const NOJ=()=>jp.t>1e6;
function presTick(dt){const p=FE.p;if(FE.echo>0&&view==='walk'){FE.es=(FE.es||0)-dt;if(FE.es<=0){FE.es=moving?(running?.33:.52):.6;FE.echo--;if(!moving)FE.echo=Math.min(FE.echo,1);soundAt(pl.x+Math.sin(pl.yaw)*2.2,pl.z+Math.cos(pl.yaw)*2.2,.42,'peta');}}
 if(!p)return;p.t+=dt;
 if(p.k==='stand'){const d=Math.hypot(pl.x-p.x,pl.z-p.z);if(dotTo(p.x,p.z)>.9&&clear(pl.x,pl.z,p.x,p.z)&&dark<=0)p.see+=dt;if((p.see>1.5||d<4.6)&&!p.go){p.go=p.t;playS('thud',.2,4);}if(p.go){FE.lamp=p.t-p.go<.42?.02:1;if(p.t-p.go>.42){FE.lamp=1;FE.p=null;}}else if(p.t>14)FE.p=null;}
 else if(p.k==='flick'){const t=p.t;FE.lamp=t<.12?.2:t<.5?1:t<1.5?0:t<1.72?.8:t<2.1?0:1;if(t>2.1){FE.lamp=1;FE.p=null;}}}
// 進行役。鬼が近いとき・追われたあとは何も起こさず、離れて安心したころに始める
const near8=()=>{for(const m of TWO?[MA,MB]:[MA]){if(m.hold>0||m.mode==='wait')continue;if(m.mode==='chase'&&m.pid===ME()||m.rg>0||flo(m.z)===flo(pl.z)&&Math.hypot(m.x-pl.x,m.z-pl.z)<7.5)return true;}return false;};
function director(dt){if(NOJ()||jp.on)return;const F1=FE,busy=!canPlay()||view!=='walk'||pl.hid||mo.hold>0||dark>0||kp||noteAt||spook||nsc||F1.p||!!lights[roomAt(pl.x,pl.z)];
 if(view!=='walk'||enc){F1.hush=0;return;}if(near8()){if(F1.ph!=='calm'||F1.t<16){F1.ph='calm';F1.t=16+Math.random()*12;F1.hush=0;F1.door=0;}return;}
 if(F1.door>0&&(F1.door-=dt)<=0)F1.used.splice(F1.used.indexOf('door'),1);
 F1.t-=dt;if(F1.t>0||busy)return;const mx=W.df?6:4;
 if(F1.ph==='calm'){F1.ph='build';F1.k=1+R(F1.n?3:2);F1.t=0;return;}
 if(F1.ph==='build'){const l=Object.keys(PRS).filter(k=>!F1.pl.slice(-4).includes(k)&&(k!=='msg'||F1.n>0)).sort(()=>Math.random()-.5);for(const k of l)if(PRS[k]()){F1.pl.push(k);break;}F1.t=11+Math.random()*13;if(--F1.k<=0){F1.ph=F1.n<mx?'hush':'calm';F1.t=F1.n<mx?7+Math.random()*9:40;}return;}
 // 館内の音が、すっと消える
 if(F1.ph==='hush'){F1.hush=1;if(Math.random()<.35)playS('riser',.5);F1.ph='turn';F1.t=3.2+Math.random()*2.6;return;}
 if(F1.ph==='turn'){const r=F1.n?Math.random():.6;F1.hush=r<.45?0:1;if(r<.2){F1.ph='calm';F1.t=22+Math.random()*16;return;}if(r<.45){playP(['slam','thud','clack'][R(3)],.6,Math.random()*1.6-.8,2600);F1.ph='big';F1.t=3.5+Math.random()*5;F1.late=0;return;}F1.ph='big';F1.t=0;F1.late=0;return;}
 if(F1.ph==='big'){F1.t=.35;if((F1.late+=.35)>14){F1.hush=0;F1.ph='calm';F1.t=8;return;}let l=JPKS.filter(k=>!F1.used.includes(k)&&(k!=='gurney'||jpG.c&&jpG.c.ok));if(!l.length){F1.used=[];l=JPKS;}l=l.map(k=>[k,Math.random()+(old9.includes(k)?.45:0)]).sort((a,b)=>a[1]-b[1]).map(a=>a[0]);
  if(jpG.ok===undefined||!jpG.c.ok){jpModel();return;}
  for(const k of l){if(k==='door'){const d=DOORS.some(d=>!d.open&&!d.locked&&flo(d.z)===flo(pl.z)&&Math.hypot(d.x-pl.x,d.z-pl.z)<7);if(!d||F1.door>0)continue;F1.door=32;}else if(!jpStart(k))continue;F1.used.push(k);F1.n++;jp.n=F1.n;F1.hush=0;F1.ph='calm';F1.t=38+Math.random()*30;try{localStorage.setItem('mihari-jl',JSON.stringify(F1.used.slice(-3)));}catch(e){}return;}}}
// 扉を開けた、その向こう
function doorFear(d){if(!(FE.door>0)||d.open||d.locked||jp.on||near8())return;const Z=d.ax==='z',s=Z?Math.sign(d.z-pl.z)||1:Math.sign(d.x-pl.x)||1,x=d.x+(Z?0:s*.62),z=d.z+(Z?s*.62:0);FE.door=0;jpGo('door',{x,z,yaw:Z?(s>0?Math.PI:0):(s>0?-Math.PI/2:Math.PI/2),L:0},true);}
// ミハリの監視カメラに、レンズのすぐ前から顔が上がってくる
function camFear(dt){const c=FE.cam;if(c){c.t+=dt;if(!c.h&&c.t>2.1){c.h=1;playS('jump2',.7);jp.shake=0;}if(c.t>2.75||c.i!==camI||view!=='cam'){if(c.h){FE.camN=.9;}FE.cam=null;}return;}
 if(FE.camN>0)FE.camN-=dt;if(NOJ()||view!=='cam'||enc||raging())return;if((FE.ct-=dt)>0)return;const occ=arukis().some(o=>roomAt(o.p.x,o.p.z)===CAMS[camI].room);if(mo.mode==='chase'||occ||roomAt(mo.x,mo.z)===CAMS[camI].room||camOff.t>0){FE.ct=4;return;}jpModel();if(!jpG.c.ok){FE.ct=2;return;}if(FE.cn>=3)return;FE.cn++;FE.ct=100+Math.random()*90;FE.cam={t:0,i:camI};playS('breath',.35);}
function jpTick(dt){if(jp.shake>0)jp.shake=Math.max(0,jp.shake-dt*1.6);
 if(net)for(const id in roster){const a=roster[id].jp;if(Array.isArray(a)&&num(a[0],0)>(jp.seen[id]??0)){const first=jp.seen[id]===undefined;jp.seen[id]=num(a[0],0);const k=JPI[num(a[5],0)]||'daruma';if(!first&&!jp.on&&view!=='cam'&&playing)jpGo(k,{x:num(a[1],0),z:num(a[2],0),yaw:num(a[3],0),L:num(a[4],0)},false);}else if(jp.seen[id]===undefined)jp.seen[id]=0;}
 camFear(dt);presTick(dt);director(dt);const o=jp.on;if(!o)return;if(enc||view==='cam'){FE.lamp=1;jp.on=null;return;}o.t+=dt;o.d=Math.hypot(pl.x-o.x,pl.z-o.z);o.near=view==='walk'&&flo(o.z)===flo(pl.z);JPT[o.k](o,dt);if(o.end){FE.lamp=1;jp.on=null;}}
// --- 描く ---
const hOf=D=>D.by+D.nk;
function fig(G,D,o){const h=hOf(D);G.g.visible=true;rigPose(G,D,Object.assign({lean:0,H:[0,h,D.z||0],hr:[0,0,0],hands:[-1,1].map(q=>[q*(D.px+.17),D.by-.08,.06]),hz:FZ,ph:0,mv:0,free:true},o));hmLive(G,Math.min(dT||.016,.05),o.lv||{});}
// 顔を、目の前 dist まで突き出す
function lunge(G,D,u,dist,o={}){const sh=calm?0:1,far=o.from||1.6,d=mix(far,dist,u),hy=1.5-D.hc,g=G.g;g.scale.setScalar(1);g.position.set(pl.x+fwX()*(d+D.fd+.34),0,pl.z+fwZ()*(d+D.fd+.34));g.rotation.set(0,pl.yaw,0);
 fig(G,D,{lean:.42*u,H:[sh*Math.sin(T*43)*.014,mix(hOf(D),hy,u)+sh*Math.sin(T*37)*.012,.34],hr:[-.06*u+pl.pitch*.0,sh*Math.sin(T*33)*.1,(o.tilt||.3)*u+sh*Math.sin(T*27)*.09],hands:[-1,1].map((q,i)=>[q*mix(.3,.3,u),mix(D.by,1.24,u)+sh*Math.sin(T*35+i)*.03,mix(.1,.34+D.fd+dist*.45,u)]),hz:HZ,lv:{jaw:u,curl:.3,wr:.5,spr:1,tr:1,k:26}});utL.position.set(pl.x+fwX()*.06,1.36,pl.z+fwZ()*.06);utL.intensity=o.li===undefined?.23:o.li;dimMe();}
const dimMe=()=>{for(const l of lamps)l.intensity*=.16;};
function jpDraw(){const o=jp.on,rs=[jpG.c,jpG.r],p=FE.p;if(jpG.g)jpG.g.visible=false;for(const r of rs)if(r)r.g.visible=false;if(!playing||!jpG.ok)return;const C=jpG.c,cD=RIG[CAST],sh=calm?0:1;
 if(FE.cam&&view==='cam'&&C.ok){const t=FE.cam.t,u=ease(t/1.7),l=ease((t-2.1)/.12),G=C,d=mix(.5,.2,l),h=hOf(cD),q=camera.quaternion;G.g.scale.setScalar(1);G.g.quaternion.copy(q);const loc=new THREE.Vector3(.04*Math.sin(t*2),-(h+cD.hc)-mix(.5,.0,u),-(d+cD.fd)).applyQuaternion(q);G.g.position.copy(camera.position).add(loc);fig(G,cD,{H:[0,h,0],hr:[.12*(1-l),0,.25*Math.sin(t*1.4)+sh*l*Math.sin(T*33)*.12],lv:{jaw:.15+.85*l,k:20,tr:l}});utL.position.copy(camera.position);utL.intensity=.12;return;}
 const cf=view==='god'?-1:flo(camera.position.z);
 if(p&&C.ok&&view==='walk'){const q=p.k==='stand'?p:p.k==='flick'&&p.g&&p.t>1.5&&p.t<1.72?p.g:null;if(q){const G=C;G.g.scale.setScalar(1);G.g.position.set(q.x,0,q.z);G.g.rotation.set(0,faceMe(q.x,q.z),0);fig(G,cD,{hr:[.18,0,.28],lv:{curl:.3}});}}
 if(!o||cf>=0&&flo(o.z)!==cf)return;const k=o.k,s=o.s||0,x=o.x+Math.sin(o.yaw)*s,z=o.z+Math.cos(o.yaw)*s,put=(G,x,z,y)=>{G.g.scale.setScalar(1);G.g.position.set(x,0,z);G.g.rotation.set(0,y,0);},snapU2=(t,d=.13)=>1-Math.pow(1-clamp(t/d,0,1),3);
 if(k==='daruma'&&jpG.b){jpG.g.visible=true;jpG.g.position.set(x,.69+Math.abs(Math.sin(s*2.3))*.05,z);jpG.g.rotation.y=o.yaw;jpG.b.rotation.set((s-(o.L-1.5))/.68,0,.12*Math.sin(s*1.3));}
 if(k==='gurney'){jpG.g.visible=true;jpG.g.position.set(x,0,z);jpG.g.rotation.set(0,o.yaw+.05*Math.sin(s*3),.015*Math.sin(s*19));const e=Math.hypot(pl.x-x,pl.z-z);o.up=Math.max(o.up||0,ease((4.4-e)/1.7));if(C.ok){const u=o.up,l=mix(-1.5,.38,u);put(C,x,z,o.yaw);C.g.rotation.copy(jpG.g.rotation);const y=.93+Math.cos(l)*cD.nk,zz=-.12+Math.sin(l)*cD.nk;fig(C,cD,{lean:l,H:[0,y,zz],hr:[mix(-1.45,-.1,u),sh*Math.sin(T*19)*.1*u,sh*Math.sin(T*23)*.16*u+.3*u],hands:[-1,1].map((q,i)=>[q*mix(.24,.3,u),mix(.86,1.35,u)+.05*Math.sin(T*21+i)*u,mix(-.1,.75,u)]),hz:u>.3?HZ:FZ,feet:[-1,1].map(q=>[q*.12,.92,-.12+cD.t+cD.s-.03]),lv:{jaw:.3+.7*u,curl:.3,tr:u,k:14}});}}
 if(k==='jintai'&&jpG.r.ok){const G=jpG.r,a=s*3.1;put(G,x,z,o.yaw);fig(G,RIG.jintai2,{lean:.25,roll:Math.sin(a)*.07,H:[0,hOf(RIG.jintai2)-.05+Math.abs(Math.sin(a))*.05,.17],hr:[-.1,Math.sin(a*2)*.08,Math.sin(a)*.14],hands:[0,1].map(i=>[(i?1:-1)*.27,1.02+Math.sin(a+i*Math.PI)*.18,.12-Math.sin(a+i*Math.PI)*.42]),ph:a,mv:1,str:.5,lift:.3,lv:{jaw:.6,curl:.1,tr:.5}});}
 if(k==='crawl'&&C.ok){const a=s*3.4,hit=o.hit?ease((o.t-o.ht)/.14):0;if(o.hit){lunge(C,cD,hit,.2,{from:1.1,tilt:.5});}else{put(C,x,z,o.yaw);fig(C,cD,{lean:1.36,roll:.16*Math.sin(a),H:[Math.sin(a)*.09,.62+.05*Math.sin(a*2),.5],hr:[-.32,sh*Math.sin(T*21)*.14,.55*Math.sin(a*.5)],hands:[0,1].map(i=>[(i?1:-1)*(.34+.05*Math.sin(a)),.07+Math.max(0,Math.cos(a+i*Math.PI))*.22,.78+Math.sin(a+i*Math.PI)*.34]),hz:new THREE.Vector3(0,-1,.1),ph:a,mv:1,str:.4,lift:.2,wide:2.6,lv:{jaw:.7,curl:.15,spr:1.4,tr:1}});}}
 if(k==='glass'&&C.ok){const t=o.t,w=Math.max(ease((t-.33)/.05)*(1-.5*ease((t-.47)/.12)),ease((t-.76)/.05))*(1-ease((t-2.1)/.6));if(t>.28){const b=mix(.75,.03,w);put(C,o.x-Math.sin(o.yaw)*b,o.z-Math.cos(o.yaw)*b,o.yaw);fig(C,cD,{lean:.12,H:[sh*Math.sin(T*31)*.01*w,hOf(cD)+.08,.03],hr:[-.05,w*clamp((d=>Math.atan2(Math.sin(d),Math.cos(d)))(faceMe(o.x,o.z)-o.yaw),-1,1),.3*w],hands:[-1,1].map((q,i)=>[q*.3,1.32+.12*i,mix(.1,.2,w)]),hz:FZ,lv:{jaw:.3+.7*w,curl:.02,spr:1.5,wr:1.2,k:20}});}}
 if(k==='ichi'&&jpG.r.ok){const G=jpG.r,D=RIG.ichi2;if(!o.h1){put(G,o.x,o.z,faceMe(o.x,o.z)+Math.PI);const u=ease((o.t-.25)/.75);fig(G,D,{hr:[0,Math.PI*.97*u,.1*u],lv:{jaw:.0,curl:.4}});}else if(o.mine){const u=snapU2(o.t);lunge(G,D,u,.15,{from:2.4,tilt:.25,li:.2});G.g.scale.setScalar(1);}}
 if(k==='behind'&&C.ok){if(o.h1)lunge(C,cD,snapU2(o.t),.2,{from:.85});else{put(C,o.x,o.z,faceMe(o.x,o.z));fig(C,cD,{hr:[.12,0,.35],lv:{curl:.3}});}}
 if(k==='blink'&&C.ok){if(o.h1)lunge(C,cD,snapU2(o.t-o.t0),.17,{from:1.2,tilt:.55});else if(o.st>=0){put(C,o.x,o.z,faceMe(o.x,o.z));const n=o.st;fig(C,cD,{lean:.12*n,H:[0,hOf(cD)-.03*n,.05+.09*n],hr:[.15-.08*n,0,[.0,.45,-.6][n]||0],hands:[-1,1].map(q=>[q*.27,[cD.by-.08,cD.by+.05,1.3][n],[.06,.2,.55][n]]),hz:n>1?HZ:FZ,lv:{jaw:n*.45,curl:.25,k:60}});}}
 if(k==='weep'&&C.ok){if(o.h2)lunge(C,cD,snapU2(o.t-o.t0-.62),.19,{from:1.6});else{const u=o.h1?ease((o.t-o.t0)/.28):0,b=.03*Math.sin(T*5.2)*(1-u);put(C,o.x,o.z,(o.fy??(o.fy=o.yaw+Math.PI)));fig(C,cD,{lean:.5,H:[0,hOf(cD)-.62+b,.3],hr:[.5*(1-u),Math.PI*.96*u,.2*u],hands:[-1,1].map(q=>[q*.09,hOf(cD)-.62+.0+b,.3+cD.fd+.08]),hz:new THREE.Vector3(0,0,-1),lv:{jaw:u*.6,curl:.3}});}}
 if(k==='door'&&C.ok&&o.t>.1){if(o.h1)lunge(C,cD,snapU2(o.t-o.t0),.2,{from:Math.max(.7,o.d-.4)});else{put(C,o.x,o.z,o.yaw);fig(C,cD,{hr:[.1,0,.4]});}}
 if(k==='drop'&&C.ok&&o.h1){const u=snapU2(o.t-o.t0,.17),h=hOf(cD),y=1.5+h+cD.hc+(1-u)*1.1,d=.27+cD.fd;C.g.scale.setScalar(1);C.g.position.set(pl.x+fwX()*d,y+sh*Math.sin(T*37)*.014,pl.z+fwZ()*d);C.g.rotation.set(0,pl.yaw,Math.PI+sh*Math.sin(T*23)*.07);fig(C,cD,{hr:[0,sh*Math.sin(T*31)*.12,sh*Math.sin(T*27)*.12],hands:[-1,1].map((q,i)=>[q*.34,h+.42+.04*Math.sin(T*29+i),.16]),lv:{jaw:1,curl:.2,spr:1.2,tr:1,k:26}});utL.position.set(pl.x,1.45,pl.z);utL.intensity=.24;dimMe();}}

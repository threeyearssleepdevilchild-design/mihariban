s=open('/home/claude/mihariban/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r('<title>ミハリバン</title>','<title>ミハリバン 画質テスト</title>')
r('\n#scan{','\n#grain{position:fixed;inset:0;pointer-events:none;display:none;background:radial-gradient(ellipse at center,transparent 55%,rgba(0,0,0,.45))}body.hd #grain{display:block}body.hd #c{image-rendering:auto}\n#fps{position:fixed;right:10px;top:calc(8px + env(safe-area-inset-top));font-size:12px;color:#cfcabf;background:rgba(0,0,0,.6);padding:1px 8px;border-radius:5px;pointer-events:none;font-variant-numeric:tabular-nums}\n#scan{')
r('<div id="scan"></div>','<div id="grain"></div><div id="scan"></div><div id="fps"></div>')
r('<button id="bSens">感度：中</button>','<button id="bSens">感度：中</button><button data-q></button>')
r('<button id="multi" class="big" hidden>','<button data-q></button><button id="multi" class="big" hidden>')
r("renderer.setPixelRatio(1);renderer.setSize(Math.max(1,w/px|0),Math.max(1,h/px|0),false);","renderer.setPixelRatio(1);const q=hd?1/(clamp(devicePixelRatio||1,1.4,1.6)*(view==='cam'?0.6:1)*auto):px;renderer.setSize(Math.max(1,w/q|0),Math.max(1,h/q|0),false);")
r("snapU.value=Math.max(60,h/px/2.2);","snapU.value=hd?30000:Math.max(60,h/px/2.2);")
r("function resize(){","let hd=true,auto=1;function resize(){")
r("const clock=new THREE.Clock();\n",r'''// ===== しっかり3D =====
const mix=(a,b,t)=>a+(b-a)*t;
function cv(n,f){const c=document.createElement('canvas');c.width=c.height=n;f(c.getContext('2d'),n);return c;}
// もやもやしたムラ（小さな乱数の絵を引き伸ばして重ねる）
function blot(g,n,col,al,steps){for(const k of steps){const t=cv(k,(q)=>{const d=q.createImageData(k,k);for(let i=0;i<k*k;i++){d.data[i*4]=col[0];d.data[i*4+1]=col[1];d.data[i*4+2]=col[2];d.data[i*4+3]=Math.random()*255;}q.putImageData(d,0,0);});g.globalAlpha=al/steps.length;g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(t,0,0,n,n);}g.globalAlpha=1;}
function crack(g,x,y,len,col){g.strokeStyle=col;g.lineWidth=1.2;g.beginPath();g.moveTo(x,y);let a=Math.random()*6.3;for(let i=0;i<len;i++){a+=(Math.random()-.5)*1.1;x+=Math.cos(a)*7;y+=Math.sin(a)*7;g.lineTo(x,y);}g.stroke();}
function tx(c,srgb,rep=true){const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;if(rep)t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t;}
function pair(n,f){return{map:tx(cv(n,(g,k)=>f(g,k,false)),true),bump:tx(cv(n,(g,k)=>f(g,k,true)),false)};}
const drips=[...Array(9)].map(()=>[Math.random(),Math.random()*.25+.1,Math.random()*.35+.1]);
const TX={
 wall:pair(512,(g,n,b)=>{const y=n*.62;g.fillStyle=b?'#888':'#9b937f';g.fillRect(0,0,n,n);blot(g,n,b?[0,0,0]:[70,62,44],b?.35:.7,[6,14,40,128]);
  if(!b){for(const[x,w,h]of drips){const q=g.createLinearGradient(0,0,0,n*h*2);q.addColorStop(0,'rgba(52,40,22,.55)');q.addColorStop(1,'rgba(52,40,22,0)');g.fillStyle=q;g.fillRect(x*n,0,w*n*.16,n*h*2);}}
  for(const[x,,h]of drips.slice(0,4))crack(g,x*n,h*n,16,b?'#222':'rgba(40,32,20,.75)');
  for(let i=0;i<8;i++){const x=i*n/8;g.fillStyle=b?'#a0a0a0':['#54402a','#4b3825','#5a452e','#463422'][i%4];g.fillRect(x,y,n/8,n-y);g.fillStyle=b?'#111':'#1c130b';g.fillRect(x,y,2.5,n-y);g.globalAlpha=.3;for(let j=0;j<26;j++){g.fillStyle=b?(j%2?'#666':'#ccc'):(j%2?'#2c1e12':'#7a5f40');g.fillRect(x+3+Math.random()*(n/8-4),y+Math.random()*60,1,n);}g.globalAlpha=1;}
  g.fillStyle=b?'#fff':'#5f4a31';g.fillRect(0,y-9,n,12);g.fillStyle=b?'#000':'#19110a';g.fillRect(0,y+3,n,3);}),
 floor:pair(512,(g,n,b)=>{const k=n/4;for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=b?'#aaa':(i+j)%2?'#5b5c52':'#6e6a5c';g.fillRect(i*k,j*k,k,k);}blot(g,n,b?[60,60,60]:[26,22,14],b?.3:.85,[5,16,60,200]);
  g.strokeStyle=b?'#000':'#1d1b15';g.lineWidth=3;for(let i=0;i<=4;i++){g.beginPath();g.moveTo(i*k,0);g.lineTo(i*k,n);g.moveTo(0,i*k);g.lineTo(n,i*k);g.stroke();}for(let i=0;i<5;i++)crack(g,Math.random()*n,Math.random()*n,14,b?'#000':'rgba(15,12,8,.8)');}),
 ceil:pair(512,(g,n,b)=>{g.fillStyle=b?'#aaa':'#8c897d';g.fillRect(0,0,n,n);blot(g,n,b?[0,0,0]:[62,46,22],b?.15:.75,[4,9,30]);g.fillStyle=b?'#000':'rgba(30,28,22,.7)';for(let i=0;i<900;i++){g.beginPath();g.arc(Math.random()*n,Math.random()*n,1+Math.random()*1.6,0,7);g.fill();}g.lineWidth=4;g.strokeStyle=b?'#111':'#3b3930';g.strokeRect(0,0,n/2,n/2);g.strokeRect(n/2,n/2,n/2,n/2);g.strokeRect(0,0,n,n);}),
 wood:pair(256,(g,n,b)=>{g.fillStyle=b?'#888':'#b9a07c';g.fillRect(0,0,n,n);for(let i=0;i<220;i++){g.globalAlpha=.28;g.fillStyle=b?(i%2?'#333':'#ddd'):(i%2?'#5e4428':'#d8c19c');g.fillRect(Math.random()*n,0,1+Math.random()*2,n);}g.globalAlpha=1;blot(g,n,b?[0,0,0]:[40,26,12],.5,[4,20]);}),
 metal:pair(256,(g,n,b)=>{g.fillStyle=b?'#888':'#cfd2cf';g.fillRect(0,0,n,n);blot(g,n,b?[0,0,0]:[92,56,26],b?.25:.6,[5,18,70]);}),
 cloth:pair(512,(g,n,b)=>{g.fillStyle=b?'#888':'#d6d5c9';g.fillRect(0,0,n,n);g.globalAlpha=.16;for(let i=0;i<n;i+=2){g.fillStyle=b?'#000':'#77756a';g.fillRect(i,0,1,n);g.fillRect(0,i,n,1);}g.globalAlpha=1;blot(g,n,b?[0,0,0]:[104,92,66],b?.35:.75,[5,12,36]);
  if(!b){const q=g.createLinearGradient(0,n*.5,0,n);q.addColorStop(0,'rgba(58,34,18,0)');q.addColorStop(1,'rgba(44,22,12,.9)');g.fillStyle=q;g.fillRect(0,n*.5,n,n*.5);}}),
 skin:pair(512,(g,n,b)=>{g.fillStyle=b?'#888':'#cfc8ba';g.fillRect(0,0,n,n);blot(g,n,b?[0,0,0]:[78,66,84],b?.6:.8,[6,11,24,64]);blot(g,n,b?[255,255,255]:[70,82,66],b?.2:.5,[9,40,180]);for(let i=0;i<46;i++)crack(g,Math.random()*n,Math.random()*n,22,b?'#ddd':'rgba(52,34,66,.6)');})
};
const std=(o)=>psx(new THREE.MeshStandardMaterial(o));
const eyeT=tx(cv(256,(g,n)=>{g.fillStyle='#e6dcc4';g.fillRect(0,0,n,n);for(let i=0;i<60;i++)crack(g,Math.random()*n,Math.random()*n,9,'rgba(150,30,22,.55)');}),true);
function hiMat(m,k){const lo=m.material;if(lo.isMeshBasicMaterial)return lo;const o={color:lo.color.clone(),side:lo.side,roughness:.8,metalness:0};let t=null;
 if(lo.map===wallT){t=TX.wall;o.bumpScale=2.2;o.roughness=.82;}else if(lo.map===floorT){t=TX.floor;o.bumpScale=1.4;o.roughness=.42;}else if(lo.map===ceilT){t=TX.ceil;o.bumpScale=2;o.roughness=.95;}
 else if(k==='cloth'){t=TX.cloth;o.color.set(0xb3aea0);o.bumpScale=1.4;o.roughness=.95;}else if(k==='skin'){t=TX.skin;o.color.set(m===skull?0xbdbdb8:0xb4b3ae);o.bumpScale=m===skull?3.4:2.2;o.roughness=.42;}else if(k==='sock'){o.color.set(0x1d0b0a);o.roughness=.3;}
 else if(k==='eye'){o.map=eyeT;o.color.set(0xc9b89a);o.roughness=.06;}else if(k==='wet'){o.roughness=.12;}
 else if(k==='body'){o.roughness=.9;}else if(lo===grayM||lo.color.getHex()===0x8a8f8c||lo.color.getHex()===0x2f4a4a||lo.color.getHex()===0xb03a2e){t=TX.metal;o.bumpScale=.6;o.roughness=.5;o.metalness=.45;}else{t=TX.wood;o.bumpScale=1;o.roughness=.62;o.color.multiplyScalar(1.25);}
 if(t){o.map=t.map;o.bumpMap=t.bump;}return std(o);}
// 怪異と人を、なめらかな形に作り直す
function hiGeo(m){const g=m.geometry,p=g.parameters||{};
 if(m===robe){const q=new THREE.CylinderGeometry(.16,.40,1.6,96,36,true);q.translate(0,.82,0);const v=q.attributes.position;for(let i=0;i<v.count;i++){const x=v.getX(i),y=v.getY(i),z=v.getZ(i),a=Math.atan2(z,x),t=clamp((1.62-y)/1.6,0,1);const f=1+.13*t*Math.sin(a*8+Math.sin(y*3.1)*.9)+.05*t*Math.sin(a*19+y*5)+.03*Math.sin(y*16+a*3)*(1-t);let ny=y;if(y<.08)ny+=.05+.05*Math.sin(a*5)+.035*Math.sin(a*13);v.setXYZ(i,x*f,ny,z*f*.92);}q.computeVertexNormals();return[q,'cloth'];}
 if(m===yoke){const q=new THREE.SphereGeometry(.2,32,20);q.scale(1.05,.55,.85);return[q,'cloth'];}
 if(m===skull){const q=new THREE.SphereGeometry(.17,56,44),v=q.attributes.position;for(let i=0;i<v.count;i++){let x=v.getX(i),y=v.getY(i),z=v.getZ(i);if(y<-.02)x*=mix(1,.68,clamp((-.02-y)/.13,0,1));let d=0;if(z>0)for(const e of eyes){const ex=e.e.position.x/.85,ey=e.e.position.y/1.2,w=Math.hypot(x-ex,y-ey);d+=.042*Math.exp(-w*w/.0008);}if(z>0){const w=Math.hypot(x*1.7,y+.1);d+=.022*Math.exp(-w*w/.0016);}{const w=Math.hypot((Math.abs(x)-.085)*1.2,y+.045);d+=.026*Math.exp(-w*w/.0012);}z-=Math.min(d,.05);x*=1-.1*Math.exp(-((y+.03)**2)/.0016);x+=.004*Math.sin(y*60);v.setXYZ(i,x,y,z);}q.computeVertexNormals();return[q,'skin'];}
 if(g.type==='CylinderGeometry'&&p.height===1){const R=p.radiusBottom*.82,pts=[];for(let i=0;i<=22;i++){const t=i/22;pts.push(new THREE.Vector2(R*(1.16-.42*Math.sin(t*Math.PI)*.9+(t<.08||t>.92?.16:0)+.05*Math.sin(t*22)),t));}return[new THREE.LatheGeometry(pts,16),'skin'];}
 if(g.type==='BoxGeometry'){if(p.width===.09&&p.height===.1){const q=new THREE.SphereGeometry(1,24,16),v=q.attributes.position,f=(x,e)=>Math.sign(x)*Math.abs(x)**e;for(let i=0;i<v.count;i++){const y=f(v.getY(i),.6);v.setXYZ(i,f(v.getX(i),.6)*mix(.028,.045,(y+1)/2),y*.056,v.getZ(i)*.014);}q.computeVertexNormals();return[q,'skin'];}
  if(p.width<.016&&p.height>.1){const h=p.height,q=new THREE.CapsuleGeometry(p.width*.62,h*.94,5,10),v=q.attributes.position;for(let i=0;i<v.count;i++){const t=clamp(v.getY(i)/h+.5,0,1),k=(p.width<.013?mix(1.05,.55,t):1)*(1+.22*Math.exp(-((t-.02)**2)/.004));v.setX(i,v.getX(i)*k);v.setZ(i,v.getZ(i)*k);}q.computeVertexNormals();return[q,'skin'];}
  if(m===mouthIn){const q=new THREE.SphereGeometry(.03,20,16);q.scale(.8,1.85,.5);return[q,'wet'];}
  if(p.width===.007){const q=new THREE.ConeGeometry(.005,.026,8);q.rotateX(Math.PI);return[q,'wet'];}}
 if(g.type==='SphereGeometry'){const q=new THREE.SphereGeometry(p.radius,28,20);return[q,m.material.color.getHex()===0xfbf6e8?'eye':m.material.color.getHex()===0x3a1f1a?'sock':'wet'];}
 return null;}
const swaps=[],hdOnly=new THREE.Group();scene.add(hdOnly);
{ // 飾り：幅木、扉の枠、掲示物、配管
 const frameM=lam(0x4d3a26),pipeM=lam(0x8a8f8c),paper=['#cdbf98','#b9b8a4','#c9a88a'];
 for(const d of DOORS)for(const sd of[-1,1]){const z=d.z+sd*.1;for(const x of[-.6,.6])box(.1,2.12,.06,d.x+x,1.06,z,frameM,false,hdOnly);box(1.3,.1,.06,d.x,2.1,z,frameM,false,hdOnly);}
 for(const[x1,x2,z]of[[0,3.4,.1],[4.6,10.4,.1],[11.6,16.4,.1],[17.6,20,.1],[0,9.4,2.5],[10.6,15.1,2.5],[16.3,20,2.5]])box(x2-x1,.12,.03,(x1+x2)/2,.06,z,frameM,false,hdOnly);
 const pg=new THREE.CylinderGeometry(.05,.05,20,14);pg.rotateZ(Math.PI/2);const pm=new THREE.Mesh(pg,pipeM);pm.position.set(10,2.42,.2);hdOnly.add(pm);
 [[2,.092,0],[7.4,.092,0],[13.8,.092,0],[8.2,2.508,1],[18.3,2.508,1]].forEach(([x,z,f],i)=>{const t=tx(cv(256,(g,n)=>{g.fillStyle=paper[i%3];g.fillRect(0,0,n,n);blot(g,n,[70,50,24],.7,[4,16]);g.fillStyle='#2c2620';g.font='bold 40px sans-serif';g.textAlign='center';g.fillText(['料理教室','お知らせ','戸締り確認','避難経路','利用時間'][i],n/2,56);for(let j=0;j<7;j++)g.fillRect(28,90+j*21,120+Math.random()*80,5);}),true,false);
  const m=new THREE.Mesh(new THREE.PlaneGeometry(.42,.56),std({map:t,roughness:.95}));m.position.set(x,1.5,z);m.rotation.set(0,f?Math.PI:0,(i%2?.05:-.04));m.userData.keep=1;hdOnly.add(m);});}
scene.traverse(m=>{if(!m.isMesh||m.userData.keep)return;let g=m.geometry,k='';let q=m,inMon=false,inBody=false;while(q){if(q===mon)inMon=true;if(bodies.includes(q))inBody=true;q=q.parent;}
 if(inMon){const h=hiGeo(m);if(h){g=h[0];k=h[1];}}else if(inBody){const p=g.parameters;k='body';if(p.height>.2&&p.width>.1){g=p.width===.2?new THREE.SphereGeometry(.13,20,16):new THREE.CapsuleGeometry(p.width*.45,p.height-p.width*.6,6,16);}}
 swaps.push({m,lo:[m.geometry,m.material],hi:[g,hiMat(m,k)]});});
const dustN=140,dustG=new THREE.BufferGeometry();dustG.setAttribute('position',new THREE.BufferAttribute(new Float32Array(dustN*3).map(()=>(Math.random()-.5)*4),3));
const dust=new THREE.Points(dustG,new THREE.PointsMaterial({color:0xffe6bd,size:.008,transparent:true,opacity:.35,depthWrite:false}));dust.frustumCulled=false;scene.add(dust);
for(const l of lamps){l.shadow.mapSize.set(1024,1024);l.shadow.camera.near=.12;l.shadow.camera.far=14;l.shadow.bias=-.0012;l.shadow.normalBias=.02;l.shadow.radius=3;}
renderer.shadowMap.type=THREE.PCFSoftShadowMap;
function setQ(v){hd=v;document.body.classList.toggle('hd',v);for(const o of swaps){[o.m.geometry,o.m.material]=v?o.hi:o.lo;o.m.castShadow=v&&!o.m.material.isMeshBasicMaterial&&o.m.parent!==ceils;o.m.receiveShadow=v;}apron.visible=!v;hdOnly.visible=dust.visible=v;renderer.shadowMap.enabled=v;renderer.toneMapping=v?THREE.ACESFilmicToneMapping:THREE.NoToneMapping;renderer.toneMappingExposure=1.35;for(const l of lamps){l.penumbra=v?.75:.55;l.angle=v?.56:.52;}scene.traverse(m=>{if(m.material&&m.material.isMaterial)m.material.needsUpdate=true;});auto=1;slow=0;document.querySelectorAll('[data-q]').forEach(b=>b.textContent='画質：'+(v?'しっかり3D':'レトロ（今の版）'));resize();}
let slow=0,fT=0,fN=0;document.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>{b.blur();setQ(!hd);});
function hdFrame(dt,raw){fT+=raw;fN++;if(fT>.6){const f=fN/fT;$('fps').textContent=Math.round(f)+' fps'+(hd&&auto<1?'（解像度を自動で調整中）':'');fT=0;fN=0;if(hd&&f<38){if(++slow>=3&&auto>.55){auto=Math.max(.55,auto-.15);slow=0;resize();}}else slow=0;}
 if(!hd)return;const v=dustG.attributes.position;for(let i=0;i<dustN;i++){v.setY(i,v.getY(i)-dt*.03);if(v.getY(i)<-1.4)v.setY(i,1.2);v.setX(i,v.getX(i)+Math.sin(T*.5+i)*dt*.02);}v.needsUpdate=true;dust.visible=view==='walk';dust.position.set(pl.x,1.4,pl.z);
 lamps.forEach((l,i)=>{const mine=view==='walk'&&l.intensity>0&&W.crew[i]===ME();if(l.castShadow!==mine)l.castShadow=mine;if(mine){const c=Math.cos(pl.yaw),s1=Math.sin(pl.yaw);l.position.x+=c*.2;l.position.z-=s1*.2;l.position.y-=.12;l.intensity*=enc?1.15:1.5;}});
 amb.intensity*=view==='walk'?1.25:1.5;}
const clock=new THREE.Clock();
''')
r("const dt=Math.min(clock.getDelta(),0.05);netTick(dt);if(playing)update(dt);draw();","const raw=clock.getDelta(),dt=Math.min(raw,0.05);netTick(dt);if(playing)update(dt);draw();hdFrame(dt,raw);")
r("ui();pose(0.01);tick();","ui();pose(0.01);setQ(true);tick();")
r("window.proto={","window.proto={setQ,hdFrame,render(){hdFrame(.01,.01);renderer.render(scene,camera)},")
open('/home/claude/mihariban/hd.html','w').write(s)

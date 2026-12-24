// ===== マップ：x=東、z=南。2階は同じ平面の北側（z が ZO だけ小さい場所）に置き、階段とはしごで行き来する =====
const H=2.6,TH=0.16,ZO=-18,Z2=ZO+2.6;
const ROOMS={
 corr:{n:'1階廊下',r:[0,0,24,2.6]},hall:{n:'大ホール',r:[0,-7,8,0]},office:{n:'事務室',r:[8,-5,14,0]},store:{n:'倉庫',r:[14,-5,20,0]},st1:{n:'階段',r:[20,-5,24,0]},
 wa:{n:'和室',r:[.6,2.6,6.4,7.2]},entry:{n:'玄関ホール',r:[7,2.6,13,7.2]},kitchen:{n:'給湯室',r:[14,2.6,17.5,6.6]},wc:{n:'トイレ',r:[18.4,2.6,22.4,6.6]},
 corr2:{n:'2階廊下',r:[0,ZO,24,Z2]},gal:{n:'ギャラリー',r:[0,ZO-7,8,ZO]},lib:{n:'図書室',r:[8,ZO-5,14,ZO]},mb:{n:'会議室B',r:[14,ZO-5,20,ZO]},st2:{n:'階段',r:[20,ZO-5,24,ZO]},
 mu:{n:'音楽室',r:[.6,Z2,6.4,ZO+7.2]},ma:{n:'会議室A',r:[7,Z2,13,ZO+7.2]},sto:{n:'物置',r:[16.4,Z2,20.4,ZO+6.4]}
};
const flo=z=>z<-9?1:0,hub=k=>flo(ROOMS[k].r[1])?'corr2':'corr';
const roomAt=(x,z)=>{for(const k in ROOMS){const r=ROOMS[k].r;if(x>=r[0]&&x<=r[2]&&z>=r[1]&&z<=r[3])return k;}return flo(z)?'corr2':'corr';};
const DOORS=[{room:'hall',x:4,z:0},{room:'office',x:11,z:0},{room:'store',x:17,z:0,lk:'key'},{room:'entry',x:10,z:2.6},{room:'kitchen',x:15.7,z:2.6,lk:'lev'},{room:'st1',x:22,z:0},{room:'wa',x:3.5,z:2.6},{room:'wc',x:20.4,z:2.6},
 {room:'gal',x:4,z:ZO},{room:'lib',x:11,z:ZO},{room:'mb',x:17,z:ZO},{room:'st2',x:22,z:ZO},{room:'mu',x:3.5,z:Z2,lk:'sw'},{room:'ma',x:10,z:Z2},{room:'sto',x:18.4,z:Z2}];
const DR={};DOORS.forEach((d,i)=>{d.i=i;d.n=d.z===0||d.z===ZO;DR[d.room]=d;});
// 階をつなぐ場所
const LINKS=[{a:'st1',ax:22,az:-3.1,b:'st2',bx:22,bz:ZO-3.1,t:2.6},{a:'hall',ax:.75,az:-1.3,b:'gal',bx:.75,bz:ZO-1.3,t:3.2}];
const solids=[[],[]],thin=[[],[]],ceils=new THREE.Group(),FL=[new THREE.Group(),new THREE.Group()];scene.add(ceils,...FL);let PAR=FL[0];
function box(w,h,d,x,y,z,mat,solid,parent=PAR){const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat);m.position.set(x,y,z);parent.add(m);if(solid){const b=[x-w/2,z-d/2,x+w/2,z+d/2],f=flo(z);solids[f].push(b);if(Math.min(w,d)<=TH+.001&&h>2)thin[f].push(b);}return m;}
const wallM=lam(0xffffff,{map:wallT}),doorM=lam(0x4a3424),woodM=lam(0x6b4f35),grayM=lam(0x7d8280),signM=lam(0xc9c2a8);
function wallBox(x1,z1,x2,z2){const w=Math.max(x2-x1,TH),d=Math.max(z2-z1,TH);const m=box(w,H,d,(x1+x2)/2,H/2,(z1+z2)/2,wallM,true),uv=m.geometry.attributes.uv,L=Math.max(w,d)/2;for(let i=0;i<uv.count;i++)uv.setX(i,uv.getX(i)*L);}
function wallX(z,x1,x2){const ds=DOORS.filter(d=>d.z===z&&d.x>x1&&d.x<x2).sort((a,b)=>a.x-b.x);let x=x1;for(const d of ds){wallBox(x,z,d.x-0.55,z);box(1.1,H-2.05,TH,d.x,(H+2.05)/2,z,wallM);x=d.x+0.55;}wallBox(x,z,x2,z);}
wallX(0,0,24);wallX(2.6,0,24);wallX(-7,0,8);wallX(-5,8,24);wallX(7.2,.6,6.4);wallX(7.2,7,13);wallX(6.6,14,17.5);wallX(6.6,18.4,22.4);
for(const[x,a,b]of[[0,-7,2.6],[24,-5,2.6],[8,-7,0],[14,-5,0],[20,-5,0],[.6,2.6,7.2],[6.4,2.6,7.2],[7,2.6,7.2],[13,2.6,7.2],[14,2.6,6.6],[17.5,2.6,6.6],[18.4,2.6,6.6],[22.4,2.6,6.6]])wallBox(x,a,x,b);
PAR=FL[1];
wallX(ZO,0,24);wallX(Z2,0,24);wallX(ZO-7,0,8);wallX(ZO-5,8,24);wallX(ZO+7.2,.6,6.4);wallX(ZO+7.2,7,13);wallX(ZO+6.4,16.4,20.4);
for(const[x,a,b]of[[0,-7,2.6],[24,-5,2.6],[8,-7,0],[14,-5,0],[20,-5,0],[.6,2.6,7.2],[6.4,2.6,7.2],[7,2.6,7.2],[13,2.6,7.2],[16.4,2.6,6.4],[20.4,2.6,6.4]])wallBox(x,ZO+a,x,ZO+b);
const tint={kitchen:0xd8d8d0,wc:0xc9d6d6,lib:0xe0c9a8,mu:0xc9b08c,hall:0xe6d2ac,gal:0xe6d2ac};
function plane(a,b,c,d,y,up,map,col=0xffffff){const w=c-a,l=d-b,g=new THREE.PlaneGeometry(w,l),uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*w/2,uv.getY(i)*l/2);const m=new THREE.Mesh(g,lam(col,{map}));m.rotation.x=up?Math.PI/2:-Math.PI/2;m.position.set((a+c)/2,y,(b+d)/2);(up?ceils:FL[flo((b+d)/2)]).add(m);return m;}
for(const k in ROOMS){const[a,b,c,d]=ROOMS[k].r;plane(a,b,c,d,H,1,ceilT);if(k==='gal')continue;plane(a,b,c,d,0,0,k==='wa'?tatT:floorT,tint[k]);}
// ギャラリー：真ん中が吹き抜け。下にホールの床が見える
const VOID=[2.2,ZO-5.6,6.6,ZO-1.9];{const[a,b,c,d]=VOID,r=ROOMS.gal.r,t=tint.gal;plane(r[0],r[1],r[2],b,0,0,floorT,t);plane(r[0],d,r[2],r[3],0,0,floorT,t);plane(r[0],b,a,d,0,0,floorT,t);plane(c,b,r[2],d,0,0,floorT,t);
 plane(a-1,b-1,c+1,d+1,-2.9,0,floorT,0x8a8070);solids[1].push(VOID);for(const y of[.55,1.0]){box(c-a,.05,.05,(a+c)/2,y,b,grayM);box(c-a,.05,.05,(a+c)/2,y,d,grayM);box(.05,.05,d-b,a,y,(b+d)/2,grayM);box(.05,.05,d-b,c,y,(b+d)/2,grayM);}
 for(let i=0;i<=8;i++){const x=a+(c-a)*i/8;for(const z of[b,d])box(.04,1,.04,x,.5,z,grayM);}for(let i=1;i<7;i++){const z=b+(d-b)*i/7;for(const x of[a,c])box(.04,1,.04,x,.5,z,grayM);}
 for(const[w,h,l,x,z]of[[c-a+2,2.9,.1,(a+c)/2,b-1],[c-a+2,2.9,.1,(a+c)/2,d+1],[.1,2.9,d-b+2,a-1,(b+d)/2],[.1,2.9,d-b+2,c+1,(b+d)/2]])box(w,h,l,x,-1.45,z,wallM);
 for(let i=0;i<6;i++)box(.45,.06,.45,a+.6+(i%3)*1.4,-2.45,b+1+(i/3|0)*1.5,grayM);}
function sign(t,x,y,z,ry,w=.62,h=.17){const c=document.createElement('canvas');c.width=256;c.height=70;const g=c.getContext('2d');g.fillStyle='#d2cab0';g.fillRect(0,0,256,70);g.fillStyle='#1d1a14';g.font='bold 42px "Hiragino Sans","Noto Sans JP",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,128,37,240);const x2=new THREE.CanvasTexture(c);x2.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),lam(0xffffff,{map:x2}));m.position.set(x,y,z);m.rotation.y=ry;m.userData.keep=1;PAR.add(m);return m;}
for(const d of DOORS){PAR=FL[flo(d.z)];d.open=false;d.a=0;d.g=new THREE.Group();d.g.position.set(d.x-0.53,0,d.z);box(1.06,2.04,0.06,0.53,1.02,0,d.lk==='lev'?grayM:doorM,false,d.g);box(0.06,0.06,0.16,0.95,1,0,signM,false,d.g);if(d.lk==='lev')for(let i=1;i<8;i++)box(1.06,.02,.08,.53,i*.25,0,lam(0x565b58),false,d.g);PAR.add(d.g);d.box=[d.x-0.55,d.z-0.08,d.x+0.55,d.z+0.08];const s=d.n?.092:-.092;sign(ROOMS[d.room].n,d.x,2.28,d.z+s,d.n?0:Math.PI);}
// ----- 家具 1階 -----
PAR=FL[0];
const chair=(x,z,y=0,r=0)=>{box(.45,.06,.45,x,.45+y,z,grayM,!r&&!y);box(.45,.5,.05,x,.72+y,z+.2,grayM);};
const desk=(x,z)=>box(1.8,.75,.8,x,.375,z,grayM,true),shelfZ=(x,z)=>box(.5,1.9,3,x,.95,z,woodM,true),shelfX=(x,z)=>box(2,1.9,.5,x,.95,z,woodM,true);
const closet=(w,d,x,z,ry)=>{const c=lam(0xb7a98a);box(w,2,d,x,1,z,c,true);const s=Math.abs(Math.sin(ry))>.5;for(const o of[-1,1])box(s?.03:w*.46,1.8,s?d*.46:.03,x+(s?Math.sign(Math.sin(ry))*(-w/2-.02):o*w*.24),.95,z+(s?o*d*.24:-d/2-.02),lam(0xcfc3a2));};
box(6,0.5,1.6,4,0.25,-6.1,woodM,true);
for(let i=0;i<3;i++)for(const x of[2.4,3.2,5.6,6.4])chair(x,-4.4+i*1.1);
desk(9.6,-3.9);desk(12.4,-3.9);box(0.4,1.8,1.2,13.7,0.9,-1.6,grayM,true);
shelfZ(14.45,-3.2);shelfX(17.4,-4.7);closet(.7,1.1,19.6,-.75,Math.PI/2);
box(0.6,0.9,2.6,17.1,0.45,4.8,grayM,true);box(0.45,1.1,2.4,7.35,0.55,5,woodM,true);
// 事務室の金庫と、音楽室の解錠スイッチ
const safeM=box(.7,.8,.6,8.45,.4,-2.2,lam(0x3c443f),true);const dial=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,.04,18),signM);dial.rotation.z=Math.PI/2;dial.position.set(8.82,.48,-2.2);PAR.add(dial);
const swM=box(.05,.26,.18,13.9,1.35,-3.3,signM),swL=box(.03,.07,.07,13.86,1.4,-3.3,new THREE.MeshBasicMaterial({color:0x5a1512}));
// 和室：座卓と押し入れ
box(1.6,.32,.9,4.1,.16,5.2,woodM,true);for(const[x,z]of[[3,5.2],[5.2,5.2],[4.1,4.3],[4.1,6.1]])box(.5,.07,.5,x,.035,z,lam(0x6a3a3a));
closet(.8,1.9,1.05,5.2,-Math.PI/2);
// トイレ：個室2つと洗面台
for(const x of[18.95,20.05,21.15])box(.05,2,1.5,x,1,5.85,lam(0x8f9a94),true);for(const x of[19.5,20.6]){box(1.02,1.85,.04,x,1.03,5.12,lam(0x9fb0a8),true);box(.4,.42,.55,x,.21,6.2,lam(0xd6d8d2));box(.42,.4,.2,x,.6,6.45,lam(0xd6d8d2));}
box(.5,.12,1.5,22.1,.85,4.3,lam(0xd6d8d2),true);box(.02,.8,1.4,22.3,1.6,4.3,lam(0x4a5a60));
// 階段
const steps=(z0,up)=>{for(let i=0;i<9;i++)box(1.7,.2,.3,21,up?.1+i*.2:-.1-i*.2,z0-1.9-i*.3,woodM);box(.06,.9,2.7,21.9,up?1.1:.45,z0-3.3,grayM);};
steps(0,1);solids[0].push([20.1,-5,21.9,-1.75]);
// ホールの非常はしご（上から下ろすまで使えない）
const ladder=new THREE.Group();for(const x of[-.2,.2])box(.05,H,.05,.12,H/2,-1.3+x,grayM,false,ladder);for(let i=0;i<8;i++)box(.04,.04,.4,.12,.25+i*.32,-1.3,grayM,false,ladder);PAR.add(ladder);
const exitDoor=box(1.8,2.1,0.1,10,1.05,7.1,lam(0x2f4a4a));const exitLamp=box(0.6,0.2,0.05,10,2.3,7.08,new THREE.MeshBasicMaterial({color:0x5a1512}));const padM=box(.2,.3,.05,11.2,1.3,7.08,signM);
const breaker=box(0.08,0.9,0.7,19.86,1.4,-3,lam(0xb03a2e,{emissive:0x240505}));
const paper=(x,y,z,ry=0)=>{const m=box(.24,.006,.32,x,y,z,new THREE.MeshBasicMaterial({color:0xb9ab84}));m.rotation.y=ry;return m;};
paper(17,.91,5.2,.3);
// ----- 家具 2階 -----
PAR=FL[1];
shelfZ(8.45,ZO-3.2);shelfX(11.4,ZO-4.7);shelfX(12.6,ZO-2.6);desk(9.9,ZO-1.2);paper(9.9,.765,ZO-1.2,-.2);
box(3.2,.74,1.1,17,.37,ZO-2.7,woodM,true);for(const x of[15.9,17,18.1]){chair(x,ZO-1.7);chair(x,ZO-3.6);}
closet(.7,1.1,14.45,ZO-4.3,-Math.PI/2);
const levB=box(.12,.4,.24,19.88,1.2,ZO-2.2,lam(0x3c443f)),levA=box(.3,.05,.05,19.75,1.3,ZO-2.2,lam(0xb03a2e));
box(1.5,1.15,.6,3.5,.575,ZO+6.75,lam(0x15110f),true);box(1.4,.05,.28,3.5,.74,ZO+6.33,lam(0xd9d4c4));box(1.4,.5,.05,3.5,1.35,ZO+6.6,lam(0x15110f));box(.8,.45,.35,3.5,.225,ZO+5.75,lam(0x15110f),true);paper(3.5,1.17,ZO+6.6);
for(const[x,z]of[[1.3,4],[2,4.6],[5.4,3.9]])chair(x,ZO+z);
chair(10,ZO+5.6);// 会議室A：椅子が1つだけ、壁を向いている
shelfZ(16.85,ZO+4.7);box(.6,.6,.6,17.8,.3,ZO+5.9,woodM,true);closet(.7,1.1,19.95,ZO+5.2,Math.PI/2);const batM=box(.12,.07,.2,17.8,.64,ZO+5.9,new THREE.MeshBasicMaterial({color:0x4be08a}));
steps(ZO,0);solids[1].push([20.1,ZO-5,21.9,ZO-1.75]);
box(1,2.04,.05,14.6,1.02,Z2-.1,lam(0x3a2f2a));sign('屋上',14.6,2.28,Z2-.092,Math.PI);
for(const x of[-.2,.2])box(.05,.9,.05,.12,.45,ZO-1.3+x,grayM);
// 隠れ場所：x,z=前の床、ix,iz=中、yaw=外を見る向き
const HIDES=[{n:'押し入れ',x:1.8,z:5.2,ix:1.1,iz:5.2,yaw:-Math.PI/2},{n:'個室',x:19.5,z:4.75,ix:19.5,iz:5.7,yaw:0},{n:'個室',x:20.6,z:4.75,ix:20.6,iz:5.7,yaw:0},{n:'ロッカー',x:18.9,z:-.75,ix:19.55,iz:-.75,yaw:Math.PI/2},{n:'ロッカー',x:19.25,z:ZO+5.2,ix:19.9,iz:ZO+5.2,yaw:Math.PI/2},{n:'ロッカー',x:15.15,z:ZO-4.3,ix:14.5,iz:ZO-4.3,yaw:-Math.PI/2}];
// 館内電話（脱落した人が鳴らせる）
const PHONES=['office','entry','lib','ma'],PHP={office:[12.9,-3.9],entry:[7.4,4.2],lib:[10.5,ZO-1.2],ma:[12.7,ZO+3.2]};
for(const k in PHP){const[x,z]=PHP[k];PAR=FL[flo(z)];box(.22,.12,.2,x,k==='entry'?1.16:k==='ma'?1.2:.81,z,lam(0x1d1f1e));}
// 防火シャッター（各階の廊下の中央）
const SX=13,SHZ=[0,ZO],SHBOX=SHZ.map(z=>[SX-0.08,z,SX+0.08,z+2.6]);
const shutM=SHZ.map((z,f)=>{PAR=FL[f];const m=box(0.1,H,2.6,SX,H/2,z+1.3,lam(0x8a8f8c));for(let i=1;i<6;i++)box(0.12,0.03,2.6,0,-H/2+i*H/6,0,lam(0x555a58),false,m);m.visible=false;box(0.3,0.25,2.6,SX,H-0.12,z+1.3,lam(0x555a58));return m;});
PAR=scene;
for(const m of[...shutM,batM,dial,levA,swL,exitDoor,exitLamp])m.userData.dyn=1;


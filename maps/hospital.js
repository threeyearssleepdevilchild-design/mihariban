import quest from './q_hospital.js';
// 廃病院：3つに分かれた廊下と、地下の霊安室
const ZO=-26,PI=Math.PI;
export default {
 props:[['plant',6.38,3,3.1416],['plant2',18.57,2.19,0],['stool',0.32,-1.03,-1.5708],['stool',8.69,-1,1.5708],['stool',11.91,-4.19,-1.5708],['bench',3.67,-30.55,1.5708],['crate',10.08,-19.28,0],['crate',21.72,-26.53,1.5708],['cratel',21.69,-27.68,1.5708],['tside',19.35,2.91,3.1416],['stool',-3.19,-26.48,-1.5708],['stool',12.48,-31.69,3.1416],['plant',14.39,2.98,-1.5708],['lampi',19,-28.5,0.7,0.9,'c'],['lampi',10,5.3,0.7,0.7,'c']],
 quest, ZO,fav:'hara',split:-16,under:1,look:{wall:'w_hosp',ceil:'c_hosp',wall2:'w_conc',ceil2:'c_aqua',rail:2,trim:0x4a6a5e},wall:'hosp',closetK:'metal',ceil:'white',floor:'lino',wallLo:['#a3a898','#4f6f62','#26302a'],frame:0x59625c,doorSt:'slide',doorC2:0x7f8f84,doorC:0x6a746c,signBg:'#c9d2c8',signFg:'#1b2a24',exitC:0x44585a,books:['karte'],ambI:1.1,
 rooms:{
  corr:{n:'1階廊下',hub:1,rs:[[0,0,9,2.6],[9,0,11.6,2.6],[11.6,0,24,2.6],[9,-9,11.6,0]]},
  entry:{n:'待合室',h:3.8,r:[6,2.6,14,8],w:[0,0xb0ae9d,0xa0b0a4,0]},office:{n:'受付',r:[14,2.6,19,7],pp:22,tint:0xd8c8b0,w:[0,0xbaa78d,0xa89a88,1]},sin1:{n:'診察室1',r:[0,-5,4.5,0],tint:0xc0d0d8,w:[0,0x98aeb1,0xa4b8bc,0]},sin2:{n:'診察室2',r:[4.5,-5,9,0],w:[0,0xadb191,0xa8ae90,0]},yaku:{n:'薬局',r:[11.6,-4.5,16,0],tint:0xc8c0d0,w:[0,0xb2a6b2,0xa49cac,0]},ray:{n:'レントゲン室',r:[16,-5,20,0],pp:2,tint:0x98a4ac,w:[0,0x6d7f85,0x5a7078,0]},wc:{n:'トイレ',r:[1,2.6,6,6.6],fl:'tile',pp:2,w:[0,0xb5c2bf,0xc0d0d0,3]},
  ope:{n:'手術室',r:[3,-11,9,-5],fl:'tile',pp:0,w:[0,0x7fab9b,0x8cc4b0,3]},store:{n:'配電室',r:[11.6,-9,16,-4.5],fl:'conc',w:[1,0x9e998e,0x8c8678,5]},ward:{n:'病室',r:[19,2.6,24,8],tint:0xd8c4b8,w:[0,0xbfa59f,0xb49c94,4]},ev1:{n:'エレベーター',st:1,r:[20,-4,24,0],fl:'conc',pp:0,w:[1,0xa7a79d,0x7a8a84,5]},st1:{n:'階段',st:1,r:[9,-13,13,-9],fl:'conc',w:[0,0xa0a699,0x8a988c,0]},
  corr2:{n:'地下廊下',hub:1,rs:[[2,ZO,12,ZO+2.4],[12,ZO,22,ZO+2.4],[2,ZO-7,4,ZO]],fl:'conc'},
  rei:{n:'霊安室',r:[4,ZO-6,11,ZO],fl:'tile',pp:0,w:[1,0x9aa7ad,0x7c9098,3]},kai:{n:'解剖室',r:[11,ZO-6,16,ZO],fl:'tile',pp:4,w:[1,0xa8b2a5,0x90a898,3]},boi:{n:'ボイラー室',h:4.2,r:[16,ZO-5,22,ZO],fl:'conc',w:[1,0x9c8c7c,0x7c5c48,5]},karte:{n:'カルテ庫',r:[5,ZO+2.4,12,ZO+7],pp:26,w:[1,0xa19a87,0x8c7c5c,5]},sen:{n:'洗濯室',r:[12,ZO+2.4,20,ZO+6.5],w:[1,0xa6afb6,0x7c98a8,5]},kaku:{n:'隔離室',r:[-3.5,ZO-3,2,ZO+2.4],fl:'tile',tint:0xc8c0a8,w:[1,0xb5ae9b,0xa89c80,3]},ev2:{n:'エレベーター',st:1,r:[22,ZO-1,26,ZO+3],fl:'conc',pp:0,w:[1,0x9b9b95,0x70807c,5]},st2:{n:'階段',st:1,r:[-2,ZO-7,2,ZO-3],fl:'conc',w:[1,0x9f9f99,0x7c8478,5]}},
 doors:[{x:10,z:2.6},{x:16.5,z:2.6},{x:14,z:5,ax:'x'},{x:2.3,z:0},{x:6.8,z:0},{x:4.5,z:-2.6,ax:'x'},{x:13.8,z:0},{x:18,z:0},{x:3.5,z:2.6},{x:9,z:-7.5,ax:'x',lk:'lev'},{x:11.6,z:-6.8,ax:'x',lk:'key',st:'steel'},{x:21.5,z:2.6},{x:22,z:0,st:'steel'},{x:10.3,z:-9,st:'steel'},
  {x:8,z:ZO,lk:'sw',st:'steel'},{x:13.5,z:ZO},{x:19,z:ZO,st:'steel'},{x:8.5,z:ZO+2.4},{x:16,z:ZO+2.4},{x:2,z:ZO+1.2,ax:'x',st:'steel'},{x:22,z:ZO+1.2,ax:'x',st:'steel'},{x:2,z:ZO-4.8,ax:'x',st:'steel'}],
 shut:[[11.6,1.3],[12,ZO+1.2]],
 links:[{sa:[10,-10.4,0,-1,2.5,1.7],sb:[.75,ZO-6.05,-1,0,2.65,1.7],ax:10.4,az:-11.4,bx:.2,bz:ZO-5.6,t:2.6,oa:[10.2,-10.2,PI],ob:[1,ZO-4.8,-PI/2]},{ax:22,az:-2.6,bx:24.4,bz:ZO+1.2,t:3.4,oa:[22,-1.6,PI],ob:[23.4,ZO+1.2,PI/2],pa:[22,-3.4],pb:[25.4,ZO+1.2]}],
 exit:[10,7.9],breaker:[15.86,-7],memo:[4.2,1.02,-7.2],score:{p:[5.2,.96,ZO-4.0],at:[5.2,ZO-3.9]},
 nest:[7.6,ZO-3.2],start:[[10,6.6,0],[14.8,ZO-1.3,0],[10,5,0],[12.4,ZO-1.4,-PI/2]],hello:['病院の待合室。自動扉が動かない','地下の解剖室で目を覚ました。台の上にいた'],ut:[-2,ZO+.9],
 lit:['ray','corr','ward','corr2'],
 cams:[{n:'待合室',room:'entry',p:[6.4,2.4,3],l:[10.6,.7,6]},{n:'レントゲン室',room:'ray',p:[19.6,2.4,-.5],l:[17.2,.7,-3]},{n:'東の廊下',room:'corr',p:[23.6,2.4,1.3],l:[15,.5,1.3]},{n:'診察室1',room:'sin1',p:[4.1,2.4,-.4],l:[1.4,.6,-3]},{n:'病室',room:'ward',p:[19.4,2.4,3],l:[22,.5,6]},{n:'受付',room:'office',p:[14.4,2.4,3],l:[17.4,.6,5.4]},
  {n:'地下廊下',room:'corr2',p:[21.6,2.4,ZO+1.2],l:[12,.5,ZO+1.2]},{n:'解剖室',room:'kai',p:[15.6,2.4,ZO-.4],l:[12.8,.6,ZO-3.2]},{n:'隔離室',room:'kaku',p:[1.6,2.4,ZO+2],l:[-1.6,.5,ZO-1]},{n:'霊安室',room:'rei',p:[10.6,2.4,ZO-.4],l:[6.4,.6,ZO-4]}],
 lair:[['wc',2.2,3.6,PI],['kaku',-1.4,ZO+.9,-PI/2],['sen',18.6,ZO+3.4,PI/2],['ope',7.4,-9.8,PI]],
 spots:{safe:[[14.45,6.2,1],[.45,-4.2,1],[15.55,-3.4,-1],[23.55,3.6,-1]],sw:[[18.9,4.6,-1],[8.9,-3.6,-1],[1.1,5.6,1],[16.1,-3.2,1]],card:[[7.9,.765,ZO+6.2],[17.9,.93,ZO+5.9],[13.6,.96,ZO-3.6]],lev:[[21.88,ZO-3.2,-1],[-3.4,ZO+1.8,1],[12.1,ZO+5.6,1]],bat:[[7.6,.485,5.0],[21.6,.8,6.6],[17,.61,ZO-4.2],[1.9,.8,-3.9]]},
 t:{exit:'待合室の自動扉',exitA:'待合室から脱出する',pad:'自動扉の電子錠',store:'配電室',memoR:'手術室',memoN:'手術記録',scoreR:'霊安室',scoreN:'検死記録',scoreT:'検死記録',scoreS:'金属の皿を落として、大きな音が響いてしまった',scoreSnd:'lever',card:'診察券',fl:['1階','地下'],close:'消灯',levT:'手術中のランプが点いたまま、開かない',lad:'エレベーター',ladUse:'エレベーターを動かして、1階へ上がる',ladMsg:'エレベーターが動きだした。行き来できる',pa1:'院内放送「まもなく、消灯の時間です」',pa2:'院内放送「消灯まで、あと3分です」'},
 posters:[[2.4,2.508,'s','面会時間'],[7.4,2.508,'s','手洗い'],[12.6,.092,'n','避難経路'],[19.4,.092,'n','投薬の順番'],[17.9,2.508,'s','お会計'],[4.6,ZO+2.308,'s','立入禁止'],[14.4,ZO+2.308,'s','搬送手順']],
 build(K){const{box,lam,lamK,solid,on,chair,desk,shelfZ,shelfX,hideBox,hide,phone,steps,stall,bed,wood,gray,THREE}=K;
  const st=lamK(0x9aa3a3,'metal'),wh=lamK(0x9da39b,'gloss'),gr=lamK(0x6f8a80,'cloth'),sheet=lamK(0xc7c9bf,'cloth'),blk=lamK(0x151718,'gloss');
  on(0);
  // 待合室：長椅子、番号札、テレビ
  const bench=(x,z)=>{box(2,.08,.5,x,.44,z,gr,true);box(2,.5,.07,x,.75,z+.25,gr);for(const a of[-.8,.8])box(.06,.42,.42,x+a,.21,z,gray);};bench(8,5);bench(8,6.3);bench(12.3,5);bench(12.3,6.3);box(.7,.5,.5,6.4,1.9,7.4,blk);box(.3,1,.3,13.6,.5,7.5,st,true);
  // 受付：待合に向いたカウンターと書類棚
  box(2.2,1.05,.45,16.3,.52,4.1,wh,true);desk(16.8,5.6);chair(16.8,6.4);shelfX(17.6,6.7);
  // 診察室1・2
  desk(1.2,-3.0-1.0);chair(2.6,-3.4);bed(3.8,-1.2);box(.05,1.7,1.5,2.95,.95,-1.1,sheet,true);
  desk(7.6,-4.3);bed(5.2,-4.0);box(1.2,1.8,.45,8.3,.9,-.5,wh,true);hideBox('白衣のロッカー',.95,1.0,5.1,-.75,0,0x6f8a80,0x9fb0a4);
  // 薬局：薬棚
  shelfZ(12.0,-2.4);shelfX(14,-4.15);box(1.6,1,.55,13.6,.5,-2.0,wh,true);
  // レントゲン室
  box(.9,.1,2.1,18.2,.75,-3.3,wh,true);box(.4,.7,.4,18.2,.35,-3.3,st);box(.14,2.3,.14,17.3,1.15,-4.4,st);box(1.1,.12,.12,17.8,2.0,-4.4+.4,st);box(.4,.36,.4,18.2,1.75,-3.9,wh);box(.05,1.0,1.3,16.14,1.55,-1.8,blk);hideBox('ロッカー',.7,1.0,19.6,-.65,PI/2,0x7a837e,0x8d9791);
  // トイレ
  stall(2,5.85);stall(3.1,5.85);box(.5,.12,1.5,5.7,.85,4.6,wh,true);box(.02,.8,1.4,5.9,1.6,4.6,lamK(0x4a5a60,'gloss'));
  // 手術室：無影灯の下の手術台
  box(.7,.14,2.0,6,.86,-8,gr,true);box(.3,.8,.5,6,.4,-8,st);box(.1,.9,.1,6,2.2,-8,st);box(1.0,.16,1.0,6,1.86,-8,wh);box(.5,.03,.8,4.2,1.0,-7.2,st,true);for(const a of[-.2,.2])for(const b of[-.35,.35])box(.03,1,.03,4.2+a,.5,-7.2+b,st);box(.6,1.5,.5,8.4,.75,-10.5,blk,true);box(1.6,1.9,.45,4.3,.95,-10.7,wh,true);
  // 配電室
  shelfX(14.8,-4.85);box(.8,1.5,.5,12.4,.75,-8.6,st,true);
  // 病室：4つのベッド
  bed(20,5);bed(20,7);
  bed(21.6,6.8);bed(23.3,6.8);box(.45,.7,.45,22.45,.35,7.6,wh,true);hideBox('ロッカー',.6,1.1,23.65,4.8,PI/2,0x9aa39a,0xb3bbb0);
  // エレベーターのかご
  const cage=(x,z,ax)=>{const Z=ax==='z';for(const s of[-1,1])box(Z?.8:.06,2.2,Z?.06:.8,x+(Z?s*.42:0),1.1,z+(Z?0:s*.42),st);box(Z?1.9:.1,.3,Z?.1:1.9,x,2.35,z,st);};on(0);cage(22,-3.7,'z');box(1.7,2.1,.1,22,1.05,-3.9,blk);on(1);cage(25.7,ZO+1.2,'x');box(.1,2.1,1.7,25.9,1.05,ZO+1.2,blk);
  on(0);bed(20.6,-1.6);
  // ----- 地下 -----
  on(1);
  // 霊安室：引き出し式の冷蔵庫と、布のかかった台
  box(6.6,2.1,.7,7.6,1.05,ZO-5.65,st,true);for(let i=0;i<5;i++)for(let j=0;j<3;j++){box(1.2,.6,.05,5+i*1.3,.38+j*.68,ZO-5.28,wh);box(.2,.05,.08,5+i*1.3,.5+j*.68,ZO-5.24,blk);}
  box(1.2,.08,2,7.6,.7,ZO-4.3,st);box(.6,.03,.8,5.2,.94,ZO-4.0,st);for(const a of[-.25,.25])for(const b of[-.35,.35])box(.03,.94,.03,5.2+a,.47,ZO-4+b,st);solid(4.9,ZO-4.4,5.5,ZO-3.6);solid(7.0,ZO-5.3,8.2,ZO-3.4);
  bed(9.8,ZO-2.6);bed(5.3,ZO-1.3,1);hideBox('空の安置棚',1.1,.8,10.35,ZO-.55-4.0,PI/2,0x8d9696,0xb4bcba);
  // 解剖室
  box(.85,.1,2.1,13.6,.88,ZO-3.2,st,true);box(.4,.85,.4,13.6,.42,ZO-3.2,st);box(2.4,.9,.55,14.6,.45,ZO-5.65,wh,true);shelfZ(11.45,ZO-3.6);
  // ボイラー室
  const T=(r,h,x,y,z,rx=0)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,h,18),st);m.position.set(x,y,z);m.rotation.x=rx;K.P.add(m);return m;};T(.75,2.2,20.9,1.1,ZO-3.8);T(.75,2.2,19.1,1.1,ZO-3.9);solid(18.3,ZO-4.7,21.7,ZO-3.0);for(const x of[17.2,19.1,20.9])T(.09,3.6,x,2.3,ZO-2.4,PI/2);box(.6,.6,.6,17,.3,ZO-4.2,wood,true);hideBox('ロッカー',.7,1.0,16.45,ZO-1.4,-PI/2,0x6f7a76,0x84908a);
  // カルテ庫：書類棚の間を抜ける
  shelfZ(5.4,ZO+5);shelfZ(9.6,ZO+5);shelfZ(11.6,ZO+5);desk(7.4,ZO+6.3);
  // 洗濯室
  for(let i=0;i<4;i++){box(.8,.95,.7,14+i*1.0,.47,ZO+6.1,wh,true);box(.5,.5,.02,14+i*1.0,.55,ZO+5.74,blk);}box(.9,.9,1.4,12.6,.45,ZO+3.4,sheet,true);hideBox('リネン庫',1.1,.9,19.4,ZO+4.8,PI/2,0xa7a898,0xbabbb0);
  // 隔離室：壁につながれたベッド
  bed(-2.7,ZO-1.8);bed(-1,ZO-2.3+.3);box(.05,2.3,2.2,.2,1.15,ZO-1.8,st,true);
  phone('office',17.4,.81,5.4);phone('ward',22.45,.76,7.6);phone('karte',7.0,.81,ZO+6.4);phone('kai',15.4,.96,ZO-5.6);},
 decals({D,i,auto}){auto(9,[13,5,13,6,3,5,1,0,13],[5,3,5,4]);
  for(let k=0;k<6;k++)D(2,'f',10.3,0,-8.4+k*1.35,1.9,1.0,PI/2+.1*Math.sin(k*2));D(4,'f',10.3,0,.9,1.3);D(1,'w',11.6-i,1.3,-3.4,1,1.5);D(0,'e',9+i,1.3,-5.9,.32);D(0,'e',9+i,1.45,-6.4,.32,.32,-.3);
  D(4,'f',6,0,-7,1.6);D(3,'f',5.2,0,-9,1.2);D(3,'s',6,1.4,-5-i,1.3);D(4,'f',6,.94,-8.3,.5);D(7,'n',7.2,1.45,-11+i,.6,1.4);D(1,'s',11.3,1.3,8-i,1.1,1.5);D(0,'s',9.5,1.4,7.84,.3);D(4,'f',13.6,.935,ZO-3.4,.7);D(3,'f',12.6,0,ZO-2.6,1.1);
  D(11,'e',-3.5+i,1.4,ZO-1.2,1.2);D(11,'n',-2.2,1.5,ZO-3+i,1.4);D(8,'n',-.7,1.4,ZO-3+i,.6,1.3);D(12,'s',21.4,1.55,8-i,1.5);D(14,'w',24-i,1.4,6.2,.5);D(15,'f',7,0,ZO+1.2,1,2.4,PI/2);D(15,'f',9.8,0,ZO+1.15,1,2.4,PI/2);D(9,'e',4+i,1.4,ZO-1.8,.6,1.3);D(2,'f',14,0,ZO+1.2,2.4,1);D(2,'f',16.3,0,ZO+1.1,2.4,1,.1);D(4,'f',17.6,0,ZO+1.0,1.2);},
 deco(K){const{THREE,put,S,bx1,cy,shroudAt,drape,candle,litter,wheelchair,win,tube,exitSign,lamp,black,rust,clothM,wax,basic,tx,cv,plane2,panelM,TX,mix}=K;
  litter(31,.05,.05);
  // 布のかかった人の形
  const body=(x,y,z,r=0,s=1)=>{const g=new THREE.PlaneGeometry(1.0,2.1,26,54),v=g.attributes.position;for(let i=0;i<v.count;i++){const a=v.getX(i),b=v.getY(i);const w=b>.62?.13:b>.3?.25:b>-.2?.2:.15,h=b>.62?.24*Math.sqrt(Math.max(0,1-((b-.8)/.19)**2)):b>.42?.14+.05*(1-Math.abs(b-.5)):b>-.85?.17+.03*Math.sin(b*7):b>-.99?.26:0;const e=Math.max(0,1-(a/(w+.09))**4);v.setZ(i,h*e+.012*Math.sin(a*30+b*9)-(Math.abs(a)>.42?.18:0));}g.rotateX(-PI/2);g.computeVertexNormals();put(g,clothM,x,y,z,0,r,0,s);};
  body(9.8,.72,ZO-2.6,PI);body(5.3,.72,ZO-1.3,PI/2);body(7.6,.75,ZO-4.3,0);body(20,.72,7,0);body(6,.95,-8,PI);
  // ベッドの間のカーテン
  for(const x of[20.8,22.45])drape(1.9,1.9,x,1.45,6.6,PI/2,clothM,.05);drape(1.9,2,2.95,1.35,-1.2,PI/2,clothM,.05);
  wheelchair(13,1.9,-.6);wheelchair(3,ZO+.7,.9);wheelchair(12.9,3.3,2.2);
  // 点滴台
  const iv=(x,z)=>{put(cy(.012,.012,1.8,8),rust,x,.9,z);put(bx1,rust,x,1.8,z,0,.4,0,.3,.015,.015);put(new THREE.CapsuleGeometry(.05,.13,4,10),S({color:0x7a1a16,roughness:.15}),x+.12,1.66,z,0,0,0,1,1,.6);for(let k=0;k<4;k++)put(bx1,rust,x,.03,z,0,k*PI/4,0,.42,.02,.02);};iv(19.25,4.2+.2);iv(4.2,-3.1);iv(7.1,-8.9);iv(22.5,5.4);
  // レントゲン写真：骨が一人分多い
  const xr=tx(cv(256,(g,n)=>{g.fillStyle='#0a1a26';g.fillRect(0,0,n,n);g.strokeStyle='#a9d6ec';g.lineCap='round';g.globalAlpha=.85;g.lineWidth=13;g.beginPath();g.moveTo(128,30);g.lineTo(128,236);g.stroke();g.lineWidth=7;for(let i=0;i<8;i++)for(const s of[-1,1]){g.beginPath();g.moveTo(128,70+i*17);g.bezierCurveTo(128+s*60,58+i*17,128+s*92,86+i*18,128+s*62,112+i*17);g.stroke();}g.fillStyle='#d8f2ff';g.beginPath();g.ellipse(150,150,26,34,.3,0,7);g.fill();g.fillStyle='#0a1a26';for(const[x,y]of[[142,142],[160,146],[150,166]]){g.beginPath();g.ellipse(x,y,7,9,0,0,7);g.fill();}}),true,false),xM=basic({map:xr});
  lamp(16.8,1.6,-1.8,0x8fd0ff,1.0);plane2(.5,.68,xM,.09,1.6,-1.6,PI/2);lamp(.8,1.6,-1.6,0x8fd0ff,.6);
  // 手術中ランプ
  const red=basic({color:0xc81e14});put(bx1,black,9.13,2.38,-7.5,0,0,0,.1,.2,.8);put(bx1,red,9.185,2.38,-7.5,0,0,0,.01,.13,.68);lamp(9.8,2.3,-7.5,0xff2a1a,.95);lamp(6,1.6,-8,0xcfe8dc,.9);
  for(const[a,b]of[[-.3,-.3],[.3,-.3],[-.3,.3],[.3,.3],[0,0]])put(cy(.13,.13,.02,18),basic({color:0x9fb8b0}),6+a,1.775,-8+b);
  // 地下の配管
  const pipe=(x1,x2,y,z,r=.06)=>put(cy(r,r,x2-x1,14),rust,(x1+x2)/2,y,z,0,0,PI/2);pipe(2,22,2.3,ZO+.45);pipe(2,22,2.42,ZO+.7,.04);pipe(2,22,2.36,ZO+2.1,.08);
  shroudAt(-.9,ZO+1.5,-2.2,1,1.05);candle(6.6,.95,ZO-4.9+.3,.1);
  tube(4,1.3);tube(17.4,1.3);tube(10.3,-4.6,1);tube(9,ZO+1.2);exitSign(10,7.9,PI,2.44);exitSign(10.3,-8.92,0);exitSign(3.92,ZO-6.2,-PI/2);
  lamp(18.4,1.6,ZO+1.2,0xb9d8cf,.7);lamp(6.2,1.9,ZO-3.8,0x9fd0e8,.8);lamp(19.6,.8,ZO-2.6,0xff6a1a,1,'candle');lamp(-1.6,2.2,ZO-.4,0xc22418,.7);lamp(24,2.2,ZO+1,0xc22418,.6);lamp(22,2.2,-2,0xc22418,.6);
  for(const[x,z,ry]of[[7,7.91,PI],[12.8,7.91,PI],[21.8,7.91,PI],[2.4,-4.91,0],[6.6,-4.91,0]]){win(x,z,ry);lamp(x,1.7,z+(ry?-.7:.7),0x6fa4e0,.5);}}
};

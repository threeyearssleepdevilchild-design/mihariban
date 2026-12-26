import quest from './q_ryokan.js';
// 旅館「月影荘」：中庭を囲む、ぐるりとつながった廊下
const ZO=-24,PI=Math.PI;
export default {
 props:[['ttall',7.27,7.73,0],['vaseb',7.27,7.73,0.4,1,0.76],['bench',13.32,-4.67,3.1416],['bench',5.67,-29.42,1.5708],['ttall',16.24,-24.73,3.1416],['vasec',16.24,-24.73,0.4,1,0.76],['ttall',13.23,-18.27,0],['vasec',13.23,-18.27,0.4,1,0.76],['crate',3.46,-30.72,3.1416],['crate',21.72,-22.47,1.5708],['crate',11.86,-8.71,3.1416],['stool',19.83,-0.32,0],['stool',20.69,-7.73,1.5708],['ttall',-1.73,-1.13,-1.5708],['vaseb',-1.73,-1.13,0.4,1,0.76],['lampi',17.5,-8,0.7,0.8,'c'],['lampi',2,-1,0.7,0.62,'c'],['lampi',10,5.5,0.7,0.62,'c'],['lampi',11,-1,0.7,0.9,'c']],
 quest, ZO,fav:'hibi',split:-15,look:{wall3:'w_conc',wall:'w_ryokan',ceil:'c_ryokan',battens:.45,ranma:1},wall:'ryokan',ceil:'wood',floor:'plank',wallLo:['#8d7d58','#3a2516','#24170c'],frame:0x2c1b10,posts:1,ambI:1.3,noPipe:1,doorSt:'shoji',signBg:'#2a1c10',signFg:'#d8c48e',signFont:'"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif',exitC:0x3a2a1c,
 rooms:{
  corr:{n:'回り廊下',hub:1,rs:[[6,-5,16,-3],[14,-3,16,1],[6,1,16,3],[6,-3,8,1]]},
  naka:{n:'中庭',h:5,r:[8,-3,14,1],fl:'conc',tint:0x6f7a5c,pp:0,bare:1,w:[1,0x8b8f7b,0x6a705a,0]},
  entry:{n:'玄関',h:3.6,r:[7,3,13,8],w:[0,0xa6977f,0x5a3a24,0]},office:{n:'帳場',r:[13,3,18,7.5],fl:'tat',pp:16,w:[0,0xa0a088,0x4a3420,0]},hall:{n:'宴会場',h:3.5,r:[-2,-5,6,3],fl:'tat',w:[0,0xa88969,0x5a2a20,2]},kitchen:{n:'板場',r:[16,-5,21,0],fl:'tile',w:[1,0xb4b7b0,0xa4aca8,3]},
  bath:{n:'大浴場',h:4.2,r:[14,-11,21,-5],fl:'tile',pp:0,w:[1,0x829996,0x6a8a88,3]},store:{n:'配電室',r:[9,-9,14,-5],fl:'conc',w:[1,0x938f8b,0x8a867e,0]},wc:{n:'厠',r:[4.5,-9,9,-5],fl:'tile',w:[1,0xa5b2ad,0x90a29c,3]},st1:{n:'階段',st:1,r:[16,0,21,3],w:[0,0x9d9585,0x4a3420,0]},
  corr2:{n:'2階廊下',hub:1,rs:[[4,ZO-1,11,ZO+1],[11,ZO-1,18,ZO+1],[4,ZO-7,6,ZO-1],[16,ZO+1,18,ZO+6]]},
  matsu:{n:'松の間',r:[6,ZO-6,11,ZO-1],fl:'tat',w:[0,0x89947c,0x4a3420,2]},take:{n:'竹の間',r:[11,ZO-6,16,ZO-1],fl:'tat',w:[0,0x969e72,0x4a3420,1]},ume:{n:'梅の間',r:[4,ZO+1,10,ZO+6],fl:'tat',w:[0,0xac8c90,0x4a2a24,4]},okami:{n:'女将の部屋',r:[10,ZO+1,16,ZO+6],fl:'tat',tint:0xd8c8c8,w:[0,0x90788b,0x3a2430,2]},
  futon:{n:'布団部屋',r:[0,ZO-7,4,ZO-2],w:[1,0xa49987,0x8a7c68,0]},doll:{n:'人形の間',r:[-2,ZO-2,4,ZO+3],fl:'tat',tint:0xd0b8a8,w:[0,0x8b5851,0x3a1410,4]},st2:{n:'階段',st:1,r:[18,ZO-2,23,ZO+1],w:[0,0x9d9585,0x4a3420,0]},hai:{n:'配膳室',r:[18,ZO+1,22,ZO+6],w:[0,0x9aa09b,0x4a4a3c,0]}},
 doors:[{x:10,z:3},{x:15,z:3},{x:13,z:5.4,ax:'x'},{x:6,z:-4,ax:'x'},{x:6,z:2,ax:'x'},{x:16,z:-1,ax:'x',lk:'lev'},{x:15,z:-5},{x:11.5,z:-5,lk:'key',st:'wood'},{x:7.5,z:-5,st:'wood'},{x:16,z:2,ax:'x',st:'wood'},{x:11,z:1},{x:11,z:-3},
  {x:8.5,z:ZO-1},{x:13.5,z:ZO-1},{x:11,z:ZO-3.5,ax:'x'},{x:6,z:ZO+1},{x:13,z:ZO+1,lk:'sw'},{x:4,z:ZO-4.5,ax:'x',st:'wood'},{x:4,z:ZO,ax:'x'},{x:18,z:ZO,ax:'x',st:'wood'},{x:18,z:ZO+4,ax:'x',st:'wood'}],
 shut:[[15,1],[11,ZO]],
 stairWood:1,links:[{sa:[17.9,.96,1,0,3,1.7],sb:[19.9,ZO-1.05,1,0,3,1.7],ax:18.6,az:1.6,bx:20.4,bz:ZO-.6,t:2.6,oa:[17.4,1.9,PI/2],ob:[19.2,ZO-.2,PI/2]},{ax:-1.35,az:-4.2,bx:21.2,bz:ZO+5.2,t:3.4,oa:[-.6,-3.6,-PI*.75],ob:[20.2,ZO+4.4,PI/2],pa:[-1.7,-4.6],pb:[21.7,ZO+5.5]}],
 exit:[10,7.9],breaker:[13.86,-7],memo:[18.6,.91,-2.6],score:{p:[13,.5,ZO+4.55],at:[13,ZO+4.5]},
 nest:[1,-3.4],start:[[10,6.2,0],[8.5,ZO-2.2,PI],[8.6,6.2,0],[9.6,ZO-3.4,PI]],hello:['旅館の玄関。引き戸が開かない','2階の松の間で目を覚ました。布団がまだ温かい'],ut:[5.4,ZO+2.4],
 lit:['hall','entry','corr2','bath'],
 cams:[{n:'玄関',room:'entry',p:[7.4,2.4,3.4],l:[10.6,.7,6.6]},{n:'帳場',room:'office',p:[17.6,2.4,3.4],l:[14.6,.7,6.4]},{n:'北の廊下',room:'corr',p:[6.4,2.4,-4],l:[14,.5,-4]},{n:'宴会場',room:'hall',p:[5.6,2.4,-4.6],l:[.6,.6,.6]},{n:'大浴場',room:'bath',p:[14.4,2.4,-5.4],l:[18.4,.5,-8.6]},{n:'配電室',room:'store',p:[13.6,2.4,-5.4],l:[10.8,.6,-7.8]},
  {n:'2階廊下',room:'corr2',p:[17.6,2.4,ZO],l:[9,.5,ZO]},{n:'梅の間',room:'ume',p:[4.4,2.4,ZO+1.4],l:[7.6,.5,ZO+4.4]},{n:'人形の間',room:'doll',p:[3.6,2.4,ZO-1.6],l:[0,.6,ZO+1.6]},{n:'竹の間',room:'take',p:[15.6,2.4,ZO-1.4],l:[12.6,.5,ZO-4.2]}],
 lair:[['wc',6.2,-6.4,PI],['futon',2.2,ZO-3.4,-PI/2],['okami',14.4,ZO+3,PI/2],['kitchen',17.2,-3.6,PI]],
 spots:{safe:[[13.45,6.6,1],[5.55,-1.2,-1],[12.55,7.1,-1],[14.45,-6.2,1]],sw:[[17.9,6.2,-1],[4.6,-7.2,1],[-1.9,1.4,1],[12.9,6.2,-1]],card:[[8.5,.335,ZO-3.6],[13.4,.335,ZO-3.4],[1.2,.335,ZO+.6]],lev:[[21.88,ZO+3,-1],[4.1,ZO+4.6,1],[.1,ZO-5.4,1]],bat:[[7.9,.335,ZO+3.6],[2.2,.335,-1.0],[19.9,.55,ZO+2],[20,.32,-6.45]]},
 t:{exit:'玄関の引き戸',exitA:'玄関から脱出する',pad:'玄関の電子錠',store:'配電室',memoR:'板場',memoN:'献立表',scoreR:'女将の部屋',scoreN:'琴の譜面',scoreT:'琴の譜面',scoreS:'弦に手が触れて、音が鳴ってしまった',card:'宿帳',close:'消灯',lad:'配膳リフト',ladUse:'配膳リフトに乗って、下りる',ladMsg:'配膳リフトが動いた。宴会場と行き来できる',pa1:'館内放送「まもなく、消灯のお時間でございます」',pa2:'館内放送「消灯まで、あと3分でございます」'},
 posters:[[8.6,-3.092,'s','露天風呂'],[13.2,-4.908,'n','本日の献立'],[9,1.092,'n','避難経路'],[13.6,2.908,'s','朝食のご案内'],[9.8,ZO-.908,'n','お知らせ'],[14.8,ZO-.908,'n','火の用心']],
 build(K){const{box,lam,lamK,solid,on,chair,shelfZ,shelfX,hideBox,hide,phone,steps,stall,lowT,zabu,futon,wood,gray,H,THREE}=K;
  const dk=lamK(0x2c1b10,'wood'),wash=lamK(0xb9ad90,'cloth'),stone=lam(0x5c605c),gold=lamK(0x8a6a2c,'metal'),blk=lamK(0x15100d,'gloss');
  on(0);
  // 玄関：下駄箱と上がりかまち、大きな古時計
  box(.4,1.2,2.4,12.75,.6,4.6-.6+.9-1,dk,true);box(3.2,.12,.5,10,.06,6.75,wood);box(.5,1.95,.4,7.4,.97,5.6,dk,true);box(.03,.5,.3,7.66,1.5,5.6,lamK(0xcfc4a0,'gloss'));
  for(let i=0;i<5;i++)box(.1,.07,.24,8.6+i*.52,.035,7.2+(i%2)*.12,i%2?dk:lam(0x5a2020));
  // 帳場：低い机と、鍵の棚
  lowT(15.4,5.8,1.5,.7);zabu(15.4,6.6);box(1.8,.9,.35,16.6,.45,3.32,dk,true);box(2.4,1.3,.1,15.2,1.5,7.38,dk);for(let i=0;i<14;i++)box(.09,.16,.03,14.2+(i%7)*.33,1.75-(i/7|0)*.5,7.3,gold);
  // 宴会場：御膳が並ぶ。誰も片づけていない
  box(7.6,.22,1.4,2,.11,-4.25+.0,dk,false);
  for(const x of[-.2,2.2,4.4])for(const z of[-2.3,-1.0,.6]){box(.5,.04,.38,x,.3,z,blk);for(const a of[-.2,.2])box(.04,.28,.34,x+a,.14,z,blk);zabu(x,z+.62,0x5a2030);solid(x-.25,z-.19,x+.25,z+.19);}
  hideBox('押し入れ',2,.75,.6,2.6,0,0x8d8364,0xb8ab86);
  // 板場
  box(1.1,.9,2.6,18.8,.45,-2.5,gray,true);box(.6,.9,3.6,20.65,.45,-2.4,gray,true);shelfX(17.4,-4.7);box(.8,1.8,.7,20.5,.9,-.45,gray,true);
  for(let i=0;i<4;i++)box(.03,.22,.05,20.92,1.55,-3.4+i*.4,gray);
  // 大浴場：湯船、洗い場、鏡
  for(const[w,d,x,z]of[[4.4,.25,18.6,-10.7],[4.4,.25,18.6,-8.1],[.25,2.8,16.5,-9.4],[.25,2.8,20.7,-9.4]])box(w,.55,d,x,.275,z,stone);solid(16.4,-10.85,20.85,-8.0);box(4.1,.02,2.5,18.6,.42,-9.4,lamK(0x1f2a26,'gloss'));
  for(let i=0;i<3;i++){box(.35,.28,.35,20,.14,-7.2+i*.75,wood);box(.02,.7,.5,20.95,1.35,-7.2+i*.75,lamK(0x4a5a60,'gloss'));box(.08,.5,.08,20.9,.7,-7.2+i*.75,gray);}hideBox('脱衣棚',.7,1.1,14.45,-9.2,-PI/2,0x5a4128,0x7a5c38);
  // 配電室・厠・階段
  shelfZ(9.35,-7.2);box(.7,1.4,.5,11,.7,-8.7,gray,true);stall(5.6,-8.15,1);stall(6.8,-8.15,1);box(1.4,.1,.45,8.2,.85,-8.7,lamK(0xd6d8d2,'gloss'),true);
  
  // 中庭：枯れ松、灯籠、井戸
  box(.5,.5,.5,9.2,.25,-2.1,stone,true);box(.24,.6,.24,9.2,.8,-2.1,stone);box(.5,.34,.5,9.2,1.2,-2.1,stone);box(.66,.12,.66,9.2,1.43,-2.1,stone);
  for(const[w,d,x,z]of[[1.2,.16,12.7,-.55],[1.2,.16,12.7,.45],[.16,1,12.18,-.05],[.16,1,13.22,-.05]])box(w,.7,d,x,.35,z,stone);solid(12.1,-.65,13.3,.55);box(1.1,.02,1,12.7,.5,-.05,new THREE.MeshBasicMaterial({color:0x020303}));box(1.5,.08,.1,12.7,1.7,-.05,dk);for(const x of[12.05,13.35])box(.1,1.7,.1,x,.85,-.05,dk);box(.02,1,.02,12.7,1.2,-.05,wash);
  for(let i=0;i<6;i++)box(.6,.08,.5,11+Math.sin(i*2)*.15,.03,-2.5+i*.62,stone);
  // 配膳リフトの口
  const lift=(x,z,s)=>{box(.9,1.3,.12,x,.95,z,dk);box(.7,1,.14,x,.95,z+s*.01,new THREE.MeshBasicMaterial({color:0x050404}));};on(0);lift(-1.35,-4.86,1);on(1);lift(21.35,ZO+5.86,-1);
  // ----- 2階 -----
  on(1);
  lowT(8.5,ZO-3.5,1.4,.9);zabu(8.5,ZO-2.7);zabu(8.5,ZO-4.3);futon(10,ZO-4.8);box(1.7,.12,.7,7.6,.06,ZO-5.62,dk);box(.7,1.5,.03,7.6,1.35,ZO-5.88,wash);hideBox('押し入れ',.75,1.7,6.45,ZO-2.6,-PI/2,0x8d8364,0xb8ab86);
  lowT(13.4,ZO-3.3,1.4,.9);futon(12,ZO-4.8,0,0x6a3038);futon(13.4,ZO-4.9,0,0x3a4458);futon(14.9,ZO-4.8,0,0x6a3038);box(.7,1.5,.03,15.9,1.35,ZO-2.4,wash).rotation.y=PI/2;
  lowT(7.7,ZO+3.6,1.4,.9);zabu(7.7,ZO+4.5);futon(5.6,ZO+4.6,0,0x7a4a50);box(1.8,1.5,.05,8.9,.75,ZO+2.1,wash,true);box(.05,1.5,1.2,9.8,.75,ZO+2.7,wash,true);
  // 女将の部屋：鏡台と琴
  box(1,.5,.4,15.4,.25,ZO+5.7,dk,true);box(.6,.9,.04,15.4,1,ZO+5.86,lamK(0x39474c,'gloss'));box(2.2,.16,.36,13,.4,ZO+4.55,wood,true);for(const x of[12.1,13.9])box(.06,.34,.36,x,.17,ZO+4.55,dk);for(let i=0;i<7;i++)box(2.1,.008,.008,13,.5,ZO+4.42+i*.045,wash);zabu(13,ZO+5.2);hideBox('押し入れ',1.8,.75,11.2,ZO+5.55,0,0x8d8364,0xb8ab86);
  // 布団部屋
  for(const[x,z,n]of[[1,ZO-6.4,7],[2.4,ZO-6.4,5],[.7,ZO-2.6,4]]){for(let i=0;i<n;i++)box(1.1,.17,.85,x+Math.sin(i*3)*.05,.09+i*.18,z,lamK([0xb9b4a4,0x8a5a5c,0x6a7484][i%3],'cloth'));solid(x-.55,z-.43,x+.55,z+.43);}hideBox('布団棚',1.2,.8,3.2,ZO-2.55,0,0xa9a394,0xc4beae);
  // 人形の間
  for(let k=0;k<3;k++)box(.4,.3+k*.35,4.2,-1.8+0-(k-2)*.38+0,.15+k*.175,ZO+.5,lamK(0x4a0d10,'cloth'),k===0);solid(-2,ZO-1.6,-.6,ZO+2.6);lowT(1.2,ZO+.6,1.1,.8);box(3.4,.52,.42,1.13,.26,ZO+2.6,lamK(0x4a0d10,'cloth'),true);
  // 階段（下り口）・配膳室
  
  box(.9,.5,1.6,19.9,.25,ZO+2,wood,true);shelfX(19.4,ZO+5.7);
  phone('office',16.6,.96,3.32);phone('hall',-1.7,.1,2.6);phone('ume',4.3,.1,ZO+3);phone('hai',19.9,.56,ZO+1.5);},
 decals({D,i,auto,ZO}){auto(5);
  D(2,'f',9,0,-4,2.2,1,0);D(2,'f',11,0,-4.1,2.2,1,.1);D(2,'f',13,0,-4,2.2,1,-.1);D(4,'f',14.9,0,-4,1.4);D(1,'n',15,1.2,-5+.09,.9,1.3);D(1,'s',10.9,1.3,8-i,1.1,1.5);D(0,'s',9.4,1.4,7.84,.3);D(4,'f',19.4,0,-7.2,1.2);D(0,'f',17.4,.56,-8.1,.25);
  D(4,'f',18.1,0,-1.0,1.2);D(3,'n',18.6,1.5,-5+i,1.4);D(9,'e',6+i,1.4,ZO-4.8,.7,1.5);D(7,'n',9.6,1.45,ZO-6+i,.7,1.4);D(12,'n',12.4,1.6,ZO-6+i,1.6);D(12,'n',14.6,1.5,ZO-6+i,1.5);D(3,'f',12,0,ZO-4,1.1);D(8,'w',16-i,1.4,ZO+3,.7,1.4);D(15,'f',9,0,ZO,1,2.4,PI/2);D(15,'f',11.6,0,ZO+.05,1,2.4,PI/2);
  for(let k=0;k<5;k++)D(10,'w',4-i,1.7-(k%2)*.4,ZO-1.4+.12*k*2+.6,.2,.36,.06*(k-2));for(let k=0;k<3;k++)D(10,'n',11.1+k*.4,2.0-(k%2)*.1,-5+i,.2,.36,.1*(k-1));D(11,'w',4-i,1.4,ZO-6.2,.9);},
 deco(K){const{THREE,put,S,bx1,cy,shroudAt,kimono,drape,doll,hina,stDoll,portrait,candle,litter,win,tube,exitSign,lamp,black,redC,gold,porc,woodO,clothM,basic,mix}=K;
  litter(11,.012,.02);
  // 宴会場：上座に並んだ客
  for(const[x,z,r]of[[-.2,-1.65,PI],[2.2,-1.65,PI+.1],[4.4,-.35,PI-.1],[2.2,1.25,PI],[-.2,1.25,PI+.15]])shroudAt(x,z,r+PI,.86,.8);
  hina(3.6,-4.0+.05);candle(1.6,.22,-3.9,.16);candle(5.6,.22,-3.9,.11);
  // 行灯と提灯
  const paperM=basic({color:0xb07a3c}),red=basic({color:0x8a1c12}),and=(x,z,i=.8)=>{put(bx1,paperM,x,.36,z,0,0,0,.24,.44,.24);for(const a of[-1,1])for(const b of[-1,1])put(bx1,black,x+a*.13,.36,z+b*.13,0,0,0,.02,.62,.02);put(bx1,black,x,.08,z,0,0,0,.3,.05,.3);put(bx1,black,x,.62,z,0,0,0,.3,.03,.3);lamp(x,.6,z,0xff9a45,i,'candle');};
  const cho=(x,z,i=.7)=>{const g=new THREE.SphereGeometry(.17,16,14);put(g,red,x,2.05,z,0,0,0,1,1.25,1);for(const y of[1.84,2.27])put(cy(.09,.09,.04,14),black,x,y,z);put(cy(.006,.006,.35,5),black,x,2.44,z);lamp(x,2.0,z,0xe0401c,i,'candle');};
  and(8.9,-3.4-.9);and(14.4,2.6);and(7.0,.2,.6);and(10.6,ZO+.7);and(4.4,ZO-6.6,.7);and(15.6,ZO-5.6,.7);and(9.4,ZO+5.5,.6);and(17.3,5,.7);and(14.7,ZO+5.6,.7);
  cho(8.6,3.6);cho(11.4,3.6);cho(17,ZO+5.5);cho(10.9,-4.75,.5);
  // 人形の間：段いっぱいの市松人形が、入口を見ている
  const kC=[0x9a2024,0x3a4e78,0x7a3a62,0x4e6238,0xa87028];for(let k=0;k<3;k++)for(let j=0;j<9;j++)stDoll(-1.04-k*.38,.3+k*.35,ZO-1.35+j*.46,Math.PI/2+.1*Math.sin(j*5+k*3),.335+.075*Math.sin(j*3+k*5),kC[(j*2+k)%5]);
  for(let j=0;j<3;j++)portrait(.6+j*.9,1.95,ZO+2.9,PI,.9);candle(1.0,.32,ZO+.35,.12);candle(1.5,.32,ZO+.8,.08);lamp(.4,.7,ZO+.6,0xff8a3a,.9,'candle');
  kimono(15.5,ZO+1.5);shroudAt(12.7,ZO-4.8+.4,0,.9,.35);
  // 掛け軸
  for(const[x,z,ry]of[[7.6,ZO-5.86,0]]){put(bx1,black,x,1.35,z+.01,0,ry,0,.4,.05,.02);put(new THREE.SphereGeometry(.1,12,10),black,x,1.6,z+.0,0,0,0,1,1.3,.12);put(bx1,black,x,1.2,z+.005,0,0,.1,.03,.6,.01);}
  // 中庭：枯れ松と、井戸からのぞくもの
  const br=(p,r)=>put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p.map(q=>new THREE.Vector3(...q))),18,r,7),woodO,0,0,0);
  const tr=(p,r)=>{const m=put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p.map(q=>new THREE.Vector3(q[0]-9.4,q[1],q[2]+.2))),18,r,8),S({color:0x2a221a,roughness:.95}),9.4,0,-.2);return m;};
  tr([[9.4,0,-.2],[9.5,.7,-.1],[9.2,1.4,-.3],[9.6,2.1,-.1],[9.5,2.6,-.2]],.09);tr([[9.25,1.3,-.3],[9.9,1.7,-.7],[10.5,1.8,-.6],[10.9,2.1,-.9]],.035);tr([[9.4,1.7,-.2],[8.9,2.1,.2],[8.5,2.2,.5]],.03);tr([[9.6,2.1,-.1],[10.2,2.3,.4],[10.6,2.5,.5]],.028);
  put(new THREE.SphereGeometry(.13,18,14),black,12.7,.74,.1,0,0,0,1,1.05,1);put(bx1,black,12.7,.6,.2,0,0,0,.24,.34,.12);for(const s of[-1,1])for(let k=0;k<4;k++)put(new THREE.CapsuleGeometry(.011,.07,3,6),porc,12.7+s*.24+k*.024,.71,.37,1.35,0,0);
  lamp(11,2.3,-1,0x7fa6d8,1.1);
  for(const[x,z,ry]of[[8.5,ZO-5.91,0],[13.5,ZO-5.91,0],[7,ZO+5.91,PI],[5,ZO-6.91,0],[.9,-4.91,0],[4,-4.91,0]]){win(x,z,ry);lamp(x,1.7,z+(ry?-.7:.7),0x6fa4e0,.5);}
  drape(3,1.0,18.6,2.05,-5.12,0,clothM,.04);tube(17.4,-3.6);tube(18,-7,0,1.2);tube(19.8,ZO+3.4,0,1.1);exitSign(10,7.9,PI,2.44);exitSign(16.08,2,PI/2);exitSign(17.92,ZO,-PI/2);
  lamp(12.6,2,-8,0xc22418,.6);}
};

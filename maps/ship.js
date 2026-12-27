// 客船「朝凪丸」：4〜8人用の広いマップ。下は機関室のある下層デッキ、上は客室デッキ。各階に1体ずつ、ヒトミシリがいる
const ZO=-30,PI=Math.PI;
export default {
 two:1,noq:1,tune:{t1:640,t2:960,tEnd:1200},big:1,
 props:[['crate',4.2,5.5,0],['crate',10.9,.5,0],['cratel',8.6,2.9,PI/2],['crate',42.4,5.4,0],['cratel',35.4,.5,0],['crate',19.6,-6.9,0],['bench',18,8.95,PI],['bench',35,-2.0,0],['stool',18.4,ZO+10.6,0],['stool',19.8,ZO+10.6,0],['stool',21.2,ZO+10.6,0],['tround',5.4,ZO+3.6,0],['tround',5.4,ZO+9.2,0],['tround',9.4,ZO+10.4,0],['tround',12.8,ZO+3.4,0],['dine',4.6,ZO+3.6,PI/2],['dine',6.2,ZO+3.6,-PI/2],['dine',4.6,ZO+9.2,PI/2],['dine',12.0,ZO+3.4,PI/2],['dine',9.4,ZO+11.2,PI],['armc',24.0,ZO+4.6,PI/2],['armc',28.9,ZO+4.4,-PI/2],['tside',26.4,ZO+3.2,0],['lounge',38.2,ZO+5.1,PI],['tround',36.6,ZO+3.6,0],['plant',.5,ZO-.5,0],['plant2',45.4,ZO+7.8,0],['vaseb',31.2,ZO+5.4,0],['lounge',44.9,ZO+12.0,PI],['lampi',22,-1.2,0,.7,'c'],['lampi',33,ZO+7.2,0,.7,'c'],['lampi',11,ZO-1.2,0,.7,'c']],
 ZO,split:-13,look:{wall:'w_ship',wall2:'w_depa',wall3:'w_ship',ceil:'c_ship',ceil2:'c_ship',trim:0x2a2622,rail:2},wall:'board',ceil:'white',floor:'steel',wallLo:['#8c9088','#46564c','#23211c'],frame:0x3a2a1c,doorSt:'steel',doorC:0x4a2e1c,signBg:'#16232c',signFg:'#d8cba0',exitC:0x5a3a2a,ambI:1.1,closetK:'wood',
 rooms:{
  corr:{n:'下層通路',hub:1,fl:'steel',rs:[[0,-2.4,22,0],[22,-2.4,46,0],[0,0,2.4,6],[43.6,0,46,6],[22,0,24.4,6],[0,6,22,8.4],[22,6,46,8.4]]},
  entry:{n:'乗船口',h:4,r:[15,8.4,29,14],fl:'plank',w:[0,0x9c9a86,0x4e6258,0]},yubin:{n:'郵便室',r:[6,8.4,15,13.4],pp:34,fl:'lino',w:[0,0xa39a80,0x6a5a44,0]},wc:{n:'洗面所',r:[1,8.4,6,12.4],fl:'tile',pp:1,w:[0,0xa8b4b0,0x8aa0a0,3]},imu:{n:'医務室',r:[29,8.4,37,13.4],fl:'tile',pp:4,w:[0,0xb0bab2,0x7c988c,0]},office:{n:'事務長室',r:[37,8.4,46,12.8],fl:'lino',pp:24,w:[0,0x9c9078,0x6e5a40,0]},
  nimotsu:{n:'荷物室',r:[2.4,0,12,6],pp:3,w:[0,0x8e8c80,0x6a5a48,0]},sentaku:{n:'洗濯室',r:[12,0,22,6],fl:'tile',pp:2,w:[0,0xa2b0b0,0x7898a0,3]},chubo:{n:'厨房',r:[24.4,0,34,6],fl:'tile',pp:2,w:[0,0xb2b6aa,0x94a498,3]},shokuryo:{n:'食料庫',r:[34,0,43.6,6],fl:'conc',pp:3,w:[0,0x94988c,0x68745c,0]},
  st1:{n:'階段',st:1,r:[0,-7.4,4,-2.4],w:[0,0x98988c,0x5c6a60,0]},kikan:{n:'機関室',h:4.2,r:[4,-10,17,-2.4],pp:2,w:[0,0x7e7a6c,0x5c3a28,0]},store:{n:'発電機室',r:[17,-7.4,22,-2.4],w:[0,0x86847a,0x6a4030,0]},nen:{n:'燃料庫',r:[22,-8,29,-2.4],pp:2,w:[0,0x7c766a,0x5a4638,0]},senin:{n:'船員室',r:[29,-8,38,-2.4],pp:9,fl:'lino',w:[0,0x8c9688,0x4c6472,0]},kogu:{n:'工具室',r:[38,-7,42,-2.4],pp:3,w:[0,0x8a8678,0x64503c,0]},ev1:{n:'エレベーター',st:1,r:[42,-6.4,46,-2.4],pp:0,w:[0,0x98988c,0x5c6a60,0]},
  corr2:{n:'客室通路',hub:1,fl:'carpet',rs:[[0,ZO-2.4,22,ZO],[22,ZO-2.4,46,ZO],[30,ZO,32.4,ZO+6],[43.6,ZO,46,ZO+6],[16,ZO+6,31,ZO+8.4],[31,ZO+6,46,ZO+8.4]]},
  ball:{n:'大広間',h:4.4,r:[2,ZO,16,ZO+12],fl:'parq',pp:6,w:[0,0xa8906c,0x5c2c24,2]},tosho:{n:'図書室',r:[16,ZO,23,ZO+6],fl:'carpet',pp:22,tint:0x90a088,w:[0,0x7c7458,0x4c3420,6]},kitsu:{n:'喫煙室',r:[23,ZO,30,ZO+6],fl:'carpet',pp:4,tint:0xa88868,w:[0,0x6e5a44,0x44281c,6]},toku:{n:'特等客室',r:[32.4,ZO,43.6,ZO+6],fl:'carpet',pp:4,tint:0x9088b0,w:[0,0x86707c,0x5a3a48,2]},
  st2:{n:'階段',st:1,r:[0,ZO-7.4,4,ZO-2.4],fl:'carpet',w:[0,0x9c8a70,0x5a3a28,1]},kya1:{n:'201号室',r:[4,ZO-7.4,10,ZO-2.4],fl:'carpet',pp:4,w:[0,0xa4907c,0x6a4438,1]},kya2:{n:'202号室',r:[10,ZO-7.4,16,ZO-2.4],fl:'carpet',pp:4,tint:0x88a0a8,w:[0,0x7e9098,0x44586a,4]},kya3:{n:'203号室',r:[16,ZO-7.4,22,ZO-2.4],fl:'carpet',pp:4,tint:0xa8a078,w:[0,0xa09c70,0x605c38,4]},sou:{n:'操舵室',h:3.4,r:[22,ZO-9.4,34,ZO-2.4],fl:'plank',pp:12,w:[1,0x949a90,0x5c6e68,0]},musen:{n:'無線室',r:[34,ZO-7,42,ZO-2.4],fl:'lino',pp:18,w:[1,0x868c80,0x586458,0]},ev2:{n:'エレベーター',st:1,r:[42,ZO-6.4,46,ZO-2.4],pp:0,w:[1,0x98988c,0x5c6a60,0]},
  bar:{n:'バー',r:[16,ZO+8.4,24,ZO+13.4],fl:'parq',pp:3,w:[0,0x6c4c44,0x3c2018,2]},yugi:{n:'遊戯室',r:[24,ZO+8.4,33,ZO+13.4],fl:'carpet',pp:14,tint:0x88a880,w:[0,0x748064,0x44502c,1]},biyo:{n:'美容室',r:[33,ZO+8.4,38,ZO+12.6],fl:'check',pp:3,w:[0,0xb498a0,0x8c6470,4]},sencho:{n:'船長室',r:[38,ZO+8.4,46,ZO+12.8],fl:'plank',pp:14,w:[0,0x847054,0x4c3018,6]}},
 doors:[{x:2.7,z:-2.4},{x:7,z:-2.4},{x:14.5,z:-2.4},{x:20.6,z:-2.4,lk:'key'},{x:25.5,z:-2.4},{x:33,z:-2.4},{x:39.8,z:-2.4},{x:44,z:-2.4},{x:38,z:-5,ax:'x',room:'kogu'},
  {x:6,z:0},{x:15,z:0},{x:28,z:0},{x:38,z:0},{x:9,z:6},{x:19,z:6},{x:31,z:6},{x:40.5,z:6},{x:34,z:3,ax:'x',room:'shokuryo'},
  {x:4.4,z:8.4},{x:10,z:8.4},{x:19,z:8.4},{x:25,z:8.4},{x:32,z:8.4},{x:41,z:8.4},{x:15,z:11.4,ax:'x',room:'yubin'},{x:29,z:11.4,ax:'x',room:'imu'},
  {x:2.7,z:ZO-2.4,st:'wood'},{x:7,z:ZO-2.4,st:'wood'},{x:13,z:ZO-2.4,st:'wood'},{x:19,z:ZO-2.4,st:'wood'},{x:26,z:ZO-2.4},{x:37,z:ZO-2.4},{x:44,z:ZO-2.4},{x:34,z:ZO-5,ax:'x',room:'musen'},
  {x:5,z:ZO,st:'wood'},{x:12,z:ZO,st:'wood'},{x:16,z:ZO+7.2,ax:'x',room:'ball',st:'wood'},{x:19,z:ZO,st:'wood'},{x:26,z:ZO,st:'wood'},{x:37,z:ZO,st:'wood'},{x:20,z:ZO+6,st:'wood'},{x:30,z:ZO+3,ax:'x',room:'kitsu',st:'wood'},{x:39,z:ZO+6,st:'wood'},
  {x:20,z:ZO+8.4,st:'wood'},{x:28,z:ZO+8.4,st:'wood'},{x:35.5,z:ZO+8.4,st:'wood'},{x:42,z:ZO+8.4,st:'wood'},{x:24,z:ZO+11,ax:'x',room:'yugi',st:'wood'}],
 shut:[[22,-1.2],[22,ZO-1.2]],
 links:[{sa:[1.1,-4.3,0,-1,3,1.9],sb:[1.1,ZO-4.3,0,-1,3,1.9],ax:2.9,az:-5.5,bx:2.9,bz:ZO-5.5,t:2.6,oa:[2.9,-3.7,PI],ob:[2.9,ZO-3.7,PI]},{ax:44,az:-5.0,bx:44,bz:ZO-5.0,t:3.4,oa:[44,-4.0,PI],ob:[44,ZO-4.0,PI],pa:[44,-5.8],pb:[44,ZO-5.8]}],
 exit:[22,13.9],breaker:[21.86,-5.2],memo:[33,1,3],score:{p:[33,1,3.1],at:[33,3.1]},
 nest:[33.5,-5.6],nest2:[27,ZO-5.6],start:[[21.4,11.8,0],[24,ZO+7.2,PI/2],[22.8,11.4,0],[25.6,ZO+7.2,PI/2]],hello:['客船の乗船口。船は、まだ少し揺れている','客室デッキの通路で目を覚ました。どこかで、蓄音機が鳴っている'],ut:[9,ZO+6],
 lit:['chubo','imu','kikan','ball','toku','sou'],
 cams:[{n:'乗船口',room:'entry',p:[15.4,2.7,8.8],l:[21.6,.6,12]},{n:'機関室',room:'kikan',p:[16.6,2.9,-2.8],l:[10.4,.6,-6.6]},{n:'洗濯室',room:'sentaku',p:[21.6,2.4,.4],l:[16.4,.6,3.6]},{n:'船員室',room:'senin',p:[29.4,2.4,-2.8],l:[34,.6,-5.6]},{n:'食料庫',room:'shokuryo',p:[43.2,2.4,.4],l:[38.4,.6,3.6]},{n:'医務室',room:'imu',p:[29.4,2.4,8.8],l:[33.4,.6,11.4]},{n:'下層 北通路',room:'corr',p:[45.6,2.4,-1.2],l:[34,.5,-1.2]},
  {n:'大広間',room:'ball',p:[2.4,3.1,ZO+.4],l:[9,.5,ZO+6.4]},{n:'201号室',room:'kya1',p:[4.4,2.4,ZO-2.8],l:[7.4,.6,ZO-5.4]},{n:'203号室',room:'kya3',p:[21.6,2.4,ZO-2.8],l:[18.6,.6,ZO-5.4]},{n:'操舵室',room:'sou',p:[22.4,2.6,ZO-2.8],l:[28,.6,ZO-6.2]},{n:'特等客室',room:'toku',p:[32.8,2.4,ZO+.4],l:[38,.6,ZO+3.4]},{n:'バー',room:'bar',p:[23.6,2.4,ZO+8.8],l:[19.6,.6,ZO+11.4]},{n:'客室 北通路',room:'corr2',p:[.4,2.4,ZO-1.2],l:[11,.5,ZO-1.2]}],
 lair:[['wc',4.4,9.8,PI],['nimotsu',4.4,3.4,-PI/2],['nen',23.6,-4.2,-PI/2],['kogu',39.2,-4.0,PI],['biyo',36.8,ZO+9.8,PI/2],['kitsu',26,ZO+1.8,0],['musen',35.4,ZO-4.4,-PI/2]],
 spots:{safe:[[33,2,1]],sw:[[33,2,1]],card:[[33,1,ZO+2]],lev:[[33,ZO+2,1]],bat:[[44.4,.8,11.6],[31.0,.96,12.7],[36.6,.8,ZO-5.7],[41.4,.82,ZO+11.6]]},
 t:{fl:['下層デッキ','客室デッキ'],exit:'乗船口の扉',exitA:'乗船口から船を降りる',pad:'乗船口の電子錠',store:'発電機室',power:'配電盤',close:'出港',lad:'エレベーター',ladUse:'エレベーターを動かして、下層デッキへ下りる',ladMsg:'エレベーターが動きだした。行き来できる',pa1:'船内放送「ご乗船のみなさま、まもなく出港いたします。お見送りの方は、お急ぎください」',pa2:'船内放送「出港まで、あと4分です。もう、降りられません」'},
 posters:[[10.4,-.092,'s','救命胴衣の着け方'],[31.6,-.092,'s','船内案内図'],[5,6.092,'n','火気厳禁'],[36,6.092,'n','点呼表'],[9.4,ZO-.092,'s','今夜の舞踏会'],[33.8,ZO-.092,'s','乗客名簿'],[27,ZO+8.492,'n','出港のお知らせ']],
 build(K){const{box,lam,lamK,solid,on,chair,desk,shelfZ,shelfX,hideBox,hide,ajar,phone,stall,bed,THREE}=K;
  const st=lamK(0x7c8486,'metal'),dst=lamK(0x4a5254,'metal'),rst=lamK(0x6a3c24,'metal'),wd=lamK(0x4a2c1a,'wood'),blk=lamK(0x141618,'gloss'),wh=lamK(0xa2a294,'gloss'),brs=lamK(0x8c6a2c,'metal'),red=lamK(0x5e1418,'cloth'),grn=lamK(0x2c4a38,'cloth'),cvs=lamK(0x7a6e54,'cloth'),gls=lam(0x9fc0c4,{transparent:true,opacity:.2,depthWrite:false});gls.userData.k='gloss';
  const L0=[0x6a726e,0x8d9791],W0=[0x4a2418,0x6a3a28];
  on(0);
  // 乗船口：舷門と救命ボート、受付
  box(2.6,1.05,.6,27.3,.52,9.6,wd,true);box(2.7,.04,.7,27.3,1.06,9.6,brs);solid(15.9,11.9,20.1,13.3);hideBox('救命胴衣の棚',.7,1.2,15.4,9.6,-PI/2,...W0);hideBox('掃除用具入れ',1.1,.7,27.9,13.55,0,...L0);
  // 郵便室
  shelfX(8.4,13.1);shelfX(12,13.1);box(3.2,.8,.9,10.4,.4,11.0,wd,true);for(let i=0;i<8;i++)box(.42,.3,.32,7.0+(i%4)*.46,.15+(i>3?.3:0),9.2,cvs).rotation.y=i;hideBox('郵便袋の棚',.7,1.2,14.6,9.5+.1,PI/2,...W0);
  // 洗面所
  stall(1.65,11.6);stall(2.75,11.6);box(.5,.12,2.0,5.7,.85,10.9,wh,true);
  // 医務室
  bed(35.8,11.8);bed(33.9,11.8);desk(30.6,12.8);chair(30.6,12.0,0,0);box(1.0,1.8,.4,31.0,.9,8.75,wh,true);box(.04,1.7,2.0,34.85,.95,11.8,lamK(0x8f9a94,'cloth'));hideBox('薬品庫',.7,1.1,36.6,9.4,PI/2,...L0);
  // 事務長室
  desk(44.4,11.9);chair(44.4,11.0);shelfZ(45.7,9.6+.4);shelfX(39.2,12.5);box(1,1.1,.7,41.8,.55,12.4,dst,true);hideBox('ロッカー',.7,1.0,37.4,9.6+.2,-PI/2,...L0);
  // 荷物室：積まれたトランクと、網
  const tr=(x,y,z,w,h,d,c)=>{box(w,h,d,x,y+h/2,z,lamK(c,'wood'));for(const s of[-.3,.3])box(.05,h+.02,d+.02,x+s*w,y+h/2,z,brs);};
  tr(3.4,0,1.0,1.4,.6,.8,0x4a2a1c);tr(3.4,.6,1.0,1.1,.4,.7,0x2c3a30);solid(2.7,.6,4.1,1.4);tr(11.3,0,3.2,.9,.7,1.4,0x5a3a22);tr(11.3,.7,3.2,.8,.4,1.1,0x3a2030);solid(10.8,2.5,11.8,3.9);shelfX(6.6,5.65);hideBox('大きなトランク',1.2,.8,9.0,.45,PI,0x5a4326,0x70552f);
  // 洗濯室
  for(let i=0;i<4;i++){box(.95,1.05,.8,13.2+i*1.15,.52,5.5,wh,true);const d=new THREE.Mesh(new THREE.CylinderGeometry(.28,.28,.05,20),blk);d.rotation.x=PI/2;d.position.set(13.2+i*1.15,.55,5.08);K.P.add(d);}box(2.6,.8,.9,17.2,.4,2.6,wd,true);for(let i=0;i<5;i++)box(.5,.12,.36,16.3+i*.45,.86+(i%2)*.1,2.6,lamK([0x9a9684,0x5a1a1c,0x8a8674][i%3],'cloth')).rotation.y=i*.4;hideBox('リネン庫',.7,1.2,12.45,3.4,-PI/2,...L0);
  // 厨房
  box(4.4,.9,.8,29.2,.45,3.0,st,true);box(2.8,.9,.6,27,.45,5.65,st,true);box(1.1,1.9,.7,24.85+.1,.95,1.0,wh,true);box(2.2,1.0,.7,31.8,.5,.4,dst,true);hideBox('食器庫',.7,1.1,33.6,4.7,PI/2,...L0);
  // 食料庫
  shelfZ(43.3,2.6);shelfX(39.2-.2,2.9);for(const[x,z]of[[35,5.2],[36,5.4],[41.4,1]]){const b=new THREE.Mesh(new THREE.CylinderGeometry(.34,.34,.9,18),wd);b.position.set(x,.45,z);K.P.add(b);solid(x-.34,z-.34,x+.34,z+.34);}hideBox('大きな木箱',1.2,.8,41.6-.2+.6,5.55-.0,0,0x5a4326,0x70552f);
  // 機関室：2基の主機と太い管
  for(const x of[7.6,12.6]){solid(x-1.7,-7.6,x+1.7,-5.6);}
  for(const[y,z,r]of[[3.4,-9.4,.26],[3.0,-9.2,.14],[3.5,-3.4,.2]]){const c=new THREE.Mesh(new THREE.CylinderGeometry(r,r,12.8,16),rst);c.rotation.z=PI/2;c.position.set(10.5,y,z);K.P.add(c);}box(1.6,1.7,.5,10.1,.85,-9.7,dst,true);hideBox('制御盤の裏',.7,1.1,4.4,-8.8,-PI/2,...L0);hideBox('工具棚',.7,1.1,16.6,-8.8,PI/2,...L0);
  // 発電機室・燃料庫
  box(2.0,1.2,1.1,18.6,.6,-6.6,dst,true);box(.8,1.7,.4,17.5,.85,-3.4+.2,st,true);
  for(const[x,z]of[[23,-7.3],[24.1,-7.3],[27.2,-7.3],[28.3,-7.3],[28.3,-6.3]]){const b=new THREE.Mesh(new THREE.CylinderGeometry(.32,.32,.95,18),rst);b.position.set(x,.47,z);K.P.add(b);solid(x-.32,z-.32,x+.32,z+.32);}hideBox('保管庫',.7,1.1,28.6,-4.4,PI/2,...L0);
  // 船員室：2段ベッド
  for(const x of[30.2,32.2,34.2]){bed(x,-6.9);box(.95,.1,2,x,1.55,-6.9,st);box(.9,.14,1.9,x,1.66,-6.9,lamK(0x4c5a5c,'cloth'));for(const a of[-.44,.44])for(const b of[-.95,.95])box(.04,1.9,.04,x+a,.95,-6.9+b,st);}box(1.2,.74,.7,36.6,.37,-7.4,wd,true);hideBox('船員ロッカー',.7,1.1,37.6,-3.7+.0,PI/2,...L0);
  // 工具室
  shelfX(40.4,-6.7);box(.6,.9,1.6,41.65,.45,-4.4,wd,true);
  const cage=z=>{for(const s of[-1,1])box(.06,2.2,.8,44+s*.95,1.1,z,st);box(1.9,.3,.1,44,2.35,z+.35,st);box(1.8,2.1,.1,44,1.05,z-.22,blk);};cage(-6.1);
  // ----- 客室デッキ -----
  on(1);cage(ZO-6.1);
  // 大広間：舞台とピアノ
  box(1.7,.95,1.4,3.6,.62,ZO+6.4,blk,true);box(1.6,.1,1.3,3.6,1.14,ZO+6.4,blk);box(.3,.72,1.3,4.6,.36,ZO+6.4,blk);box(.35,.5,.9,5.2,.25,ZO+6.4,red);hideBox('幕の裏',1.2,.7,14.6,ZO+11.6,0,0x5e1418,0x6e1c22);hideBox('食器戸棚',.7,1.2,2.4,ZO+10.6,-PI/2,...W0);
  // 図書室・喫煙室
  shelfX(17.4,ZO+5.7);shelfX(22-.1,ZO+.35);shelfZ(16.35,ZO+2.4);box(2.0,.74,1.0,20.4,.37,ZO+3.2,wd,true);hideBox('本棚の裏',.7,1.1,22.6,ZO+4.4,PI/2,...W0);
  box(2.6,1.0,.5,26.4,.5,ZO+5.7,wd,true);box(.5,1.1,1.6,23.35,.55,ZO+2.2,wd,true);hideBox('酒棚',1.1,.7,28.6,ZO+.4,PI,...W0);
  // 特等客室
  bed(41.6,ZO+1.4,0,0x6a3a4a);bed(40.65,ZO+1.4,0,0x6a3a4a);box(.55,.55,.5,39.6,.27,ZO+.45,wd,true);box(1.6,.8,.5,34.4,.4,ZO+5.65,wd,true);hideBox('洋服だんす',.7,1.2,43.2,ZO+4.4,PI/2,...W0);
  // 客室
  for(const x of[4,10,16]){bed(x+1.0,ZO-6.2);box(.5,.55,.45,x+1.85,.27,ZO-7.05,wd,true);box(1.2,.74,.5,x+5.3-.1,.37,ZO-3.0+.2-.0,wd,true);hideBox('洋服だんす',.7,1.1,x+5.6,ZO-5.6,PI/2,...W0);}
  // 操舵室：舵輪と計器
  box(6,1.0,.7,28,.5,ZO-8.4,wd,true);box(5.6,.3,.5,28,1.1,ZO-8.5,dst);box(1.2,1.1,.6,24,.55,ZO-6.4,brs,true);box(1.8,.9,1.2,31.4,.45,ZO-5.4,wd,true);hideBox('海図の棚',.7,1.1,33.6,ZO-7.4,PI/2,...W0);
  // 無線室
  desk(38.2,ZO-6.5);box(1.7,.7,.4,38.2,1.1,ZO-6.7,dst);chair(38.2,ZO-5.7);shelfZ(41.7,ZO-4.6-.2);hideBox('機材ロッカー',.7,1.0,34.4,ZO-6.4,-PI/2,...L0);
  // バー・遊戯室・美容室・船長室
  box(5.2,1.08,.6,20.2,.54,ZO+11.6,wd,true);box(5.3,.05,.72,20.2,1.1,ZO+11.6,brs);shelfX(18.8,ZO+13.1);shelfX(21.4,ZO+13.1);hideBox('ワイン棚',.7,1.2,16.4,ZO+9.7,-PI/2,...W0);
  box(2.3,.8,1.3,27.4,.4,ZO+11.0,wd,true);box(2.1,.03,1.1,27.4,.82,ZO+11.0,grn);const rt=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,.8,26),wd);rt.position.set(30.8,.4,ZO+11.4);K.P.add(rt);solid(30.25,ZO+10.85,31.35,ZO+11.95);hideBox('遊具入れ',.7,1.2,32.6,ZO+9.7,PI/2,...W0);
  for(const z of[9.9,11.4]){box(.5,.5,.5,34.4,.45,ZO+z,red,true);box(.5,.6,.1,34.4,.95,ZO+z+.25,red);box(.04,.9,.6,33.13,1.5,ZO+z,lamK(0x4a5a60,'gloss'));}box(.9,1.8,.4,36.9,.9,ZO+12.3,wh,true);
  desk(41.4,ZO+12.0);chair(41.4,ZO+11.2);bed(39.0,ZO+11.6);hideBox('洋服だんす',.7,1.1,45.6,ZO+9.6,PI/2,...W0);box(1.2,1.0,.45,43.6,.5,ZO+12.5,wd,true);
  phone('entry',26.8,1.13,9.6);phone('office',43.8,.81,11.8);phone('senin',36.6,.8,-7.4);phone('sentaku',18.2,.86,2.7);phone('musen',37.6,.81,ZO-6.3);phone('ball',3.4,1.25,ZO+6.4);phone('bar',18.4,1.18,ZO+11.6);},
 decals({D,i,auto}){auto(31,[13,5,13,13,6,3,13,0,5],[3,5,5,5,4],.2);
  for(let k=0;k<7;k++)D(15,'f',26+k*2.6,0,-1.2+.2*Math.sin(k*2),1,2.4,PI/2);D(4,'f',33.4,0,-4.2,1.6);D(2,'f',33,0,-2.6,1,2.4);D(3,'f',17.4,0,1.4,1.2);D(0,'s',21.2,1.4,13.94,.3);D(0,'s',22.8,1.2,13.94,.32);D(1,'e',15+i,1.3,12.9,1,1.4);
  for(let k=0;k<6;k++)D(15,'f',18+k*2.6,0,ZO+7.2+.2*Math.sin(k*2),1,2.4,-PI/2);D(4,'f',9,0,ZO+6.6,2.2);D(2,'f',9,0,ZO+4.2,1,2.6);D(12,'n',10.4,1.6,ZO+i,1.4);D(8,'s',13,1.5,ZO-2.4-i,.7,1.4);D(9,'n',27,1.6,ZO-9.4+i,.8,1.6);D(3,'f',28.2,.0,ZO-7.4,1.4);D(11,'n',7,1.4,ZO-7.4+i,1.1);D(14,'s',44.4,1.5,ZO+12.8-i,.5);},
 deco(K){const{THREE,put,S,bx1,cy,shroudAt,kimono,drape,doll,portrait,candle,litter,tube,exitSign,lamp,black,rust,clothM,redC,porc,gold,woodO,basic,tx,cv,blot,plane2}=K;
  litter(53,.01,.05);
  const steel=S({color:0x7c8486,metalness:.6,roughness:.45}),glow=basic({color:0x20384a});
  // 丸窓：外は黒い海。ときどき、何かが貼りついている
  const seaT=tx(cv(256,(g,n)=>{const q=g.createLinearGradient(0,0,0,n);q.addColorStop(0,'#1c3a4c');q.addColorStop(.5,'#10242f');q.addColorStop(1,'#040b10');g.fillStyle=q;g.fillRect(0,0,n,n);blot(g,n,[2,8,12],.8,[4,9,30]);}),true,false),seaH=tx(cv(256,(g,n)=>{const q=g.createLinearGradient(0,0,0,n);q.addColorStop(0,'#1c3a4c');q.addColorStop(1,'#050d13');g.fillStyle=q;g.fillRect(0,0,n,n);g.fillStyle='rgba(150,170,160,.62)';g.beginPath();g.ellipse(128,140,60,78,0,0,7);g.fill();g.fillStyle='#04080a';for(const x of[-24,24]){g.beginPath();g.ellipse(128+x,122,12,16,0,0,7);g.fill();}g.beginPath();g.ellipse(128,178,16,24,0,0,7);g.fill();}),true,false);
  const port=(x,z,ry,h=0)=>{const o=[Math.sin(ry),Math.cos(ry)],m=new THREE.Mesh(new THREE.CircleGeometry(.24,30),basic({map:h?seaH:seaT}));m.position.set(x+o[0]*.012,1.62,z+o[1]*.012);m.rotation.y=ry;m.userData.keep=1;put(bx1,black,0,-9,z,0,0,0,.001);K.hdF[K.flo(z)].add(m);put(new THREE.TorusGeometry(.27,.045,10,34),gold,x+o[0]*.03,1.62,z+o[1]*.03,0,ry,0);for(let i=0;i<8;i++){const a=i/8*6.283;put(cy(.012,.012,.03,6),rust,x+o[0]*.07+Math.cos(a)*.27*Math.cos(ry),1.62+Math.sin(a)*.27,z+o[1]*.07-Math.cos(a)*.27*Math.sin(ry),PI/2,ry,0);}};
  for(const x of[8,12.6])port(x,13.31,PI);port(31.4+.6,13.31,PI);port(43,12.71,PI,1);port(16.6,13.91,PI);port(27.0-.6,13.91,PI);port(33.2,-7.91,0,1);
  for(const x of[7.2,13.2,19.2])port(x,ZO-7.31,0,x>13&&x<14);port(17.6+.0,ZO+13.31,PI);port(23,ZO+13.31,PI);port(26.6,ZO+13.31,PI,1);port(31,ZO+13.31,PI);port(43.6-1.2,ZO+12.71,PI);
  // 操舵室：前面の大きな窓と舵輪
  for(let i=0;i<5;i++){plane2(1.9,1.1,basic({map:seaT}),24+i*2.0,1.95,ZO-9.3);for(const s of[-1,1])put(bx1,steel,24+i*2.0+s*.98,1.95,ZO-9.28,0,0,0,.07,1.2,.06);}
  const wheel=(x,y,z)=>{put(new THREE.TorusGeometry(.42,.035,10,40),woodO,x,y,z);put(cy(.07,.07,.12,18),gold,x,y,z,PI/2);for(let i=0;i<8;i++){const a=i/8*PI;if(i<4)put(cy(.017,.017,1.12,8),woodO,x,y,z,0,0,a);}};wheel(28,1.45,ZO-7.95);put(cy(.03,.04,.9,10),gold,28,1,ZO-8.1,.3);
  for(let i=0;i<7;i++){put(new THREE.CylinderGeometry(.13,.13,.03,22),gold,25.8+i*.72,1.3,ZO-8.22,PI/2);put(new THREE.CircleGeometry(.11,22),porc,25.8+i*.72,1.3,ZO-8.2);put(bx1,black,25.8+i*.72,1.33,ZO-8.195,0,0,i*1.3,.012,.09,.004);}
  // 通路の配管と、防水扉の枠
  for(const[x0,x1,z]of[[0,22,-2.12],[24,46,-2.12],[0,22,8.12],[24,46,8.12]])for(const[y,r]of[[2.44,.055],[2.3,.032]])put(cy(r,r,x1-x0,10),r>.05?rust:steel,(x0+x1)/2,y,z,0,0,PI/2);
  for(const[x,z]of[[9,-1.2],[33,-1.2],[14,7.2],[36,7.2]]){for(const s of[-1,1])put(bx1,steel,x,1.3,z+s*1.12,0,0,0,.14,2.6,.12);put(bx1,steel,x,2.52,z,0,0,0,.14,.14,2.3);}
  // 浮き輪
  const ring=(x,y,z,ry)=>{put(new THREE.TorusGeometry(.27,.07,12,34),porc,x,y,z,0,ry,0);for(let i=0;i<4;i++){const a=i*PI/2+.4;put(bx1,redC,x+Math.cos(a)*.27*Math.cos(ry),y+Math.sin(a)*.27,z-Math.cos(a)*.27*Math.sin(ry),0,ry,a,.16,.12,.16);}};ring(20,1.6,13.8,PI);ring(24.2,1.6,13.8,PI);ring(24.0,1.6,ZO+6.12,0);
  // 大広間：白い布の客が踊りの輪で止まっている。シャンデリア
  for(let i=0;i<7;i++){const a=i/7*6.283;shroudAt(9.2+Math.cos(a)*2.3,ZO+6.6+Math.sin(a)*2.0,a,1.22,1.24);}
  put(cy(.012,.012,1.1,6),black,9.2,3.9,ZO+6.6);for(const[r,y,n]of[[.75,3.3,12],[.42,3.55,8]]){put(new THREE.TorusGeometry(r,.02,8,40),gold,9.2,y,ZO+6.6,PI/2);for(let i=0;i<n;i++){const a=i/n*6.283;candle(9.2+Math.cos(a)*r,y,ZO+6.6+Math.sin(a)*r,.1);put(new THREE.ConeGeometry(.02,.14,6),porc,9.2+Math.cos(a)*r,y-.1,ZO+6.6+Math.sin(a)*r,PI);}}lamp(9.2,2.9,ZO+6.6,0xffb060,1.2);
  drape(5,2.8,9,1.6,ZO+11.88,PI);drape(1.6,2.8,2.16,1.6,ZO+3.2,PI/2);portrait(8.4,1.9,ZO+.09,0,1.7);portrait(14.6,1.9,ZO+.09,0,1.3);
  // 蓄音機
  put(bx1,woodO,14.6,.45,ZO+8.8,0,0,0,.6,.9,.6);put(new THREE.ConeGeometry(.32,.6,24,1,true),S({color:0x8a6a2c,metalness:.7,roughness:.35,side:THREE.DoubleSide}),14.6,1.35,ZO+8.8,2.3,.5,0);
  // 客室：片方のベッドだけ、ふくらんでいる
  put(new THREE.SphereGeometry(.42,24,16),clothM,11,.7,ZO-6.1,0,0,0,.66,.42,1.8);drape(1.5,1.4,7.2,1.7,ZO-7.12,0,redC,.04);drape(1.5,1.4,19.2,1.7,ZO-7.12,0,redC,.04);
  shroudAt(37.8,ZO+4.8,PI,.95,.95);kimono(33.2,ZO+1.0,.6);shroudAt(24.4,ZO+4.6,PI/2,.8,.75);doll(26.4,.55,ZO+3.2,1.3,redC,0);
  // バーの瓶、遊戯室の札とルーレット
  const gB=[S({color:0x1c3a24,roughness:.1}),S({color:0x4a2410,roughness:.1}),S({color:0x5a5a50,roughness:.1})];for(let i=0;i<22;i++)put(cy(.035,.04,.26,12),gB[i%3],18+(i%11)*.4+(i%11>5?.2:0),(i>10?1.28:.68),ZO+13.0);for(let i=0;i<9;i++)put(cy(.03,.025,.1,12),porc,18+i*.5,1.17,ZO+11.5+.1*Math.sin(i*4));
  put(new THREE.CylinderGeometry(.42,.42,.04,36),black,30.8,.83,ZO+11.4);put(new THREE.TorusGeometry(.4,.03,8,40),gold,30.8,.86,ZO+11.4,PI/2);for(let i=0;i<18;i++){const a=i/18*6.283;put(bx1,i%2?redC:porc,30.8+Math.cos(a)*.31,.853,ZO+11.4+Math.sin(a)*.31,0,-a,0,.1,.01,.08);}for(let i=0;i<12;i++)put(bx1,porc,26.6+i*.14,.842,ZO+10.8+.18*Math.sin(i*3),0,i*1.3,0,.06,.003,.09);
  // 食料庫：つるされた肉
  const meat=S({color:0x5c1e1a,roughness:.35}),fat=S({color:0x9c8670,roughness:.5});for(const[x,z]of[[37.6,1.4],[38.8,1.2],[40,1.5]]){put(cy(.006,.006,.7,5),steel,x,2.25,z);put(new THREE.SphereGeometry(.22,20,16),meat,x,1.42,z,.1,x,0,.85,2.1,.6);put(new THREE.SphereGeometry(.21,16,12),fat,x+.03,1.46,z+.03,.1,x,0,.7,2,.5);}
  shroudAt(36.6,4.0,0,1.2,1.2);
  // 主機：鋳物の台、気筒の列、排気管、はずみ車
  const iron=S({color:0x39433e,metalness:.35,roughness:.6}),oil=S({color:0x15130f,metalness:.4,roughness:.25}),V3=(...a)=>new THREE.Vector3(...a);for(const x of[7.6,12.6]){put(bx1,oil,x,.12,-6.6,0,0,0,3.4,.24,2);put(bx1,iron,x,.75,-6.6,0,0,0,3.1,1.1,1.5);for(let i=0;i<5;i++){const X=x-1.24+i*.62;put(cy(.25,.28,.75,20),iron,X,1.62,-6.6);put(cy(.29,.29,.08,20),rust,X,2.02,-6.6);for(let k=0;k<6;k++){const a=k/6*6.283;put(cy(.02,.02,.05,6),gold,X+Math.cos(a)*.24,2.08,-6.6+Math.sin(a)*.24);}for(const s of[-1,1]){put(cy(.17,.17,.05,18),rust,X,.8,-6.6+s*.77,PI/2);put(cy(.05,.05,.08,8),gold,X,.8,-6.6+s*.8,PI/2);}put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(0,0,0),V3(0,.3,-.1),V3(0,.42,-.4),V3(0,.45,-.75)]),12,.07,10),steel,X,2.05,-6.6);}put(cy(.13,.13,3.3,16),steel,x,2.5,-7.35,0,0,PI/2);put(cy(.5,.5,.14,32),oil,x-1.72,.9,-6.6,0,0,PI/2);put(new THREE.TorusGeometry(.46,.05,10,32),rust,x-1.8,.9,-6.6,0,PI/2,0);}
  // 救命ボート
  {const n=26,m=9,p=[],ix=[],u=[];for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){const t=i/n*2-1,w=Math.sqrt(Math.max(0,1-Math.abs(t)**2.6)),a=(j/m-.5)*PI,x=t*2.05,z=Math.sin(a)*.62*w,y=.92+.22*t*t-Math.cos(a)*.62*(.35+.65*w);p.push(x,y,z);u.push(i/n*3,j/m);if(i&&j){const q=i*(m+1)+j;ix.push(q-m-2,q-1,q-m-1,q-m-1,q-1,q);}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setIndex(ix);g.computeVertexNormals();put(g.toNonIndexed(),S({color:0x9c988a,roughness:.55,side:THREE.DoubleSide}),18,0,12.6);for(const s of[-1,1]){const q=[];for(let i=0;i<=n;i++){const t=i/n*2-1;q.push(V3(t*2.05,.93+.22*t*t,s*.63*Math.sqrt(Math.max(0,1-Math.abs(t)**2.6))));}put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q),40,.03,8),redC,18,0,12.6);}for(const x of[-1.1,0,1.1])put(bx1,woodO,18+x,.78,12.6,0,0,0,.24,.04,1.05);for(const x of[-1.2,1.2])for(const s of[-1,1])put(bx1,woodO,18+x,.24,12.6+s*.3,s*.35,0,0,.1,.5,.08);put(new THREE.SphereGeometry(.4,20,14),clothM,17.4,.62,12.6,0,.3,0,1.7,.55,.85);}
  // 機関室の計器と赤い灯
  for(let i=0;i<5;i++){put(new THREE.CylinderGeometry(.13,.13,.04,22),gold,9.5+i*.3,1.35,-9.42,PI/2);put(new THREE.CircleGeometry(.11,22),porc,9.5+i*.3,1.35,-9.39);}
  
  const dir=(t,x,z,ry)=>{const m=basic({map:tx(cv(512,(g,n)=>{g.fillStyle='#0e1a22';g.fillRect(0,0,n,n);g.fillStyle='#d8cba0';g.font='bold 92px "Hiragino Mincho ProN","Noto Serif JP",serif';g.textAlign='center';g.textBaseline='middle';t.forEach((s,i)=>g.fillText(s,n/2,n*(i+.5)/t.length,480));}),true,false),color:0x8a8272});for(const s of[0,PI])plane2(1.5,.5,m,x,2.05,z,ry+s);put(bx1,black,x,2.05,z,0,ry,0,1.54,.54,.012);};
  dir(['機関室','乗船口'],18.2,-1.2,PI/2);dir(['食料庫','医務室'],28,-1.2,PI/2);dir(['大広間','客室'],24.6,ZO-1.2,PI/2);dir(['バー 遊戯室','船長室'],26,ZO+7.2,PI/2);
  tube(12,-1.2);tube(35,7.2);tube(9,ZO-1.2);tube(36,ZO+7.2);exitSign(22,13.9,PI,2.5);exitSign(2.7,-2.32,0);exitSign(2.7,ZO-2.32,0);exitSign(44,-2.32,0);
  lamp(10.4,2.4,-6.4,0xc22418,1.1);lamp(25.4,2.1,-6.2,0xff7a30,.6);lamp(33.6,2.1,-5.2,0x8fb0a0,.5);lamp(26.4,1.9,9.8,0xffb060,.8);lamp(33,1.9,11,0xb9d8cf,.7);lamp(16.6,2,3,0x9fd0ff,.5);lamp(38.8,2.0,2.6,0xc22418,.8);lamp(28.8,2,3,0xffd9a0,.5);lamp(3.4,1.8,10,0xb9d8cf,.4);
  lamp(28,2.0,ZO-7.2,0x6fa4e0,.9);lamp(38,1.7,ZO-5.8,0xff5030,.6);lamp(20.2,1.8,ZO+11.0,0xffa050,.8);lamp(28.8,1.9,ZO+10.8,0x9fd08a,.5);lamp(41.6,1.7,ZO+11.4,0xffb878,.6);lamp(38,1.8,ZO+3,0xffa0b0,.6);lamp(26.4,1.7,ZO+3,0xff9050,.5);lamp(20,1.8,ZO+3,0xffc080,.5);for(const x of[7,13,19])lamp(x,1.7,ZO-4.6,0xffc8a0,.35);}
};

// 夢見遊園：4〜8人用の広いマップ。屋内の古い遊園地。まんなかに回転木馬、2階に劇場。各階に1体ずつ、ヒトミシリがいる
const ZO=-32,PI=Math.PI;
export default {
 two:1,noq:1,tune:{t1:640,t2:960,tEnd:1200},big:1,
 props:[['bench',16,7.4,PI],['bench',24,7.4,PI],['bench',16,-3.4,0],['bench',24.2,-3.4,0],['crate',24.4,-11.6,0],['cratel',26.2,-11.6,0],['crate',30.4,-9.8,PI/2],['tround',14.8,ZO-9.0,0],['tround',17.4,ZO-8.6,0],['tround',19.8,ZO-9.2,0],['tround',16.2,ZO-10.6,0],['stool',14.0,ZO-9.0,PI/2],['stool',15.6,ZO-9.0,-PI/2],['stool',18.2,ZO-8.6,-PI/2],['stool',20.6,ZO-9.2,-PI/2],['tround',4.4,ZO-3.4,0],['tround',6.6,ZO-2.2,0],['stool',3.6,ZO-3.4,PI/2],['stool',5.2,ZO-3.4,-PI/2],['stool',7.4,ZO-2.2,-PI/2],['plant2',37.5,8.6,0],['plant',5.5,8.6,0],['tround',34.4,ZO-3.6,0],['dine',33.6,ZO-3.6,PI/2],['dine',35.2,ZO-3.6,-PI/2],['armc',20.0,ZO+12.7,PI],['armc',18.0,ZO+12.7,PI],['bench',12,ZO+6.55,0],['lampi',20,-5.2,0,.7,'c'],['lampi',20,9.2,0,.7,'c'],['lampi',20,ZO+7.2,0,.7,'c']],
 ZO,split:-15,look:{wall:'w_yuen',wall3:'w_conc',ceil:'c_school',trim:0x4a1c14,rail:2,battens:0},wall:'school',ceil:'white',floor:'check',wallLo:['#a89a7c','#7a2c22','#3a120c'],frame:0x4a1c14,doorSt:'wood',doorC:0x6a2a20,signBg:'#5c1512',signFg:'#f0d890',exitC:0x6a2a20,ambI:1.15,closetK:'wood',
 rooms:{
  corr:{n:'1階通路',hub:1,rs:[[5,-6.4,20,-4],[20,-6.4,35,-4],[10.6,-4,13,8],[27,-4,29.4,8],[5,8,20,10.4],[20,8,38,10.4]]},
  mokuba:{n:'木馬広場',h:4.6,r:[13,-4,27,8],fl:'plank',pp:10,w:[0,0xb8a27c,0x8a3a2c,1]},
  entry:{n:'入場口',h:4,r:[14,10.4,26,16],w:[0,0xb49a78,0x7c4030,1]},office:{n:'切符売場',r:[26,10.4,33,15],fl:'lino',pp:40,w:[0,0xa49468,0x6c5434,0]},wc:{n:'お手洗い',r:[33,10.4,38,14.4],fl:'tile',pp:1,w:[1,0xa8a8a0,0x908478,3]},maigo:{n:'迷子センター',r:[6,10.4,14,15],fl:'lino',pp:10,tint:0xc8c0a0,w:[0,0x9cac98,0xb07060,4]},
  obake:{n:'お化け屋敷',r:[1,-4,10.6,2],fl:'conc',pp:2,tint:0x605a58,w:[1,0x4a4440,0x2c2422,6]},kagami:{n:'鏡の迷路',r:[1,2,10.6,8],fl:'navy',pp:0,w:[0,0x5c5a74,0x34324a,0]},
  shateki:{n:'射的場',r:[29.4,-4,39,2],fl:'plank',pp:4,w:[0,0xb08a58,0x7c3028,1]},game:{n:'ゲームコーナー',r:[29.4,2,39,8],fl:'carpet',pp:6,tint:0x8880a8,w:[0,0x605a80,0x443a58,2]},
  st1:{n:'階段',st:1,r:[5,-11.4,9,-6.4],fl:'conc',w:[1,0xa09a88,0x7a5444,5]},baiten:{n:'おみやげ売場',r:[9,-12,17,-6.4],pp:8,w:[0,0xb8a080,0x9c5040,4]},store:{n:'機械室',r:[17,-11,22,-6.4],fl:'conc',w:[1,0x8c887c,0x6c6458,5]},kigu:{n:'着ぐるみ倉庫',r:[22,-12,31,-6.4],fl:'conc',pp:3,w:[1,0x847c70,0x5c5048,0]},ev1:{n:'エレベーター',st:1,r:[31,-10.4,35,-6.4],fl:'conc',pp:0,w:[1,0xa09a88,0x7a5444,5]},
  corr2:{n:'2階通路',hub:1,fl:'carpet',rs:[[9,ZO-6.4,20,ZO-4],[20,ZO-6.4,31,ZO-4],[9,ZO-4,11.4,ZO+6],[28.6,ZO-4,31,ZO+6],[9,ZO+6,20,ZO+8.4],[20,ZO+6,31,ZO+8.4]]},
  gekijo:{n:'人形劇場',h:4.4,r:[11.4,ZO-4,21,ZO+6],fl:'carpet',pp:6,w:[0,0x7c4038,0x4c2020,2]},ballp:{n:'遊び場',r:[21,ZO-4,28.6,ZO+1],fl:'lino',tint:0xc0b8a0,pp:4,w:[0,0xa8b0a0,0x7890a0,4]},gakuya:{n:'楽屋',r:[21,ZO+1,28.6,ZO+6],fl:'plank',pp:12,w:[0,0x98806c,0x6c4438,0]},
  st2:{n:'階段',st:1,r:[9,ZO-11.4,13,ZO-6.4],fl:'conc',w:[1,0xa09a88,0x7a5444,5]},shokudo:{n:'お子様食堂',r:[13,ZO-12,22,ZO-6.4],pp:6,w:[0,0xbca878,0xa85c40,1]},chubo:{n:'厨房',r:[22,ZO-11,27,ZO-6.4],fl:'tile',pp:2,w:[1,0xaab0a8,0x98a49c,3]},ev2:{n:'エレベーター',st:1,r:[27,ZO-10.4,31,ZO-6.4],fl:'conc',pp:0,w:[1,0xa09a88,0x7a5444,5]},
  party:{n:'誕生日の部屋',r:[1,ZO-6.4,9,ZO-.2],fl:'lino',tint:0xd0b8b0,pp:8,w:[0,0xb89890,0x9c6c7c,4]},koubou:{n:'人形工房',r:[1,ZO-.2,9,ZO+6],fl:'plank',pp:12,w:[0,0x8c7c64,0x5c4430,6]},uranai:{n:'占いの館',r:[31,ZO-6.4,38,ZO-1],fl:'carpet',tint:0x7868a0,pp:5,w:[0,0x4c3c5c,0x30243c,2]},rou:{n:'ろう人形館',r:[31,ZO-1,39,ZO+6],fl:'carpet',pp:2,tint:0xa07060,w:[0,0x7c6050,0x4c2c24,6]},
  jimu:{n:'事務室',r:[9,ZO+8.4,16,ZO+13.4],fl:'lino',pp:28,w:[1,0xa09c8c,0x7c8478,5]},kyukei:{n:'休憩室',r:[16,ZO+8.4,23,ZO+13.4],fl:'lino',pp:10,w:[1,0xa49884,0x84705c,5]},shashin:{n:'写真館',r:[23,ZO+8.4,31,ZO+13.4],fl:'plank',pp:14,w:[0,0x7c7068,0x504038,2]}},
 doors:[{x:7.7,z:-6.4},{x:12,z:-6.4},{x:15.4,z:-6.4},{x:19,z:-6.4,lk:'key',st:'steel'},{x:26,z:-6.4},{x:33,z:-6.4,st:'steel'},
  {x:13,z:-1,ax:'x',room:'mokuba'},{x:27,z:-1,ax:'x',room:'mokuba'},{x:20,z:8,room:'mokuba'},{x:17,z:-4,room:'mokuba'},{x:13,z:5.4,ax:'x',room:'mokuba'},{x:27,z:5.4,ax:'x',room:'mokuba'},
  {x:8,z:-4,room:'obake'},{x:10.6,z:0,ax:'x',room:'obake'},{x:10.6,z:6.4,ax:'x',room:'kagami'},{x:7,z:8,room:'kagami'},{x:29.4,z:-2.4,ax:'x',room:'shateki'},{x:29.4,z:4,ax:'x',room:'game'},{x:35,z:8,room:'game'},
  {x:10,z:10.4},{x:17,z:10.4},{x:23,z:10.4},{x:29.6,z:10.4},{x:35,z:10.4},{x:14,z:13.4,ax:'x',room:'maigo'},{x:26,z:13.6,ax:'x',room:'office'},
  {x:11.7,z:ZO-6.4,st:'steel'},{x:15.4,z:ZO-6.4},{x:20.6,z:ZO-6.4},{x:24.4,z:ZO-6.4,st:'steel'},{x:29,z:ZO-6.4,st:'steel'},{x:22,z:ZO-9,ax:'x',room:'chubo',st:'steel'},
  {x:9,z:ZO-5.2,ax:'x',room:'party'},{x:9,z:ZO+3,ax:'x',room:'koubou'},{x:5,z:ZO-.2,room:'koubou'},{x:31,z:ZO-5.2,ax:'x',room:'uranai'},{x:31,z:ZO+3.4,ax:'x',room:'rou'},{x:35,z:ZO-1,room:'rou'},
  {x:12.6,z:ZO-4,room:'gekijo'},{x:11.4,z:ZO+4.6,ax:'x',room:'gekijo'},{x:17,z:ZO+6,room:'gekijo'},{x:25,z:ZO-4,room:'ballp'},{x:28.6,z:ZO-1.2,ax:'x',room:'ballp'},{x:28.6,z:ZO+3.4,ax:'x',room:'gakuya'},{x:21,z:ZO+4.6,ax:'x',room:'gakuya'},
  {x:12.4,z:ZO+8.4},{x:19,z:ZO+8.4},{x:27,z:ZO+8.4},{x:16,z:ZO+11,ax:'x',room:'jimu'}],
 shut:[[20,-5.2],[20,ZO-5.2]],
 links:[{sa:[6.1,-8.3,0,-1,3,1.9],sb:[10.1,ZO-8.3,0,-1,3,1.9],ax:7.9,az:-9.5,bx:11.9,bz:ZO-9.5,t:2.6,oa:[7.9,-7.7,PI],ob:[11.9,ZO-7.7,PI]},{ax:33,az:-9.0,bx:29,bz:ZO-9.0,t:3.4,oa:[33,-8.0,PI],ob:[29,ZO-8.0,PI],pa:[33,-9.8],pb:[29,ZO-9.8]}],
 exit:[20,15.9],breaker:[21.86,-8.6],memo:[33,1,1],score:{p:[33,1,1.1],at:[33,1.1]},
 nest:[26,-9],nest2:[4,ZO+3],start:[[19.4,13.8,0],[24,ZO+7.2,PI/2],[20.8,13.4,0],[25.6,ZO+7.2,PI/2]],hello:['夢見遊園の入場口。奥から、回転木馬の曲が聞こえる','2階の通路で目を覚ました。劇場の幕が、少しだけ開いている'],ut:[16,ZO+2],
 lit:['mokuba','game','baiten','shokudo','shashin'],
 cams:[{n:'入場口',room:'entry',p:[14.4,2.7,10.8],l:[20.4,.6,14]},{n:'木馬広場',room:'mokuba',p:[13.4,3.3,-3.6],l:[20.6,.6,3]},{n:'射的場',room:'shateki',p:[38.6,2.4,1.6],l:[33.6,.6,-1.4]},{n:'ゲームコーナー',room:'game',p:[38.6,2.4,2.4],l:[33.4,.6,5.6]},{n:'おみやげ売場',room:'baiten',p:[9.4,2.4,-6.8],l:[13.6,.6,-9.8]},{n:'着ぐるみ倉庫',room:'kigu',p:[30.6,2.4,-6.8],l:[26,.6,-9.6]},{n:'1階 北通路',room:'corr',p:[34.6,2.4,-5.2],l:[24,.5,-5.2]},
  {n:'人形劇場',room:'gekijo',p:[11.8,3.0,ZO+5.6],l:[16.6,.6,ZO+.4]},{n:'誕生日の部屋',room:'party',p:[8.6,2.4,ZO-.6],l:[4.6,.6,ZO-3.6]},{n:'人形工房',room:'koubou',p:[8.6,2.4,ZO+5.6],l:[4.6,.6,ZO+2.6]},{n:'お子様食堂',room:'shokudo',p:[21.6,2.4,ZO-6.8],l:[17,.6,ZO-9.6]},{n:'ろう人形館',room:'rou',p:[31.4,2.4,ZO+5.6],l:[35.4,.6,ZO+2]},{n:'写真館',room:'shashin',p:[23.4,2.4,ZO+8.8],l:[27.4,.6,ZO+11.4]},{n:'2階 南通路',room:'corr2',p:[9.4,2.4,ZO+7.2],l:[20,.5,ZO+7.2]}],
 lair:[['wc',36.4,11.8,PI],['maigo',7.6,13.5,-PI/2],['kagami',6.8,6.9,0],['chubo',24.4,ZO-8.2,PI],['uranai',32.6,ZO-3.2,-PI/2],['gakuya',24.4,ZO+4.6,0]],
 spots:{safe:[[33,1,1]],sw:[[33,1,1]],card:[[33,1,ZO+2]],lev:[[33,ZO+2,1]],bat:[[31.6,.8,14.2],[10.0,.8,14.2],[12.2,.8,ZO+12.6],[24.6,.93,ZO-10.4]]},
 t:{exit:'入場口の扉',exitA:'入場口から脱出する',pad:'入場口の電子錠',store:'機械室',close:'閉園',lad:'エレベーター',ladUse:'エレベーターを動かして、1階へ下りる',ladMsg:'エレベーターが動きだした。行き来できる',pa1:'園内放送「本日の営業は終了しました。お子さまの手を、離さないでください」',pa2:'園内放送「閉園まで、あと4分です。まだ、あそんでいるのは、だれ？」'},
 posters:[[23.4,-6.308,'n','着ぐるみショー'],[29.6,-6.308,'n','のりもの券'],[10.4,8.092,'n','迷子のお知らせ'],[32,8.092,'n','身長制限'],[17.4,ZO-6.308,'n','本日のメニュー'],[22.6,ZO+6.092,'n','人形劇 開演中'],[14,ZO+6.092,'n','記念写真']].map(p=>p),
 build(K){const{box,lam,lamK,solid,on,chair,desk,shelfZ,shelfX,hideBox,hide,ajar,phone,stall,THREE}=K;
  const st=lamK(0x8d9494,'metal'),wd=lamK(0x5a3a20,'wood'),blk=lamK(0x151718,'gloss'),wh=lamK(0xa8a496,'gloss'),brs=lamK(0x8a6a2c,'metal'),red=lamK(0x6e1a18,'cloth'),pr=lamK(0x7a2a20,'plain'),py=lamK(0xa8883a,'plain'),pb=lamK(0x34546a,'plain'),pg=lamK(0x3c6248,'plain'),mir=lamK(0x4a5a60,'gloss');const PC=[pr,py,pb,pg],W0=[0x6a2a20,0x8a4030],L0=[0x6a726e,0x8d9791];
  on(0);
  // 木馬広場：回転木馬の土台
  solid(17.2,.4,22.8,3.6);solid(18.4,-.8,21.6,4.8);solid(17.7,-.3,22.3,4.3);box(1.3,1.1,.8,14.2,.55,2.2,pr,true);hideBox('曲の制御盤の裏',.7,1.1,26.6,2.2,PI/2,...W0);hideBox('呼び込みの箱',1.1,.7,14.4,7.6,0,...W0);
  // 入場口：回転する入場ゲートと切符箱
  for(const x of[17.6,22.4]){box(.35,1.0,1.4,x,.5,12.2,pr,true);box(.4,.05,1.45,x,1.02,12.2,brs);}box(.9,1.2,.7,24.9,.6,15.3,py,true);hideBox('貸しベビーカー置き場',1.2,.7,15.0,15.55,0,...W0);
  // 切符売場
  box(3.4,1.0,.6,29.4,.5,14.0,wd,true);chair(29.2,13.0);desk(31.6,14.5).visible=true;shelfZ(26.4,11.9);hideBox('ロッカー',.7,1.0,32.6,11.8,PI/2,...L0);
  stall(33.65,13.6);stall(34.75,13.6);box(.5,.12,2.0,37.7,.85,12.6,wh,true);
  // 迷子センター
  desk(10,14.4);chair(10,13.6);for(let i=0;i<5;i++){box(.42,.36,.36,6.5,.18,11.2+i*.62,PC[i%4]);}solid(6.2,11,6.8,14);box(1.3,.3,1.3,8.5,.15,12,pb,true);hideBox('おもちゃ箱の棚',.7,1.2,13.6,11.6+.2,PI/2,...W0);
  // お化け屋敷：仕切りと井戸
  box(.08,2.2,3.0,4.2,1.1,-2.5,wd,true);box(3.0,2.2,.08,7.4,1.1,-.4,wd,true);box(.9,.7,.9,2.4,.35,.8,st,true);box(1.6,.5,.7,6.2,.25,1.5,wd,true);hideBox('棺おけ',.7,1.2,1.4,-2.6,-PI/2,0x3a2418,0x4c3020);
  // 鏡の迷路
  for(const[w,d,x,z]of[[.08,2.4,3.4,3.3],[2.2,.08,4.6,5.6],[.08,2.2,7.2,3.6],[1.8,.08,8.2,4.9-.0]]){box(w,2.2,d,x,1.1,z,mir,true);box(Math.max(w,.12),.1,Math.max(d,.12),x,2.24,z,brs);box(Math.max(w,.12),.1,Math.max(d,.12),x,.05,z,brs);}hideBox('鏡の裏',.7,1.2,1.4,6.6,-PI/2,0x34324a,0x4c4a68);
  // 射的場
  box(6.4,1.0,.55,35.2,.5,-.4,pr,true);for(let k=0;k<3;k++)box(6.6,.05,.4,35.2,.9+k*.5,-3.5+k*.0,wd);box(6.8,.8,.5,35.2,.4,-3.6,wd,true);for(let i=0;i<14;i++)box(.16,.22,.12,32.4+(i%7)*.95,1.04+(i>6?.5:0),-3.45,PC[i%4]);hideBox('景品の戸棚',.7,1.1,38.6,1.2-.1,PI/2,...W0);
  // ゲームコーナー
  for(const[x,z,r]of[[31.2,7.5,0],[32.4,7.5,0],[37.6-.0,7.5,0]]){box(.8,1.75,.8,x,.87,z,PC[(x*3|0)%4],true);box(.62,.5,.05,x,1.35,z-.42,blk);}for(const x of[32.8,34.6]){box(1.0,.9,1.0,x,.45,4.8,pr,true);box(.96,.9,.96,x,1.35,4.8,lam(0x9fc0c4,{transparent:true,opacity:.2,depthWrite:false})).userData.dyn=1;box(1.0,.12,1.0,x,1.86,4.8,py);}hideBox('両替機の裏',.7,1.1,38.6,5.6,PI/2,...L0);
  // おみやげ売場
  shelfX(11.0,-11.7);shelfX(13.4,-11.7);shelfZ(16.7,-9.6);box(2.6,.8,.9,12.6,.4,-9.0,pb,true);hideBox('ぬいぐるみの棚',.7,1.1,9.4,-9.9,-PI/2,...W0);
  // 機械室・着ぐるみ倉庫
  box(2.2,1.5,1.0,18.6,.75,-10.3,st,true);box(.7,1.7,.5,17.5,.85,-8.0,st,true);
  shelfX(28.6,-11.7);box(1.3,1.0,.9,22.8,.5,-11.2,wd,true);hideBox('衣装ケース',1.2,.8,28.4,-6.95,0,0x5a4326,0x70552f);
  const cage=(x,z)=>{for(const s of[-1,1])box(.06,2.2,.8,x+s*.95,1.1,z,st);box(1.9,.3,.1,x,2.35,z+.35,st);box(1.8,2.1,.1,x,1.05,z-.22,blk);};cage(33,-10.1);
  // ----- 2階 -----
  on(1);cage(29,ZO-10.1);
  // 劇場：舞台と客席
  box(6.6,.6,1.9,17.4,.3,ZO-2.95,wd,true);for(let r=0;r<3;r++)for(let i=0;i<5;i++){const x=13.7+i*1.25,z=ZO+.6+r*1.35;if(i===2&&r===1)continue;box(.6,.42,.5,x,.21,z,red);box(.6,.5,.1,x,.62,z+.25,red);solid(x-.3,z-.25,x+.3,z+.3);}hideBox('緞帳の裏',.7,1.2,20.6,ZO+.4,PI/2,0x5e1418,0x6e1c22);
  // 遊び場：ボールプール
  box(3.6,.5,.12,24.3,.25,ZO-.35+.9,pr,true);box(3.6,.5,.12,24.3,.25,ZO-2.6,pr,true);box(.12,.5,3.1,22.5,.25,ZO-1.02,py,true);box(.12,.5,3.1,26.1,.25,ZO-1.02,pb,true);solid(22.5,ZO-2.6,26.1,ZO+.55);hideBox('遊具の箱',.7,1.1,21.4,ZO-2.9+.0,-PI/2,...W0);
  // 楽屋
  for(const x of[22.6,24.4]){box(1.4,.74,.5,x,.37,ZO+1.4,wd,true);box(1.2,.9,.04,x,1.5,ZO+1.1,mir);}hideBox('衣装だんす',1.2,.7,27.0,ZO+5.55,0,...W0);hideBox('洋服かけの裏',1.1,.7,23.2,ZO+5.55,0,...W0);
  // 食堂・厨房
  box(4.4,.95,.6,17.0,.47,ZO-11.6,pr,true);hideBox('椅子の倉庫',.7,1.1,13.4,ZO-7.9,-PI/2,...W0);box(3.0,.9,.7,24.8,.45,ZO-10.6,st,true);box(1.6,.9,.7,25.9,.45,ZO-8.2+.0,st,true);
  // 誕生日の部屋：長い机とケーキ
  box(3.6,.72,1.0,4.8,.36,ZO-5.2,wd,true);for(let i=0;i<4;i++)box(.36,.4,.36,3.5+i*.85,.2,ZO-4.35,PC[i]);hideBox('飾りの戸棚',.7,1.1,1.4,ZO-1.6,-PI/2,...W0);
  // 人形工房
  box(3.0,.8,1.0,4.6,.4,ZO+4.9,wd,true);shelfZ(1.36,ZO+3.0);shelfX(7.2,ZO+.2);hideBox('木箱',1.2,.8,2.2,ZO+.35,PI,0x5a4326,0x70552f);
  // 占いの館・ろう人形館
  box(1.6,.9,.4,36.4,.45,ZO-6.05,wd,true);hideBox('カーテンの裏',.7,1.1,37.6,ZO-3.0+.6,PI/2,0x30204a,0x44305c);for(const[x,z]of[[33,ZO+.6],[37.6,ZO+.8],[37.8,ZO+3.0],[37.4,ZO+5.2],[34.4,ZO+5.2]]){box(.9,.24,.9,x,.12,z,wd);solid(x-.45,z-.45,x+.45,z+.45);}hideBox('展示の裏',.7,1.1,31.4,ZO+1.0,-PI/2,...W0);
  // 事務室・休憩室・写真館
  desk(11.2,ZO+12.8);chair(11.2,ZO+12.0);desk(13.6,ZO+12.8);chair(13.6,ZO+12.0);shelfZ(9.36,ZO+10.9);hideBox('ロッカー',.7,1.0,15.6,ZO+12.7,PI/2,...L0);
  box(.8,1.7,.7,22.5,.85,ZO+9.2,wh,true);hideBox('ロッカー',.7,1.0,22.6,ZO+11.6,PI/2,...L0);
  box(3.0,2.2,.06,29.0,1.1,ZO+13.2,pb);box(1.4,.5,.6,28.8,.25,ZO+12.6,red,true);hideBox('暗室の戸棚',.7,1.1,30.6,ZO+10.4,PI/2,...L0);
  phone('office',29.8,1.07,14.0);phone('maigo',9.6,.81,14.2);phone('baiten',12.0,.86,-9.0);phone('shateki',33,1.06,-.4);phone('jimu',10.7,.81,ZO+12.6);phone('shokudo',15.4,1.0,ZO-11.5);phone('koubou',3.8,.86,ZO+4.7);phone('gakuya',22.2,.8,ZO+1.4);},
 decals({D,i,auto}){auto(47,[13,5,13,6,3,14,14,13,0,5],[3,5,5,5],.22);
  for(let k=0;k<6;k++)D(15,'f',21+k*2.2,0,-5.2+.2*Math.sin(k*2),.8,2,PI/2);D(4,'f',26,0,-8.6,1.6);D(2,'f',26,0,-6.8,1,2.2);D(4,'f',20,0,13.4,1.6);D(0,'s',19.2,1.4,15.94,.3);D(0,'s',20.8,1.2,15.94,.32);D(9,'n',7,1.4,2+i,.7,1.4);D(12,'n',5,1.6,-4+i,1.2);D(11,'e',1+i,1.3,-.4,1.2);D(14,'e',6+i,1.2,12.8,.5);D(14,'e',6+i,1.15,13.5,.45);
  for(let k=0;k<6;k++)D(15,'f',11+k*2.4,0,ZO+7.2+.2*Math.sin(k*2),.8,2,-PI/2);D(4,'f',4.6,0,ZO+3.0,1.5);D(3,'f',24.3,0,ZO+3.4,1.2);D(8,'e',1+i,1.5,ZO-3.6,.7,1.4);D(12,'w',39-i,1.6,ZO+2.4,1.3);D(2,'f',16,0,ZO+7.0,1,2.2,PI/2);D(14,'n',4,1.5,ZO-6.4+i,.5);D(14,'n',5.4,1.4,ZO-6.4+i,.45,.45,.2);},
 deco(K){const{THREE,put,S,bx1,cy,shroudAt,kimono,drape,doll,stPut,portrait,candle,litter,tube,exitSign,lamp,black,rust,clothM,redC,porc,gold,woodO,basic,tx,cv,blot,plane2,painting}=K;
  litter(61,.025,.03);
  const V3=(...a)=>new THREE.Vector3(...a),SP=(r,a=18,b=14)=>new THREE.SphereGeometry(r,a,b),C=[S({color:0x8a2a20,roughness:.5}),S({color:0xa8883a,roughness:.5}),S({color:0x34546a,roughness:.5}),S({color:0x3c6248,roughness:.5})],cream=S({color:0xb4a88c,roughness:.45}),hair=S({color:0x2a1c14,roughness:.8}),bulbOn=basic({color:0xffc878}),bulbOff=S({color:0x5a5448,roughness:.3});
  // 回転木馬：屋根・柱・馬。何頭かは、首がない
  const cx=20,cz=2;put(new THREE.CylinderGeometry(2.95,3.05,.26,48),C[0],cx,.13,cz);put(new THREE.CylinderGeometry(2.85,2.85,.03,48),woodO,cx,.275,cz);put(cy(.55,.6,3.1,16),cream,cx,1.8,cz);for(let i=0;i<8;i++){const a=i/8*6.283;put(bx1,i%2?gold:S({color:0x4a5a60,roughness:.12,metalness:.6}),cx+Math.cos(a)*.6,1.7,cz+Math.sin(a)*.6,0,-a+PI/2,0,.42,1.7,.04);}
  const seg=20;for(let i=0;i<seg;i++){const a=i/seg*6.283,b=(i+1)/seg*6.283,g=new THREE.BufferGeometry(),R=3.15,p=[[0,4.15,0],[Math.cos(b)*R,3.3,Math.sin(b)*R],[Math.cos(a)*R,3.3,Math.sin(a)*R]];g.setAttribute('position',new THREE.Float32BufferAttribute(p.flat(),3));g.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,1,1],2));g.computeVertexNormals();const m=S({color:i%2?0x7a2018:0xa89a78,roughness:.8,side:THREE.DoubleSide});put(g,m,cx,0,cz);const q=(a+b)/2;put(bx1,i%2?C[0]:cream,cx+Math.cos(q)*3.12,3.15,cz+Math.sin(q)*3.12,0,-q+PI/2,0,1.0,.32,.05);const bl=put(SP(.035,10,8),(i*7)%5<2?bulbOn:bulbOff,cx+Math.cos(q)*3.17,3.15,cz+Math.sin(q)*3.17);bl.castShadow=false;}
  const T=(pts,r,m,g)=>{const q=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>V3(...p))),14,r,9),m);g.add(q);return q;},horse=(x,y,z,ry,k)=>{const g=new THREE.Group(),m=[cream,S({color:0x3a3634,roughness:.5}),S({color:0x7c6650,roughness:.5})][k%3],A=(ge,mt,px,py,pz,sx=1,sy=1,sz=1,rx=0,rz=0)=>{const q=new THREE.Mesh(ge,mt);q.position.set(px,py,pz);q.scale.set(sx,sy,sz);q.rotation.set(rx,0,rz);g.add(q);return q;};
   A(SP(.2,22,16),m,0,0,0,.82,.95,1.75);A(SP(.17),m,0,.03,.2,.85,1.05,1.0);A(SP(.17),m,0,.02,-.22,.9,1.0,1.0);if(k%4!==2){for(const[y0,z0,r0]of[[.08,.27,.15],[.15,.31,.135],[.22,.345,.12],[.29,.375,.108],[.36,.4,.1],[.42,.415,.095]])A(SP(r0,18,14),m,0,y0,z0,.72,1.05,1.1);A(SP(.1,20,14),m,0,.45,.47,.78,.95,1.15);A(SP(.075,18,14),m,0,.39,.56,.72,.85,1.7,.5);A(SP(.058,16,12),m,0,.32,.665,.85,.85,1.1,.4);for(const s of[-1,1]){A(new THREE.ConeGeometry(.022,.075,8),m,s*.045,.56,.42,1,1,1,-.25);A(SP(.016,10,8),basic({color:k%3===1?0xc02010:0x050404}),s*.068,.47,.52);A(SP(.01,8,6),black,s*.028,.335,.72);}A(bx1,black,0,.295,.7,.07,.006,.05);for(let i=0;i<11;i++)A(SP(.05,10,8),hair,(i%2-.5)*.03,.55-.05*i,.4-.022*i-(i>6?.02*(i-6):0)-.04,.45,1.2,.9);A(new THREE.TorusGeometry(.066,.009,6,20),C[k%4],0,.38,.59,.9,1,1,-.55);}else{A(cy(.075,.085,.03,14),redC,0,.2,.36,1,1,1,.5);}
   for(const[s,f,b]of[[-1,1,.5],[1,1,-.2],[-1,-1,-.5],[1,-1,.35]]){const z0=f>0?.24:-.28;T([[s*.09,-.08,z0],[s*.1,-.26,z0+b*.18],[s*.1,-.42,z0+b*.05-(f>0?.08:-.02)]],.036,m,g);A(cy(.03,.04,.05,10),black,s*.1,-.45,z0+b*.05-(f>0?.09:-.02));}
   T([[0,.06,-.36],[0,.02,-.5],[0,-.2,-.54]],.035,hair,g);A(SP(.15),C[(k+1)%4],0,.15,-.02,.95,.35,1.1);A(SP(.1),C[(k+2)%4],0,.2,-.13,.9,.7,.4);A(cy(.018,.018,3.0,10),gold,0,1.5-(y-.28),0);g.position.set(x,y,z);g.rotation.y=ry;g.updateMatrixWorld(true);g.traverse(q=>{if(q.isMesh){q.updateMatrixWorld(true);const n=q.geometry.clone().applyMatrix4(q.matrixWorld);put(n,q.material,0,0,0).position.set(0,0,0);}});};
  const put0=K.hdF;void put0;for(let i=0;i<10;i++){const a=i/10*6.283,R=2.25;horse(cx+Math.cos(a)*R,.98+.22*Math.sin(i*2.4),cz+Math.sin(a)*R,-a,i);}shroudAt(cx+1.3,cz-1.0,2,.62,.6);
  lamp(20,3.0,2,0xffb060,1.3);lamp(16.4,2.2,5.4,0xffa050,.5);lamp(23.6,2.2,-1.6,0xffa050,.5);
  // 三角の旗を渡す
  const flags=(x0,z0,x1,z1,y,n)=>{for(let i=0;i<n;i++){const t=(i+.5)/n,g=new THREE.BufferGeometry(),dx=(x1-x0)/n*.42,dz=(z1-z0)/n*.42,yy=y-.35*Math.sin(t*PI);g.setAttribute('position',new THREE.Float32BufferAttribute([-dx,0,-dz,dx,0,dz,0,-.26,0],3));g.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,.5,1],2));g.computeVertexNormals();put(g,S({color:[0x8a2a20,0xa8883a,0x34546a,0x3c6248][i%4],side:THREE.DoubleSide,roughness:.9}),x0+(x1-x0)*t,yy,z0+(z1-z0)*t);}};
  flags(13.2,-3.8,26.8,7.8,4.4,22);flags(26.8,-3.8,13.2,7.8,4.4,22);flags(14.2,10.8,25.8,15.6,3.8,16);flags(1.4,ZO-6.2,8.6,ZO-.6,2.45,12);
  // 着ぐるみ：立ったまま並ぶ体と、床に転がる頭
  const FUR=[0x6a4628,0xa89c94,0x8a7a4c,0x9a6a68].map(c=>S({color:c,roughness:1})),suit=(x,z,ry,k,hd=1)=>{const c=Math.cos(ry),s=Math.sin(ry),P=(px,pz)=>[x+px*c+pz*s,z-px*s+pz*c],A=(ge,m,px,py,pz,sx=1,sy=1,sz=1,rz=0)=>{const[a,b]=P(px,pz);return put(ge,m,a,py,b,0,ry,rz,sx,sy,sz);},f=FUR[k%4];A(SP(.3),f,0,.95,0,1,1.35,.85);A(SP(.24),cream,0,.93,.1,.9,1.3,.75);for(const q of[-1,1]){A(cy(.11,.12,.62,14),f,q*.14,.36,0);A(SP(.13),f,q*.14,.09,.07,1,.7,1.5);A(cy(.08,.09,.62,12),f,q*.36,.95,.02,1,1,1,q*.18);A(SP(.1),f,q*.42,.62,.04,1,1.1,1);}if(hd){A(SP(.25,22,18),f,0,1.55,.02,1,.95,.95);A(SP(.12),cream,0,1.48,.2,1,.8,.8);A(SP(.035,10,8),black,0,1.54,.31);for(const q of[-1,1]){A(SP(.045,12,10),basic({color:0x050404}),q*.1,1.6,.21,1,1.2,.6);k%4===1?A(SP(.07),f,q*.1,1.92,0,.7,2.4,.6):A(SP(.085),f,q*.18,1.77,0,1,1,.6);}}else A(cy(.15,.17,.04,18),basic({color:0x020202}),0,1.33,0);};
  suit(24.0,-7.3,.2,0,0);suit(25.0+.2,-11.0,2.8-PI,1);suit(27.2,-10.7,.2,2,0);suit(30.2,-8.2,-1.4,3);suit(24.2,14.9-.6,PI+.4,0);suit(34.5,-4.5,-2.4,1,0);suit(15.6,14.6,2.4,3);suit(1.9,ZO-5.7,.7,2);suit(30.4,ZO+7.8,-2.2,0);suit(18.4,-9.0+.2,.4,1,0);
  for(const[x,z,k,r]of[[25.6,-8.3,0,1],[29.2,-10.4,3,2.4],[23.4,-9.4,1,.3],[12.7,-4.6,2,1.2]]){put(SP(.25,22,18),FUR[k],x,.22,z,0,r,.5,1,.95,.95);put(SP(.05,10,8),basic({color:0x050404}),x+.2*Math.sin(r+.4),.28,z+.2*Math.cos(r+.4));put(SP(.05,10,8),basic({color:0x050404}),x+.2*Math.sin(r-.4),.26,z+.2*Math.cos(r-.4));for(const q of[-1,1])put(SP(.085),FUR[k],x+q*.16,.42,z,0,r,0,1,1,.6);}
  // 劇場：舞台の糸あやつり人形と幕
  drape(3.0,3.4,14.9,2.3,ZO-3.85,0);drape(3.0,3.4,19.6,2.3,ZO-3.85,0);drape(9.2,.7,16.2,3.9,ZO-1.9,0);const DC=[C[0],C[2],C[1],C[3],black];for(let i=0;i<5;i++){const x=15.2+i*1.1,y=.95+.12*Math.sin(i*2);doll(x,y,ZO-3.0,2.1,DC[i],0);for(const q of[-.09,.09])put(cy(.003,.003,2.6,4),black,x+q,y+1.7,ZO-3.0);}for(const[x,z]of[[13.7,.6],[17.45,1.95],[18.7,3.3],[14.95,3.3]])shroudAt(x,ZO+z,PI,.66,.62);lamp(17.2,2.6,ZO-2.4,0xffa050,1.1);
  // ボールプール
  {const BC=[S({color:0x8a2a20,roughness:.3}),S({color:0xa8883a,roughness:.3}),S({color:0x34546a,roughness:.3}),S({color:0x3c6248,roughness:.3}),S({color:0xa89c90,roughness:.3})],G=BC.map(()=>[]);let s=5;const r=()=>(s=(s*16807)%2147483647)/2147483647;const bg=SP(.075,10,8);for(let i=0;i<330;i++){const x=22.65+r()*3.3,z=ZO-2.45+r()*2.85;G[i%5].push([x,.3+r()*.16+.1*Math.exp(-((x-24.4)**2+(z-ZO+1.1)**2)*3),z]);}G.forEach((l,k)=>{const p=[],n=[],u=[],q=bg.toNonIndexed();for(const[x,y,z]of l){for(let i=0;i<q.attributes.position.count;i++){p.push(q.attributes.position.getX(i)+x,q.attributes.position.getY(i)+y,q.attributes.position.getZ(i)+z);n.push(q.attributes.normal.getX(i),q.attributes.normal.getY(i),q.attributes.normal.getZ(i));u.push(0,0);}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p.map((v,i)=>i%3===2?v-ZO:v),3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));put(g,BC[k],0,0,ZO);});const sk=S({color:0x8f8a7c,roughness:.6});put(cy(.035,.045,.4,12),sk,24.4,.6,ZO-1.1,.3,0,.2);put(SP(.05),sk,24.36,.83,ZO-1.03,0,0,0,1,1.3,.6);for(let i=0;i<4;i++)put(cy(.009,.01,.09,7),sk,24.32+i*.025,.91,ZO-1.0,.5,0,(1.5-i)*.12);}
  // 占いの館：水晶玉。ろう人形館：溶けかけた人
  put(SP(.16,26,20),S({color:0x6a7088,roughness:.05,metalness:.2}),34.4,.92,ZO-3.6);put(cy(.1,.13,.06,18),gold,34.4,.78,ZO-3.6);drape(2.4,2.2,34.6,1.3,ZO-6.24,0,S({color:0x2c1c44,roughness:.9,side:THREE.DoubleSide}),.05);lamp(34.4,1.3,ZO-3.6,0x9a70ff,.9);candle(36.0,.9,ZO-6.0,.14);candle(36.8,.9,ZO-6.05,.1);
  const wx=S({color:0xb8a486,roughness:.25});for(const[i,[x,z,r]]of[[33,.6,0],[37.6,.8,-.6],[37.8,3.0,-1.57],[37.4,5.2,-2.4],[34.4,5.2,PI]].entries()){stPut('mq'+i%4,x,.24,ZO+z,r,1,0xb8a486);if(i!==2)stPut('mh'+i%4,x,.24,ZO+z,r,1,0xb8a486);stPut('md'+i%4,x,.24,ZO+z,r,1,[0x3a2430,0x24303a,0x4a4030,0x2a2a2a,0x5a2420][i]);for(let k=0;k<5;k++)put(cy(.012,.004,.1+.06*k%.2,7),wx,x-.2+k*.1,.3,ZO+z+.2);put(cy(.24,.32,.03,20),wx,x,.255,ZO+z);}for(const x of[35.4,35.4])put(cy(.02,.02,.9,8),gold,x,.45,ZO+2.4);lamp(36,1.9,ZO+2.6,0xff9050,.8);
  // 鏡の迷路・お化け屋敷・射的・ゲーム
  kimono(9.6,-3.4,-.7);kimono(2.2,3.0,.6);for(const[x,z]of[[6.2,-2.2],[2.6,-1.0]])shroudAt(x,z,.4,1.2,1.24);doll(2.4,.72,.8,1.5,redC,PI);lamp(6,2.0,-2.0,0x50a070,.6);lamp(6,1.9,5,0x7080ff,.7);
  for(let i=0;i<9;i++)doll(32.4+i*.7,1.44+(i%2?.5:0),-3.5,1.3,DC[i%5],0);lamp(35,2.2,-2,0xffb060,.8);for(let i=0;i<6;i++)doll(32.5+(i%3)*.28+(i>2?1.8:0),.98,4.75+.12*Math.sin(i*5),1,DC[i%5],i);lamp(32.8,1.5,4.8,0xff70a0,.6);lamp(34.6,1.5,4.8,0x70b0ff,.6);lamp(32,1.4,6.9,0x60d090,.5);
  // 風船：天井にたまったままのもの
  for(let i=0;i<16;i++){const p=[[18,14.6],[21.6,12],[24.2,13],[16.4,11.6],[4,ZO-2.4],[7.4,ZO-4.6],[2.4,ZO-4.2],[6,ZO-3.4]][i%8],x=p[0]+.35*Math.sin(i*3),z=p[1]+.3*Math.cos(i*5),y=(z>0?3.72:2.36)-.05*(i%3);put(SP(.15,18,14),C[i%4],x,y,z,0,0,0,1,1.18,1);put(cy(.002,.002,.9,4),black,x,y-.62,z);}
  // 誕生日のケーキ、名前のない席札
  put(cy(.3,.3,.16,30),cream,4.8,.8,ZO-5.2);put(cy(.2,.2,.13,26),S({color:0x9a7068,roughness:.6}),4.8,.94,ZO-5.2);for(let i=0;i<7;i++){const a=i/7*6.283;candle(4.8+Math.cos(a)*.14,1.0,ZO-5.2+Math.sin(a)*.14,.07);}lamp(4.8,1.4,ZO-5.0,0xffa858,.8);for(let i=0;i<3;i++)doll(3.5+i*.85,.42,ZO-4.35,1.7,DC[i],0);
  // 人形工房：ならぶ顔、つるされた手足
  for(let i=0;i<7;i++){put(SP(.07,16,12),porc,3.4+i*.36,.88,ZO+4.8+.12*Math.sin(i*3),0,0,0,.85,1.1,.9);for(const q of[-1,1])put(SP(.011,8,6),black,3.4+i*.36+q*.025,.9,ZO+4.8+.12*Math.sin(i*3)-.06);}for(let i=0;i<8;i++){const x=2.6+i*.55;put(cy(.003,.003,.5,4),black,x,2.35,ZO+2.2);put(cy(.022,.03,.32,10),porc,x,1.96,ZO+2.2,0,0,.1*Math.sin(i*4));put(SP(.032),porc,x,1.78,ZO+2.2);}lamp(4.6,1.8,ZO+3.6,0xffb878,.7);
  portrait(24.6,1.7,ZO+8.49,0,1.2);portrait(25.6,1.7,ZO+8.49,0,1);painting(2,30.92,ZO+12.4,-PI/2);put(bx1,black,26,1.35,ZO+10.4,0,.4,0,.22,.2,.3);for(let i=0;i<3;i++){const a=i*2.09;put(cy(.012,.012,1.3,6),black,26+Math.cos(a)*.2,.62,ZO+10.4+Math.sin(a)*.2,Math.sin(a)*.3,0,-Math.cos(a)*.3);}lamp(28.6,1.8,ZO+11.8,0xfff0d0,.6);
  const dir=(t,x,z,ry)=>{const m=basic({map:tx(cv(512,(g,n)=>{g.fillStyle='#4a1210';g.fillRect(0,0,n,n);g.fillStyle='#f0d890';g.font='bold 88px "Hiragino Mincho ProN","Noto Serif JP",serif';g.textAlign='center';g.textBaseline='middle';t.forEach((s,i)=>g.fillText(s,n/2,n*(i+.5)/t.length,480));}),true,false),color:0x8a8272});for(const s of[0,PI])plane2(1.6,.52,m,x,2.28,z,ry+s);put(bx1,black,x,2.28,z,0,ry,0,1.64,.56,.012);};
  dir(['おみやげ','お化け屋敷'],15,-5.2,PI/2);dir(['着ぐるみ倉庫','射的'],25,-5.2,PI/2);dir(['入場口','迷子センター'],15,9.2,PI/2);dir(['ゲーム','お手洗い'],27,9.2,PI/2);dir(['人形劇場','人形工房'],15,ZO+7.2,PI/2);dir(['写真館','ろう人形館'],25,ZO+7.2,PI/2);
  tube(9,-5.2);tube(31,9.2);tube(16,ZO-5.2);tube(26,ZO+7.2);exitSign(20,15.9,PI,2.5);exitSign(7.7,-6.32,0);exitSign(11.7,ZO-6.32,0);exitSign(33,-6.32,0);
  lamp(20,2.4,13.4,0xffb878,.7);lamp(12.8,2,-9.4,0xffb878,.6);lamp(26.4,2.2,-9.4,0xb8c46a,.8);lamp(29.6,1.9,12.8,0xffd9a0,.5);lamp(10,1.9,12.8,0xa0d0ff,.5);lamp(17,2,ZO-9.4,0xffd0a0,.6);lamp(24.6,2,ZO-9.2,0xb9d8cf,.5);lamp(24.4,2,ZO-1.4,0xa0c0ff,.6);lamp(23.6,1.9,ZO+2.4,0xffe0b0,.6);lamp(19.4,1.9,ZO+11,0xb9d8cf,.4);}
};

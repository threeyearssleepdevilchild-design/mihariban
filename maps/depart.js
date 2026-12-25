import quest from './q_depart.js';
// 日暮百貨店：3〜5人用の広いマップ。売場を囲む環状の通路が2階ぶん。各階に1体ずつ、ヒトミシリがいる
const ZO=-30,PI=Math.PI;
// マネキン [x, z, 向き, 服の色(0は裸), 首なし]
const MAN=[[16.2,12.9,2.9,0x5a1420],[17.4,13.1,3.3,0x2a2f4a],[24.7,13.1,2.8,0x3a3a34,1],[25.8,12.9,3.4,0x6a5a3a],[10.2,4.7,-2.6,0],[25.4,-4.0,0,0,1],
 [4.0,ZO+4.5,1.9,0x6a1c2a],[5.2,ZO+4.8,2.6,0x2c3f3a],[8.2,ZO+1.0,.4,0x4a3a5a],[10.2,ZO+1.0,-.6,0x7a6a4a,1],[4.0,ZO+1.2,.8,0x20242e],
 [12.2,ZO+1.0,.5,0x14161c],[13.0,ZO+4.7,2.8,0x2a2c30],[18.6,ZO+4.6,-2.3,0x1c2230,1],[18.4,ZO+1.0,-.7,0x3a2c20],
 [23.0,ZO-7.7,.2,0],[23.8,ZO-6.9,.5,0,1],[23.1,ZO-6.0,.9,0],[27.6,ZO-8.0,-.1,0],[28.4,ZO-7.4,-.4,0],[29.2,ZO-8.0,-.2,0,1],[30.2,ZO-7.3,-.8,0],[29.6,ZO-6.2,-1,0],[30.4,ZO-5.2,-1.4,0,1],[22.7,ZO-4.4,1.4,0],[29.3,ZO-4.2,-2,0],
 [33.9,ZO+12.4,2.6,0x5a5a50],[24.9,ZO+4.8,2.7,0]];
export default {
 two:1,tune:{t1:640,t2:960,tEnd:1200},big:1,
 props:[['bench',10,-2.3,0],['bench',29.5,7.6,PI],['plant',22.0,.5,0],['plant2',19.95,5.0,0],['plant',41.4,.6,0],['crate',17,-7.9,0],['cratel',18.6,-7.9,0],['crate',22.9,-3.3,PI/2],['cratel',30.0,-8.5,0],['crate',31.6,-8.5,0],['crate',36.9,-8.5,.0],['bench',37,ZO+11.9,PI],['tround',37,ZO+10.6,0],['tround',6.2,ZO-4.6,0],['tround',9.6,ZO-4.8,0],['tround',13.6,ZO-5.0,0],['tround',6.4,ZO-7.4,0],['tround',13.4,ZO-7.6,0],['stool',5.4,ZO-4.6,PI/2],['stool',8.8,ZO-4.8,PI/2],['stool',10.4,ZO-4.8,-PI/2],['stool',14.4,ZO-5.0,-PI/2],['stool',12.6,ZO-7.6,PI/2],['plant',.5,ZO+.6,0],['plant2',41.4,ZO+5,0],['bench',12.2,ZO+7.7,PI],['bench',30,ZO-2.3,0],['vaseb',21,ZO+4.9,0],['lampi',21,2.7,0,.75,'c'],['lampi',21,ZO+2.7,0,.75,'c'],['lampi',36,4,0,.8,'c']],
 quest,ZO,split:-13,look:{wall:'w_depa',ceil:'c_hosp',trim:0x3a1c16,rail:1},wall:'school',ceil:'white',floor:'check',wallLo:['#a8897a','#4a1f18','#2a100c'],frame:0x3a1c16,doorSt:'slide',doorC2:0x6a4a3c,doorC:0x4a2a20,signBg:'#2a1210',signFg:'#e6cf9a',exitC:0x5a4a2a,ambI:1.15,closetK:'wood',
 rooms:{
  corr:{n:'1階通路',hub:1,rs:[[0,-2.6,20,0],[20,-2.6,42,0],[0,0,2.6,5.5],[39.4,0,42,5.5],[19.5,0,22.5,5.5],[0,5.5,21,8.1],[21,5.5,42,8.1]]},
  entry:{n:'正面ホール',h:4,r:[15,8.1,27,14]},kesho:{n:'化粧品売場',r:[5,8.1,15,13.6],fl:'tile',pp:2},kutsu:{n:'靴売場',r:[27,8.1,36,13.6],fl:'carpet'},office:{n:'守衛室',r:[36,8.1,42,12.6],fl:'lino',pp:22},wc:{n:'化粧室',r:[0,8.1,5,12.1],fl:'tile',pp:1},
  kaban:{n:'かばん売場',r:[2.6,0,11,5.5],fl:'carpet'},hoshoku:{n:'宝飾売場',r:[11,0,19.5,5.5],fl:'carpet',pp:0},shokki:{n:'食器売場',r:[22.5,0,31,5.5]},annai:{n:'案内所',r:[31,0,39.4,5.5],fl:'carpet',pp:10},
  st1:{n:'階段',st:1,r:[0,-7.6,4,-2.6],fl:'conc'},shoku:{n:'食品売場',r:[4,-9.6,16,-2.6],fl:'tile'},souko:{n:'倉庫',r:[16,-8.6,24,-2.6],fl:'conc'},store:{n:'配電室',r:[24,-7.6,29,-2.6],fl:'conc'},hannyu:{n:'搬入口',r:[29,-9.1,38,-2.6],fl:'conc'},ev1:{n:'エレベーター',st:1,r:[38,-6.6,42,-2.6],fl:'conc',pp:0},
  corr2:{n:'2階通路',hub:1,rs:[[0,ZO-2.6,20,ZO],[20,ZO-2.6,42,ZO],[0,ZO,2.6,ZO+5.5],[39.4,ZO,42,ZO+5.5],[19.5,ZO,22.5,ZO+5.5],[0,ZO+5.5,21,ZO+8.1],[21,ZO+5.5,42,ZO+8.1]]},
  saiji:{n:'催事場',h:3.6,r:[14,ZO+8.1,28,ZO+14],fl:'carpet'},omocha:{n:'おもちゃ売場',r:[5,ZO+8.1,14,ZO+13.6]},shichaku:{n:'試着室',r:[28,ZO+8.1,35,ZO+13.1],fl:'carpet'},tencho:{n:'店長室',r:[35,ZO+8.1,42,ZO+12.6],fl:'carpet',pp:8},wc2:{n:'従業員トイレ',r:[0,ZO+8.1,5,ZO+12.1],fl:'tile',pp:1},
  fujin:{n:'婦人服売場',r:[2.6,ZO,11,ZO+5.5],fl:'carpet'},shinshi:{n:'紳士服売場',r:[11,ZO,19.5,ZO+5.5],fl:'carpet'},gofuku:{n:'呉服売場',r:[22.5,ZO,31,ZO+5.5],fl:'tat'},shingu:{n:'寝具売場',r:[31,ZO,39.4,ZO+5.5]},
  st2:{n:'階段',st:1,r:[0,ZO-7.6,4,ZO-2.6],fl:'conc'},shokudo:{n:'大食堂',r:[4,ZO-9.6,16,ZO-2.6]},chubo:{n:'厨房',r:[16,ZO-7.6,22,ZO-2.6],fl:'tile'},mane:{n:'マネキン倉庫',r:[22,ZO-8.6,31,ZO-2.6],fl:'conc'},hoso:{n:'放送室',r:[31,ZO-6.6,38,ZO-2.6],fl:'lino',pp:12},ev2:{n:'エレベーター',st:1,r:[38,ZO-6.6,42,ZO-2.6],fl:'conc',pp:0}},
 doors:[{x:2.8,z:-2.6,st:'steel'},{x:7,z:-2.6},{x:13,z:-2.6},{x:20,z:-2.6,st:'steel'},{x:26.5,z:-2.6,lk:'key',st:'steel'},{x:33,z:-2.6,st:'steel'},{x:40,z:-2.6,st:'steel'},{x:16,z:-5.6,ax:'x',room:'souko',st:'steel'},
  {x:6,z:0},{x:14,z:0},{x:26,z:0},{x:35,z:0},{x:6,z:5.5},{x:16.5,z:5.5},{x:28,z:5.5},{x:34,z:5.5},{x:2.5,z:8.1},{x:8,z:8.1},{x:19,z:8.1},{x:23,z:8.1},{x:31,z:8.1},{x:39,z:8.1},{x:15,z:11,ax:'x',room:'kesho'},{x:27,z:11,ax:'x',room:'kutsu'},
  {x:2.8,z:ZO-2.6,st:'steel'},{x:7,z:ZO-2.6},{x:13,z:ZO-2.6},{x:19,z:ZO-2.6,st:'steel'},{x:26,z:ZO-2.6,st:'steel'},{x:34.5,z:ZO-2.6},{x:40,z:ZO-2.6,st:'steel'},{x:16,z:ZO-5,ax:'x',room:'chubo',st:'steel'},
  {x:6,z:ZO},{x:14,z:ZO},{x:26,z:ZO,st:'shoji'},{x:35,z:ZO},{x:6.5,z:ZO+5.5},{x:16.5,z:ZO+5.5},{x:28,z:ZO+5.5,st:'shoji'},{x:34,z:ZO+5.5},{x:2.5,z:ZO+8.1},{x:9,z:ZO+8.1},{x:18,z:ZO+8.1},{x:24.5,z:ZO+8.1},{x:31.5,z:ZO+8.1},{x:38.5,z:ZO+8.1,st:'wood'},{x:14,z:ZO+11,ax:'x',room:'omocha'}],
 shut:[[20,-1.3],[21,ZO+6.8]],
 links:[{ax:2.9,az:-5.7,bx:2.9,bz:ZO-5.7,t:2.6,oa:[2.9,-3.9,PI],ob:[2.9,ZO-3.9,PI]},{ax:40,az:-5.2,bx:40,bz:ZO-5.2,t:3.4,oa:[40,-4.2,PI],ob:[40,ZO-4.2,PI],pa:[40,-6.0],pb:[40,ZO-6.0]}],
 exit:[21,13.9],breaker:[28.86,-5.4],memo:[33,1,3],score:{p:[33,1,3.1],at:[33,3.1]},
 nest:[33.5,-5.6],nest2:[26,ZO-5.6],start:[[20.4,11.6,0],[21,ZO+10.8,0],[21.8,11.2,0],[22,ZO+10.4,0]],hello:['百貨店の正面ホール。閉店の音楽だけが、鳴りつづけている','2階の催事場で目を覚ました。人形が、こちらを向いている'],ut:[12.5,ZO+3],
 lit:['hoshoku','shoku','gofuku','omocha'],
 cams:[{n:'正面ホール',room:'entry',p:[15.4,2.5,8.5],l:[21,.6,12]},{n:'宝飾売場',room:'hoshoku',p:[19.1,2.4,.4],l:[14.6,.6,3.6]},{n:'食品売場',room:'shoku',p:[15.6,2.4,-3],l:[9.6,.6,-6.6]},{n:'靴売場',room:'kutsu',p:[27.4,2.4,8.5],l:[32,.6,11.4]},{n:'食器売場',room:'shokki',p:[30.6,2.4,.4],l:[26,.6,3.4]},{n:'1階 北通路',room:'corr',p:[41.6,2.4,-1.3],l:[31,.5,-1.3]},
  {n:'催事場',room:'saiji',p:[14.4,2.5,ZO+8.5],l:[21,.6,ZO+11.6]},{n:'婦人服売場',room:'fujin',p:[3,2.4,ZO+.4],l:[7.6,.6,ZO+3.2]},{n:'おもちゃ売場',room:'omocha',p:[13.6,2.4,ZO+8.5],l:[9,.6,ZO+11.4]},{n:'呉服売場',room:'gofuku',p:[22.9,2.4,ZO+5.1],l:[27.4,.6,ZO+2]},{n:'大食堂',room:'shokudo',p:[15.6,2.4,ZO-3],l:[9.8,.6,ZO-6.6]},{n:'2階 南通路',room:'corr2',p:[.4,2.4,ZO+6.8],l:[11,.5,ZO+6.8]}],
 lair:[['wc',3.2,9.6,PI],['kaban',4,3.9,-PI/2],['souko',21.4,-5.6,PI/2],['shichaku',30.2,ZO+9.4,PI],['hoso',36.4,ZO-3.9,PI/2],['wc2',3.2,ZO+9.6,PI]],
 spots:{safe:[[33,2,1]],sw:[[33,2,1]],card:[[33,1,ZO+2]],lev:[[33,ZO+2,1]],bat:[[39.6,.8,11.4],[20.6,.96,-7.9],[36.2,.8,ZO-5.7],[19.2,.93,ZO-6.9]]},
 t:{exit:'正面玄関の扉',exitA:'正面玄関から脱出する',pad:'正面玄関の電子錠',store:'配電室',close:'閉店',lad:'エレベーター',ladUse:'エレベーターを動かして、1階へ下りる',ladMsg:'エレベーターが動きだした。行き来できる',pa1:'館内放送「本日は、ご来店ありがとうございました。まもなく、閉店のお時間です」',pa2:'館内放送「閉店まで、あと4分です。まだ、いらっしゃいますか」'},
 posters:[[4.4,-.092,'s','大売出し'],[10.4,-.092,'s','歳末福引'],[23.6,-.092,'s','迷子のお知らせ'],[31.6,-.092,'s','館内案内'],[11.4,5.592,'n','お中元'],[36.6,5.592,'n','忘れ物'],[4,ZO-.092,'s','人形供養展'],[17.4,ZO-.092,'s','紳士服'],[32.6,ZO-.092,'s','婚礼寝具'],[12.8,ZO+5.592,'n','七五三'],[37,ZO+5.592,'n','迷子のお知らせ']],
 build(K){const{box,lam,lamK,solid,on,chair,desk,shelfZ,shelfX,hideBox,hide,ajar,phone,steps,stall,bed,wood,gray,THREE}=K;
  const st=lamK(0x8d9494,'metal'),bw=lamK(0x5a2c1c,'wood'),blk=lamK(0x151718,'gloss'),wh=lamK(0xa8a496,'gloss'),brs=lamK(0x8a6a2c,'metal'),red=lamK(0x5e1418,'cloth'),gls=lam(0x9fc0c4,{transparent:true,opacity:.2,depthWrite:false});gls.userData.k='gloss';
  const cloth=c=>lamK(c,'cloth'),CL=[0x5a1a24,0x2a3a4a,0x4a4a3a,0x6a5a48,0x2c2a30,0x5c4a5a];
  // ガラスの陳列台
  const kase=(x,z,w,d)=>{box(w,.5,d,x,.25,z,bw,true);box(w-.04,.42,d-.04,x,.73,z,gls).userData.dyn=1;box(w,.04,d,x,.96,z,brs);for(const a of[-1,1])for(const b of[-1,1])box(.03,.46,.03,x+a*(w/2-.02),.73,z+b*(d/2-.02),brs);box(w-.12,.03,d-.12,x,.53,z,red);};
  // 服の掛かったラック
  const rack=(x,z,L,ax,s=0)=>{const X=ax==='x';box(X?L:.04,.04,X?.04:L,x,1.45,z,st);for(const a of[-1,1])box(.04,1.45,.04,x+(X?a*L/2:0),.72,z+(X?0:a*L/2),st);const n=Math.round(L/.17);for(let i=0;i<n;i++){if((i*7+s)%9===4)continue;const o=-L/2+.12+i*(L-.24)/(n-1),h=.75+((i*5+s)%4)*.09;box(X?.07:.46,h,X?.46:.07,x+(X?o:0),1.4-h/2,z+(X?0:o),cloth(CL[(i*3+s)%6]));}solid(x-(X?L/2:.25),z-(X?.25:L/2),x+(X?L/2:.25),z+(X?.25:L/2));};
  const plat=(x,z,w,d,h=.18)=>box(w,h,d,x,h/2,z,bw,true);
  for(const m of MAN){on(m[1]<-13?1:0);solid(m[0]-.2,m[1]-.2,m[0]+.2,m[1]+.2);}
  on(0);
  // 正面ホール：止まった大時計とショーウインドウ
  box(1.1,3.6,1.1,21,1.8,10.2-.9+.2,bw,true);for(const s of[-1,1]){box(1.0,.95,.04,21,2.35,9.5+s*.57,wh);box(.06,.34,.06,21,2.45,9.5+s*.6,blk).rotation.z=.5;box(.05,.26,.06,21.08,2.3,9.5+s*.6,blk).rotation.z=-1.1;}box(1.3,.3,1.3,21,.15,9.5,brs);
  plat(16.8,13.3,3.2,1.2);plat(25.2,13.3,3.2,1.2);hideBox('受付の戸棚',1.2,.7,15.4,9.3,-PI/2,0x4a2418,0x6a3a28);
  // 化粧品売場
  kase(8.2,10.6,3,.6);kase(12,10.6,2.6,.6);kase(9.8,12.0-.1,.6,1.8);kase(6.0,12.2,.6,2);for(const x of[7.4,11.2,13])box(.5,.7,.04,x,1.75,13.5,lamK(0x4a5a60,'gloss'));box(8,.8,.4,10.6,.4,13.36,wh,true);hideBox('商品棚',.7,1.1,5.4,9.6,-PI/2,0x4a2418,0x6a3a28);
  // 靴売場
  shelfX(29,13.3);shelfX(33,13.3);shelfZ(35.7,10.6);for(const z of[10,11.6])box(2.2,.42,.55,30.4,.21,z,red,true);for(let i=0;i<9;i++)box(.09,.08,.24,28.4+(i*1.37)%6,.04,9.2+(i*.83)%3.6,i%3?blk:cloth(0x5a1a24)).rotation.y=i;hideBox('在庫棚',1.2,.7,34.6,8.5,PI,0x4a2418,0x6a3a28);
  // 守衛室
  desk(40.6,11.6);chair(40.6,12.3);box(1.8,.9,.12,40.6,1.6,12.45,blk);shelfZ(36.35,11.0);hideBox('ロッカー',.7,1.0,41.6,9.6,PI/2,0x6a726e,0x8d9791);
  // 化粧室
  stall(.65,11.3);stall(1.75,11.3);box(.5,.12,2.2,4.7,.85,10.7,wh,true);box(.02,.8,2.0,4.9,1.6,10.7,lamK(0x4a5a60,'gloss'));
  // かばん売場
  shelfX(8.6,.35);shelfZ(10.7,2.4);kase(5.2,2.7,2.2,.7);kase(8.2,3.0,1.6,.7);for(let i=0;i<8;i++)box(.34,.26,.14,7.75+(i%4)*.55,.55+(i>3?.6:0),.62,[bw,blk,red,brs][i%4]);hideBox('商品棚',.7,1.2,2.98,1.2,-PI/2,0x4a2418,0x6a3a28);
  // 宝飾売場
  kase(14.4,2.6,3.4,.7);kase(17.4,2.6,.7,2.2);kase(12.0,2.8,.7,2.4);kase(18.3,4.9,1.6,.6);box(1.0,1.9,.8,11.6,.95,.6,blk,true);hideBox('カーテンの裏',1.0,.7,18.8,.5,PI,0x5e1418,0x6e1c22);
  // 食器売場
  shelfZ(22.85,2.0);shelfX(29.8,5.15);for(const[x,z]of[[25.2,2.7],[28,2.7]]){box(1.8,.74,.9,x,.37,z,bw,true);for(let i=0;i<5;i++)box(.2,.03+(i%3)*.05,.2,x-.7+i*.34,.78+(i%3)*.02,z+(i%2?.2:-.2),wh);}hideBox('食器戸棚',.7,1.2,30.6,2.4,PI/2,0x4a2418,0x6a3a28);
  // 案内所：忘れ物の窓口
  box(5.4,1.02,.55,34.6,.51,2.8,bw,true);box(5.5,.04,.66,34.6,1.03,2.8,brs);chair(34.4,1.6);shelfX(37.9,.35);box(1.9,.42,.6,32.3,.21,5.05,red,true);
  // 階段・エレベーター
  steps(1.1,-4.5,1.9,9,1);box(.06,.9,2.7,2.1,1.1,-5.9,st);solid(.05,-7.6,2.15,-4.35);
  const cage=z=>{for(const s of[-1,1])box(.8,2.2,.06,40+s*.0+ (s*.0),1.1,z,st).visible=false;for(const s of[-1,1])box(.06,2.2,.8,40+s*.95,1.1,z,st);box(1.9,.3,.1,40,2.35,z+.35,st);box(1.8,2.1,.1,40,1.05,z-.22,blk);};cage(-6.3);
  // 食品売場：冷蔵ケースとレジ
  for(const x of[6.6,11.2]){box(3,.85,1.0,x,.42,-7.3,wh,true);box(3,.5,.9,x,1.1,-7.3,gls).userData.dyn=1;}box(9,1.9,.6,9.6,.95,-9.25,wh,true);box(8.8,1.6,.1,9.6,1.0,-8.96,blk);for(const x of[9.2,11.0])box(.6,.95,1.3,x,.47,-4.7,bw,true);shelfZ(4.35,-6.4);hideBox('清掃用具入れ',.7,.8,15.6,-8.7,PI/2,0x6a726e,0x8d9791);hideBox('段ボール置き場',.7,1.1,4.4,-3.7+.05,-PI/2,0x6a5a3c,0x8a7850);
  // 倉庫
  shelfZ(23.65,-6.6);box(2.0,.92,.6,20.6,.46,-8.2,bw,true);shelfX(18.2,-5.0+.4);box(1.2,1.1,1.0,16.8,.55,-3.4,lamK(0x7a6040,'cloth'),true);
  hideBox('大きな木箱',1.2,.8,22.4,-8.15,PI,0x5a4326,0x70552f);
  // 配電室
  box(.8,1.7,1.4,24.5,.85,-6.6,st,true);shelfX(27,-7.3);
  // 搬入口：台車とシャッター
  box(5,2.4,.1,34,1.2,-9.0,lamK(0x6f7674,'metal'));for(let i=1;i<9;i++)box(5,.03,.14,34,i*.27,-9.0,st);box(1.0,.12,1.6,36.6,.22,-6.0,st,true);box(.8,.7,.9,36.6,.6,-6.0,lamK(0x7a6040,'cloth'));shelfZ(29.35,-5.6);hideBox('配送ロッカー',.7,1.1,37.6,-3.9,PI/2,0x6a726e,0x8d9791);
  // ----- 2階 -----
  on(1);steps(1.1,ZO-4.5,1.9,9,0);box(.06,.9,2.7,2.1,.45,ZO-5.9,st);solid(.05,ZO-7.6,2.15,ZO-4.35);cage(ZO-6.3);
  // 催事場：人形供養展のひな壇
  for(const x of[17.6,21,24.4])for(let k=0;k<4;k++)box(2.6,.3+k*.3,.34,x,.15+k*.15,ZO+12.2+k*.34,red,k===0||k===3);for(const x of[17.6,21,24.4])solid(x-1.3,ZO+12.0,x+1.3,ZO+13.6);for(const x of[19.3,22.7])box(.05,.8,.05,x,.4,ZO+11.6,brs);hideBox('道具箱',.7,1.2,27.6,ZO+9.6,PI/2,0x4a2418,0x6a3a28);hideBox('幕の裏',1.2,.7,15.2,ZO+13.6,0,0x5e1418,0x6e1c22);
  // おもちゃ売場
  shelfZ(5.35,ZO+10.4);shelfX(8,ZO+13.3);shelfX(11.4,ZO+13.3);for(const x of[8.1,11.2]){box(2,.7,.9,x,.35,ZO+10.9,lamK(0x7a2a24,'plain'),true);for(let i=0;i<6;i++)box(.2,.2,.2,x-.75+i*.3,.8+(i%3===1?.2:0),ZO+10.8+(i%2)*.2,lam([0x9a2a22,0x2a5a8a,0xb09030,0x3a7a4a][i%4])).rotation.y=i*.5;}hideBox('ぬいぐるみの棚',.7,1.1,13.6,ZO+9.4-.1+3.2,PI/2,0x7a5a3a,0x9a7a52);
  // 試着室
  for(const x of[29.0,30.3,31.6]){for(const q of[-.6,.6])box(.05,2.1,1.3,x+q,1.05,ZO+12.4,bw,true);box(.5,.5,.4,x,.25,ZO+12.85,red);hide('試着室',x,ZO+11.3,x,ZO+12.3,0);ajar(x,ZO+11.77,0,1.1,0x6e1c22);solid(x-.6,ZO+11.72,x+.6,ZO+11.8);}box(.05,1.8,.9,34.9,1.1,ZO+10.4,lamK(0x4a5a60,'gloss'));rack(32.8,ZO+9.6,1.6,'x',3);
  // 店長室
  desk(39.4,ZO+10.8);chair(39.4,ZO+11.7);box(.9,1.0,.6,41.5,.5,ZO+12.2,blk,true);shelfZ(41.7,ZO+9.9);hideBox('洋服だんす',.7,1.1,35.4,ZO+9.2,-PI/2,0x4a2418,0x6a3a28);
  stall(.65,ZO+11.3);stall(1.75,ZO+11.3);box(.5,.12,1.5,4.7,.85,ZO+10.7,wh,true);
  // 婦人服・紳士服
  rack(6.0,ZO+2.6,2.2,'x',1);rack(8.4,ZO+4.0,1.6,'x',4);rack(3.6,ZO+2.8,1.6,'z',2);hideBox('カーテンの裏',.7,1.1,10.6,ZO+3.7,PI/2,0x5e1418,0x6e1c22);
  rack(13.6,ZO+2.7,1.8,'x',5);rack(16.6,ZO+2.7,1.8,'x',2);box(1.4,.9,.6,16.6,.45,ZO+.5,bw,true);shelfX(14.6,ZO+5.15);hideBox('洋服だんす',.7,1.1,11.4,ZO+3.0,-PI/2,0x4a2418,0x6a3a28);
  // 呉服売場
  for(const x of[24.4,27.2])box(1.8,.32,.9,x,.16,ZO+3.0,bw,true);for(let i=0;i<7;i++)box(.13,.13,.9,23.8+(i%4)*.42+(i>3?2.8:0),.39,ZO+3.0,cloth(CL[i%6]));shelfZ(22.85,ZO+1.8);hideBox('桐だんす',.7,1.2,30.6,ZO+3.2,PI/2,0x7a6242,0x9a8058);
  // 寝具売場
  bed(32.6,ZO+2.2);bed(34.4,ZO+2.4);bed(36.2,ZO+2.2);bed(38.2,ZO+2.4);shelfX(37.4,ZO+5.15);hideBox('ふとん部屋',.7,1.1,38.98,ZO+4.3,PI/2,0x7a6242,0x9a8058);
  // 大食堂・厨房
  box(4,.9,.6,8.6,.45,ZO-9.25,wh,true);box(3.6,.8,.5,8.6,1.35,ZO-9.25,gls).userData.dyn=1;hideBox('食器戸棚',.7,1.2,4.4,ZO-6.2,-PI/2,0x4a2418,0x6a3a28);
  box(3.2,.9,.8,19.2,.45,ZO-5.0,st,true);box(4.5,.9,.6,19.2,.45,ZO-7.25,st,true);box(.9,1.9,.7,21.6,.95,ZO-3.3,wh,true);hideBox('食材庫',1.0,.7,17.0,ZO-3.05,0,0x8d9494,0xb4b9b2);
  // マネキン倉庫
  shelfX(26,ZO-8.3);hideBox('木箱',1.2,.8,24.2,ZO-3.05,0,0x5a4326,0x70552f);
  // 放送室
  desk(36.2,ZO-6.15);box(1.6,.5,.4,36.2,1.0,ZO-6.3,blk);chair(36.2,ZO-5.3);shelfX(33.2,ZO-6.3);box(.05,1.2,2.4,31.1,1.5,ZO-4.7,lamK(0x2a2c30,'cloth'));hideBox('機材ロッカー',.7,1.0,37.6,ZO-3.7,PI/2,0x6a726e,0x8d9791);
  phone('annai',36.9,1.11,2.8);phone('office',40.0,.81,11.4);phone('tencho',38.9,.81,ZO+10.6);phone('hoso',35.7,.81,ZO-5.95);phone('kesho',8.2,1.04,10.6);phone('shokudo',7.4,.96,ZO-9.2);},
 decals({D,i,auto}){auto(23,[13,5,13,6,3,14,13,0,5],[3,5,5,5],.2);
  for(let k=0;k<6;k++)D(15,'f',24+k*2.6,0,-1.3+.2*Math.sin(k*2),1,2.4,PI/2);D(2,'f',33,0,-3.6,1.0,2.4);D(2,'f',33.2,0,-1.6,1,2.2,.2);D(4,'f',21,0,11.6,1.8);D(0,'s',20.2,1.4,13.94,.3);D(0,'s',21.9,1.3,13.94,.32);
  D(3,'f',9.6,0,-6.0,1.2);D(4,'f',35,0,1.4,1.1);D(12,'s',35,1.6,5.5-i,1.2);D(11,'n',35,1.5,i,1.3);D(1,'e',15+i,1.3,12.6,1,1.4);D(9,'n',19.4,1.5,-8.6+i,.6,1.2);
  for(let k=0;k<5;k++)D(15,'f',8+k*2.6,0,ZO+6.8+.2*Math.sin(k*2),1,2.4,-PI/2);D(4,'f',26,0,ZO-5.6,1.6);D(2,'f',26,0,ZO-3.4,1,2.4);D(3,'s',21,1.6,ZO+14-i,1.4);D(12,'n',12.4,1.5,ZO-9.6+i,1.2);D(8,'n',34.2,1.5,ZO+i,.7,1.4);D(14,'s',10,1.5,ZO+13.6-i,.5);D(14,'s',9.4,1.4,ZO+13.6-i,.45,.45,.2);D(3,'f',34.4,.73,ZO+2.6,.7);D(11,'e',35+i,1.5,ZO+11.6,1.1);},
 deco(K){const{THREE,put,S,bx1,cy,shroudAt,kimono,drape,doll,hina,portrait,candle,litter,win,tube,exitSign,lamp,black,rust,clothM,redC,porc,gold,basic,TX,tx,cv,plane2,painting}=K;
  litter(47,.03,.03);
  // マネキン：つるりとした顔。首のないものが混じる
  const pl=S({color:0xb9aa98,roughness:.32}),jt=S({color:0x3a332c,roughness:.6}),cap=(r,l)=>new THREE.CapsuleGeometry(r,l,6,14);
  const tor=new THREE.LatheGeometry([[.001,0],[.1,.0],[.155,.06],[.15,.14],[.115,.27],[.13,.38],[.165,.48],[.16,.55],[.09,.61],[.05,.63],[.045,.7],[.001,.7]].map(([a,b])=>new THREE.Vector2(a,b)),26),skirt=(()=>{const g=new THREE.CylinderGeometry(.15,.36,.8,36,8,true),v=g.attributes.position;for(let i=0;i<v.count;i++){const t=.5-v.getY(i)/.8,a=Math.atan2(v.getZ(i),v.getX(i)),k=1+t*.13*Math.sin(a*8+t*3);v.setX(i,v.getX(i)*k);v.setZ(i,v.getZ(i)*k*.82);}g.computeVertexNormals();return g;})(),dressM=new Map(),dm=c=>{if(!dressM.has(c))dressM.set(c,S({color:c,bumpMap:TX.cloth.bump,bumpScale:1,roughness:.95,side:THREE.DoubleSide}));return dressM.get(c);};
  MAN.forEach(([x,z,r,c,nh],i)=>{const base=(z>12.6&&z<13.6)?.18:0,cs=Math.cos(r),sn=Math.sin(r),P=(g,m,dx,y,dz,rx=0,rz=0,sx=1,sy=sx,sz=sx)=>{const o=put(g,m,x+dx*cs+dz*sn,base+y,z-dx*sn+dz*cs,rx,r,rz,sx,sy,sz);o.rotation.order='YXZ';return o;};
   P(cy(.17,.18,.02,22),jt,0,.01,0);for(const s of[-1,1]){P(cap(.058,.36),pl,s*.08,.7,0);P(cap(.045,.36),pl,s*.08,.27,0);P(new THREE.SphereGeometry(.05,12,10),pl,s*.08,.05,.04,0,0,.8,.6,1.7);}
   P(tor,pl,0,.86,0,0,0,1,1,.72);const up=(i*7)%5;for(const s of[-1,1]){const lift=up===1&&s>0?1.9:up===3?.75:.14;const ax=s*(.19+Math.sin(lift)*.15),ay=1.38-Math.cos(lift)*.15;P(new THREE.SphereGeometry(.05,12,10),jt,s*.185,1.38,0);P(cap(.036,.24),pl,ax,ay,0,0,s*lift);const bx=s*(.19+Math.sin(lift)*.44),by=1.38-Math.cos(lift)*.42;P(cap(.03,.24),pl,bx,by,.05,-.35,s*lift);P(new THREE.SphereGeometry(.036,10,8),pl,s*(.19+Math.sin(lift)*.6),1.38-Math.cos(lift)*.6,.11,0,0,.7,1.6,.5);}
   if(!nh){const t=((i*5)%7-3)*.12;P(new THREE.SphereGeometry(.105,22,18),pl,Math.sin(t)*.05,1.67,.01,0,t,.86,1.22,1);P(new THREE.ConeGeometry(.016,.05,8),pl,Math.sin(t)*.05,1.66,.11,1.9,0);}else P(cy(.044,.044,.01,14),jt,0,1.565,0);
   if(c){P(skirt,dm(c),0,.62,0);P(tor,dm(c),0,.855,-.002,0,0,1.09,.92,.82);}});
  // 催事場の人形：ひな壇に並び、客席にも座っている
  const DC=[S({color:0x5a1a24}),S({color:0x2a3a52}),S({color:0x6a5a2a}),S({color:0x3a2a3a})];for(const[b,x0]of[17.6,21,24.4].entries())for(let k=0;k<4;k++)for(let j=0;j<6;j++)if((b*5+k*3+j)%7)doll(x0-1.05+j*.42,.3+k*.3,ZO+12.2+k*.34,1.15+((j+k)%3)*.2,DC[(b+j+k)%4]);
  for(const[x,z]of[[17.4,10.2],[18.5,10.4],[23.4,10.2],[25,10.4]])shroudAt(x,ZO+z,0,.62,.6);drape(12,2.6,21,1.9,ZO+13.88,PI);for(const x of[19.3,22.7])candle(x,.8,ZO+11.6,.12);lamp(21,1.4,ZO+11.4,0xffa050,.9);
  // おもちゃ売場：棚の人形と、宙づりの風船
  for(let i=0;i<14;i++)doll(7.2+(i%7)*.27+(i%7>3?.2:0),i>6?1.05:.5,ZO+13.0,.9,DC[i%4]);for(let i=0;i<5;i++){const x=6.6+i*1.5,y=2.25+.12*Math.sin(i*3);put(new THREE.SphereGeometry(.14,18,14),DC[i%4],x,y,ZO+9.4+(i%2)*.8,0,0,0,1,1.15,1);put(cy(.002,.002,.8,4),black,x,y-.55,ZO+9.4+(i%2)*.8);}
  // 呉服：広げた着物
  kimono(24.0,ZO+4.7);kimono(26.4,ZO+4.9);kimono(29.4,ZO+1.6);kimono(23.7,ZO+.7);
  // 寝具：ひとつだけ、ふくらんでいる
  put(new THREE.SphereGeometry(.5,24,16),clothM,34.4,.7,ZO+2.5,0,0,0,.62,.42,1.5);
  // 正面ホール：額縁とつり照明、宝飾の中身
  portrait(16.8,1.9,8.19,0,1.5);portrait(25.6,1.9,8.19,0,1.5);for(let i=0;i<16;i++)put(new THREE.TorusGeometry(.03,.006,6,16),gold,13+(i%8)*.4,.57,2.45+(i>7?.3:0),PI/2,0,0);
  for(const x of[6,9.6,13.2])drape(2.2,.5,x,2.3,-2.72,PI);for(const x of[33,37])drape(2.4,1.6,x,1.75,.09,0);drape(1.6,2.2,18.9,1.2,.92,0,redC,.05);
  // 館内放送のスピーカー、天井の案内板
  const dir=(t,x,z,ry)=>{const m=basic({map:tx(cv(512,(g,n)=>{g.fillStyle='#1d0c0a';g.fillRect(0,0,n,n);g.fillStyle='#d9bd7c';g.font='bold 92px "Hiragino Mincho ProN","Noto Serif JP",serif';g.textAlign='center';g.textBaseline='middle';t.forEach((s,i)=>g.fillText(s,n/2,n*(i+.5)/t.length,480));}),true,false),color:0x8a8272});for(const s of[0,PI])plane2(1.7,.55,m,x,2.28,z,ry+s);put(bx1,black,x,2.28,z,0,ry,0,1.74,.59,.012);};
  dir(['案内所','靴 化粧品'],21,6.8,PI/2);dir(['食品 倉庫','宝飾 食器'],21,-1.3,PI/2);dir(['催事場','おもちゃ'],21,ZO+6.8+.0,PI/2);dir(['大食堂','呉服 寝具'],21,ZO-1.3,PI/2);
  tube(10,-1.3);tube(34,6.8);tube(10,ZO+6.8);tube(31,ZO-1.3);exitSign(21,13.9,PI,2.5);exitSign(2.8,-2.52,0);exitSign(2.8,ZO-2.52,0);exitSign(40,-2.52,0);
  win(38.5,12.51,PI);lamp(38.5,1.7,11.8,0x6fa4e0,.4);
  lamp(34.6,1.8,2.2,0xffb060,.9);lamp(14.6,1.5,2.4,0xffd9a0,.7);lamp(9.6,1.6,-8.2,0x9fd0ff,.9);lamp(21,2.6,11.4,0xffb878,.7);lamp(33.5,2.1,-7.6,0xc22418,.8);lamp(27.8,2,-5.2,0xc22418,.6);lamp(4.2,1.8,10.7,0xb9d8cf,.6);lamp(8,1.8,10.6,0xffc8b0,.5);lamp(31,2,10.8,0xffb878,.4);
  lamp(26.5,2.1,ZO-6,0xb8c46a,.8);lamp(9.6,1.9,ZO+10.6,0xffa0a0,.6);lamp(7,2,ZO+2.8,0xffc8b0,.5);lamp(26.8,1.8,ZO+3.6,0xffb060,.6);lamp(35.4,1.9,ZO+3,0x9fb8e0,.6);lamp(8.6,1.7,ZO-8.6,0xb9d8cf,.7);lamp(36,1.6,ZO-5.8,0xff5030,.6);lamp(31,1.9,ZO+10.4,0xffc8b0,.4);}
};

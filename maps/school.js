import quest from './q_school.js';
// 夜の小学校：長い廊下と、広い体育館
const ZO=-21,PI=Math.PI;
export default {
 props:[['armc',14.46,-0.51,-1.5708],['tround',18.02,-0.53,1.5708],['plant',14.39,-1.3,-1.5708],['plant2',17.6,3.43,1.5708],['bench',-13.67,3.38,-1.5708],['bench',-11.36,-4.67,3.1416],['cratel',-11.69,-7.01,-1.5708],['plant',18.39,4.1,-1.5708],['tround',0.48,-25.29,-1.5708],['lounge',7.33,-22.33,1.5708],['stool',11.82,-26.69,3.1416],['stool',10.5,-26.69,3.1416],['stool',11.65,-13.31,0],['stool',13.33,-13.31,0],['stool',5.46,7.18,0],['bench',19.12,-20.67,3.1416],['crate',27.88,6.71,0],['lampi',-10.67,1,0.7,1.3,'c'],['lampi',-7.33,1,1.4,1.3,'c'],['lampi',14,5.75,0.7,0.6,'c']],
 quest, ZO,split:-11,look:{wall3:'w_conc',wall:'w_school',ceil:'c_school',transom:1,beams:2,trim:0x5a6058},wall:'school',ceil:'white',floor:'parq',wallLo:['#b0ab94','#6e5230','#3e2c18'],frame:0x5a4326,doorSt:'slide',doorC2:0x8a7450,doorC:0x6d563a,signBg:'#ddd8c4',exitC:0x5a6a62,books:['lib'],ambI:1.1,closetK:'metal',
 rooms:{
  corr:{n:'1階廊下',hub:1,rs:[[0,0,14,3],[14,0,30,3],[-4,.4,0,2.6]]},gym:{n:'体育館',h:6,r:[-14,-5,-4,7],fl:'gym',pp:2,w:[0,0xab9e81,0xa88858,6]},tai:{n:'体育倉庫',r:[-12,-9,-7,-5],fl:'conc',pp:2,w:[1,0x9f9f99,0x8a8a80,0]},
  entry:{n:'昇降口',h:3.4,r:[10,3,18,8.5],fl:'conc',w:[0,0xa8b2a8,0xa08c6c,0]},hoken:{n:'保健室',r:[4,3,10,7.5],fl:'lino',pp:3,tint:0xe0d8d0,w:[0,0xbdb0ad,0xb0a8a0,4]},office:{n:'職員室',r:[18,3,26,8],fl:'lino',pp:30,w:[0,0xa4aaa1,0x98886c,0]},store:{n:'機械室',r:[26,3,30,7],fl:'conc',w:[1,0x979791,0x848478,5]},
  c11:{n:'1年1組',r:[0,-6,7,0],pp:14,w:[0,0xb4ae91,0xa88c60,0]},c12:{n:'1年2組',r:[7,-6,14,0],pp:12,w:[0,0x9baeb1,0x9c8a6c,0]},kou:{n:'校長室',r:[14,-5,18.5,0],fl:'carpet',w:[0,0x987a5f,0x6c4830,2]},st1:{n:'階段',st:1,r:[18.5,-5,22.5,0],fl:'lino',w:[0,0xa8aea1,0x8c9080,0]},wc:{n:'トイレ',r:[22.5,-5,27,0],fl:'tile',pp:2,w:[0,0xa8bec1,0xa8c4c4,3]},
  corr2:{n:'2階廊下',hub:1,rs:[[0,ZO,15,ZO+3],[15,ZO,30,ZO+3]]},lib:{n:'図書室',r:[0,ZO-6,8,ZO],pp:20,tint:0xc8b090,w:[0,0x9e926e,0x8c6c44,1]},rika:{n:'理科室',r:[8,ZO-6,15,ZO],fl:'lino',tint:0xb8c8b0,w:[0,0x9db096,0x7c8468,0]},jun:{n:'準備室',r:[15,ZO-5,18.5,ZO],fl:'lino',w:[0,0xa3a39d,0x84786c,0]},st2:{n:'階段',st:1,r:[18.5,ZO-5,22.5,ZO],fl:'lino',w:[0,0xa8aea1,0x8c9080,0]},c61:{n:'6年1組',r:[22.5,ZO-6,30,ZO],pp:14,tint:0xb89c90,w:[0,0xa08d8d,0x7c5c50,0]},
  mu:{n:'音楽室',r:[2,ZO+3,9,ZO+8],fl:'carpet',tint:0x9a9aa0,w:[0,0x86735d,0x6c5038,6]},zu:{n:'図工室',r:[9,ZO+3,16,ZO+8],fl:'conc',w:[0,0xb3a38d,0x988468,0]},kasei:{n:'家庭科室',r:[16,ZO+3,23,ZO+8],fl:'lino',tint:0xe0d0b0,w:[0,0xc1baa4,0xb4a890,1]},kyo:{n:'教材室',r:[24,ZO+3,29,ZO+7],w:[1,0x9e9b91,0x8c8474,0]}},
 doors:[{x:-4,z:1.5,ax:'x',room:'gym',st:'steel'},{x:-9.5,z:-5,lk:'lev'},{x:14,z:3},{x:7,z:3},{x:19.8,z:3},{x:24.2,z:3},{x:28,z:3,lk:'key',st:'steel'},{x:1.5,z:0},{x:5.5,z:0},{x:8.5,z:0},{x:12.5,z:0},{x:16.3,z:0,st:'wood'},{x:21.2,z:0,st:'steel'},{x:24.7,z:0},
  {x:2,z:ZO},{x:6,z:ZO},{x:11.5,z:ZO},{x:15,z:ZO-2.6,ax:'x',room:'jun',st:'wood'},{x:16.8,z:ZO,st:'wood'},{x:21.2,z:ZO,st:'steel'},{x:24,z:ZO},{x:28.5,z:ZO},{x:5.5,z:ZO+3,lk:'sw'},{x:12.5,z:ZO+3},{x:19.5,z:ZO+3},{x:26.5,z:ZO+3,st:'wood'}],
 shut:[[14,1.5],[15,ZO+1.5]],
 links:[{sa:[19.6,-1.9,0,-1,3,1.9],sb:[19.6,ZO-1.9,0,-1,3,1.9],ax:21.3,az:-3.1,bx:21.3,bz:ZO-3.1,t:2.6,oa:[21.3,-1.3,PI],ob:[21.3,ZO-1.3,PI]},{ax:25.2,az:7.2,bx:28.2,bz:ZO+6.2,t:3.2,oa:[24.6,6.4,PI/4],ob:[27.4,ZO+5.4,PI/4],pa:[25.5,7.4],pb:[28.5,ZO+6.5]}],
 exit:[14,8.4],breaker:[29.86,5],memo:[-10.8,.98,-8.2],score:{p:[3.9,1.17,ZO+7.4],at:[3.9,ZO+7.25]},
 nest:[-12.4,-3.4],start:[[14,6.6,0],[4,ZO-1.6,0],[13,5.4,0],[5.2,ZO-1.6,0]],hello:['小学校の昇降口。扉に鎖がかかっている','2階の図書室で目を覚ました。窓の外は真っ暗だ'],ut:[12.5,ZO+4.4],
 lit:['gym','corr','office','corr2'],
 cams:[{n:'昇降口',room:'entry',p:[10.4,2.4,3.4],l:[14.4,.7,6.8]},{n:'職員室',room:'office',p:[18.4,2.4,7.6],l:[22,.6,5]},{n:'1階廊下',room:'corr',p:[29.6,2.4,1.5],l:[20,.5,1.5]},{n:'体育館',room:'gym',p:[-4.4,2.4,6.6],l:[-9,.6,1.4]},{n:'1年1組',room:'c11',p:[.4,2.4,-.4],l:[3.6,.6,-3.4]},{n:'保健室',room:'hoken',p:[4.4,2.4,3.4],l:[7.8,.6,6]},
  {n:'理科室',room:'rika',p:[14.6,2.4,ZO-.4],l:[11.4,.6,ZO-3.4]},{n:'図工室',room:'zu',p:[9.4,2.4,ZO+3.4],l:[12.6,.6,ZO+6]},{n:'2階廊下',room:'corr2',p:[.4,2.4,ZO+1.5],l:[10,.5,ZO+1.5]},{n:'音楽室',room:'mu',g:1.5,p:[8.6,2.4,ZO+7.6],l:[5,.6,ZO+5]}],
 lair:[['wc',25.6,-1.6,PI],['kasei',17,ZO+4.2,-PI/2],['jun',17.6,ZO-1.4,PI/2],['tai',-7.8,-6,PI/2]],
 spots:{safe:[[25.55,4.2,-1],[14.45,-3.9,1],[9.55,6.4,-1],[-4.45,-4.2,-1]],sw:[[18.1,6.4,1],[.1,-3.4,1],[4.1,6.2,1],[26.9,-.9,-1]],card:[[4,.745,ZO-3.1],[28.0,.725,ZO-4.6],[12.4,.8,ZO+5.6]],lev:[[22.9,ZO+6.6,-1],[8.1,ZO-4.4,1],[29.9,ZO-1.6,-1]],bat:[[6.6,.8,5.9],[10.2,.725,-3.6],[17.2,1.02,ZO-4.4],[21.2,.96,ZO+5.6]]},
 t:{exit:'昇降口の扉',exitA:'昇降口から脱出する',pad:'昇降口の電子錠',store:'機械室',memoR:'体育倉庫',memoN:'点検表',scoreR:'音楽室',card:'図書カード',close:'施錠',pa1:'校内放送「下校の時刻を過ぎています。まもなく、施錠します」',pa2:'校内放送「施錠まで、あと3分です」',lad:'避難はしご',ladUse:'避難はしごを下ろして、職員室へ下りる',ladMsg:'避難はしごが下りた。職員室と行き来できる'},
 posters:[[3.4,.092,'n','ろうかははしらない'],[10.4,.092,'n','きゅうしょく'],[14.8,.092,'n','校長だより'],[11,2.908,'s','なわとび名人'],[3,2.908,'s','ほけんだより'],[22,2.908,'s','避難経路'],[4,ZO+.092,'n','読書週間'],[9.6,ZO+.092,'n','実験の約束'],[7.6,ZO+2.908,'s','歌の発表会'],[14.6,ZO+2.908,'s','じぶんのかお'],[25.9,ZO+.092,'n','卒業まで']],
 build(K){const{box,lam,lamK,solid,on,chair,desk,sdesk,shelfZ,shelfX,hideBox,hide,phone,steps,stall,bed,wood,gray,THREE}=K;
  const st=lamK(0x8d9494,'metal'),bw=lamK(0x8a6438,'wood'),blk=lamK(0x151718,'gloss'),brd=lamK(0x1d3a2c,'plain'),wh=lamK(0xa5a89e,'gloss'),mat=lamK(0x3f5f7a,'cloth'),red=lamK(0x6e1c1c,'cloth');
  const board=(x,z,s=1)=>{box(4.2,1.15,.05,x,1.55,z,brd);box(4.3,.05,.12,x,.95,z+s*.04,bw);},teach=(x,z)=>box(1.1,.95,.5,x,.47,z,bw,true);
  on(0);
  // 昇降口：下駄箱が並ぶ
  for(const x of[11.4,16.6]){box(.5,1.5,2.6,x,.75,6.0,bw,true);for(let i=0;i<4;i++)for(let j=0;j<6;j++)for(const s of[-1,1])if((i*5+j*3+(s>0?1:0))%4)box(.03,.24,.34,x+s*.255,.26+i*.35,4.95+j*.42,(i+j)%5?lamK(0x70502c,'wood'):blk);}
  box(2.2,.04,1,14,.02,7.6,lamK(0x2f3a30,'cloth'));for(let i=0;i<3;i++)box(.09,.09,.24,12.4+i*.4,.045,7.9+(i%2)*.1,lam([0xb8b4a8,0x8a2020,0xb8b4a8][i]));
  // 保健室
  bed(4.75,4.5);bed(4.75,6.45);desk(8.6,6.9);box(1.3,1.8,.45,8.5,.9,3.36,wh,true);box(.6,.8,.45,6.6,.4,5.9,wh,true);hideBox('シーツの戸棚',.7,1.1,9.6,4.6,PI/2,0x8d9494,0xb4b9b2);
  // 職員室：向かい合う机
  for(const x of[20.2,22.1])for(const z of[5.1,6.0])desk(x,z);chair(20.2,6.8);chair(22.1,6.8);shelfX(20,7.7);shelfX(22.2,7.7);hideBox('ロッカー',1.0,.7,24.0-.6+1.0,7.6,0,0x7a837e,0x8d9791);
  // 避難はしご（職員室側）
  const ladder=new THREE.Group();for(const s of[-.2,.2])box(.05,2.6,.05,25.55+0,1.3,7.4+s,st,false,ladder);for(let i=0;i<8;i++)box(.04,.04,.4,25.55,.25+i*.32,7.4,st,false,ladder);K.P.add(ladder);K.hooks.push(F=>ladder.visible=!!F.lad);
  // 機械室
  box(.9,1.7,1.6,26.6,.85,5.6,st,true);for(const x of[27.4,28.4])box(.12,2.6,.12,x,1.3,6.8,st);
  // 1年1組・1年2組
  board(3.5,-5.9);teach(3.5,-5.0);for(let i=0;i<4;i++)for(let j=0;j<3;j++)sdesk(1.3+i*1.45,-3.8+j*1.05,((i*3+j*5)%7)-3);
  board(10.5,-5.9);teach(12.8,-5.1);for(let i=0;i<4;i++)for(let j=0;j<2;j++)sdesk(8.75+i*1.45-(i===0?0:0),-3.6+j*1.3,((i*5+j*2)%7)-3);hideBox('掃除用具入れ',.7,.7,13.6,-4.9+.6,PI/2,0x7f8a86,0x98a29c);
  // 校長室
  box(2,.78,.9,16.4,.39,-3.6,bw,true);box(.6,1.1,.6,16.4,.55,-4.5,blk,true);box(.9,.45,2,18,.22,-1.6-.4,red,true);box(.9,.4,.2,18,.6,-1.6-.4,red);
  // 階段・トイレ
  stall(23.2,-4.2,1);stall(24.3,-4.2,1);stall(25.4,-4.2,1);box(1.4,.12,.5,23.3-.0,.85,-.35,wh,true);
  // 体育館：舞台、跳び箱、バスケットのゴール
  box(8,.8,1.6,-9,.4,6.15,bw,true);box(1.6,1.0,.05,-13.86,2.05,1,wh).rotation.y=PI/2;const tobi=(x,z)=>{for(let i=0;i<4;i++)box(1.1-i*.09,.24,.62-i*.06,x,.12+i*.25,z,i===3?lamK(0xa9a28c,'cloth'):bw);solid(x-.55,z-.31,x+.55,z+.31);};tobi(-7.2,-1.6);tobi(-11.6,2.4);
  for(let i=0;i<5;i++)box(1.9,.1,1.1,-12.6,.05+i*.1,-1.2+Math.sin(i*4)*.05,mat);solid(-13.55,-1.75,-11.65,-.65);hideBox('衣装戸棚',1.2,.7,-5.0,4.9,0,0x5a1416,0x6a1a1c);
  // 体育倉庫：ボールかごとマット
  for(let i=0;i<4;i++)box(1.8,.12,1.1,-10.8,.06+i*.24+ (i>2?0:0),-8.2,mat);box(1.8,.96,1.1,-10.8,.48,-8.2,mat,true);shelfZ(-7.35,-7.4+.2);box(.9,.8,.9,-8.8,.4,-8.4,st,true);
  // ----- 2階 -----
  on(1);
  shelfX(1.4,ZO-3.6);shelfX(1.4,ZO-5.7);shelfX(6.4,ZO-3.6);shelfX(6.4,ZO-5.7);shelfX(4,ZO-5.7);box(1.7,.72,.9,4,.36,ZO-3.1,bw,true);chair(3.6,ZO-2.2);chair(4.5,ZO-4.0-.2);
  // 理科室：実験台
  for(const x of[9.9,12.7])for(const z of[-4.2,-2.2]){box(1.7,.85,.8,x,.42,ZO+z,bw,true);box(1.74,.04,.84,x,.86,ZO+z,blk);box(.3,.03,.3,x+.6,.885,ZO+z,st);}
  hideBox('薬品戸棚',.7,1.2,14.6,ZO-5.2,PI/2,0x6b5a3c,0x8a7850);
  // 準備室：標本棚
  shelfZ(18.2,ZO-3.2);box(1.3,1,.5,17.2,.5,ZO-4.6+.2,bw,true);
  
  // 6年1組：机が後ろに寄せられ、1つだけ残っている
  board(26.2,ZO-5.9);sdesk(28.0,ZO-4.6,0);for(let i=0;i<5;i++)for(let j=0;j<2;j++)box(.6,.7,.42,23.2+.0+j*.7,.35+(i>2?.7:0),ZO-4.8+(i%3)*.5,bw);solid(22.9,ZO-5.05,24.2,ZO-3.55);hideBox('掃除用具入れ',.7,.7,29.6,ZO-5.55,PI/2,0x7f8a86,0x98a29c);
  // 音楽室
  box(1.5,1.15,.6,3.9,.575,ZO+7.55,blk,true);box(1.4,.05,.28,3.9,.74,ZO+7.13,lam(0xd9d4c4));box(1.4,.5,.05,3.9,1.35,ZO+7.4,blk);box(.8,.45,.35,3.9,.225,ZO+6.55,blk,true);for(let i=0;i<3;i++)for(let j=0;j<2;j++)chair(6+i*.95,ZO+5.2+j*1.2);hideBox('楽器棚',1.6,.7,3.2,ZO+3.5,PI,0x5a4326,0x70552f);
  // 図工室：石膏像と作業台
  for(const x of[10.8,13.8])box(1.8,.76,1.0,x,.38,ZO+5.6,bw,true);shelfX(14.6,ZO+7.6);box(.45,.95,.45,9.6,.47,ZO+7.4,wh,true);box(.45,.95,.45,10.5,.47,ZO+7.5,wh,true);
  // 家庭科室
  for(const x of[18.2,21])  {box(1.8,.88,.9,x,.44,ZO+5.6,wh,true);box(.5,.04,.4,x-.4,.9,ZO+5.6,st);}box(2.4,.9,.6,19.5,.45,ZO+7.65,wh,true);hideBox('食器戸棚',.7,1.2,16.45,ZO+6.6,-PI/2,0x6b5a3c,0x8a7850);
  // 教材室
  shelfZ(24.35,ZO+5.2);box(1.2,1.1,.6,26.2,.55,ZO+6.6,bw,true);for(const s of[-.2,.2])box(.05,.9,.05,28.55,.45,ZO+6.4+s,st);
  phone('office',22.6,.81,5.0);phone('hoken',8.9,.81,6.7);phone('rika',9.5,.95,ZO-4.2);phone('kasei',19.5,.96,ZO+7.5);},
 decals({D,i,auto}){auto(17,[13,5,13,6,3,14,13,0,5],[3,5,5,5],.24);
  for(let k=0;k<5;k++)D(15,'f',3+k*2.7,0,1.5+.2*Math.sin(k*2),1,2.4,-PI/2);D(1,'n',13,1.2,i,1,1.4);D(1,'s',15.3,1.3,8.5-i,1.1,1.5);D(0,'s',13.4,1.4,8.34,.3);D(2,'f',18,0,1.5,2.4,1);D(2,'f',20.3,0,1.4,2.4,1,.1);D(4,'f',21.8,0,1.2,1.3);
  for(let k=0;k<7;k++)D(14,'s',1+k*.62,1.5+.12*Math.sin(k*3),-i,.42,.46,.1*Math.sin(k*5));D(9,'n',3.5,1.55,-5.86,.5,.95);D(7,'n',11.2,1.55,-5.86,.5,.95);D(12,'n',26.2,1.55,ZO-5.86,1.05);D(12,'n',27.2,1.6,ZO-5.86,.8);D(8,'w',30-i,1.4,ZO-3.4,.7,1.5);
  D(4,'f',-9,0,1,2);D(2,'f',-9,0,-1.2,1.0,2.4);D(2,'f',-9.2,0,-3.4,1.0,2.4,.1);D(3,'s',-9,1.4,-5-i-.0,1.2);D(0,'e',-14+i,1.4,-2.6,.4);D(11,'n',25.0,1.5,ZO+3+i,1.1);D(4,'f',11.3,0,ZO-1.1,1.1);D(3,'f',19.6,0,ZO+4.3,1.1);D(9,'s',19.5,1.5,ZO+8-i,.6,1.2);
  for(let k=0;k<4;k++)D(14,'s',9.6+k*1.55,1.62,ZO+8-i,.44,.48,.06*(k-2));D(12,'w',9-i,1.5,ZO+5,1.5);D(8,'n',24.2,1.5,-5+i,.6,1.3);},
 deco(K){const{THREE,put,S,bx1,cy,shroudAt,kimono,drape,doll,stPut,portrait,candle,litter,win,tube,exitSign,lamp,black,rust,clothM,redC,porc,gold,woodO,wax,basic,TX,mix,tx,cv,plane2}=K;
  litter(23,.03,.03);
  // 体育館の舞台幕と、整列した白い影
  drape(8.2,1.8,-9,1.7,5.42);for(let i=0;i<5;i++)for(let j=0;j<2;j++)if((i+j*2)%4!==1)shroudAt(-11.4+i*1.2,3.55-j*1.15-(j?0:0)+.6,PI,.72,.74);
  const ring=S({color:0x8a3a18,roughness:.5,metalness:.4});put(new THREE.TorusGeometry(.23,.015,8,24),ring,-13.5,1.75,1,PI/2,0,0);
  const ball=S({color:0x7a3e1c,roughness:.7});for(const[x,z]of[[-6.2,.4],[-10.4,-3.4],[-8.8,-8.4]])put(new THREE.SphereGeometry(.12,18,14),ball,x,z<-8?.92:.12,z);
  // 人体模型：半分は皮膚がない
  const skin=S({color:0xa87f66,roughness:.45}),mus=S({color:0x6e1f1a,roughness:.3,bumpMap:TX.skin.bump,bumpScale:2});{const x=14.2,z=ZO-1.2;const half=(g,y,sx,sy,sz,dx=0)=>{for(const s of[-1,1]){const h=g(s);put(h,s<0?skin:mus,x+dx,y,z,0,-PI/2,0,sx,sy,sz);}};const hs=s=>new THREE.SphereGeometry(1,20,16,s<0?-PI/2:PI/2,PI);half(hs,1.62,.1,.14,.11);half(hs,1.2,.19,.32,.13);half(hs,.86,.15,.14,.11);for(const s of[-1,1]){put(cy(.055,.045,.75,12),s<0?skin:mus,x,.42,z+s*.08);put(cy(.04,.035,.62,10),s<0?skin:mus,x,1.12,z+s*.24,s*.16,0,0);}put(cy(.05,.05,.12,10),mus,x,1.47,z);put(cy(.22,.24,.05,20),black,x,.03,z);for(const s of[-1,1])put(new THREE.SphereGeometry(.018,10,8),porc,x-.095,1.65,z+s*.035);const org=[[.02,1.22,.05,.05,0x8a2a22],[-.13,1.12,-.02,.055,0x9a5a3a],[-.12,1.02,.04,.05,0x7a3030]];for(const[dx,y,dz,r,c]of org)put(new THREE.SphereGeometry(r,14,10),S({color:c,roughness:.2}),x+dx,y,z+dz);}
  // ホルマリン漬けの瓶
  const gl=S({color:0xa8b46a,transparent:true,opacity:.35,roughness:.08}),fl=S({color:0xc9b79a,roughness:.4});for(let i=0;i<4;i++)for(let j=0;j<5;j++){if((i*3+j)%4===3)continue;const z=ZO-4.4+j*.58,y=.14+i*.56,a=put(cy(.1,.1,.3,18),gl,18.15,y+.15,z);a.userData.keep=1;put(cy(.103,.103,.03,18),black,18.15,y+.31,z);put(new THREE.SphereGeometry(.05,10,8),fl,18.15,y+.13,z,0,j,0,1,1.3,.8);put(new THREE.SphereGeometry(.03,10,8),fl,18.12,y+.2,z+.01);put(new THREE.SphereGeometry(.006,6,5),black,18.09,y+.205,z+.018);}
  // 石膏像：1つだけ、こちらを向いている
  const bust=(x,z,r,c=0xb5b0a4)=>{const m=S({color:c,roughness:.7});put(bx1,m,x,.975,z,0,r,0,.2,.05,.2);put(cy(.05,.075,.07,20),m,x,1.03,z);stPut('hd',x,1.17,z,r+PI*0,1.45,0xd8d4c8);};bust(9.6,ZO+7.4,2.4);bust(10.5,ZO+7.5,PI);
  // 教室：机の上の花瓶、席に座る影
  put(cy(.035,.05,.16,14),porc,28.15,.78,ZO-4.62);for(let k=0;k<4;k++){put(cy(.004,.004,.24,5),S({color:0x3a4a24}),28.15+Math.sin(k*2)*.03,.95,ZO-4.62+Math.cos(k*2)*.03,Math.cos(k*2)*.25,0,-Math.sin(k*2)*.25);put(new THREE.SphereGeometry(.03,10,8),S({color:0xb9b3a0}),28.15+Math.sin(k*2)*.07,1.06,ZO-4.62+Math.cos(k*2)*.07);}lamp(28.1,1.4,ZO-4.3,0x9fb8e0,.7);
  shroudAt(5.7,-1.15,0,.78,.8);shroudAt(8.8,-1.7,0,.78,.8);
  for(const x of[2.6,4.9,5.7,8.4])portrait(x,1.85,ZO+7.91,PI,.95);portrait(14.6,1.75,-4.91,0,.9);portrait(15.2,1.75,-4.91,0,.9);portrait(17.7,1.75,-4.91,0,.9);
  candle(20.6,.9,ZO+5.5,.1);kimono(28.9,ZO+3.7);
  for(const[x,z,ry]of[[2.2,8.4,0],[11.4,8.41,PI],[16.6,8.41,PI],[7.4,7.41,PI],[3,ZO-5.91,0],[11.5,ZO-5.91,0],[7.2,ZO+7.91,PI],[21.4,ZO+7.91,PI],[16.4,-4.91,0]].slice(1)){win(x,z,ry);lamp(x,1.7,z+(ry?-.7:.7),0x6fa4e0,.5);}
  tube(5,1.5);tube(24.6,1.5);tube(8,ZO+1.5);tube(11.4,ZO-3.2);exitSign(14,8.4,PI,2.44);exitSign(21.2,.08,0);exitSign(21.2,ZO+.08,0);exitSign(-4.08,1.5,-PI/2);
  lamp(-9,2.3,1.5,0x7f9fd0,1.2);lamp(-9.6,2.1,-7,0xc22418,.7);lamp(27.6,2.2,5,0xc22418,.6);lamp(24.7,1.9,-1.6,0xb9d8cf,.7);lamp(12.4,2,ZO+6.6,0x9fb8e0,.6);lamp(17.4,1.8,ZO-2.6,0xb8c46a,.6);}
};

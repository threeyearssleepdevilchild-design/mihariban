import quest from './q_aqua.js';
// 夜の水族館：大水槽を囲む暗い通路。ガラスの向こう側まで見える
const ZO=-27,PI=Math.PI;
const tankFx={fish:[],fig:[],ray:[]};
export default {
 props:[['tround',17.44,-24.12,3.1416],['dine',17.71,-20.36,0],['dine',16.05,-24.24,3.1416],['plant',11.39,-23.36,-1.5708],['crate',19.93,-13.21,3.1416],['stool',20.19,-12.05,1.5708],['crate',21.72,-31.53,1.5708],['stool',-0.69,-32.69,-1.5708],['bench',4.34,-8.67,3.1416],['bench',21.37,-4.33,0],['cratel',9.31,-11.28,-1.5708],['crate',-0.46,-27.72,3.1416],['bench',6.67,-4.12,1.5708],['cratel',9.88,-32.69,3.1416],['lampi',11,4,0.7,0.9,'c'],['lampi',11,-8,0.7,0.9,'c'],['lampi',16,-4,1.4,0.9,'c']],
 tankFx,
 quest, ZO,split:-16.5,look:{wall3:'w_conc',wall:'w_aqua',ceil:'c_aqua',strip:0x1c6f9c,beams:2,trim:0x10181e},wall:'aqua',ceil:'dark',floor:'navy',wallLo:['#1f3347','#122230','#0a141d'],frame:0x22303a,doorSt:'steel',signBg:'#0f3a55',signFg:'#d6f1ff',exitC:0x2a4552,closetK:'metal',ambC:0x7fb0dc,ambI:1.35,
 rooms:{
  corr:{n:'順路',h:4.2,hub:1,rs:[[5,-9,17,-7],[15,-7,17,-1],[5,-1,17,1],[5,-7,7,-1]],pp:4},tank:{n:'大水槽',h:4.2,r:[7,-7,15,-1],glass:1,fl:'conc',tint:0x7f9aa0,pp:0},
  entry:{n:'エントランス',h:4.2,r:[7,1,15,7],pp:10,w:[0,0xa4bec4,0x8098a0,0]},shop:{n:'売店',r:[15,1,20.5,6.5],pp:8,fl:'lino',tint:0xb0a090,w:[0,0xc6a079,0xa07850,0]},kura:{n:'クラゲ館',r:[-1,-9,5,-4],pp:0,tint:0x9890d8,w:[0,0x7d7dc4,0x5050a0,0]},touch:{n:'ふれあい磯',r:[-1,-4,5,1],fl:'tile',pp:2,w:[0,0x79b9ac,0x509488,3]},deep:{n:'深海の部屋',r:[17,-9,23,-4],pp:0,w:[0,0x4c5972,0x303848,0]},st1:{n:'階段',st:1,r:[17,-4,22,0],fl:'conc',w:[1,0x8a97a1,0x607480,5]},wc:{n:'トイレ',r:[2,1,7,5.4],fl:'tile',pp:2,w:[1,0x9cb6bc,0x88a8b0,3]},
  store:{n:'機械室',r:[9,-13.5,15,-9],fl:'conc',w:[1,0x8c8f8f,0x6c7474,5]},shiiku:{n:'飼育員室',r:[15,-13.5,20.5,-9],fl:'lino',pp:14,w:[1,0xa4aea1,0x74908c,5]},
  corr2:{n:'2階通路',hub:1,rs:[[5,ZO,11,ZO+2.4],[11,ZO,17,ZO+2.4],[5,ZO-6,7,ZO],[15,ZO-6,17,ZO]],pp:4},pool:{n:'水槽の上',r:[7,ZO-6,15,ZO],fl:'conc',nofloor:1,w:[1,0x8ca2ac,0x60808c,5]},
  hyo:{n:'標本室',r:[-1,ZO-6,5,ZO-1],pp:4,fl:'lino',tint:0x9a9a80,w:[0,0x9c9c76,0x707048,0]},ike:{n:'繁殖室',r:[-1,ZO-1,5,ZO+4],fl:'tile',pp:2,w:[1,0x91b4ae,0x74a098,3]},jimu:{n:'事務所',r:[4,ZO+2.4,11,ZO+7],fl:'lino',pp:22,w:[1,0xb1aa97,0x8c8c80,5]},cafe:{n:'カフェ',r:[11,ZO+2.4,18,ZO+7],fl:'check',tint:0xa8b0b8,w:[0,0xb78a7d,0x905848,0]},st2:{n:'階段',st:1,r:[17,ZO-4,22,ZO],fl:'conc',w:[1,0x8a97a1,0x607480,5]},esa:{n:'調餌室',r:[17,ZO-9,22,ZO-4],fl:'tile',pp:2,w:[1,0xa9b3b6,0x94a4a8,3]}},
 doors:[{x:11,z:1},{x:15,z:4.6,ax:'x'},{x:16.2,z:1},{x:5,z:-6.4,ax:'x'},{x:5,z:-1.9,ax:'x'},{x:2,z:-4},{x:17,z:-6.2,ax:'x'},{x:17,z:-2,ax:'x'},{x:12,z:-9,lk:'key'},{x:16,z:-9,lk:'lev'},{x:6,z:1},
  {x:7,z:ZO-3,ax:'x',room:'pool'},{x:15,z:ZO-3,ax:'x',room:'pool'},{x:5,z:ZO-3.4,ax:'x',lk:'sw'},{x:5,z:ZO+1.2,ax:'x'},{x:8,z:ZO+2.4},{x:14.5,z:ZO+2.4},{x:17,z:ZO-2,ax:'x'},{x:17,z:ZO-5,ax:'x'}],
 shut:[[6,-1],[11,ZO+1.2]],
 links:[{sa:[18.9,-2.98,1,0,3,1.8],sb:[18.9,ZO-2.98,1,0,3,1.8],ax:19.0,az:-2,bx:19.0,bz:ZO-2,t:2.6,oa:[18,-2,PI/2],ob:[18,ZO-2,PI/2]},{ax:22.1,az:-8.3,bx:12.6,bz:ZO-5.0,t:3.4,oa:[21.4,-7.7,PI*.75],ob:[12,ZO-4.9,PI/2],pa:[22.55,-8.55],pb:[12.6,ZO-5.6]}],
 exit:[11,6.9],breaker:[14.86,-11.4],memo:[18.2,.81,-12.0],score:{p:[1.6,1.02,ZO-3.2],at:[1.6,ZO-3.2]},
 nest:[20,-6.6],start:[[11,5.4,0],[13.4,ZO+3.9,PI*.75],[9.4,5.2,0],[14.6,ZO+4,PI*.75]],hello:['水族館のエントランス。自動扉が開かない','2階のカフェで目を覚ました。水の音がする'],ut:[2,ZO+.4],
 lit:['entry','shop','touch','corr2'],
 camG:3.2,cams:[{n:'エントランス',room:'entry',p:[7.4,2.4,1.4],l:[11,.6,5]},{n:'売店',room:'shop',p:[20.1,2.4,1.4],l:[17.4,.6,4.4]},{n:'大水槽の前',room:'corr',p:[5.4,2.4,0],l:[13,.5,0]},{n:'クラゲ館',room:'kura',p:[4.6,2.4,-4.4],l:[1.6,.6,-7]},{n:'深海の部屋',room:'deep',p:[17.4,2.4,-4.4],l:[20.6,.5,-7.2]},{n:'ふれあい磯',room:'touch',g:1.6,p:[4.6,2.4,.6],l:[1,.5,-2.4]},
  {n:'2階通路',room:'corr2',p:[16.6,2.4,ZO+1.2],l:[8,.5,ZO+1.2]},{n:'水槽の上',room:'pool',g:1.9,p:[7.4,2.4,ZO-.4],l:[12,.3,ZO-3.6]},{n:'カフェ',room:'cafe',p:[17.6,2.4,ZO+6.6],l:[14,.6,ZO+4]},{n:'事務所',room:'jimu',g:1.7,p:[10.6,2.4,ZO+6.6],l:[7,.5,ZO+4]}],
 lair:[['wc',5.8,2.4,PI],['esa',18.2,ZO-7.6,PI],['ike',3.6,ZO+2.9,PI/2],['hyo',3.8,ZO-5.0,PI]],
 spots:{safe:[[20.05,3.4,-1],[7.45,3.6,1],[-.55,-1.4,1],[22.55,-5.2,-1]],sw:[[20.4,5.4,-1],[-.9,-6.4,1],[6.9,2.2,-1],[7.1,6.0,1]],card:[[6.6,.765,ZO+5.4],[16.2,.745,ZO+5.6],[1.6,.82,ZO+1.4]],lev:[[21.88,ZO-6.6,-1],[10.88,ZO+6.2,-1],[-.9,ZO+3.1,1]],bat:[[1.9,.62,-1.3],[20.6,.62,-7.0],[13.0,.745,ZO+5.6],[8.9,1.06,5.8]]},
 t:{exit:'エントランスの扉',exitA:'エントランスから脱出する',pad:'エントランスの電子錠',store:'機械室',memoR:'飼育員室',memoN:'飼育日誌',scoreR:'標本室',scoreN:'標本ラベル',scoreT:'標本のラベル',scoreS:'瓶に手が当たって、大きな音が響いてしまった',scoreSnd:'lever',card:'入館証',lad:'点検はしご',ladUse:'点検はしごを下ろして、深海の部屋へ下りる',ladMsg:'点検はしごが下りた。深海の部屋と行き来できる'},
 posters:[[9,.908,'s','餌やり時間'],[13.6,.908,'s','館内図'],[7.8,-8.908,'n','順路'],[14.2,-8.908,'n','ガラスを叩かないで'],[9.6,ZO+2.308,'s','本日のランチ'],[12.8,ZO+2.308,'s','スタッフ募集'],[8.2,ZO+.092,'n','水温の記録']],
 build(K){const{box,lam,lamK,solid,on,chair,desk,shelfZ,shelfX,hideBox,hide,phone,steps,stall,plane,wood,gray,LOT,THREE}=K;
  const st=lamK(0x6f7f88,'metal'),wh=lamK(0x98a4a8,'gloss'),blk=lamK(0x0e1418,'gloss'),rock=lam(0x49555a),water=new THREE.MeshBasicMaterial({color:0x0a4a6c}),glow=new THREE.MeshBasicMaterial({color:0x2a9fd0}),red=lamK(0x6a2424,'cloth');
  const P=(g,m,x,y,z,s=[1,1,1])=>{const q=new THREE.Mesh(g,m);q.position.set(x,y,z);q.scale.set(...s);K.P.add(q);return q;};
  on(0);
  // 大水槽の底：岩と沈んだもの
  const ico=new THREE.IcosahedronGeometry(1,1);for(const[x,z,a,b,c]of[[9,-5.4,1.2,.7,.9],[10.1,-4.9,.7,.45,.6],[13.2,-2.6,1.1,.85,.8],[12.4,-2.1,.6,.4,.5],[13.6,-5.8,.8,.5,.6],[8.6,-2.2,.6,.35,.5]])P(ico,rock,x,.1,z,[a,b,c]);for(const[x,z]of[[8.2,-6.8],[11,-6.85],[13.8,-6.8],[8.2,-1.2],[11,-1.15],[13.8,-1.2]])box(1.6,.05,.12,x,4.0,z,glow);
  // エントランス：受付と発券機、アシカの看板
  box(2.6,1.05,.7,8.9,.52,5.8,wh,true);chair(8.6,6.5);for(const x of[13.6,14.4])box(.55,1.7,.5,x,.85,1.45,st,true);for(const z of[2.6,4.0])for(const x of[10,12])box(.07,.95,.07,x,.47,z,st,true);for(const x of[10,12])box(.03,.04,1.4,x,.9,3.3,red);
  // 売店：棚に並んだぬいぐるみ
  shelfX(17.2,6.2);box(1.4,.85,1.0,17.6,.42,3.6,wood,true);box(.55,1,1.7,19.9,.5,5.0-.0,wh,true);hideBox('衣装ロッカー',.8,.8,20.0,1.6,PI/2,0x2f5a72,0x3f7a94);
  // クラゲ館：光る円柱の水槽
  const cyl=(x,z,r=.5)=>{P(new THREE.CylinderGeometry(r+.06,r+.1,.5,20),blk,x,.25,z);P(new THREE.CylinderGeometry(r+.06,r+.06,.35,20),blk,x,2.42,z);solid(x-r,z-r,x+r,z+r);const g=new THREE.CylinderGeometry(r,r,1.8,24,1,true),m=P(g,new THREE.MeshBasicMaterial({color:0x0d5288,transparent:true,opacity:.4,side:THREE.DoubleSide,depthWrite:false}),x,1.4,z);m.userData.keep=1;box(r*1.2,.02,r*1.2,x,.51,z,glow);};
  cyl(1,-7.4);cyl(3,-7.8);cyl(1.4,-5.6,.45);cyl(3.6,-5.9,.42);hideBox('機材ロッカー',.7,1.1,-.55,-8.2,-PI/2,0x1c2a34,0x26394a);
  // ふれあい磯：浅い水槽
  box(2.6,.55,1.4,1.9,.27,-1.3,rock,true);box(2.4,.02,1.2,1.9,.56,-1.3,water);box(1.6,.7,.5,.4,.35,.6,wh,true);
  // 深海の部屋：壁に埋まった小窓の水槽、カニの標本
  for(const z of[-8.2,-6.6])box(.1,.8,1.1,17.08,1.4,z-.3,blk);box(1.5,.6,1.0,20.6,.3,-7.0,blk,true);for(const x of[18.6,20.4]){box(1.3,1,.12,x,1.4,-8.88,blk);box(1.1,.8,.02,x,1.4,-8.8,water);}hideBox('ロッカー',.7,1.0,22.6,-7.2,PI/2,0x32444e,0x40545f);
  const ladder=new THREE.Group();for(const s of[-.2,.2])box(.05,2.6,.05,22.6,1.3,-8.55+s,st,false,ladder);for(let i=0;i<8;i++)box(.04,.04,.4,22.6,.25+i*.32,-8.55,st,false,ladder);K.P.add(ladder);K.hooks.push(F=>ladder.visible=!!F.lad);
  stall(2.75,4.65);stall(3.85,4.65);box(1.2,.12,.5,6.2,.85,5.1,wh,true);
  // 機械室：ろ過タンク
  for(const x of[10,11.6]){P(new THREE.CylinderGeometry(.6,.6,2,20),st,x,1,-12.6);solid(x-.6,-13.2,x+.6,-12);}for(const x of[10,11.6,13.4])box(.12,.12,3.4,x,2.3,-11.4,st);box(.8,1.5,.5,13.4,.75,-13.2,st,true);
  // 飼育員室
  desk(18.2,-12.0);chair(18.2,-11.2);shelfX(16.4,-13.2);hideBox('ロッカー',.7,1.0,20.1,-10.3,PI/2,0x5f6f78,0x70828b);for(let i=0;i<4;i++)box(.42,1.15,.06,15.6+i*.0+.0,1.3,-12.4+i*.46,red).rotation.y=PI/2;
  // ----- 2階 -----
  on(1);
  // 水槽の上：真っ暗な水面と、その上の足場
  {const a=8.6,b=13.4,c=ZO-4.4,d=ZO-1.6,F=LOT.conc,t=0x7f8f94;plane(7,ZO-6,15,c,0,0,F,t);plane(7,d,15,ZO,0,0,F,t);plane(7,c,a,d,0,0,F,t);plane(b,c,15,d,0,0,F,t);solid(a,c,b,d);box(b-a,.02,d-c,(a+b)/2,-.18,(c+d)/2,new THREE.MeshBasicMaterial({color:0x07304a}));for(const[x,z,w,l]of[[(a+b)/2,c,b-a,.12],[(a+b)/2,d,b-a,.12],[a,(c+d)/2,.12,d-c],[b,(c+d)/2,.12,d-c]]){box(w,.28,l,x,-.04,z,st);box(w>.2?w:.04,.04,l>.2?l:.04,x,.9,z,st);}for(let i=0;i<=6;i++){const x=a+(b-a)*i/6;for(const z of[c,d])box(.04,.9,.04,x,.45,z,st);}for(const x of[a,b])box(.04,.9,.04,x,.45,(c+d)/2,st);}
  box(1.0,.05,.8,12.6,.03,ZO-5.45,blk);for(const s of[-.2,.2])box(.05,.8,.05,12.6+s,.4,ZO-5.8,st);box(1.1,1,.6,8,.5,ZO-5.6,wh,true);hideBox('潜水服の棚',.7,1.2,14.6,ZO-5.3,PI/2,0x2a3a44,0x364a56);
  // 標本室
  shelfX(1.4,ZO-5.7);shelfX(3.5,ZO-5.7);shelfZ(-.65,ZO-3.2);box(1.4,1,.7,1.6,.5,ZO-3.2,wood,true);
  // 繁殖室
  for(const[x,z]of[[1.6,1.4],[.2,3.6]]){box(1.6,.8,.7,x,.4,ZO+z,wh,true);box(1.4,.02,.5,x,.81,ZO+z,water);}hideBox('用具入れ',1.2,.7,3.9,ZO-.55,PI,0x4a5a64,0x5c6e78);
  // 事務所・カフェ
  desk(6.6,ZO+5.4);desk(8.9,ZO+5.4);chair(6.6,ZO+6.2);chair(8.9,ZO+6.2);shelfZ(4.35,ZO+5.2);
  const ct=(x,z)=>{P(new THREE.CylinderGeometry(.45,.45,.04,20),wh,x,.72,z);P(new THREE.CylinderGeometry(.04,.04,.7,8),st,x,.36,z);solid(x-.32,z-.32,x+.32,z+.32);chair(x,z+.75);};ct(13,ZO+5.6);ct(16.2,ZO+5.6);box(1.6,1.1,.6,12.0,.55,ZO+3.0,wh,true);
  // 階段・調餌室
  box(2.2,.9,.7,20.4,.45,ZO-8.6,st,true);box(1.0,.85,1.8,19.8,.42,ZO-6.2,wh,true);hideBox('冷凍庫',.9,.7,18,ZO-8.6,PI,0x7f8c92,0x95a2a8);
  phone('entry',8.2,1.11,5.8);phone('shop',19.9,1.06,4.6);phone('jimu',9.3,.81,ZO+5.3);phone('cafe',12.3,1.16,ZO+3.0);},
 decals({D,i,auto}){auto(29,[13,5,13,5,3,0,1,13],[5,5,3],.2);
  D(4,'f',19.6,0,ZO-4.8,1.0);D(3,'f',18.7,0,ZO-6.6,1.2);D(2,'f',18.0,0,ZO-5.4,1.9,.9,PI/4);D(3,'n',20.4,1.5,ZO-9+i,1.4);D(1,'s',12.3,1.3,7-i,1.1,1.5);D(0,'s',10.5,1.4,6.84,.3);D(7,'n',10,1.45,-9+i,.6,1.3);D(9,'w',5-i,1.4,-7.7,.6,1.3);D(8,'e',5+i,1.4,ZO-5,.6,1.3);
  for(let k=0;k<4;k++)D(15,'f',6,0,-6.4+k*1.6,.9,1.9,k%2*.1);D(12,'s',2,1.5,ZO+4-i,1.4);D(11,'w',20.5-i,1.4,-12.2,.9);D(2,'f',11.2,0,ZO-5.2,1.6,.9);D(2,'f',9.4,0,-8,2.2,1);D(4,'f',11.9,0,-8.1,1.1);},
 deco(K){const{jelly,stPut,THREE,put,S,bx1,cy,shroudAt,drape,litter,win,exitSign,lamp,black,rust,clothM,porc,wax,basic,TX,tx,cv,blot,plane2,mix,hdF,wheelchair}=K;
  litter(41,.012,.03);
  // 手形：大水槽の内側から
  const palmT=tx(cv(256,(g,n)=>{g.clearRect(0,0,n,n);g.fillStyle='rgba(190,235,255,.85)';for(const[x,y,r,s]of[[80,130,-.15,1.1],[176,110,.2,1.1]]){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);g.beginPath();g.ellipse(0,0,20,23,0,0,7);g.fill();for(let k=0;k<5;k++){const a=k===4?-1.2:(k-1.5)*.25,l=k===4?26:[48,56,53,44][k];g.save();g.rotate(a);g.beginPath();g.ellipse(0,-l*.72,5.5,l*.42,0,0,7);g.fill();g.restore();}g.restore();}g.globalCompositeOperation='destination-out';for(let i=0;i<260;i++){g.beginPath();g.arc(Math.random()*n,Math.random()*n,Math.random()*4,0,7);g.fill();}}),true,false),palmM=new THREE.MeshBasicMaterial({map:palmT,transparent:true,opacity:.75,depthWrite:false,side:THREE.DoubleSide});
  plane2(.7,.7,palmM,9.4,1.4,-1.05,0);plane2(.7,.7,palmM,12.6,1.55,-6.95,PI);plane2(.7,.7,palmM,7.05,1.3,-4,-PI/2);
  // 水の中の光の筋と泡
  const shT=tx(cv(128,(g,n)=>{const q=g.createLinearGradient(0,0,0,n);q.addColorStop(0,'rgba(120,215,255,.55)');q.addColorStop(1,'rgba(40,120,190,0)');g.fillStyle=q;g.beginPath();g.moveTo(n*.38,0);g.lineTo(n*.62,0);g.lineTo(n,n);g.lineTo(0,n);g.fill();}),true,false),shM=new THREE.MeshBasicMaterial({map:shT,transparent:true,opacity:.35,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending});
  for(const[x,z]of[[8.6,-5.6],[10.2,-3.2],[11.4,-5.0],[12.8,-3.6],[14,-5.2],[9.2,-1.9]])for(const r of[0,PI/2])tankFx.ray.push(plane2(2.0,4,shM,x,2.05,z,r+.3));
  // 海藻
  const wd=[S({color:0x1f4a34}),S({color:0x31552a})];for(let i=0;i<34;i++){const x=7.6+((i*37)%70)/10,z=-6.6+((i*53)%50)/10,h=.7+((i*29)%10)/9,q=[];for(let k=0;k<6;k++)q.push(new THREE.Vector3(Math.sin(k*1.1+i)*.08*k/2,h*k/5,Math.cos(k*1.3+i*2)*.08*k/2));put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q),10,.018,4),wd[i%2],x,0,z,0,0,0,1.6,1,.5);}
  // 魚（腹を見せて浮いているものもいる）
  const fishG=(()=>{const p=[],n=[],c=[],ix=[],V=(x,y,z,nx,ny,nz,q)=>{p.push(x,y,z);n.push(nx,ny,nz);c.push(...q);return p.length/3-1;},sm=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x);},N=22,R=14;
   // 胴：頭は丸く、尾の付け根で細くなる。背は暗く、腹は白い
   for(let i=0;i<=N;i++){const t=i/N,x=-1+t*1.62,h=Math.pow(Math.sin(Math.PI*Math.pow(t,.62)*.93+.03),.8)*(1-.12*t)+.05,w=h*(1-.35*t);for(let j=0;j<=R;j++){const a=j/R*6.2832,y=Math.cos(a),z=Math.sin(a),band=.86+.14*Math.sin(t*46+Math.abs(z)*5)*Math.sin(j*2.4),d=sm(-.55,.6,y),gill=Math.abs(t-.25+.03*y*y)<.012?.45:1,col=[1.25-.95*d,1.22-.86*d,1.12-.74*d].map(v=>v*band*gill);V(x,y*h*.9,z*w,(t<.2?-.8:.25)*.6,y,z*1.4,col);if(i&&j){const k=p.length/3-1,q=k-R-1;ix.push(q-1,q,k-1,q,k,k-1);}}}
   const fin=(L,dk)=>{for(const s of[-1,1]){const b=L.map(([x,y,z],i)=>V(x,y,z+s*.004,0,.2,s,i?[.42*dk,.46*dk,.5*dk]:[.8*dk,.8*dk,.8*dk]));for(let i=1;i<L.length-1;i++)s>0?ix.push(b[0],b[i],b[i+1]):ix.push(b[0],b[i+1],b[i]);}};
   fin([[.5,0,0],[.62,.2,0],[1.06,1.02,0],[.98,.5,0],[.84,0,0],[.98,-.5,0],[1.06,-1.02,0],[.62,-.2,0]],1);fin([[-.05,.75,0],[-.4,.92,0],[-.18,1.45,0],[.1,1.3,0],[.36,.82,0],[.42,.5,0]],.8);fin([[.12,-.6,0],[.02,-.78,0],[.2,-1.2,0],[.42,-.5,0]],.9);
   for(const s of[-1,1]){fin([[-.42,-.18,s*.8],[-.3,.06,s*.95],[.08,-.2,s*1.5],[-.08,-.55,s*1.35]],1);for(const[r,q,o]of[[.105,[1.5,1.4,1.1],0],[.062,[.02,.02,.02],.03]]){const m=V(-.7,.2,s*(.62+o+.03),0,0,s,q),b=[];for(let i=0;i<14;i++){const a=i/14*6.2832;b.push(V(-.7+Math.cos(a)*r*.6,.2+Math.sin(a)*r*1.4,s*(.62+o),0,0,s,q));}for(let i=0;i<14;i++)s>0?ix.push(m,b[i],b[(i+1)%14]):ix.push(m,b[(i+1)%14],b[i]);}}
   const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(p.length/3*2),2));g.setIndex(ix);return g;})(),fm=[[0x9fb8c4,.45],[0xc08a5e,.1],[0x6f8a9a,.5]].map(([color,metalness])=>S({color,metalness,roughness:.28,vertexColors:true,side:THREE.DoubleSide})).slice();
  for(let i=0;i<22;i++){const x=8+((i*41)%64)/10,z=-6.3+((i*23)%48)/10,d=i%5===0,y=d?3.9:.9+((i*17)%13)/5,s=.13+((i*7)%6)/30;{const f=put(fishG,fm[i%3],x,y,z,d?PI:0,i*1.3,0,s,s*.34,s*.15);Object.assign(f.userData,{keep:1,y0:y,r0:d?PI:0});f.material=fm[i%3];tankFx.fish.push(f);}}
  // 大水槽の底に立っている、髪の長い影
  {const P0=put0=>(...a)=>{const m=put0(...a);m.userData.keep=1;tankFx.fig.push(m);return m;};((put)=>{const x=11.6,z=-4.1,hm=S({color:0x07090b,roughness:.5});const g=new THREE.CylinderGeometry(.13,.34,1.35,36,10,true),v=g.attributes.position;for(let i=0;i<v.count;i++){const a=Math.atan2(v.getZ(i),v.getX(i)),t=.5-v.getY(i)/1.35;v.setX(i,v.getX(i)*(1+.16*t*Math.sin(a*6+t*5)));v.setZ(i,v.getZ(i)*(1+.16*t*Math.sin(a*6+t*5)));}g.computeVertexNormals();put(g,S({color:0x8fa3a6,roughness:.9,side:THREE.DoubleSide}),x,.72,z);put(new THREE.SphereGeometry(.13,20,16),S({color:0x9fb0ae,roughness:.4}),x,1.52,z,0,0,0,.9,1.2,.95);for(let k=0;k<30;k++){const a=k/30*6.283,q=[new THREE.Vector3(Math.cos(a)*.04,1.66,Math.sin(a)*.04)];for(let j=1;j<7;j++)q.push(new THREE.Vector3(Math.cos(a)*(.12+.045*j+.05*Math.sin(j+k)),1.62+.1*Math.sin(j*.9+k)+.055*j,Math.sin(a)*(.12+.045*j+.05*Math.cos(j*1.3+k))));put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q),12,.012,4),hm,x,0,z);}for(const s of[-1,1])put(new THREE.SphereGeometry(.022,10,8),black,x+s*.045,1.53,z+.115);for(const s of[-1,1])put(new THREE.CapsuleGeometry(.025,.6,4,8),S({color:0x9fb0ae,roughness:.5}),x+s*.23,1.05,z+.05,-.15,0,s*.2);})(P0(put));}
  // クラゲ
  for(const[x,z]of[[1,-7.4],[3,-7.8],[1.4,-5.6],[3.6,-5.9]])for(let k=0;k<3;k++)jelly(x+Math.sin(k*2.4+x)*.2,1.05+k*.42,z+Math.cos(k*2.1+z)*.2,1.1-.2*k);
  // クラゲに混じった、人の頭
  stPut('hd',3,1.6,-7.8,.2,1,0xc8d8d4);
  // 売店のぬいぐるみ：全部こちらを向いている
  const pl=[0x6f8f9f,0x8f6f7a,0x7f8a5f,0xa0907a].map(c=>S({color:c,roughness:.95,map:TX.cloth.map}));const plush=(x,y,z,c,s=1,r=0)=>{put(new THREE.SphereGeometry(.13,16,12),c,x,y+.11*s,z,0,r,0,s,s*.85,s);put(new THREE.SphereGeometry(.1,16,12),c,x,y+.27*s,z,0,r,0,s);for(const e of[-1,1])put(new THREE.SphereGeometry(.014,8,6),black,x+(e*.04*Math.cos(r)+Math.sin(r)*.09)*s,y+.29*s,z+(Math.cos(r)*.09-e*.04*Math.sin(r))*s);};
  for(let i=0;i<4;i++)for(let j=0;j<5;j++)plush(16.5+j*.36,.14+i*.56,6.0,pl[(i+j)%4],.95,PI);for(let j=0;j<5;j++)plush(17.1+j*.25,.85,3.35+(j%2)*.4,pl[j%4],.9,PI*(j%2?1:0));
  // 水面から出ている手
  const sk=S({color:0x9fada8,roughness:.35});const arm=(x,z,h,r)=>{put(cy(.028,.036,h,10),sk,x,-.18+h/2,z,0,0,r);const X=x-Math.sin(r)*h,Y=-.18+Math.cos(r)*h;put(new THREE.SphereGeometry(.045,12,10),sk,X,Y+.03,z,0,0,0,1,1.2,.5);for(let k=0;k<5;k++)put(new THREE.CapsuleGeometry(.009,.07,3,6),sk,X+(k-2)*.02,Y+.11-(k===0||k===4?.02:0),z+.015,.35,0,-(k-2)*.16);};arm(10.4,ZO-2.3,.42,.15);arm(10.8,ZO-2.5,.34,-.2);arm(12.3,ZO-3.4,.5,.05);
  // 標本瓶
  const gl=S({color:0xa8b46a,transparent:true,opacity:.35,roughness:.08}),fl=S({color:0xc9b79a,roughness:.4,vertexColors:true,side:THREE.DoubleSide});for(const X of[1.4,3.5])for(let i=0;i<4;i++)for(let j=0;j<5;j++){if((i*3+j+(X>2?1:0))%4===3)continue;const x=X-.8+j*.4,y=.14+i*.56,a=put(cy(.1,.1,.3,16),gl,x,y+.15,ZO-5.55);a.userData.keep=1;put(cy(.103,.103,.03,16),black,x,y+.31,ZO-5.55);put(fishG,fl,x,y+.15,ZO-5.55,0,0,PI/2,.11,.045,.03);}
  for(const[x,z]of[[1.3,ZO-3.1],[2.0,ZO-3.3]]){const a=put(cy(.13,.13,.42,18),gl,x,1.22,z);a.userData.keep=1;put(new THREE.SphereGeometry(.075,16,12),fl,x,1.2,z,0,0,0,1,1.25,1);for(const s of[-1,1])put(new THREE.SphereGeometry(.012,6,5),black,x+s*.028,1.22,z+.07);}
  // 調餌室：まな板の上
  const meat=S({color:0x6a1c1a,roughness:.25});for(let k=0;k<7;k++)put(new THREE.SphereGeometry(.09,12,9),meat,19.5+((k*31)%7)*.1,.88,ZO-6.7+((k*17)%10)*.1,k,k*2,0,1.2,.5,.8);for(let k=0;k<3;k++)put(fishG,fm[0],19.7+k*.6,.95,ZO-8.6,PI/2,0,.1*k,.22,.09,.05);put(cy(.16,.13,.3,16),rust,18.6,.15,ZO-4.6);
  shroudAt(20.0,1.55+.0,PI/2,.01,.01);shroudAt(16.2,ZO+6.3,0,.85,.86);shroudAt(13,ZO+6.3,0,.85,.86);
  const B=0x2f9fe0;for(const[x,z,i]of[[11,-4,1.9],[9,.2,1.1],[13,.2,1.1],[6,-4,1.1],[16,-4,1.1],[9,-8,1.0],[13,-8,1.0]])lamp(x,1.5,z,B,i);
  lamp(2.2,1.4,-6.8,0x3a8fe8,1.6);lamp(3.4,1.2,-8,0x5a6fe8,.8);lamp(1.9,1,-1.5,0x2fa0c0,.9);lamp(19.5,1.4,-8.6,0x1f6fb0,.9);lamp(11,.5,ZO-3,0x1f8fc0,1.3);lamp(1.6,1.2,ZO+1.4,0x2fa0c0,.8);lamp(1.6,1.6,ZO-4.8,0xb8c46a,.8);lamp(19.6,2,ZO-6.6,0xc22418,.7);lamp(12,2,-11,0xc22418,.6);
  exitSign(11,6.9,PI,2.44);exitSign(17.08,-2,PI/2);exitSign(17.08,ZO-2,PI/2);for(const[x,z,ry]of[[14.5,ZO+6.91,PI],[7.6,ZO+6.91,PI]]){win(x,z,ry);lamp(x,1.7,z-.7,0x6fa4e0,.6);}}
};

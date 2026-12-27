// 運搬の謎。どれも「物を運んで、正しい所に納める」が土台で、物とルールが違う。1マップに複数あり、人狼モードではこの種類だけを使う
//  match：4つの物を、それぞれ正しい台に納める　order：1つの台に、正しい順で納める
//  flame：火を運んで灯籠に灯す（走ると消える・灯は時間で消える）　feed：水槽ごとに、好む餌を入れる
//  gather：本物だけを1か所に集める（似た偽物が混ざっている）　pour：水や血を汲んで運び、器を満たす（歩くだけでこぼれ、走るともっとこぼれる）
export const NALT={kominkan:3,ryokan:2,hospital:3,school:3,aqua:3,depart:2};
export default(E,NO=0)=>{const id=E.MAPID,spot=E.spot;const{THREE,ZO,R}=E,P=(c,o)=>E.mat(c,o),SP=(r,a=16,b=12)=>new THREE.SphereGeometry(r,a,b),CY=(a,b,h,n=18)=>new THREE.CylinderGeometry(a,b,h,n),BX=(a,b,c)=>new THREE.BoxGeometry(a,b,c);
 const add=(g,ge,m,x,y,z,sx=1,sy=1,sz=1,rx=0,ry=0,rz=0)=>{const q=E.mesh(g,ge,m,x,y,z,rx,ry,rz);q.scale.set(sx,sy,sz);return q;};
 const wood=P(0x5a4430),dk=P(0x14110f),bone=P(0xcfc6b0,{roughness:.6}),red=P(0x8e1a18,{roughness:.4}),glass=P(0x9fb6b0,{roughness:.12,transparent:true,opacity:.28,depthWrite:false}),steel=P(0x8d9494,{metalness:.6,roughness:.35});
 // ----- 物の形 -----
 const rice=g=>{add(g,new THREE.ConeGeometry(.075,.13,3),P(0xe4e0d4,{roughness:.9}),0,.085,0,1,1,.6);add(g,BX(.05,.055,.07),dk,0,.045,.005);add(g,CY(.11,.08,.02,24),P(0x7a2f22),0,.01,0);},
  kiku=g=>{add(g,CY(.05,.035,.14),P(0x39506a,{roughness:.2}),0,.07,0);for(const[a,b]of[[-.04,.02],[.04,-.01],[0,.05]]){add(g,CY(.004,.004,.16,5),P(0x3c5a2c),a*.6,.2,b*.6);const h=add(g,SP(.045,14,8),P(0xd9c04a),a,.29,b,1,.55,1);for(let i=0;i<12;i++){const t=i/12*6.283;add(g,SP(.018,6,5),h.material,a+Math.cos(t)*.045,.285,b+Math.sin(t)*.045,1,.5,1);}}},
  yunomi=g=>{add(g,CY(.05,.04,.11),P(0x6d6a58,{roughness:.35}),0,.065,0);add(g,CY(.042,.042,.004),P(0x3a0a08,{roughness:.1}),0,.115,0);add(g,CY(.085,.07,.014,20),wood,0,.007,0);},
  kaza=g=>{add(g,CY(.006,.006,.34,6),wood,0,.17,0);add(g,BX(.12,.04,.12),wood,0,.02,0);for(let i=0;i<6;i++){const t=i/6*6.283;add(g,new THREE.ConeGeometry(.032,.1,3),P(i%2?0xb8322a:0xd8d0bc),Math.cos(t)*.06,.33+Math.sin(t)*.06,.02,1,1,.3,0,0,t-1.57);}},
  shoe=n=>g=>{const w=P(0xcfcabc,{roughness:.8}),t=P([0xa02a24,0x2a4a8a,0x2f6a3a,0xc09a2a][n]);for(const s of[-1,1]){add(g,SP(.05),w,s*.055,.045,.02,.85,.8,1.9);add(g,SP(.036),t,s*.055,.045,.085,1.05,.8,1);add(g,CY(.034,.038,.045),w,s*.055,.075,-.035);add(g,BX(.075,.014,.2),t,s*.055,.008,.01);}},
  jar=(c,fn)=>g=>{add(g,CY(.09,.09,.2,22),P(c,{roughness:.1,transparent:true,opacity:.35,depthWrite:false}),0,.11,0);add(g,CY(.094,.094,.03,22),steel,0,.225,0);add(g,CY(.092,.092,.012,22),steel,0,.006,0);fn(g);},
  flesh=P(0x7c2420,{roughness:.22}),pink=P(0xa85c54,{roughness:.3}),liver=P(0x4a1614,{roughness:.2}),
  heart=jar(0xb8a060,g=>{add(g,SP(.045),flesh,0,.1,0,1,1.25,.9,0,0,.3);add(g,CY(.012,.014,.07,8),pink,-.012,.165,0,1,1,1,0,0,.4);add(g,CY(.01,.01,.06,8),liver,.02,.16,.005,1,1,1,0,0,-.5);}),
  lung=jar(0xa8a878,g=>{for(const s of[-1,1])add(g,SP(.034),pink,s*.034,.1,0,.9,1.9,.9,0,0,-s*.15);add(g,CY(.009,.009,.06,8),bone,0,.17,0);}),
  livr=jar(0xb09058,g=>{add(g,SP(.06),liver,-.012,.09,0,1.15,.7,.8,0,0,.25);add(g,SP(.034),liver,.035,.1,0,1,.7,.8);}),
  eyes=jar(0xa8b890,g=>{for(const[x,y,z,r]of[[-.026,.055,.02,.2],[.03,.085,.0,-.5],[-.005,.13,.02,.6]]){const e=new THREE.Group();e.position.set(x,y,z);e.rotation.set(-.2,r,0);g.add(e);add(e,SP(.027),bone,0,0,0);add(e,SP(.012,10,8),P(0x3a4a2a,{roughness:.1}),0,0,.02,1,1,.6);add(e,SP(.006,8,6),dk,0,0,.026);add(e,CY(.004,.002,.05,5),flesh,0,-.005,-.045,1,1,1,1.5);}}),
  head=n=>g=>{const hg=new THREE.Group();g.add(hg);E.stIn(hg,'hd',0xcfc6b4,1,.09);const h=P([0x17110d,0x5a4326,0x8a8a84,0x3a1412][n]);if(n!==2){add(g,SP(.1,20,14),h,0,.168,-.022,.97,.86,1.1);add(g,SP(.09,16,12),h,0,.12,-.05,1.02,1,.9);}if(n===1){add(g,SP(.09),h,0,.05,-.085,1.05,1.5,.5);for(const s of[-1,1])add(g,SP(.03),h,s*.078,.07,-.01,.8,3,1.3);}if(n===2){const w=P(0xd4d2cc,{roughness:.95});for(let i=0;i<16;i++){const t=i/16*6.283;add(g,SP(.036,8,6),w,Math.cos(t)*.07,.15+.03*Math.sin(i*2.3),-.03+Math.sin(t)*.075);}add(g,SP(.09),w,0,.185,-.02,1,.75,1.1);};if(n===3){add(g,SP(.052),h,0,.275,-.05);add(g,new THREE.TorusGeometry(.036,.012,8,18),P(0x8e1a18),0,.24,-.04,1,1,1,1.57);}};
 const bait=n=>g=>{add(g,CY(.1,.08,.17,20),P([0x4a6a78,0x8a4a3a,0x5a6a3a][n],{metalness:.4,roughness:.4}),0,.085,0);add(g,CY(.09,.09,.01,20),P(0x2a1a14),0,.15,0);const m=P([0x9fb4bc,0xc4735a,0x7a8a3a][n],{roughness:.2});for(let i=0;i<9;i++){const t=i*2.4,r=.012+.007*i;add(g,n===2?BX(.05,.008,.02):SP(.02,8,6),m,Math.cos(t)*r,.162,Math.sin(t)*r,n===0?.7:1,.6,n===0?2.4:1,0,t,0);}};
 const fM=new THREE.MeshBasicMaterial({color:0xffb347}),fI=new THREE.MeshBasicMaterial({color:0xfff0b8}),flame=(g,y,s=1)=>{const f=new THREE.Group();f.position.y=y;f.scale.setScalar(s);g.add(f);add(f,SP(.02,10,8),fM,0,.02,0,1,1.8,1);add(f,SP(.011,8,6),fI,0,.014,0,1,1.6,1);return f;},
  bucket=g=>{add(g,CY(.12,.09,.19,20),P(0x6c7472,{metalness:.55,roughness:.4}),0,.095,0);add(g,new THREE.TorusGeometry(.12,.007,6,24),steel,0,.19,0,1,1,1,1.57);add(g,new THREE.TorusGeometry(.12,.005,6,20,3.14),dk,0,.19,0);const w=new THREE.Group();g.add(w);add(w,CY(.108,.1,.008,20),P(C.liq,{roughness:.08}),0,0,0);g.w=w;},
  shoku=g=>{add(g,CY(.05,.06,.015,20),dk,0,.007,0);add(g,CY(.014,.016,.12,12),P(0xd8cdb4,{roughness:.5}),0,.07,0);g.fl=flame(g,.13);};
 const face2=(g,w,h,kind)=>{g.fillStyle='#6f675a';g.fillRect(0,0,w,h);const v=g.createRadialGradient(w/2,h*.45,w*.1,w/2,h*.5,w*.75);v.addColorStop(0,'rgba(190,180,160,.55)');v.addColorStop(1,'rgba(10,8,6,.85)');g.fillStyle=v;g.fillRect(0,0,w,h);g.fillStyle='#1b1815';g.beginPath();g.ellipse(w/2,h*1.02,w*.4,h*.32,0,0,7);g.fill();g.fillStyle='#a89c88';g.beginPath();g.ellipse(w/2,h*.45,w*.2,h*.24,0,0,7);g.fill();g.fillStyle='#14110f';for(const x of[-.08,.08]){g.beginPath();g.ellipse(w*(.5+x),h*.42,w*.028,h*.02,0,0,7);g.fill();}
   if(kind===0){g.beginPath();g.ellipse(w/2,h*.56,w*.13,h*.06,0,0,7);g.fill();}if(kind===1){g.strokeStyle='#14110f';g.lineWidth=w*.022;for(const x of[-.085,.085]){g.beginPath();g.arc(w*(.5+x),h*.42,w*.065,0,7);g.stroke();}}if(kind===2){g.fillRect(w*.24,h*.25,w*.52,h*.045);g.fillRect(w*.33,h*.09,w*.34,h*.17);}if(kind===3){g.strokeStyle='#14110f';g.lineWidth=w*.03;g.beginPath();g.arc(w/2,h*.43,w*.15,.35,2.79);g.stroke();}if(kind!==2){g.fillStyle='#14110f';g.beginPath();g.ellipse(w/2,h*.26,w*.2,h*.09,0,0,7);g.fill();}},
  photo=n=>g=>{add(g,BX(.25,.32,.025),P(0x15110e,{roughness:.5}),0,.17,0,1,1,1,-.12);const c=document.createElement('canvas');c.width=128;c.height=160;face2(c.getContext('2d'),128,160,n);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;add(g,new THREE.PlaneGeometry(.2,.26),P(0xffffff,{map:t,roughness:.7}),0,.172,.015,1,1,1,-.12);add(g,BX(.02,.2,.02),wood,0,.1,-.07,1,1,1,.45);},
  zen=n=>g=>{const u=P(0x3a0d0a,{roughness:.25});add(g,BX(.32,.02,.26),u,0,.09,0);for(const a of[-1,1])add(g,BX(.02,.08,.22),u,a*.13,.04,0);for(const a of[-1,1]){add(g,BX(.32,.025,.012),u,0,.11,a*.125);add(g,BX(.012,.025,.26),u,a*.155,.11,0);}add(g,CY(.045,.03,.045),dk,-.09,.125,.05);
   if(n===0){add(g,CY(.09,.07,.014),bone,.05,.11,-.02);add(g,SP(.03),P(0x4c4a40,{roughness:.4}),.05,.135,-.02,3,.8,1.1);add(g,new THREE.ConeGeometry(.03,.05,4),P(0x4c4a40),.15,.135,-.02,1,1,.4,0,0,1.57);}
   if(n===1){add(g,CY(.075,.05,.05),bone,.05,.125,0);add(g,SP(.07),P(0x7c2e28,{roughness:.8}),.05,.145,0,1,.6,1);}
   if(n===2){add(g,CY(.075,.05,.05),bone,.05,.125,0);for(let i=0;i<7;i++)add(g,new THREE.TorusGeometry(.025+.006*i,.004,5,16),dk,.05+.01*Math.sin(i*2),.15+.004*i,.01*Math.cos(i*3),1,1,1,1.4+.2*Math.sin(i),.2*i);}
   if(n===3){add(g,CY(.09,.07,.014),dk,.05,.11,0);for(let i=0;i<6;i++){const y=.125+.008*(i%3),t=i*1.1;add(g,CY(.007,.007,.11,7),bone,.05,y,0,1,1,1,1.57,0,t);for(const e of[-1,1])add(g,SP(.012,7,6),bone,.05-Math.sin(t)*.055*e,y,Math.cos(t)*.055*e);}}},
  kusuri=n=>g=>{const c=[0xa01c18,0x2050a8,0x2f8a48,0xc8a020,0x0c0a0c,0xdcd8cc][n];add(g,CY(.05,.055,.15,16),P(c,{roughness:.12}),0,.08,0);add(g,CY(.02,.045,.035,14),P(c,{roughness:.12}),0,.17,0);add(g,CY(.024,.024,.04,12),wood,0,.2,0);add(g,CY(.057,.057,.06,16),P(0xb8ae94),0,.08,0);},
  hon=n=>g=>{const c=[0x8a1c1a,0x20407c,0x2a5a34,0xb08a20,0x16130f,0xc8c0ac][n],m=P(c,{roughness:.75});add(g,BX(.2,.012,.27),m,0,.008,0);add(g,BX(.2,.012,.27),m,0,.062,0);add(g,BX(.012,.066,.27),m,-.1,.035,0);add(g,BX(.188,.044,.255),P(0xa89c7c),.002,.035,0);add(g,BX(.1,.004,.05),P(0x9a7c34,{metalness:.5}),0,.07,-.05);},
  gakki=n=>g=>{const br=P(0xb08a3a,{metalness:.8,roughness:.3});
   if(n===0){add(g,CY(.13,.13,.14,24),P(0x8e2018),0,.08,0);for(const y of[.01,.15]){add(g,CY(.137,.137,.018,24),steel,0,y,0);}add(g,CY(.125,.125,.004,24),bone,0,.162,0);for(const a of[-1,1])add(g,CY(.006,.008,.24,8),wood,a*.04,.175,0,1,1,1,1.57,0,a*.4);}
   if(n===1){add(g,CY(.012,.014,.34,12),P(0xc8bc98,{roughness:.4}),0,.16,0,1,1,1,0,0,.75);for(let i=0;i<6;i++)add(g,CY(.004,.004,.004,8),dk,-.06+.028*i,.225-.028*i,.013,1,1,1,1.57);add(g,BX(.1,.02,.1),wood,0,.01,0);add(g,CY(.006,.006,.14,6),wood,0,.08,0);}
   if(n===2){add(g,new THREE.TorusGeometry(.11,.016,8,28),P(0x9a2a24),0,.03,0,1,1,1,1.57);for(let i=0;i<8;i++){const t=i/8*6.283;add(g,SP(.022,10,8),br,Math.cos(t)*.115,.04,Math.sin(t)*.115);}}
   if(n===3){for(let i=0;i<7;i++)add(g,BX(.034,.014,.26-.02*i),P([0xa83a2c,0xb8742c,0xb8a83a,0x4a8a44,0x3a7a9a,0x3c4a92,0x74408a][i]),-.12+.04*i,.06,0);for(const a of[-1,1])add(g,BX(.3,.03,.02),wood,0,.03,a*.06);}},
  hyohon=n=>jar([0xa8b080,0xb09868,0x98a890,0xa8a070,0x90a8a8,0xa09878][n],g=>{const p=P([0x9a4038,0xb05a30,0xb87a50,0x4c4a38,0xb0a890,0xb09cac][n],{roughness:.25});
   if(n===0){add(g,SP(.034),p,0,.15,0,1,1.3,1);for(let i=0;i<7;i++){const t=i/7*6.283;add(g,CY(.009,.003,.1,6),p,Math.cos(t)*.032,.075,Math.sin(t)*.032,1,1,1,Math.sin(t)*.35,0,-Math.cos(t)*.35);}}
   if(n===1){add(g,SP(.04),p,0,.09,0,1.35,.6,1);for(const a of[-1,1]){add(g,SP(.018),p,a*.055,.12,.02,1,1.4,.8);for(let i=0;i<3;i++)add(g,CY(.005,.003,.06,5),p,a*.05,.06,-.02+.02*i,1,1,1,0,0,a*.6);}}
   if(n===2)for(let i=0;i<5;i++){const t=i/5*6.283+1.57;add(g,SP(.02),p,Math.cos(t)*.034,.11+Math.sin(t)*.034,0,1,1,.6);add(g,SP(.013),p,Math.cos(t)*.058,.11+Math.sin(t)*.058,0,1,1,.6);}
   if(n===3)for(let i=0;i<16;i++){const t=i*.6;add(g,SP(.016,8,6),p,Math.cos(t)*.042,.03+.009*i,Math.sin(t)*.042);}
   if(n===4){for(let i=0;i<8;i++)add(g,SP(.014+.004*i,10,8),p,-.03+.009*i,.05+.012*i,0,1,1,1);}
   if(n===5){add(g,SP(.05),p,0,.15,0,1,.6,1);for(let i=0;i<8;i++){const t=i/8*6.283;add(g,CY(.003,.001,.1,4),p,Math.cos(t)*.034,.085,Math.sin(t)*.034);}}}),
  toy=n=>g=>{const eye=(x,y,z)=>add(g,SP(.009,8,6),dk,x,y,z);
   if(n<2){const m=P(n?0xb8a8a4:0x6a4628,{roughness:1});add(g,SP(.075),m,0,.08,0,1,1.1,.9);add(g,SP(.06),m,0,.19,0);for(const a of[-1,1]){n?add(g,SP(.018),m,a*.028,.285,0,1,3,.7):add(g,SP(.022),m,a*.045,.24,0,1,1,.6);add(g,SP(.026),m,a*.075,.1,.02,1,1.7,1,0,0,a*.6);add(g,SP(.03),m,a*.045,.03,.05,1,.9,1.5);}eye(.022,.2,.055);if(!n)eye(-.022,.2,.055);else add(g,SP(.012),red,-.022,.2,.053);add(g,SP(.022),bone,0,.175,.05,1,.8,.7);}
   if(n===2){const m=P(0x5a7078,{metalness:.5,roughness:.4});add(g,BX(.12,.13,.08),m,0,.13,0);add(g,BX(.085,.075,.075),m,0,.245,0);for(const a of[-1,1]){add(g,BX(.035,.07,.05),m,a*.035,.035,0);add(g,BX(.025,.11,.03),m,a*.078,.13,0);add(g,SP(.011),red,a*.02,.252,.038);}add(g,CY(.003,.003,.05,5),steel,0,.3,0);}
   if(n===3){const m=P(0x26402c);add(g,BX(.09,.03,.26),dk,0,.045,0);add(g,CY(.038,.038,.15,14),m,0,.1,.04,1,1,1,1.57);add(g,BX(.085,.11,.08),m,0,.115,-.085);add(g,CY(.016,.012,.06,10),dk,0,.155,.09);for(const a of[-1,1])for(const b of[-.09,0,.09])add(g,CY(.03,.03,.012,14),red,a*.05,.03,b,1,1,1,0,0,1.57);}
   if(n===4){add(g,CY(.085,.012,.08,20),red,0,.08,0);add(g,CY(.087,.087,.015,20),P(0xc0a040),0,.125,0);add(g,CY(.008,.008,.09,8),wood,0,.15,0);add(g,CY(.05,.05,.04),wood,0,.02,0);}
   if(n===5){add(g,BX(.13,.12,.13),P(0x5a2a6a),0,.06,0);for(let i=0;i<5;i++)add(g,new THREE.TorusGeometry(.024,.005,6,14),steel,0,.13+.02*i,0,1,1,1,1.57);add(g,SP(.045),bone,0,.27,0);add(g,new THREE.ConeGeometry(.035,.09,10),red,0,.34,0);add(g,SP(.012),red,0,.27,.045);eye(.018,.283,.04);eye(-.018,.283,.04);}};
 // ----- マップごとの決めごと -----
 const CF={
  kominkan:[{mode:'match',n:['握り飯','菊の花','湯のみ','風車'],mk:[rice,kiku,yunomi,kaza],src:['office','kitchen','entry','wc','mb','mu','ma','sto'],dst:['hall','wa','lib','gal'],altar:1,slow:1,cloth:0x7a1a1a,
   book:['entry','館長の走り書き','四つの部屋に、台を置いた。\n正しい供え物を納めるまで、\n誰も帰れない','どの台に何を供えるかは、監視カメラにだけ映る。運ぶあいだは走らないこと'],hint:'玄関ホールの走り書き',place:'4つの台',verb:'供える',what:'供え物',
   ev:['どこかで、手を合わせる音がした','供え物が納まった。鈴の音が鳴った','違う。台が、激しく鳴り出した','すべて供えられた。館内が静まり、倉庫の鍵が台に置かれている']},
   {mode:'order',n:['髭の館長','眼鏡の館長','帽子の館長','笑う館長'],mk:[0,1,2,3].map(photo),src:['office','kitchen','entry','wc','mb','mu','ma','sto','lib'],dst:['hall'],shelf:1,noun:'の写真',
   book:['entry','写真の裏の書き付け','歴代の館長を、\n就いた順に並べなさい','大ホールの祭壇へ、1枚ずつ。順番は、大ホールの監視カメラにだけ映る'],hint:'玄関ホールの書き付け',place:'大ホールの祭壇',lab:'祭壇',verb:'飾る',what:'館長の写真',
   ev:['写真の目が、こちらを向いた','写真が飾られた。線香のにおいがする','順番が違う。写真の顔が、怒りにゆがんだ','歴代の館長がそろった。祭壇から、倉庫の鍵が落ちた']},
   {mode:'pour',src:['kitchen','wc'],dst:['gal'],liq:0x3a4a4c,lname:'水',
   book:['entry','清掃員の書き置き','2階の水鉢を、\n決して乾かさないこと','給湯室かトイレで水を汲み、2階のギャラリーの水鉢へ運ぶ。歩くだけでもこぼれ、走るともっとこぼれる'],hint:'玄関ホールの書き置き',place:'ギャラリーの水鉢',verb:'注ぐ',what:'水',from:'給湯室かトイレ',
   ev:['','水が注がれた。底で、何かが動いた','','水鉢が満ちた。水面に、倉庫の鍵が浮かんできた']}],
  ryokan:[{mode:'flame',src:['kitchen'],dst:['hall','take','office','doll','ume'],book:['entry','番頭の書き置き','板場の種火を運んで、\n灯籠をすべて、同時に灯すこと','走ると火は消える。灯した灯籠も、しばらくすると消えてしまう'],hint:'玄関の書き置き',place:'灯籠',what:'種火',
   ev:['種火を移した','灯籠に火が入った','火が消えた','すべての灯籠が灯った。配電室の鍵が、灯籠の下から出てきた']},
   {mode:'match',n:['焼き魚の膳','赤飯の膳','髪の毛の膳','骨の膳'],mk:[0,1,2,3].map(zen),src:['kitchen','bath','office','wc','futon','okami','hai','matsu'],dst:['doll','take','ume','hall'],altar:1,slow:1,cloth:0x3a2a4a,
   book:['entry','仲居の覚え書き','お客様が、\nお待ちです','四つの部屋に、膳を運ぶこと。どの部屋にどの膳かは、監視カメラにだけ映る。走ると、こぼして落とす'],hint:'玄関の覚え書き',place:'4つの部屋の膳台',verb:'出す',what:'お膳',
   ev:['ふすまの奥で、箸の音がした','「いただきます」と、だれもいない部屋から聞こえた','お客様が違う。膳台が、内側から叩かれた','すべての膳が空になった。椀の底に、配電室の鍵があった']}],
  hospital:[{mode:'order',n:['心臓','肺','肝臓','目玉'],mk:[heart,lung,livr,eyes],src:['sin1','sin2','yaku','ope','ward','rei','boi','sen'],dst:['kai'],beat:1,
   book:['office','執刀医の覚え書き','取り出した順に、\n戻してやらなければならない','地下の解剖室の台へ、1つずつ。順番は、解剖室の監視カメラにだけ映る'],hint:'受付の覚え書き',place:'解剖室の台',verb:'戻す',what:'臓器の瓶',
   ev:['瓶の中で、何かが動いた','台の上の体が、小さく震えた','順番が違う。体が、大きくのけぞった','すべて戻った。閉じた手の中に、配電室の鍵があった']},
   {mode:'pour',src:['sen'],dst:['ope'],liq:0x5a0606,lname:'血液',
   book:['office','当直医の引き継ぎ','手術室の患者に、\n血が足りない','地下の洗濯室で血液を汲み、1階の手術室へ運ぶ。歩くだけでもこぼれ、走るともっとこぼれる'],hint:'受付の引き継ぎ',place:'手術室の輸血槽',verb:'注ぐ',what:'血液',from:'地下の洗濯室',
   ev:['','どこかで、心電図の音が鳴った','','脈が戻った。患者の手が開き、配電室の鍵が落ちた']},
   {mode:'gather',n:['赤い薬','青い薬','緑の薬','黄色い薬','黒い薬','白い薬'],mk:[0,1,2,3,4,5].map(kusuri),src:['yaku','sin2','office','ope','ward','rei','boi','sen','karte'],dst:['sin1'],
   book:['office','薬剤師の指示書','正しい薬だけを、\n診察室1に集めること','館内に6本ある。どれが正しいかは、診察室1の監視カメラにだけ映る'],hint:'受付の指示書',place:'診察室1の調合台',lab:'調合台',verb:'置く',what:'薬',
   ev:['瓶の中身が、ひとりでに泡立った','薬が混ざり、甘いにおいがした','違う薬だ。調合台から、煙が噴き出した','調合できた。溶けた瓶の底に、配電室の鍵があった']}],
  school:[{mode:'match',n:['3番の上履き','8番の上履き','14番の上履き','21番の上履き'],num:[3,8,14,21],kids:['あおい','けんた','みさき','ゆうと'],mk:[0,1,2,3].map(shoe),src:['hoken','c11','c12','lib','rika','c61','mu','zu','kasei'],dst:['entry','entry','entry','entry'],names:1,
   book:['office','学級名簿','','上履きには、出席番号だけが書いてある。昇降口の靴箱には、名前だけが書いてある'],hint:'職員室の学級名簿',place:'昇降口の靴箱',verb:'入れる',what:'上履き',
   ev:['廊下で、子どもの足音がした','靴箱に、上履きが戻った','違う子の靴箱だ。中から、扉を叩く音がする','「みんな、そろったね」　配電室の鍵が、靴箱の上に置かれている']},
   {mode:'match',n:['太鼓','笛','鈴の輪','木琴'],mk:[0,1,2,3].map(gakki),src:['office','hoken','tai','kou','lib','jun','c61','kasei','wc','c12'],dst:['c11','rika','zu','mu'],altar:1,beat:1,cloth:0x2a3a4a,
   book:['office','音楽会のしおり','楽器がそろうまで、\n音楽会は終わらない','四つの教室に、楽器を届けること。どの教室にどれかは、監視カメラにだけ映る。運んでいるあいだ、楽器はときどき勝手に鳴る'],hint:'職員室のしおり',place:'4つの教室の台',verb:'置く',what:'楽器',
   ev:['だれも触れていないのに、楽器が鳴った','教室の中から、拍手が聞こえた','違う教室だ。ひどい音が、廊下まで響いた','合奏が始まり、すぐに止んだ。機械室の鍵が、台の上に残っていた']},
   {mode:'gather',n:['赤い本','青い本','緑の本','黄色い本','黒い本','白い本'],mk:[0,1,2,3,4,5].map(hon),src:['hoken','c11','c12','lib','kou','rika','c61','mu','zu','kasei'],dst:['office'],
   book:['entry','図書委員の督促状','返却期限を、\n過ぎています','借りられた本だけを、1階の職員室へ返すこと。どの色の本かは、職員室の監視カメラにだけ映る'],hint:'昇降口の督促状',place:'職員室の返却台',lab:'返却台',verb:'返す',what:'本',
   ev:['ページのあいだから、髪の毛がこぼれた','本が、ひとりでに閉じた','借りた本ではない。本棚から、本が次々と落ちてきた','すべて返された。最後のページに、機械室の鍵がはさまっていた']}],
  aqua:[{mode:'feed',n:['小魚','むき身のエビ','海藻'],mk:[0,1,2].map(bait),src:['esa'],dst:['touch','deep','kura','ike','hyo'],
   book:['shiiku','給餌の当番表','','空腹のまま夜になると、水槽の外へ出てくる'],hint:'2階の飼育員室の当番表',place:'餌入れ',what:'餌',
   ev:['','水の中で、何かが餌に群がった','餌が違う。水面が、激しく跳ねた','すべての水槽が静かになった。配電室の鍵が、餌入れに引っかかっている']},
   {mode:'pour',src:['touch'],dst:['ike'],liq:0x1c4a5a,lname:'海水',
   book:['shiiku','飼育員の書き置き','繁殖室の水槽から、\n水が抜けている','1階のふれあい磯で海水を汲み、2階の繁殖室へ運ぶ。歩くだけでもこぼれ、走るともっとこぼれる'],hint:'飼育員室の書き置き',place:'繁殖室の水槽',verb:'注ぐ',what:'海水',from:'1階のふれあい磯',
   ev:['','水が注がれた。卵が、いっせいに脈打った','','水槽が満ちた。底の砂から、機械室の鍵が出てきた']},
   {mode:'gather',n:['タコの標本','カニの標本','ヒトデの標本','ウツボの標本','貝の標本','クラゲの標本'],mk:[0,1,2,3,4,5].map(hyohon),src:['shop','kura','touch','deep','wc','shiiku','entry','ike','hyo','cafe','esa'],dst:['jimu'],
   book:['shiiku','標本の持ち出し票','持ち出した標本を、\n事務所へ','2階の事務所へ集めること。どれを返すかは、事務所の監視カメラにだけ映る'],hint:'飼育員室の持ち出し票',place:'事務所の標本台',lab:'標本の台',verb:'返す',what:'標本',
   ev:['瓶の中で、何かが身をよじった','標本が、棚の闇を見つめている','返す標本が違う。すべての瓶が、いっせいに揺れた','標本がそろった。瓶の底に、機械室の鍵が沈んでいた']}],
  depart:[{mode:'match',n:['黒髪の首','長い髪の首','白髪の首','お団子の首'],mk:[0,1,2,3].map(head),src:['kaban','shoku','hannyu','shokudo','mane','gofuku','shichaku','omocha'],dst:['kutsu','kesho','fujin','saiji'],torso:1,beat:1,
   book:['annai','閉店後の申し送り','首のないマネキンが、\n4体、立っている','取れた首を探して、元の体に戻すこと。どの首が誰のものかは、監視カメラにだけ映る'],hint:'1階の案内所の申し送り',place:'首のないマネキン',verb:'戻す',what:'マネキンの首',
   ev:['手の中で、首が瞬きをした','首が、元の体に戻った','違う体だ。マネキンが、首を投げ返してきた','すべての首が戻った。マネキンの手に、配電室の鍵がある']},
   {mode:'gather',n:['クマのぬいぐるみ','ウサギのぬいぐるみ','ブリキのロボット','木の汽車','大きなコマ','びっくり箱'],mk:[0,1,2,3,4,5].map(toy),src:['kaban','shoku','hannyu','kesho','kutsu','shokki','shokudo','mane','gofuku','shichaku','fujin','shingu'],dst:['omocha'],
   book:['annai','迷子の書いた手紙','おもちゃを、\nかえして','2階のおもちゃ売場へ届けること。どのおもちゃが欲しいかは、おもちゃ売場の監視カメラにだけ映る'],hint:'1階の案内所の手紙',place:'おもちゃ売場の台',lab:'台',verb:'置く',what:'おもちゃ',
   ev:['おもちゃが、小さく笑った','だれかが、おもちゃを受け取った','「これじゃない」　耳元で、子どもが叫んだ','「ありがとう」　台の上に、配電室の鍵が置かれていた']}]};
 const C=CF[id][NO],K=C.mode,NM=C.n||[],sameD=K==='order'||C.names,TB=C.shelf||K==='gather',ONE=K==='order'||K==='gather',OBJ=K==='match'||ONE,NN=NM.length,nn=C.noun||'';
 // 置き場所は、部屋の空いている壁ぎわから自動で決める
 // 同じ材質どうしを1つにまとめて、描画を軽くする
 const mg=g=>{const by=new Map();for(const m of g.children.slice()){if(!m.isMesh)continue;m.updateMatrix();const k=m.material;if(!by.has(k))by.set(k,[]);by.get(k).push(m);}for(const[k,l]of by){if(l.length<2)continue;const p=[],n=[],u=[];for(const m of l){const q=(m.geometry.index?m.geometry.toNonIndexed():m.geometry.clone()).applyMatrix4(m.matrix);p.push(...q.attributes.position.array);n.push(...q.attributes.normal.array);u.push(...q.attributes.uv.array);g.remove(m);}const q=new THREE.BufferGeometry(),F=(a,w)=>new THREE.Float32BufferAttribute(a,w);q.setAttribute('position',F(p,3));q.setAttribute('normal',F(n,3));q.setAttribute('uv',F(u,2));const o=new THREE.Mesh(q,k);o.userData.keep=1;o.castShadow=o.receiveShadow=!k.isMeshBasicMaterial;g.add(o);}return g;};
 const DST=K==='order'&&!C.shelf?spot(C.dst[0],1,1,[],.38,.98):TB?spot(C.dst[0],1,1,[],.42,.42):C.names?spot(C.dst[0],4,.62):C.dst.map(k=>spot(k,1)[0]),BOOK=spot(C.book[0],1,1.2,C.names?DST:[])[0],SRC=[];for(const k of C.src)SRC.push(...spot(k,K==='feed'?3:1,.75,DST.concat([BOOK])));
 const f=(z)=>E.flo(z),pw=P(0x3a2a1c);
 E.paper([BOOK[0],.62,BOOK[1]]);const furn=new THREE.Group();E.FL[1].add(furn);const F0=new THREE.Group();E.FL[0].add(F0);const FF=z=>E.flo(z)?furn:F0;const bk=(x,z,h,w=.34,m=pw)=>{const furn=FF(z);add(furn,BX(w,.04,w),m,x,h-.02,z);for(const a of[-1,1])for(const b of[-1,1])add(furn,BX(.035,h-.04,.035),m,x+a*(w/2-.03),(h-.04)/2,z+b*(w/2-.03));};bk(BOOK[0],BOOK[1],.615,.42);
 const face0=0,face=q=>Math.atan2(q[2]||0,q[3]||0);
 // 納める所
 const SLOTY=C.torso?1.27:C.names?.42:TB?.66:K==='order'?.83:K==='flame'?.5:.62,LIT=[];
 DST.forEach((q,j)=>{const[x,z]=q,furn=FF(z);
  if(C.altar){bk(x,z,.6,.5,P(0x2a1c14));add(furn,BX(.56,.012,.56),P(C.cloth),x,.606,z);for(const s of[-1,1]){add(furn,CY(.013,.02,.13,10),P(0xd8d0bc),x+s*.2,.67,z-.16);}}
  else if(TB){bk(x,z,.65,.86,P(0x2a1c14));add(furn,BX(.9,.012,.9),P(C.shelf?0x5a1414:0x4a4438),x,.655,z);if(C.shelf)for(const s of[-1,1])add(furn,CY(.013,.02,.16,10),P(0xd8d0bc),x+s*.38,.74,z-.36);}
  else if(K==='pour'){const st=P(0x5c605c,{roughness:.95});add(furn,CY(.36,.3,.5,28),st,x,.25,z);add(furn,new THREE.TorusGeometry(.34,.035,10,32),st,x,.51,z,1,1,1,1.57);add(furn,CY(.32,.32,.01,28),dk,x,.505,z);}
  else if(C.names){add(furn,BX(.5,.78,.36),P(0x8c7a5c),x,.39,z);add(furn,BX(.42,.3,.3),dk,x+(q[2]||0)*.04,.55,z+(q[3]||0)*.04);add(furn,BX(.54,.03,.4),wood,x,.795,z);}
  else if(K==='order'&&!j){add(furn,BX(.7,.05,1.9),steel,x,.8,z);for(const a of[-1,1])for(const b of[-1,1])add(furn,BX(.04,.78,.04),steel,x+a*.3,.39,z+b*.85);const b=new THREE.Group();b.position.set(x,.9,z+.76);b.rotation.x=-Math.PI/2;furn.add(b);E.stIn(b,'mq0',0x8f8872);const hg=new THREE.Group();hg.position.set(0,1.36,.03);b.add(hg);E.stIn(hg,'hd',0x8f8872);add(furn,SP(.2,24,14),P(0x9c988a,{map:E.TX.cloth.map,roughness:.95}),x,.95,z+.02,1.35,.55,1.2);add(furn,BX(.12,.03,.3),flesh,x,1.02,z-.27);add(furn,SP(.05,12,8),liver,x+.01,1.03,z-.22,1,.6,1.6);}
  else if(C.torso){const b=new THREE.Group();b.position.set(x,0,z);b.rotation.y=face(q);furn.add(b);E.stIn(b,'mq'+j,0xcfc6b4);E.stIn(b,'md'+j,[0x8a3a40,0x3a4a70,0x70705c,0x54406a][j]);add(furn,CY(.2,.2,.02,24),steel,x,.01,z);}
  else if(K==='flame'){add(furn,CY(.2,.24,.12,6),P(0x55584f),x,.06,z);add(furn,CY(.07,.09,.34,8),P(0x5c605c),x,.29,z);add(furn,CY(.19,.12,.06,6),P(0x55584f),x,.48,z);for(let i=0;i<6;i++){const t=i/6*6.283+.52;add(furn,BX(.025,.24,.025),P(0x4c5048),x+Math.cos(t)*.14,.62,z+Math.sin(t)*.14);}add(furn,new THREE.ConeGeometry(.27,.16,6),P(0x4c5048),x,.82,z);const g=new THREE.Group();g.position.set(x,.52,z);E.scene.add(g);flame(g,0,2.2);const gl=add(g,CY(.11,.11,.2,6),new THREE.MeshBasicMaterial({color:0xffa040,transparent:true,opacity:.42,depthWrite:false}),0,.1,0);void gl;LIT.push(g);}
  else if(K==='feed'){add(furn,CY(.17,.14,.42,20),P(0x34505e,{metalness:.4,roughness:.4}),x,.21,z);add(furn,CY(.155,.155,.02,20),dk,x,.42,z);}});
 if(K==='flame'){const[x,z]=SRC[0];const furn2=furn;{const furn=FF(z);add(furn,BX(.62,.5,.62),P(0x4a4038),x,.25,z);add(furn,BX(.3,.2,.02),dk,x+(SRC[0][2]||0)*.31,.2,z+(SRC[0][3]||0)*.31,1,1,1,0,face(SRC[0]));}const g=new THREE.Group();g.position.set(x,.5,z);E.scene.add(g);for(const a of[-.12,.02,.13])flame(g,0,2.6+a*4).position.x=a;furn2.fire=g;}
 const LQ=C.liq?P(C.liq,{roughness:.08,metalness:.1}):null,LV2=LQ?add(E.scene,CY(.315,.315,.012,28),LQ,DST[0][0],.5,DST[0][1]):null;
 if(K==='pour')for(const q of SRC){const[x,z]=q,furn=FF(z);add(furn,CY(.3,.26,.62,22),P(0x4a5452,{metalness:.3,roughness:.6}),x,.31,z);add(furn,CY(.28,.28,.01,22),LQ,x,.6,z);const bx=x-(q[2]||0)*.24,bz=z-(q[3]||0)*.24;add(furn,CY(.02,.02,.45,10),steel,bx,.82,bz);add(furn,CY(.018,.018,.2,10),steel,bx+(q[2]||0)*.09,1.04,bz+(q[3]||0)*.09,1,1,1,q[3]?1.57:0,0,q[2]?1.57:0);}
 // 持っている物（1人1つ）と、置いてある物
 const N8=8,G=NM.map((_,k)=>{const g=new THREE.Group();C.mk[k](g);mg(g);E.scene.add(g);return g;}),dim=(g,on)=>{if(!!g.dm===on&&g.dc===g.children.length)return;g.dm=on;g.dc=g.children.length;g.traverse(m=>{if(!m.isMesh||m.material.isMeshBasicMaterial)return;if(!m.userData.own){m.userData.own=1;m.material=m.material.clone();m.userData.bc=m.material.color.clone();m.userData.br=[m.material.roughness,m.material.metalness];}m.material.color.copy(m.userData.bc).multiplyScalar(on?.3:1);m.material.roughness=on?1:m.userData.br[0];m.material.metalness=on?.88:m.userData.br[1];});},HB=K==='flame'||K==='feed'||K==='pour'?Array.from({length:N8},()=>{const g=new THREE.Group();if(K==='flame')shoku(g);else if(K==='pour')bucket(g);else{g.v=NM.map((_,k)=>{const q=new THREE.Group();C.mk[k](q);mg(q);g.add(q);return q;});}E.scene.add(g);g.visible=false;return g;}):[],
  STD=OBJ?SRC.map(q=>{const g=new THREE.Group();add(g,BX(.3,.03,.3),pw,0,.27,0);for(const a of[-1,1])for(const b of[-1,1])add(g,BX(.03,.26,.03),pw,a*.12,.13,b*.12);mg(g);g.position.set(q[0],0,q[1]);E.scene.add(g);return g;}):[];
 if(K==='feed')SRC.forEach(q=>bk(q[0],q[1],.45,.36,steel));
mg(furn);mg(F0);{const a=TB?[.45,.45]:K==='pour'?[.33,.33]:K==='order'?[.38,.98]:C.names?[.25,.2]:K==='flame'?[.2,.2]:K==='feed'?[.15,.15]:C.torso?[.15,.12]:[.25,.25];for(const[x,z]of DST)E.solid(x,z,a[0],a[1]);if(K==='flame')E.solid(SRC[0][0],SRC[0][1],.3,.3);else if(K==='pour')for(const[x,z]of SRC)E.solid(x,z,.27,.27);else if(K!=='feed')for(const[x,z]of SRC)E.solid(x,z,.12,.12);}
 // カメラにだけ映る答え
 const CL=q=>{const c=E.M.cams.find(v=>v.room===E.roomAt(q[0],q[1]));return c?[c.l[0],ONE?.6:.95,c.l[2]]:[q[0],1.6,q[1]];},clue=(C.names||!OBJ)?[]:(ONE?[DST[0]]:DST).map((q,j)=>{const b=E.board(f(q[1]),ONE?2.1:1.3,ONE?.62:.45,...CL(q),0,(g,w,h,t)=>{g.fillStyle='rgba(6,4,4,.78)';g.fillRect(0,0,w,h);g.fillStyle='#f6f0da';g.textAlign='center';g.textBaseline='middle';const c=t.includes('→')?'→':'・',a=t.split(c),n=t.length>13?Math.ceil(a.length/2):a.length,L=n<a.length?[a.slice(0,n).join(c)+(c==='→'?c:''),a.slice(n).join(c)]:[t],s=Math.min(h*.66/L.length,w*.94/Math.max(...L.map(l=>l.length)));g.font='900 '+s+'px "Hiragino Mincho ProN","Yu Mincho",serif';L.forEach((l,i)=>g.fillText(l,w/2,h*((i+.5)/L.length+.02)));});b.visible=false;Object.assign(b.material,{fog:false,depthTest:false,toneMapped:false});b.renderOrder=20;return b;});
 const label=C.names?DST.map((q,j)=>{const b=E.board(f(q[1]),.4,.15,q[0]+(q[2]||0)*.19,.72,q[1]+(q[3]||0)*.19,face(q),(g,w,h,t)=>{g.fillStyle='#8f8768';g.fillRect(0,0,w,h);g.fillStyle='#1c1812';g.textAlign='center';g.textBaseline='middle';g.font='700 '+h*.62+'px sans-serif';g.fillText(t,w/2,h*.54);},false);return b;}):[];
 // ----- 状態 -----  s:0置いてある 1持っている 2納めた　h:持っている人　p:置き場所の番号　d:落とした場所　w:納めた台　m:台jに合う物
 const cr=()=>E.W.crew||[],q=()=>E.Q,st=k=>+(q().s||'')[k],cnt=()=>K==='match'||K==='order'?NM.length:(q().n||0),cN=()=>[...(q().s||'')].filter(c=>c==='2').length,set=(k,v)=>{q().s=[...q().s].map((c,j)=>j===k?v:c).join('');},at=k=>(q().d||[])[k]||SRC[(q().p||[])[k]]||[0,0],
  heldBy=c=>K==='flame'||K==='pour'?((q().h||[])[c]>0?0:-1):K==='feed'?(((q().h||[])[c]||0)-1):(q().h||[]).findIndex((h,k)=>h===c&&st(k)===1),mine=()=>{const c=cr().indexOf(E.ME());return c<0?-1:heldBy(c);},want=j=>+(q().m||'')[j],inSlot=j=>(q().w||[]).findIndex((w,k)=>w===j&&st(k)===2),left=j=>+(q().t||[])[j]||0,
  room=z=>(E.ROOMS[E.roomAt(z[0],z[1])]||{n:''}).n,done=()=>K==='pour'?Math.floor(q().v||0):K==='flame'?(q().t||[]).filter(t=>t>0).length:cN(),need=()=>cnt(),say=E.say,[eP,eO,eN,eA]=C.ev;
 const fin=(x,z)=>{E.F.key=1;E.ev('aA',x,z);E.hearNoise(x,z,13);},drop=(k,x,z)=>{q().d[k]=[+x.toFixed(1),+z.toFixed(1)];q().h[k]=-1;set(k,'0');};let op=0,bt=15,gn=0,lo={},rn={},hT={};
 const ordTxt=()=>[...(q().m||'')].map(k=>NM[+k]).join(K==='order'?'→':'・'),table=()=>C.names?[0,1,2,3].map(k=>C.num[k]+'番　'+C.kids[+(q().m||'0123').indexOf(k)]).join('\n'):DST.slice(0,cnt()).map((d,j)=>room(d)+'　'+NM[want(j)]).join('\n');
 C.ev[3]=C.ev[3].replace(/配電室|倉庫|機械室/,E.T_.store);const eA2=C.ev[3];
 return{auto:1,alt:NO+1,NM,carries:()=>OBJ?NM.map((n,k)=>st(k)===1?[n+nn,cr()[(q().h||[])[k]]]:0).filter(Boolean):(q().h||[]).map((v,c)=>v>0?[K==='feed'?NM[v-1]:K==='pour'?C.lname:'種火',cr()[c]]:0).filter(v=>v&&v[1]),mode:K,evs:{slip:{t:'持っていた物が消えた。元の場所に戻ったようだ',s:'creak',near:4},aP:{t:eP,s:'piano',near:9},aO:{t:eO,s:'unlock',near:14},aN:{t:eN,s:'neck'},aA:{t:eA2,s:'unlock'},aX:{t:K==='flame'?eN:'',s:'',near:7}},spots:{DST,BOOK,SRC},
  init(){op=0;bt=15;lo={};rn={};hT={};gn=0;const sh=a=>a.slice().sort(()=>Math.random()-.5),c=cr().length;
   if(K==='flame'){const n=Math.min(5,2+c);return{q:{a:NO+1,n,t:Array(n).fill(0),h:Array(N8).fill(0)}};}
   if(K==='feed'){const n=Math.min(5,2+c);let m='';for(let i=0;i<n;i++)m+=i<3?'':R(3);m=sh([0,1,2]).join('')+m;return{q:{a:NO+1,n,s:'0'.repeat(n),m,h:Array(N8).fill(0)}};}
   if(K==='pour'){const n=c<2?150:c<3?210:c<4?280:c<5?350:c<7?430:520;return{q:{a:NO+1,n,v:0,h:Array(N8).fill(0)}};}
   const up=sh(SRC.map((_,i)=>i).filter(i=>f(SRC[i][1]))),dn=sh(SRC.map((_,i)=>i).filter(i=>!f(SRC[i][1]))),p=[];for(let i=0;i<NN;i++){const a=i%2?up:dn,b=i%2?dn:up;p.push(a.length?a.pop():b.pop());}
   const all=NM.map((_,i)=>i),z=v=>all.map(()=>v),gn2=c<3?3:c<7?4:5;return{q:{a:NO+1,...K==='gather'?{n:gn2}:{},s:'0'.repeat(NN),h:z(-1),d:z(0),w:z(-1),p:sh(p),m:sh(all).slice(0,K==='gather'?gn2:NN).join('')}};},
  guide(a){const F=E.F,A=E.arukis(),h=mine();if(!q().a)return;a(C.hint+'を読む（読まなくても進める）',BOOK[0],BOOK[1],F.safe||done()>0||F.key);
   if(K==='flame'){a('板場の種火を取る（走ると消える）',SRC[0][0],SRC[0][1],F.key);for(let j=0;j<cnt();j++)a(room(DST[j])+'の灯籠を灯す'+(left(j)>0?'　残り'+left(j)+'秒':''),DST[j][0],DST[j][1],left(j)>0||F.key);}
   else if(K==='feed')for(let j=0;j<cnt();j++)a(room(DST[j])+'に「'+NM[want(j)]+'」を入れる',DST[j][0],DST[j][1],st(j)===2||F.key);
   else if(K==='pour'){a(C.from+'で'+C.lname+'を汲む（走るとこぼれる）',SRC[0][0],SRC[0][1],F.key);a(C.place+'に'+C.verb+'　'+done()+'/'+cnt(),DST[0][0],DST[0][1],F.key);}
   else for(let k=0;k<NN;k++){if(K==='gather'&&!q().m.includes(k))continue;const s=st(k),o=s===1?A.find(v=>v.id===cr()[q().h[k]]):0,p=s===2?DST[ONE?0:q().w[k]]:o?[o.p.x,o.p.z]:at(k),j=[...q().m].map(Number).indexOf(k);a(NM[k]+nn+(K==='order'?'（'+(j+1)+'番目）':'　→　'+(C.names?C.kids[j]+'の靴箱':room(DST[j])))+(s===1?'　運んでいる人':''),p[0],p[1],s===2||F.key);}
   a('配電盤で電源を入れる',E.BK[0],E.BK[1],F.power,F.key);void h;},
  targets(add){const F=E.F,h=mine(),_=0;add(BOOK[0],BOOK[1],C.book[1]+'を読む',()=>{E.act('q',0);const nm=E.noMi()&&clue.length;E.note(C.book[1],C.names||K==='feed'?table():nm?(ONE?ordTxt():table()):C.book[2],nm?'（ミハリがいないので、答えがここに書かれている）':C.book[3],1);});
   if(!F.power)add(E.BK[0],E.BK[1],'電源を入れる',()=>E.act('power',0));if(F.key)return;
   if(K==='flame'){if(h<0)add(SRC[0][0],SRC[0][1],'種火を取る',()=>{E.act('q',10);say('火を持った。走ったり隠れたりすると消える',4);});DST.slice(0,cnt()).forEach((p,j)=>{add(p[0],p[1],h>=0?'灯籠を灯す':left(j)>0?'灯籠（あと'+left(j)+'秒ほど）':'灯籠を調べる',()=>{if(h>=0)E.act('q',30+j);else say(left(j)>0?'灯っている。しばらくすると消えそうだ':'火が消えている。板場の種火がいる');});});return;}
   if(K==='pour'){SRC.forEach(p=>add(p[0],p[1],h<0?C.lname+'を汲む':C.lname+'を汲み直す',()=>{E.act('q',10);if(h<0)say('歩くだけでもこぼれる。走ると、もっとこぼれる',4);}));add(DST[0][0],DST[0][1],h>=0?C.lname+'を注ぐ':C.place+'を調べる',()=>{if(h>=0)E.act('q',30);else say('まだ足りない。'+C.from+'で汲んでくる　'+done()+'/'+cnt());});return;}
   if(K==='feed'){NM.forEach((n,k)=>add(SRC[k][0],SRC[k][1],n+(h>=0?'に持ち替える':'を持つ'),()=>E.act('q',10+k)));DST.slice(0,cnt()).forEach((p,j)=>{if(st(j)!==2)add(p[0],p[1],h>=0?NM[h]+'を入れる':'空の餌入れを調べる',()=>{if(h>=0)E.act('q',30+j);else say('空だ。2階の調餌室に、餌があるはず');});});return;}
   for(let k=0;k<NN;k++)if(st(k)===0){const p=at(k);const sw=K==='gather'&&h>=0;add(p[0],p[1],NM[k]+nn+(sw?'と持ち替える':'を拾う'),()=>{if(mine()>=0&&!sw){say('手がふさがっている。先に'+NM[mine()]+nn+'を納めよう');return;}E.act('q',10+k);if(C.slow)say('壊れやすい。走ると落としてしまう',3);});}
   (ONE?[DST[0]]:DST).forEach((p,j)=>{const w=ONE?-1:inSlot(j),lab=C.lab?C.lab:C.names?C.kids[j]+'の靴箱':K==='order'?'台':C.torso?'首のないマネキン':'台';
    if(h>=0&&w<0)add(p[0],p[1],lab+'に'+NM[h]+nn+'を'+C.verb,()=>E.act('q',30+j));
    else add(p[0],p[1],lab+'を調べる',()=>say(w>=0?NM[w]+'が納まっている':ONE?'あと'+(cnt()-cN())+'つ、足りない':E.noMi()&&!C.names?'小さな札に「'+NM[want(j)]+'」と書いてある':C.names?'「'+C.kids[j]+'」と書かれている。中は空だ':'ここに'+C.what+'を納めるらしい',4));});},
  act(k,i,id){const Q=q(),F=E.F,c=cr().indexOf(id);if(k!=='q'||c<0)return;if(i===0){F.safe=1;return;}if(F.key)return;const h=heldBy(c),me=E.arukis().find(o=>o.id===id);
   if(i>=10&&i<20){const j=i-10;if(K==='pour'){Q.h[c]=100;F.safe=1;E.hearNoise(...SRC[0].slice(0,2),6);return;}if(K==='flame'){Q.h[c]=1;F.safe=1;E.ev('aP',...SRC[0].slice(0,2));return;}if(K==='feed'){if(j<3)Q.h[c]=j+1;F.safe=1;return;}if(j<NN&&st(j)===0&&(h<0||K==='gather')){const p=at(j);if(h>=0)drop(h,p[0],p[1]);set(j,'1');Q.h[j]=c;F.safe=1;E.ev('aP',p[0],p[1]);if(C.beat)E.hearNoise(p[0],p[1],9);}return;}
   if(i>=30&&i<40){const j=i-30;if(h<0||j>=(ONE||K==='pour'?1:cnt()))return;const p=DST[j];
    if(K==='flame'){Q.t[j]=cr().length<2?300:cr().length<3?240:200;E.ev('aO',p[0],p[1]);E.hearNoise(p[0],p[1],6);if(Q.t.every(t=>t>0))fin(p[0],p[1]);return;}
    if(K==='pour'){const v=Q.h[c];Q.h[c]=0;Q.v=Math.min(Q.n,(Q.v||0)+v);E.ev('aO',p[0],p[1]);E.hearNoise(p[0],p[1],8);if(Q.v>=Q.n)fin(p[0],p[1]);return;}
    if(K==='feed'){if(st(j)===2)return;Q.h[c]=0;if(want(j)===h){set(j,'2');E.ev('aO',p[0],p[1]);E.hearNoise(p[0],p[1],10);if(cN()===cnt())fin(p[0],p[1]);}else{E.ev('aN',p[0],p[1]);E.hearNoise(p[0],p[1],18);}return;}
    const n0=cN(),ok=K==='gather'?Q.m.includes(h):K==='order'?+Q.m[n0]===h:inSlot(j)<0&&want(j)===h;if(!ok){if(!ONE&&inSlot(j)>=0)return;E.ev('aN',p[0],p[1]);E.hearNoise(p[0],p[1],18);if(K==='gather'){Q.d[h]=0;Q.h[h]=-1;set(h,'0');}return;}set(h,'2');Q.h[h]=-1;Q.w[h]=ONE?n0:j;E.ev('aO',p[0],p[1]);E.hearNoise(p[0],p[1],7);if(cN()===cnt())fin(p[0],p[1]);return;}
   void me;},
  tick(dt){const Q=q(),F=E.F;if(!Q.a)return;const A=E.arukis(),G1=E.W.G,ng=G1&&G1.n!==gn;
   if(!F.key){if(K==='flame'){for(let j=0;j<cnt();j++)if(Q.t[j]>0){const k='t'+j;lo[k]=(lo[k]||0)+dt;if(lo[k]>=1){lo[k]-=1;Q.t[j]-=1;if(Q.t[j]===0)E.ev('aX',DST[j][0],DST[j][1]);}}
     Q.h.forEach((v,c)=>{if(!v)return;const o=A.find(a=>a.id===cr()[c]);rn[c]=o&&E.runs(o)?(rn[c]||0)+dt:0;if(!o||o.p.hid||rn[c]>.35||ng&&G1.w===cr()[c]){Q.h[c]=0;rn[c]=0;if(o)E.ev('aX',o.p.x,o.p.z);}});}
    else if(K==='pour')Q.h.forEach((v,c)=>{if(!v)return;const o=A.find(a=>a.id===cr()[c]);if(!o||ng&&G1.w===cr()[c]){Q.h[c]=0;return;}lo[c]=(lo[c]||0)+dt*(E.runs(o)?3.2:!(o.p.still>0)?.9:.25);if(lo[c]>=1){lo[c]-=1;Q.h[c]=Math.max(0,v-1);}});
    else if(K==='feed')Q.h.forEach((v,c)=>{if(v&&!A.some(a=>a.id===cr()[c]))Q.h[c]=0;});
    else for(let k=0;k<NN;k++)if(st(k)!==1)hT[k]=0;else{const id=cr()[Q.h[k]],o=A.find(a=>a.id===id);if(ng&&G1.w===id){drop(k,G1.x,G1.z);continue;}if(!o){if((lo[k]=(lo[k]||0)+dt)>26){lo[k]=0;Q.d[k]=0;Q.h[k]=-1;set(k,'0');}continue;}lo[k]=0;if(E.W.wm&&(hT[k]=(hT[k]||0)+dt)>75){hT[k]=0;Q.d[k]=0;Q.h[k]=-1;set(k,'0');E.ev('slip',o.p.x,o.p.z);continue;}
     if(C.slow){rn[k]=E.runs(o)?(rn[k]||0)+dt:0;if(rn[k]>.5){rn[k]=0;drop(k,o.p.x,o.p.z);E.ev('aN',o.p.x,o.p.z);E.hearNoise(o.p.x,o.p.z,13);}}}
    if(C.beat&&(bt-=dt)<=0){bt=20+Math.random()*12;for(let k=0;k<NN;k++)if(st(k)===1){const o=A.find(a=>a.id===cr()[Q.h[k]]);if(o)E.hearNoise(o.p.x,o.p.z,9);}}}
   gn=G1?G1.n:0;if(F.power&&!F.open){if(op<=0)op=3.5;if((op-=dt)<=0){F.open=1;E.ev('open',E.EX,E.EZ);E.hearNoise(E.EX,E.EZ,11);}}},
  goal(){const F=E.F,h=E.view==='walk'?mine():-1,c=done()+'/'+need();if(F.power)return'出口へ向かう。まもなく開く';if(F.key)return E.T_.store+'の'+E.T_.power+'で電源を入れる';
   if(K==='flame')return h>=0?'火を消さないように歩いて、灯籠を灯す　'+c:F.safe?'板場の種火で、すべての灯籠を同時に灯す　'+c:C.hint+'を読む';
   if(K==='feed')return h>=0?NM[h]+'を、好む水槽の餌入れに入れる　'+c:F.safe?'2階の調餌室の餌を、水槽ごとに入れる　'+c+'（好みは当番表）':C.hint+'を読む';
   if(K==='pour')return h>=0?C.lname+'（残り'+q().h[cr().indexOf(E.ME())]+'）を、'+C.place+'へ運ぶ　'+c:F.safe||done()?C.from+'で'+C.lname+'を汲み、'+C.place+'に注ぐ　'+c:C.hint+'を読む';
   if(h>=0&&ONE&&C.lab)return NM[h]+nn+'を、'+(K==='order'?'正しい順番で':'本物なら')+C.place+'に'+C.verb+'　'+c;
   if(h>=0)return NM[h]+nn+'を、正しい'+(K==='order'?'順番で解剖室の台':C.names?'名前の靴箱':C.torso?'体':'台')+'へ運ぶ　'+c;if(F.safe||cN())return C.what+'を探して、'+C.place+'に'+C.verb+'　'+c+(E.noMi()||C.names?'':'（答えはカメラに映る）');return C.hint+'を読む';},
  frame(T,dt){const Q=q(),on=E.playing()&&!!Q.a,cam=E.view==='cam',me=cr().indexOf(E.EYE()),walk=E.view==='walk';furn.visible=F0.visible=on;
   const hold=(g,o,mineH,y=0)=>{const p=mineH?E.pl:o.p,s=Math.sin(p.yaw),c=Math.cos(p.yaw);g.visible=!p.hid;dim(g,mineH);if(mineH){g.position.set(p.x-s*.52+c*.23,1.08+y+.008*Math.sin(T*2.6),p.z-c*.52-s*.23);g.rotation.set(0,p.yaw+(C.torso?-.15:.2),0);}else{g.position.set(p.x-s*.3+c*.12,.98+y,p.z-c*.3-s*.12);g.rotation.set(0,p.yaw,0);}};
   STD.forEach((g,i)=>{g.visible=on&&(Q.p||[]).includes(i);});
   if(OBJ)G.forEach((g,k)=>{const s=on?st(k):-1;g.visible=on;if(!on)return;if(s===1){const c=Q.h[k],o=E.arukis().find(a=>a.id===cr()[c]);if(!o){g.visible=false;return;}hold(g,o,walk&&c===me);}
    else dim(g,false);if(s===1);else if(s===2){if(TB){const d=DST[0],n=Q.w[k],t=face(d),X=K==='order'?(n%2?.2:-.2):[-.24,.24,-.24,.24,0][n],Z=K==='order'?(n<2?-.16:.2):[-.22,-.22,.2,.2,0][n];g.position.set(d[0]+X*Math.cos(t)+Z*Math.sin(t),SLOTY,d[1]-X*Math.sin(t)+Z*Math.cos(t));g.rotation.set(0,t,0);return;}const j=K==='order'?0:Q.w[k],d=DST[j]||DST[0],n=K==='order'?[...Q.m].map(Number).indexOf(k):0;g.position.set(d[0]+(C.names?(d[2]||0)*.1:K==='order'?(n%2?.26:-.26):0),SLOTY,d[1]+(C.names?(d[3]||0)*.1:K==='order'?(n>>1?.72:.34):0));g.rotation.set(0,face(d),0);}
    else{const a=at(k),dr=(Q.d||[])[k];g.position.set(a[0],dr?0:.285,a[1]);g.rotation.set(0,C.shelf&&!dr?face(SRC[(Q.p||[])[k]]||[0,0,0,1]):k*1.9+(C.torso?Math.sin(T*.35+k)*.25:0),0);}});
   HB.forEach((g,c)=>{const v=on&&(Q.h||[])[c]||0,o=v?E.arukis().find(a=>a.id===cr()[c]):0;g.visible=!!o;if(!o)return;hold(g,o,walk&&c===me);if(g.v)g.v.forEach((x,k)=>x.visible=k===v-1);if(g.w){g.w.position.y=.03+.14*v/100;g.w.scale.setScalar(.8+.2*v/100);}if(g.fl){const s=1+.14*Math.sin(T*17+c)+.1*Math.sin(T*29);g.fl.scale.set(1,s,1);}});
   if(LV2){LV2.visible=on&&done()>0;LV2.position.y=.5+.03*done()/(cnt()||1);LV2.scale.setScalar(.6+.4*done()/(cnt()||1));}
   if(K==='feed')G.forEach((g,k)=>{g.visible=on;g.position.set(SRC[k][0],.45,SRC[k][1]);});
   LIT.forEach((g,j)=>{const t=on&&j<cnt()?(E.F.key?99:left(j)):0;g.visible=t>0;if(t>0){const s=(t<20?.6+.25*Math.sin(T*9):1)*(1+.06*Math.sin(T*13+j));g.scale.set(1,s,1);}});if(furn.fire){furn.fire.visible=on;furn.fire.scale.y=1+.12*Math.sin(T*12);}
   clue.forEach((b,j)=>{b.visible=on&&cam&&!E.F.key;if(!b.visible)return;b.draw(ONE?[...(q().m||'')].map(k=>NM[+k].replace(/(の館長|館長|の標本|のぬいぐるみ)$/,'')).join(K==='order'?'→':'・'):NM[want(j)]);b.rotation.y=Math.atan2(E.camPos.x-b.position.x,E.camPos.z-b.position.z);b.scale.setScalar(Math.max(1,Math.hypot(E.camPos.x-b.position.x,E.camPos.z-b.position.z)*(ONE?.36:.3)));if(E.flo(b.position.z)!==E.flo(E.camPos.z)||E.ROOMS[E.roomAt(b.position.x,b.position.z)]!==E.ROOMS[E.cam])b.visible=false;});label.forEach((b,j)=>{b.visible=on;if(on)b.draw(C.kids[j]);});void dt;}};};

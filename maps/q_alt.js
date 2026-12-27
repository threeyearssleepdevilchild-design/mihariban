// 2つ目の謎。どのマップも「物を運んで、正しい所に納める」が土台で、物とルールがマップごとに違う
//  match：4つの物を、それぞれ正しい台に納める　order：1つの台に、正しい順で納める
//  flame：火を運んで灯籠に灯す（走ると消える・灯は時間で消える）　feed：水槽ごとに、好む餌を入れる
export default E=>{const id=E.MAPID,spot=E.spot;const{THREE,ZO,R}=E,P=(c,o)=>E.mat(c,o),SP=(r,a=16,b=12)=>new THREE.SphereGeometry(r,a,b),CY=(a,b,h,n=18)=>new THREE.CylinderGeometry(a,b,h,n),BX=(a,b,c)=>new THREE.BoxGeometry(a,b,c);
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
  shoku=g=>{add(g,CY(.05,.06,.015,20),dk,0,.007,0);add(g,CY(.014,.016,.12,12),P(0xd8cdb4,{roughness:.5}),0,.07,0);g.fl=flame(g,.13);};
 // ----- マップごとの決めごと -----
 const CF={
  kominkan:{mode:'match',n:['握り飯','菊の花','湯のみ','風車'],mk:[rice,kiku,yunomi,kaza],src:['office','kitchen','entry','wc','mb','mu','ma','sto'],dst:['hall','wa','lib','gal'],altar:1,slow:1,cloth:0x7a1a1a,
   book:['entry','館長の走り書き','四つの部屋に、台を置いた。\n正しい供え物を納めるまで、\n誰も帰れない','どの台に何を供えるかは、監視カメラにだけ映る。運ぶあいだは走らないこと'],hint:'玄関ホールの走り書き',place:'4つの台',verb:'供える',what:'供え物',
   ev:['どこかで、手を合わせる音がした','供え物が納まった。鈴の音が鳴った','違う。台が、激しく鳴り出した','すべて供えられた。館内が静まり、倉庫の鍵が台に置かれている']},
  ryokan:{mode:'flame',src:['kitchen'],dst:['hall','take','office','doll','ume'],book:['entry','番頭の書き置き','板場の種火を運んで、\n灯籠をすべて、同時に灯すこと','走ると火は消える。灯した灯籠も、しばらくすると消えてしまう'],hint:'玄関の書き置き',place:'灯籠',what:'種火',
   ev:['種火を移した','灯籠に火が入った','火が消えた','すべての灯籠が灯った。配電室の鍵が、灯籠の下から出てきた']},
  hospital:{mode:'order',n:['心臓','肺','肝臓','目玉'],mk:[heart,lung,livr,eyes],src:['sin1','sin2','yaku','ope','ward','rei','boi','sen'],dst:['kai'],beat:1,
   book:['office','執刀医の覚え書き','取り出した順に、\n戻してやらなければならない','地下の解剖室の台へ、1つずつ。順番は、解剖室の監視カメラにだけ映る'],hint:'受付の覚え書き',place:'解剖室の台',verb:'戻す',what:'臓器の瓶',
   ev:['瓶の中で、何かが動いた','台の上の体が、小さく震えた','順番が違う。体が、大きくのけぞった','すべて戻った。閉じた手の中に、配電室の鍵があった']},
  school:{mode:'match',n:['3番の上履き','8番の上履き','14番の上履き','21番の上履き'],num:[3,8,14,21],kids:['あおい','けんた','みさき','ゆうと'],mk:[0,1,2,3].map(shoe),src:['hoken','c11','c12','lib','rika','c61','mu','zu','kasei'],dst:['entry','entry','entry','entry'],names:1,
   book:['office','学級名簿','','上履きには、出席番号だけが書いてある。昇降口の靴箱には、名前だけが書いてある'],hint:'職員室の学級名簿',place:'昇降口の靴箱',verb:'入れる',what:'上履き',
   ev:['廊下で、子どもの足音がした','靴箱に、上履きが戻った','違う子の靴箱だ。中から、扉を叩く音がする','「みんな、そろったね」　配電室の鍵が、靴箱の上に置かれている']},
  aqua:{mode:'feed',n:['小魚','むき身のエビ','海藻'],mk:[0,1,2].map(bait),src:['esa'],dst:['touch','deep','kura','ike','hyo'],
   book:['shiiku','給餌の当番表','','空腹のまま夜になると、水槽の外へ出てくる'],hint:'2階の飼育員室の当番表',place:'餌入れ',what:'餌',
   ev:['','水の中で、何かが餌に群がった','餌が違う。水面が、激しく跳ねた','すべての水槽が静かになった。配電室の鍵が、餌入れに引っかかっている']},
  depart:{mode:'match',n:['黒髪の首','長い髪の首','白髪の首','お団子の首'],mk:[0,1,2,3].map(head),src:['kaban','shoku','hannyu','shokudo','mane','gofuku','shichaku','omocha'],dst:['kutsu','kesho','fujin','saiji'],torso:1,beat:1,
   book:['annai','閉店後の申し送り','首のないマネキンが、\n4体、立っている','取れた首を探して、元の体に戻すこと。どの首が誰のものかは、監視カメラにだけ映る'],hint:'1階の案内所の申し送り',place:'首のないマネキン',verb:'戻す',what:'マネキンの首',
   ev:['手の中で、首が瞬きをした','首が、元の体に戻った','違う体だ。マネキンが、首を投げ返してきた','すべての首が戻った。マネキンの手に、配電室の鍵がある']}};
 const C=CF[id],K=C.mode,NM=C.n||[],sameD=K==='order'||C.names;
 // 置き場所は、部屋の空いている壁ぎわから自動で決める
 // 同じ材質どうしを1つにまとめて、描画を軽くする
 const mg=g=>{const by=new Map();for(const m of g.children.slice()){if(!m.isMesh)continue;m.updateMatrix();const k=m.material;if(!by.has(k))by.set(k,[]);by.get(k).push(m);}for(const[k,l]of by){if(l.length<2)continue;const p=[],n=[],u=[];for(const m of l){const q=(m.geometry.index?m.geometry.toNonIndexed():m.geometry.clone()).applyMatrix4(m.matrix);p.push(...q.attributes.position.array);n.push(...q.attributes.normal.array);u.push(...q.attributes.uv.array);g.remove(m);}const q=new THREE.BufferGeometry(),F=(a,w)=>new THREE.Float32BufferAttribute(a,w);q.setAttribute('position',F(p,3));q.setAttribute('normal',F(n,3));q.setAttribute('uv',F(u,2));const o=new THREE.Mesh(q,k);o.userData.keep=1;o.castShadow=o.receiveShadow=!k.isMeshBasicMaterial;g.add(o);}return g;};
 const DST=K==='order'?spot(C.dst[0],1,1,[],.38,.98):C.names?spot(C.dst[0],4,.62):C.dst.map(k=>spot(k,1)[0]),BOOK=spot(C.book[0],1,1.2,C.names?DST:[])[0],SRC=[];for(const k of C.src)SRC.push(...spot(k,K==='feed'?3:1,.75,DST.concat([BOOK])));
 const f=(z)=>E.flo(z),pw=P(0x3a2a1c);
 E.paper([BOOK[0],.62,BOOK[1]]);const furn=new THREE.Group();E.FL[1].add(furn);const F0=new THREE.Group();E.FL[0].add(F0);const FF=z=>E.flo(z)?furn:F0;const bk=(x,z,h,w=.34,m=pw)=>{const furn=FF(z);add(furn,BX(w,.04,w),m,x,h-.02,z);for(const a of[-1,1])for(const b of[-1,1])add(furn,BX(.035,h-.04,.035),m,x+a*(w/2-.03),(h-.04)/2,z+b*(w/2-.03));};bk(BOOK[0],BOOK[1],.615,.42);
 const face0=0,face=q=>Math.atan2(q[2]||0,q[3]||0);
 // 納める所
 const SLOTY=C.torso?1.27:C.names?.42:K==='order'?.83:K==='flame'?.5:.62,LIT=[];
 DST.forEach((q,j)=>{const[x,z]=q,furn=FF(z);
  if(C.altar){bk(x,z,.6,.5,P(0x2a1c14));add(furn,BX(.56,.012,.56),P(C.cloth),x,.606,z);for(const s of[-1,1]){add(furn,CY(.013,.02,.13,10),P(0xd8d0bc),x+s*.2,.67,z-.16);}}
  else if(C.names){add(furn,BX(.5,.78,.36),P(0x8c7a5c),x,.39,z);add(furn,BX(.42,.3,.3),dk,x+(q[2]||0)*.04,.55,z+(q[3]||0)*.04);add(furn,BX(.54,.03,.4),wood,x,.795,z);}
  else if(K==='order'&&!j){add(furn,BX(.7,.05,1.9),steel,x,.8,z);for(const a of[-1,1])for(const b of[-1,1])add(furn,BX(.04,.78,.04),steel,x+a*.3,.39,z+b*.85);const b=new THREE.Group();b.position.set(x,.9,z+.76);b.rotation.x=-Math.PI/2;furn.add(b);E.stIn(b,'mq0',0x8f8872);const hg=new THREE.Group();hg.position.set(0,1.36,.03);b.add(hg);E.stIn(hg,'hd',0x8f8872);add(furn,SP(.2,24,14),P(0x9c988a,{map:E.TX.cloth.map,roughness:.95}),x,.95,z+.02,1.35,.55,1.2);add(furn,BX(.12,.03,.3),flesh,x,1.02,z-.27);add(furn,SP(.05,12,8),liver,x+.01,1.03,z-.22,1,.6,1.6);}
  else if(C.torso){const b=new THREE.Group();b.position.set(x,0,z);b.rotation.y=face(q);furn.add(b);E.stIn(b,'mq'+j,0xcfc6b4);E.stIn(b,'md'+j,[0x8a3a40,0x3a4a70,0x70705c,0x54406a][j]);add(furn,CY(.2,.2,.02,24),steel,x,.01,z);}
  else if(K==='flame'){add(furn,CY(.2,.24,.12,6),P(0x55584f),x,.06,z);add(furn,CY(.07,.09,.34,8),P(0x5c605c),x,.29,z);add(furn,CY(.19,.12,.06,6),P(0x55584f),x,.48,z);for(let i=0;i<6;i++){const t=i/6*6.283+.52;add(furn,BX(.025,.24,.025),P(0x4c5048),x+Math.cos(t)*.14,.62,z+Math.sin(t)*.14);}add(furn,new THREE.ConeGeometry(.27,.16,6),P(0x4c5048),x,.82,z);const g=new THREE.Group();g.position.set(x,.52,z);E.scene.add(g);flame(g,0,2.2);const gl=add(g,CY(.11,.11,.2,6),new THREE.MeshBasicMaterial({color:0xffa040,transparent:true,opacity:.42,depthWrite:false}),0,.1,0);void gl;LIT.push(g);}
  else if(K==='feed'){add(furn,CY(.17,.14,.42,20),P(0x34505e,{metalness:.4,roughness:.4}),x,.21,z);add(furn,CY(.155,.155,.02,20),dk,x,.42,z);}});
 if(K==='flame'){const[x,z]=SRC[0];const furn2=furn;{const furn=FF(z);add(furn,BX(.62,.5,.62),P(0x4a4038),x,.25,z);add(furn,BX(.3,.2,.02),dk,x+(SRC[0][2]||0)*.31,.2,z+(SRC[0][3]||0)*.31,1,1,1,0,face(SRC[0]));}const g=new THREE.Group();g.position.set(x,.5,z);E.scene.add(g);for(const a of[-.12,.02,.13])flame(g,0,2.6+a*4).position.x=a;furn2.fire=g;}
 // 持っている物（1人1つ）と、置いてある物
 const N8=8,G=NM.map((_,k)=>{const g=new THREE.Group();C.mk[k](g);mg(g);E.scene.add(g);return g;}),dim=(g,on)=>{if(!!g.dm===on&&g.dc===g.children.length)return;g.dm=on;g.dc=g.children.length;g.traverse(m=>{if(!m.isMesh||m.material.isMeshBasicMaterial)return;if(!m.userData.own){m.userData.own=1;m.material=m.material.clone();m.userData.bc=m.material.color.clone();m.userData.br=[m.material.roughness,m.material.metalness];}m.material.color.copy(m.userData.bc).multiplyScalar(on?.3:1);m.material.roughness=on?1:m.userData.br[0];m.material.metalness=on?.88:m.userData.br[1];});},HB=K==='flame'||K==='feed'?Array.from({length:N8},()=>{const g=new THREE.Group();if(K==='flame')shoku(g);else{g.v=NM.map((_,k)=>{const q=new THREE.Group();C.mk[k](q);mg(q);g.add(q);return q;});}E.scene.add(g);g.visible=false;return g;}):[],
  STD=K==='match'||K==='order'?SRC.map(q=>{const g=new THREE.Group();add(g,BX(.3,.03,.3),pw,0,.27,0);for(const a of[-1,1])for(const b of[-1,1])add(g,BX(.03,.26,.03),pw,a*.12,.13,b*.12);mg(g);g.position.set(q[0],0,q[1]);E.scene.add(g);return g;}):[];
 if(K==='feed')SRC.forEach(q=>bk(q[0],q[1],.45,.36,steel));
mg(furn);mg(F0);{const a=K==='order'?[.38,.98]:C.names?[.25,.2]:K==='flame'?[.2,.2]:K==='feed'?[.15,.15]:C.torso?[.15,.12]:[.25,.25];for(const[x,z]of DST)E.solid(x,z,a[0],a[1]);if(K==='flame')E.solid(SRC[0][0],SRC[0][1],.3,.3);else if(K!=='feed')for(const[x,z]of SRC)E.solid(x,z,.12,.12);}
 // カメラにだけ映る答え
 const CL=q=>{const c=E.M.cams.find(v=>v.room===E.roomAt(q[0],q[1]));return c?[c.l[0],K==='order'?.6:.95,c.l[2]]:[q[0],1.6,q[1]];},clue=(C.names||K==='flame'||K==='feed')?[]:(K==='order'?[DST[0]]:DST).map((q,j)=>{const b=E.board(f(q[1]),K==='order'?1.9:1.3,K==='order'?.36:.45,...CL(q),0,(g,w,h,t)=>{g.fillStyle='rgba(6,4,4,.78)';g.fillRect(0,0,w,h);g.fillStyle='#f6f0da';g.textAlign='center';g.textBaseline='middle';let s=Math.min(h*.62,w*.92/t.length);g.font='900 '+s+'px "Hiragino Mincho ProN","Yu Mincho",serif';g.fillText(t,w/2,h*.53);});b.visible=false;Object.assign(b.material,{fog:false,depthTest:false,toneMapped:false});b.renderOrder=20;return b;});
 const label=C.names?DST.map((q,j)=>{const b=E.board(f(q[1]),.4,.15,q[0]+(q[2]||0)*.19,.72,q[1]+(q[3]||0)*.19,face(q),(g,w,h,t)=>{g.fillStyle='#8f8768';g.fillRect(0,0,w,h);g.fillStyle='#1c1812';g.textAlign='center';g.textBaseline='middle';g.font='700 '+h*.62+'px sans-serif';g.fillText(t,w/2,h*.54);},false);return b;}):[];
 // ----- 状態 -----  s:0置いてある 1持っている 2納めた　h:持っている人　p:置き場所の番号　d:落とした場所　w:納めた台　m:台jに合う物
 const cr=()=>E.W.crew||[],q=()=>E.Q,st=k=>+(q().s||'')[k],cnt=()=>K==='flame'||K==='feed'?(q().n||0):NM.length,cN=()=>[...(q().s||'')].filter(c=>c==='2').length,set=(k,v)=>{q().s=[...q().s].map((c,j)=>j===k?v:c).join('');},at=k=>(q().d||[])[k]||SRC[(q().p||[])[k]]||[0,0],
  heldBy=c=>K==='flame'?((q().h||[])[c]>0?0:-1):K==='feed'?(((q().h||[])[c]||0)-1):(q().h||[]).findIndex((h,k)=>h===c&&st(k)===1),mine=()=>{const c=cr().indexOf(E.ME());return c<0?-1:heldBy(c);},want=j=>+(q().m||'')[j],inSlot=j=>(q().w||[]).findIndex((w,k)=>w===j&&st(k)===2),left=j=>+(q().t||[])[j]||0,
  room=z=>(E.ROOMS[E.roomAt(z[0],z[1])]||{n:''}).n,done=()=>K==='flame'?(q().t||[]).filter(t=>t>0).length:cN(),need=()=>K==='flame'||K==='feed'?cnt():NM.length,say=E.say,[eP,eO,eN,eA]=C.ev;
 const fin=(x,z)=>{E.F.key=1;E.ev('aA',x,z);E.hearNoise(x,z,13);},drop=(k,x,z)=>{q().d[k]=[+x.toFixed(1),+z.toFixed(1)];q().h[k]=-1;set(k,'0');};let op=0,bt=15,gn=0,lo={},rn={},hT={};
 const ordTxt=()=>[...(q().m||'')].map(k=>NM[+k]).join('→'),table=()=>C.names?[0,1,2,3].map(k=>C.num[k]+'番　'+C.kids[+(q().m||'0123').indexOf(k)]).join('\n'):DST.slice(0,cnt()).map((d,j)=>room(d)+'　'+NM[want(j)]).join('\n');
 C.ev[3]=C.ev[3].replace(/配電室|倉庫/,E.T_.store);const eA2=C.ev[3];
 return{auto:1,alt:1,evs:{slip:{t:'持っていた物が、手から滑り落ちた',s:'creak',near:4},aP:{t:eP,s:'piano',near:9},aO:{t:eO,s:'unlock',near:14},aN:{t:eN,s:'neck'},aA:{t:eA2,s:'unlock'},aX:{t:K==='flame'?eN:'',s:'',near:7}},spots:{DST,BOOK,SRC},
  init(){op=0;bt=15;lo={};rn={};hT={};gn=0;const sh=a=>a.slice().sort(()=>Math.random()-.5),c=cr().length;
   if(K==='flame'){const n=Math.min(5,2+c);return{q:{a:1,n,t:Array(n).fill(0),h:Array(N8).fill(0)}};}
   if(K==='feed'){const n=Math.min(5,2+c);let m='';for(let i=0;i<n;i++)m+=i<3?'':R(3);m=sh([0,1,2]).join('')+m;return{q:{a:1,n,s:'0'.repeat(n),m,h:Array(N8).fill(0)}};}
   const up=sh(SRC.map((_,i)=>i).filter(i=>f(SRC[i][1]))),dn=sh(SRC.map((_,i)=>i).filter(i=>!f(SRC[i][1]))),p=[];for(let i=0;i<4;i++){const a=i%2?up:dn,b=i%2?dn:up;p.push(a.length?a.pop():b.pop());}
   return{q:{a:1,s:'0000',h:[-1,-1,-1,-1],d:[0,0,0,0],w:[-1,-1,-1,-1],p:sh(p),m:sh([0,1,2,3]).join('')}};},
  guide(a){const F=E.F,A=E.arukis(),h=mine();if(!q().a)return;a(C.hint+'を読む（読まなくても進める）',BOOK[0],BOOK[1],F.safe||done()>0||F.key);
   if(K==='flame'){a('板場の種火を取る（走ると消える）',SRC[0][0],SRC[0][1],F.key);for(let j=0;j<cnt();j++)a(room(DST[j])+'の灯籠を灯す'+(left(j)>0?'　残り'+left(j)+'秒':''),DST[j][0],DST[j][1],left(j)>0||F.key);}
   else if(K==='feed')for(let j=0;j<cnt();j++)a(room(DST[j])+'に「'+NM[want(j)]+'」を入れる',DST[j][0],DST[j][1],st(j)===2||F.key);
   else for(let k=0;k<4;k++){const s=st(k),o=s===1?A.find(v=>v.id===cr()[q().h[k]]):0,p=s===2?DST[sameD&&K==='order'?0:q().w[k]]:o?[o.p.x,o.p.z]:at(k),j=[...q().m].map(Number).indexOf(k);a(NM[k]+(K==='order'?'（'+(j+1)+'番目）':'　→　'+(C.names?C.kids[j]+'の靴箱':room(DST[j])))+(s===1?'　運んでいる人':''),p[0],p[1],s===2||F.key);}
   a('配電盤で電源を入れる',E.BK[0],E.BK[1],F.power,F.key);void h;},
  targets(add){const F=E.F,h=mine(),W=E.wolf&&E.wolf();add(BOOK[0],BOOK[1],C.book[1]+'を読む',()=>{E.act('q',0);const nm=E.noMi()&&clue.length;E.note(C.book[1],C.names||K==='feed'?table():nm?(K==='order'?ordTxt():table()):C.book[2],nm?'（ミハリがいないので、答えがここに書かれている）':C.book[3],1);});
   if(!F.power)add(E.BK[0],E.BK[1],'電源を入れる',()=>E.act('power',0));if(F.key)return;
   if(K==='flame'){if(h<0)add(SRC[0][0],SRC[0][1],'種火を取る',()=>{E.act('q',10);say('火を持った。走ったり隠れたりすると消える',4);});DST.slice(0,cnt()).forEach((p,j)=>{if(W&&left(j)>0&&h<0)add(p[0],p[1],'灯りを吹き消す（人狼）',()=>E.act('q',70+j));else add(p[0],p[1],h>=0?'灯籠を灯す':left(j)>0?'灯籠（あと'+left(j)+'秒ほど）':'灯籠を調べる',()=>{if(h>=0)E.act('q',30+j);else say(left(j)>0?'灯っている。しばらくすると消えそうだ':'火が消えている。板場の種火がいる');});});return;}
   if(K==='feed'){NM.forEach((n,k)=>add(SRC[k][0],SRC[k][1],n+(h>=0?'に持ち替える':'を持つ'),()=>E.act('q',10+k)));DST.slice(0,cnt()).forEach((p,j)=>{if(st(j)!==2)add(p[0],p[1],h>=0?NM[h]+'を入れる':'空の餌入れを調べる',()=>{if(h>=0)E.act('q',30+j);else say('空だ。2階の調餌室に、餌があるはず');});});return;}
   for(let k=0;k<4;k++)if(st(k)===0){const p=at(k);add(p[0],p[1],NM[k]+'を拾う',()=>{if(mine()>=0){say('手がふさがっている。先に'+NM[mine()]+'を納めよう');return;}E.act('q',10+k);if(C.slow)say('壊れやすい。走ると落としてしまう',3);});}
   (K==='order'?[DST[0]]:DST).forEach((p,j)=>{const w=K==='order'?-1:inSlot(j),lab=C.names?C.kids[j]+'の靴箱':K==='order'?'台':C.torso?'首のないマネキン':'台';
    if(h>=0&&w<0)add(p[0],p[1],lab+'に'+NM[h]+'を'+C.verb,()=>E.act('q',30+j));
    else if(W&&h<0&&(K==='order'?cN()>0:w>=0))add(p[0],p[1],(K==='order'?'最後に戻した瓶':NM[w])+'を持ち去る（人狼）',()=>E.act('q',50+j));
    else add(p[0],p[1],lab+'を調べる',()=>say(w>=0?NM[w]+'が納まっている':K==='order'?'あと'+(4-cN())+'つ、足りない':E.noMi()&&!C.names?'小さな札に「'+NM[want(j)]+'」と書いてある':C.names?'「'+C.kids[j]+'」と書かれている。中は空だ':'ここに'+C.what+'を納めるらしい',4));});},
  act(k,i,id){const Q=q(),F=E.F,c=cr().indexOf(id);if(k!=='q'||c<0)return;if(i===0){F.safe=1;return;}if(F.key)return;const h=heldBy(c),me=E.arukis().find(o=>o.id===id),wolf=E.isWolf&&E.isWolf(id);
   if(i>=10&&i<20){const j=i-10;if(K==='flame'){Q.h[c]=1;F.safe=1;E.ev('aP',...SRC[0].slice(0,2));return;}if(K==='feed'){if(j<3)Q.h[c]=j+1;F.safe=1;return;}if(j<4&&st(j)===0&&h<0){const p=at(j);set(j,'1');Q.h[j]=c;F.safe=1;E.ev('aP',p[0],p[1]);if(C.beat)E.hearNoise(p[0],p[1],9);}return;}
   if(i>=30&&i<40){const j=i-30;if(h<0||j>=(K==='order'?1:cnt()))return;const p=DST[j];
    if(K==='flame'){Q.t[j]=cr().length<2?300:cr().length<3?240:200;E.ev('aO',p[0],p[1]);E.hearNoise(p[0],p[1],6);if(Q.t.every(t=>t>0))fin(p[0],p[1]);return;}
    if(K==='feed'){if(st(j)===2)return;Q.h[c]=0;if(want(j)===h){set(j,'2');E.ev('aO',p[0],p[1]);E.hearNoise(p[0],p[1],10);if(cN()===cnt())fin(p[0],p[1]);}else{E.ev('aN',p[0],p[1]);E.hearNoise(p[0],p[1],18);}return;}
    const ok=K==='order'?+Q.m[cN()]===h:inSlot(j)<0&&want(j)===h;if(!ok){if(K!=='order'&&inSlot(j)>=0)return;E.ev('aN',p[0],p[1]);E.hearNoise(p[0],p[1],18);return;}set(h,'2');Q.h[h]=-1;Q.w[h]=K==='order'?0:j;E.ev('aO',p[0],p[1]);E.hearNoise(p[0],p[1],7);if(cN()===4)fin(p[0],p[1]);return;}
   if(i>=50&&i<60&&wolf&&h<0){const w=K==='order'?(cN()?+Q.m[cN()-1]:-1):inSlot(i-50);if(w<0)return;set(w,'1');Q.h[w]=c;Q.w[w]=-1;return;}
   if(i>=70&&i<80&&wolf&&K==='flame'&&left(i-70)>0)Q.t[i-70]=0;void me;},
  tick(dt){const Q=q(),F=E.F;if(!Q.a)return;const A=E.arukis(),G1=E.W.G,ng=G1&&G1.n!==gn;
   if(!F.key){if(K==='flame'){for(let j=0;j<cnt();j++)if(Q.t[j]>0){const k='t'+j;lo[k]=(lo[k]||0)+dt;if(lo[k]>=1){lo[k]-=1;Q.t[j]-=1;if(Q.t[j]===0)E.ev('aX',DST[j][0],DST[j][1]);}}
     Q.h.forEach((v,c)=>{if(!v)return;const o=A.find(a=>a.id===cr()[c]);rn[c]=o&&E.runs(o)?(rn[c]||0)+dt:0;if(!o||o.p.hid||rn[c]>.35||ng&&G1.w===cr()[c]){Q.h[c]=0;rn[c]=0;if(o)E.ev('aX',o.p.x,o.p.z);}});}
    else if(K==='feed')Q.h.forEach((v,c)=>{if(v&&!A.some(a=>a.id===cr()[c]))Q.h[c]=0;});
    else for(let k=0;k<4;k++)if(st(k)!==1)hT[k]=0;else{const id=cr()[Q.h[k]],o=A.find(a=>a.id===id);if(ng&&G1.w===id){drop(k,G1.x,G1.z);continue;}if(!o){if((lo[k]=(lo[k]||0)+dt)>26){lo[k]=0;Q.d[k]=0;Q.h[k]=-1;set(k,'0');}continue;}lo[k]=0;if(E.W.wm&&(hT[k]=(hT[k]||0)+dt)>75){hT[k]=0;drop(k,o.p.x,o.p.z);E.ev('slip',o.p.x,o.p.z);continue;}
     if(C.slow){rn[k]=E.runs(o)?(rn[k]||0)+dt:0;if(rn[k]>.5){rn[k]=0;drop(k,o.p.x,o.p.z);E.ev('aN',o.p.x,o.p.z);E.hearNoise(o.p.x,o.p.z,13);}}}
    if(C.beat&&(bt-=dt)<=0){bt=20+Math.random()*12;for(let k=0;k<4;k++)if(st(k)===1){const o=A.find(a=>a.id===cr()[Q.h[k]]);if(o)E.hearNoise(o.p.x,o.p.z,9);}}}
   gn=G1?G1.n:0;if(F.power&&!F.open){if(op<=0)op=3.5;if((op-=dt)<=0){F.open=1;E.ev('open',E.EX,E.EZ);E.hearNoise(E.EX,E.EZ,11);}}},
  goal(){const F=E.F,h=E.view==='walk'?mine():-1,c=done()+'/'+need();if(F.power)return'出口へ向かう。まもなく開く';if(F.key)return E.T_.store+'の'+E.T_.power+'で電源を入れる';
   if(K==='flame')return h>=0?'火を消さないように歩いて、灯籠を灯す　'+c:F.safe?'板場の種火で、すべての灯籠を同時に灯す　'+c:C.hint+'を読む';
   if(K==='feed')return h>=0?NM[h]+'を、好む水槽の餌入れに入れる　'+c:F.safe?'2階の調餌室の餌を、水槽ごとに入れる　'+c+'（好みは当番表）':C.hint+'を読む';
   if(h>=0)return NM[h]+'を、正しい'+(K==='order'?'順番で解剖室の台':C.names?'名前の靴箱':C.torso?'体':'台')+'へ運ぶ　'+c;if(F.safe||cN())return C.what+'を探して、'+C.place+'に'+C.verb+'　'+c+(E.noMi()||C.names?'':'（答えはカメラに映る）');return C.hint+'を読む';},
  frame(T,dt){const Q=q(),on=E.playing()&&!!Q.a,cam=E.view==='cam',me=cr().indexOf(E.EYE()),walk=E.view==='walk';furn.visible=F0.visible=on;
   const hold=(g,o,mineH,y=0)=>{const p=mineH?E.pl:o.p,s=Math.sin(p.yaw),c=Math.cos(p.yaw);g.visible=!p.hid;dim(g,mineH);if(mineH){g.position.set(p.x-s*.52+c*.23,1.08+y+.008*Math.sin(T*2.6),p.z-c*.52-s*.23);g.rotation.set(0,p.yaw+(C.torso?-.15:.2),0);}else{g.position.set(p.x-s*.3+c*.12,.98+y,p.z-c*.3-s*.12);g.rotation.set(0,p.yaw,0);}};
   STD.forEach((g,i)=>{g.visible=on&&(Q.p||[]).includes(i);});
   if(K==='match'||K==='order')G.forEach((g,k)=>{const s=on?st(k):-1;g.visible=on;if(!on)return;if(s===1){const c=Q.h[k],o=E.arukis().find(a=>a.id===cr()[c]);if(!o){g.visible=false;return;}hold(g,o,walk&&c===me);}
    else dim(g,false);if(s===1);else if(s===2){const j=K==='order'?0:Q.w[k],d=DST[j]||DST[0],n=K==='order'?[...Q.m].map(Number).indexOf(k):0;g.position.set(d[0]+(C.names?(d[2]||0)*.1:K==='order'?(n%2?.26:-.26):0),SLOTY,d[1]+(C.names?(d[3]||0)*.1:K==='order'?(n>>1?.72:.34):0));g.rotation.set(0,face(d),0);}
    else{const a=at(k),dr=(Q.d||[])[k];g.position.set(a[0],dr?0:.285,a[1]);g.rotation.set(0,k*1.9+(C.torso?Math.sin(T*.35+k)*.25:0),0);}});
   HB.forEach((g,c)=>{const v=on&&(Q.h||[])[c]||0,o=v?E.arukis().find(a=>a.id===cr()[c]):0;g.visible=!!o;if(!o)return;hold(g,o,walk&&c===me);if(g.v)g.v.forEach((x,k)=>x.visible=k===v-1);if(g.fl){const s=1+.14*Math.sin(T*17+c)+.1*Math.sin(T*29);g.fl.scale.set(1,s,1);}});
   if(K==='feed')G.forEach((g,k)=>{g.visible=on;g.position.set(SRC[k][0],.45,SRC[k][1]);});
   LIT.forEach((g,j)=>{const t=on&&j<cnt()?(E.F.key?99:left(j)):0;g.visible=t>0;if(t>0){const s=(t<20?.6+.25*Math.sin(T*9):1)*(1+.06*Math.sin(T*13+j));g.scale.set(1,s,1);}});if(furn.fire){furn.fire.visible=on;furn.fire.scale.y=1+.12*Math.sin(T*12);}
   clue.forEach((b,j)=>{b.visible=on&&cam&&!E.F.key;if(!b.visible)return;b.draw(K==='order'?ordTxt():NM[want(j)]);b.rotation.y=Math.atan2(E.camPos.x-b.position.x,E.camPos.z-b.position.z);b.scale.setScalar(Math.max(1,Math.hypot(E.camPos.x-b.position.x,E.camPos.z-b.position.z)*.24));if(E.flo(b.position.z)!==E.flo(E.camPos.z)||E.ROOMS[E.roomAt(b.position.x,b.position.z)]!==E.ROOMS[E.cam])b.visible=false;});label.forEach((b,j)=>{b.visible=on;if(on)b.draw(C.kids[j]);});void dt;}};};

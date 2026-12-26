// 小学校の謎：2階にだけ流れる校内放送を聞き、4つの部屋の音を同じ順に鳴らす。そのあと、離れた2つのレバーを同時に下ろす
// 放送で聞き取れない1音は、1年1組の黒板に書いてある（監視カメラにだけ映る）
export default E=>{const{THREE,ZO,R}=E,SN=['ポロン','チリン','ブー','ジリリ'],WH=['ピアノ','理科室のベル','体育館のブザー','保健室の電話'],DV=[[3.9,ZO+7.25],[10.5,ZO-4.2],[-4.2,-1.6],[8.9,6.7]],PA=[18.2,5.2],LB=[15.15,ZO-1.1],HINT=[20.6,.79,5.2];
 const st=E.mat(0x4c5553,{metalness:.5,roughness:.5}),rd=E.mat(0xb03a2e),go=E.mat(0xa07c34,{metalness:.6,roughness:.35});E.paper(HINT);
 E.mesh(1,new THREE.CylinderGeometry(.07,.07,.02,18),st,10.5,.9,ZO-4.2);E.mesh(1,new THREE.SphereGeometry(.06,18,10,0,7,0,1.6),go,10.5,.915,ZO-4.2);E.mesh(0,new THREE.BoxGeometry(.06,.36,.36),st,-4.11,1.35,-1.6);E.mesh(0,new THREE.CylinderGeometry(.09,.09,.06,18),rd,-4.16,1.35,-1.6,0,0,Math.PI/2);
 E.mesh(0,new THREE.BoxGeometry(.22,.4,.6),st,18.2,1.25,5.2);const lp=E.mesh(0,new THREE.SphereGeometry(.03,12,8),new THREE.MeshBasicMaterial({color:0x5a1512}),18.32,1.36,5.0);for(let i=0;i<4;i++)E.mesh(0,new THREE.BoxGeometry(.02,.05,.05),go,18.32,1.18,5.0+i*.12);
 const lev=(f,x,z,s)=>{E.mesh(f,new THREE.BoxGeometry(.1,.5,.3),st,x,1.25,z);const g=new THREE.Group();g.position.set(x+s*.06,1.25,z);E.FL[f].add(g);E.mesh(g,new THREE.BoxGeometry(.3,.05,.05),rd,s*.13,0,0);return g;},L1=lev(0,29.86,4.2,-1),L2=lev(1,15.12,ZO-1.1,1);const LA=[29.8,4.2];
 const bd=E.board(0,3.6,.95,3.5,1.55,-5.86,0,(g,w,h,t)=>{g.fillStyle='#e9efe6';g.font='900 74px "Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,w/2,h*.52,w*.94);});bd.visible=false;
 for(const x of[[4,ZO+.12],[20,ZO+.12]]){E.mesh(1,new THREE.BoxGeometry(.4,.26,.14),E.mat(0x6a5638),x[0],2.3,x[1]);}
 let wt=0,bn=-1,pq=null,op=0,tm={};const mult=()=>E.arukis().length>1;
 return{auto:1,evs:{k0:{t:'ポロン　…ピアノの音',s:'piano'},k1:{t:'チリン　…ベルの音',s:'bell'},k2:{t:'ブー　…ブザーの音',s:'ng'},k3:{t:'ジリリ　…電話の音',s:'ring'},bad:{t:'順番が違う。校内のどこかで、子どもが笑った',s:'neck'},good:{t:'4つの音がそろった。1階の機械室と、2階の準備室のレバーが動くようになった',s:'unlock'},lv:{t:'レバーが下りた。もう1か所も下ろす。急いで',s:'lever'},up:{t:'時間切れ。レバーが戻ってしまった',s:'lever'}},
  init(){const s=[R(4)];while(s.length<4){const v=R(4);if(v!==s[s.length-1])s.push(v);}wt=0;bn=-1;pq=null;return{q:{s:s.join(''),m:1+R(3),b:0,p:0,g:0,k:0,a:0,c:0}};},
  guide(a){const Q=E.Q,F=E.F;if(!Q.s)return;a('放送を流す（流さなくても進める）',PA[0],PA[1],F.card||Q.g||Q.k);[0,1,2,3].forEach(j=>{const i=+Q.s[j];a((j+1)+'番目の音：'+WH[i]+'（'+SN[i]+'）',DV[i][0],DV[i][1],Q.k||j<Q.g,j===Q.g);});a('主電源のレバーを下ろす（同時に）',LA[0],LA[1],F.power||Q.a,Q.k);a('補助電源のレバーを下ろす（同時に）',LB[0],LB[1],F.power||Q.c,Q.k);},
  targets(add){const Q=E.Q,F=E.F;add(HINT[0],HINT[2],'当番の日誌を読む',()=>{E.act('q',1);E.note('放送当番の日誌','放送と同じ順に\n4つの音を鳴らすこと','スピーカーが鳴るのは2階だけ。'+(E.noMi()?'':'聞こえない音は、1年1組の黒板に残っている。ただし、カメラ越しにしか見えない'),1);});
   if(!Q.k){add(PA[0]+.1,PA[1],Q.b?'放送を止める':'放送を流す',()=>E.act('q',10));const m=['ピアノを鳴らす','ベルを鳴らす','ブザーを押す','電話のベルを鳴らす'];DV.forEach((d,i)=>add(d[0],d[1],m[i],()=>E.act('q',20+i)));}
   else if(!F.power){const f=(n,on)=>on?'レバーは下りている':n;add(LA[0],LA[1],f('主電源のレバーを下ろす',Q.a),()=>E.act('q',30));add(LB[0],LB[1],f('補助電源のレバーを下ろす',Q.c),()=>E.act('q',31));}
   else;if(!Q.k)add(LB[0],LB[1],'レバーを動かす',()=>E.say('固くて動かない。先に、放送の音をそろえるらしい'));},
  act(k,i){const Q=E.Q,F=E.F;if(i===1){F.safe=1;return;}if(i===10&&!Q.k){Q.b=Q.b?0:1;wt=mult()?6:16;F.card=1;return;}
   if(i>=20&&i<24&&!Q.k){const n=i-20,d=DV[n];if(+Q.s[Q.g]===n){Q.g++;if(Q.g>=4){Q.k=1;Q.b=0;E.DL.key.locked=false;E.ev('good',...d);}else E.ev('k'+n,...d);E.hearNoise(...d,8);}else{E.ev(Q.g?'bad':'k'+n,...d);if(Q.g)E.hearNoise(...d,17);else{E.hearNoise(...d,8);}Q.g=0;}return;}
   if((i===30||i===31)&&Q.k&&!F.power){const t=mult()?9:75;if(i===30?Q.a:Q.c)return;Q[i===30?'a':'c']=1;tm[i===30?'a':'c']=t;const p=i===30?LA:LB;E.hearNoise(...p,7);if(Q.a&&Q.c){F.power=1;op=3.5;E.ev('power',...E.BK);E.hearNoise(...E.BK,22);}else E.ev('lv',...p);}},
  tick(dt){const Q=E.Q,F=E.F;if(Q.b&&!Q.k&&(wt-=dt)<=0){wt=22;Q.p++;E.hearNoise(14,ZO+1.5,12);}if(!F.power)for(const k of['a','c'])if(Q[k]&&(tm[k]=(tm[k]===undefined?9:tm[k])-dt)<=0){Q[k]=0;E.ev('up',...(k==='a'?LA:LB));}
   if(F.power&&!F.open){if(op<=0)op=.5;if((op-=dt)<=0){F.open=1;E.ev('open',E.EX,E.EZ);E.hearNoise(E.EX,E.EZ,11);}}},
  goal(up){const Q=E.Q,F=E.F;if(F.power)return'昇降口へ向かう。まもなく扉が開く';if(Q.k)return'機械室（1階）と準備室（2階）のレバーを、同時に下ろす'+(mult()?'。声を合わせて':'');if(Q.b||Q.g||F.card)return'放送と同じ順に、4つの音を鳴らす　'+Q.g+'/4'+(Q.b?(up?'　2階で放送を聞く':'　放送は2階にだけ流れている'):'　放送は職員室で流せる');if(F.safe)return'職員室の放送機で、放送を流す';return F.look?'電源を入れる方法を探す。職員室に日誌があるらしい':'昇降口の扉を調べる';},
  frame(T,dt){const Q=E.Q,on=E.playing();bd.visible=on&&E.view==='cam'&&!Q.k;if(on&&Q.s)bd.draw((+Q.m+1)+'番目は「'+SN[Q.s[Q.m]]+'」');lp.material.color.set(Q.b?0x4be08a:0x5a1512);L1.rotation.z=Q.a?-.6:.5;L2.rotation.z=Q.c?.6:-.5;
   if(!on){bn=-1;pq=null;return;}if(bn<0)bn=Q.p||0;if(Q.p!==bn){bn=Q.p;if(E.view==='walk'){if(E.flo(E.pl.z)===1)pq={i:-1,t:0};else E.say('上の階のスピーカーから、かすかに何かが流れている',3);}}
   if(pq&&(pq.t-=dt)<=0){pq.i++;if(pq.i>=4)pq=null;else{pq.t=1.7;const n=+Q.s[pq.i],miss=pq.i===+Q.m&&!E.noMi();E.say('♪ 放送 '+(pq.i+1)+'／4　'+(miss?'ザーッ……（雑音で聞き取れない）':SN[n]),1.9);if(miss)E.playS('creak1',.3,6);else if(n===1)E.bell(.09);else E.playS(['piano','','ng','ring'][n],.4,3);}}}};};

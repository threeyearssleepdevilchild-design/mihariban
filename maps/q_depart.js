// 百貨店の謎：館内に散らばった「迷子の忘れ物」を、手分けして案内所へ返す
// 忘れ物のそばには、カメラにだけ子どもの影が映る。全部返すと、配電室の鍵が置かれる
export default E=>{const{THREE,ZO,R}=E,IT=['赤い靴','麦わら帽子','うさぎの人形','黄色い風船','小さなかばん'],LIST=[36.4,1.06,3.35],RET=[33.6,3.35],
 // [x, z, 場所]。先の6つは1階、あとの6つは2階
 SP=[[13.2,4.6,'宝飾売場'],[8.6,-6.2,'食品売場'],[33.6,11.9,'靴売場'],[9.6,12.6,'化粧品売場'],[24.0,4.7,'食器売場'],[31.6,-7.6,'搬入口'],
     [9.5,ZO+2.7,'婦人服売場'],[29.9,ZO+1.0,'呉服売場'],[6.4,ZO+12.7,'おもちゃ売場'],[26.6,ZO+12.7,'催事場'],[10.0,ZO-8.4,'大食堂'],[24.4,ZO-7.6,'マネキン倉庫']];
 const m=(c,o)=>E.mat(c,o),red=m(0xa3161a,{roughness:.35}),straw=m(0xc2a058),wh=m(0xd8cfc0,{roughness:.95}),yel=m(0xd9b32a,{roughness:.3}),br=m(0x6a3a1e),blk=m(0x0c0b0b);
 const S=(r,a=16,b=12)=>new THREE.SphereGeometry(r,a,b),C=(a,b,h,n=18)=>new THREE.CylinderGeometry(a,b,h,n);
 const G=IT.map((n,k)=>{const g=new THREE.Group(),q=(ge,ma,x,y,z,rx=0,ry=0,rz=0,sx=1,sy=1,sz=1)=>E.mesh(g,ge,ma,x,y,z,rx,ry,rz).scale.set(sx,sy,sz);
  if(k===0)for(const s of[-1,1]){q(S(.055),red,s*.06,.035,.03*s,0,0,0,.8,.6,1.7);q(C(.012,.012,.1),red,s*.06,.065,.03*s-.02,0,0,Math.PI/2);}
  if(k===1){q(C(.2,.2,.012,28),straw,0,.02,0);q(S(.1),straw,0,.03,0,0,0,0,1,.95,1);q(C(.102,.104,.03,24),red,0,.05,0);}
  if(k===2){q(S(.075),wh,0,.08,0,0,0,0,1,1.15,.9);q(S(.06),wh,0,.2,.01);for(const s of[-1,1]){q(S(.022),wh,s*.03,.31,0,0,0,-s*.15,1,3,.6);q(S(.008,8,6),blk,s*.022,.21,.064);q(S(.028),wh,s*.05,.03,.06,0,0,0,1,.8,1.5);}}
  if(k===3){q(S(.15,22,16),yel,0,1.05,0,0,0,0,1,1.18,1);q(C(.0025,.0025,.9,5),wh,0,.45,0);q(C(.03,.035,.04),br,0,.02,0);}
  if(k===4){q(new THREE.BoxGeometry(.26,.17,.09),br,0,.09,0);q(new THREE.TorusGeometry(.06,.009,8,18,Math.PI),br,0,.175,0);q(new THREE.BoxGeometry(.03,.04,.1),yel,0,.11,0);}
  E.scene.add(g);return g;});
 // カメラにだけ映る、忘れ物の持ち主
 const kM=new THREE.MeshBasicMaterial({color:0x000000,transparent:true,opacity:.82,depthWrite:false}),eM=new THREE.MeshBasicMaterial({color:0xffffff}),KID=IT.map(()=>{const g=new THREE.Group();E.mesh(g,S(.13),kM,0,.98,0).scale.set(1,1.1,1);E.mesh(g,C(.09,.22,.55,14),kM,0,.6,0);for(const s of[-1,1]){E.mesh(g,C(.03,.03,.4,8),kM,s*.07,.2,0);E.mesh(g,C(.025,.025,.42,8),kM,s*.17,.62,0,0,0,s*.2);E.mesh(g,S(.014,8,6),eM,s*.045,1.0,.125);}E.scene.add(g);g.visible=false;return g;});
 E.paper(LIST);let op=0,tk=9,hT={};const cr=()=>E.W.crew||[],st=k=>+(E.Q.s||'')[k],n=()=>[...(E.Q.s||'')].filter(c=>c==='2').length,N=()=>(E.Q.s||'').length,mine=()=>{const i=cr().indexOf(E.ME());return(E.Q.h||[]).findIndex((h,k)=>h===i&&i>=0&&st(k)===1);},at=k=>(E.Q.d||[])[k]||SP[(E.Q.p||[])[k]]||[0,0];
 const set=(k,v)=>{E.Q.s=[...E.Q.s].map((c,j)=>j===k?v:c).join('');},drop=(k,x,z)=>{E.Q.d[k]=[+x.toFixed(1),+z.toFixed(1)];E.Q.h[k]=-1;set(k,0);};
 return{auto:1,carries:()=>(E.Q.p||[]).map((_,k)=>st(k)===1?[IT[k],cr()[(E.Q.h||[])[k]]]:0).filter(v=>v&&v[1]),evs:{slip:{t:'持っていた物が消えた。元の場所に戻ったようだ',s:'creak',near:4},pick:{t:'どこかで、子どもの笑い声がした',s:'piano'},back:{t:'忘れ物が、案内所へ返された',s:'unlock'},all:{t:'館内放送「お忘れ物は、すべて、お返しいただきました」　配電室の鍵が置かれている',s:'unlock'},giggle:{t:'',s:''}},
  init(){const c=Math.min(5,Math.max(3,cr().length+1)),a=[0,1,2,3,4,5].sort(()=>Math.random()-.5),b=[6,7,8,9,10,11].sort(()=>Math.random()-.5),p=[];for(let i=0;i<c;i++)p.push(i%2?a.pop():b.pop());op=0;tk=9;hT={};return{q:{p,s:'0'.repeat(c),h:p.map(()=>-1),d:p.map(()=>0)}};},
  guide(a){const F=E.F,A=E.arukis();let c=0;for(let k=0;k<N();k++){const s=st(k),o=s===1?A.find(v=>v.id===cr()[E.Q.h[k]]):0,q=o?[o.p.x,o.p.z]:at(k);if(s===1)c=1;a(IT[k]+(s===1?'を案内所へ返す（持っている人）':'を拾う'),q[0],q[1],s===2||F.key);}a('案内所の窓口に返す　'+n()+'/'+N(),RET[0],RET[1],F.key,c);a('配電盤で電源を入れる',E.BK[0],E.BK[1],F.power,F.key);},
  targets(add){const Q=E.Q,F=E.F,me=mine();add(LIST[0],LIST[2],'忘れ物の届け出を読む',()=>{E.act('q',0);E.note('忘れ物の届け出',(Q.p||[]).map((s,k)=>IT[k]+(st(k)===2?'　済':E.noMi()?'　'+SP[s][2]:'')).join('\n'),E.noMi()?'案内所の窓口へ、1つずつ返してください':'なくした場所は書かれていない。カメラに、持ち主の影が映るらしい',1);});
   if(me>=0)add(RET[0],RET[1],IT[me]+'を窓口に返す',()=>E.act('q',1));
   (Q.p||[]).forEach((_,k)=>{if(st(k)===0&&!F.key){const q=at(k);add(q[0],q[1],IT[k]+'を拾う',()=>{if(mine()>=0){E.say('手がふさがっている。先に'+IT[mine()]+'を返そう');return;}E.act('q',10+k);});}});
   if(!F.power)add(E.BK[0],E.BK[1],'電源を入れる',()=>E.act('power',0));},
  act(k,i,id){const Q=E.Q,F=E.F,c=cr().indexOf(id);if(c<0)return;if(i===0){F.safe=1;return;}
   const has=Q.h.findIndex((h,j)=>h===c&&st(j)===1);if(i===1){if(has<0)return;set(has,2);Q.h[has]=-1;F.safe=1;if(n()===N()){F.key=1;E.ev('all',...RET);E.hearNoise(RET[0],RET[1],14);}else{E.ev('back',...RET);E.hearNoise(RET[0],RET[1],8);}return;}
   const j=i-10;if(j>=0&&j<N()&&st(j)===0&&has<0){const q=at(j);set(j,1);Q.h[j]=c;F.safe=1;E.ev('pick',q[0],q[1]);E.hearNoise(q[0],q[1],11);}},
  tick(dt){const Q=E.Q,F=E.F;if(!Q.p)return;const A=E.arukis();
   // 持ったまま捕まると、その場に落とす。持ち歩いていると、ときどき笑い声がして居場所が漏れる
   for(let k=0;k<N();k++)if(st(k)===1){const id=cr()[Q.h[k]],o=A.find(a=>a.id===id),g=E.W.G;if(g&&g.w===id&&g.n!==this.gn){drop(k,g.x,g.z);continue;}if(!o){if((this.lo=(this.lo||0)+dt)>26){this.lo=0;Q.d[k]=0;Q.h[k]=-1;set(k,0);}continue;}this.lo=0;if(E.W.wm&&(hT[k]=(hT[k]||0)+dt)>75){hT[k]=0;Q.d[k]=0;Q.h[k]=-1;set(k,0);E.ev('slip',o.p.x,o.p.z);}}else hT[k]=0;
   this.gn=E.W.G?E.W.G.n:0;
   if((tk-=dt)<=0){tk=22+Math.random()*12;for(let k=0;k<N();k++)if(st(k)===1){const o=A.find(a=>a.id===cr()[Q.h[k]]);if(o)E.hearNoise(o.p.x,o.p.z,9);}}
   if(F.power&&!F.open){if(op<=0)op=3.5;if((op-=dt)<=0){F.open=1;E.ev('open',E.EX,E.EZ);E.hearNoise(E.EX,E.EZ,11);}}},
  goal(){const F=E.F,me=mine();if(F.power)return'正面ホールへ向かう。まもなく扉が開く';if(F.key)return'配電室の配電盤で電源を入れる';if(me>=0)return IT[me]+'を、1階の案内所へ返す　'+n()+'/'+N();if(F.safe)return'迷子の忘れ物を探して、1階の案内所へ返す　'+n()+'/'+N()+(E.noMi()?'':'（持ち主の影がカメラに映る）');return F.look?'電源を入れる方法を探す。1階の案内所に、何か届いているらしい':'正面玄関の扉を調べる';},
  frame(T,dt){const on=E.playing()&&!!E.Q.p,i=cr().indexOf(E.ME()),cam=E.view==='cam';G.forEach((g,k)=>{const has=on&&k<N(),s=has?st(k):2,q=has?at(k):[0,0];g.visible=has&&s!==1;if(s===2){g.position.set(32.6+k*.42,.98,2.75);g.rotation.y=k*.7;}else{g.position.set(q[0],0,q[1]);g.rotation.y=k*2;}if(k===3)g.rotation.z=.05*Math.sin(T*.9);
    const m=KID[k];m.visible=has&&cam&&s===0;if(m.visible){m.position.set(q[0]+.34,0,q[1]+.12);m.rotation.y=Math.atan2(E.camPos.x-m.position.x,E.camPos.z-m.position.z);m.children[0].rotation.z=.25*Math.sin(T*.4+k);}});
   // 運んでいる本人の手元と、仲間から見た手元
   for(let k=0;k<N()&&on;k++)if(st(k)===1){const h=E.Q.h[k],g=G[k];if(h===i&&E.view==='walk'){const p=E.pl,s=Math.sin(p.yaw),c=Math.cos(p.yaw);g.visible=!p.hid;g.position.set(p.x-s*.5+c*.24,k===3?.45:1.12,p.z-c*.5-s*.24);g.rotation.y=p.yaw;}else{const o=E.arukis().find(a=>cr()[h]===a.id);if(o){g.visible=!o.p.hid;g.position.set(o.p.x+.25,k===3?.7:.9,o.p.z);}}}
   if(on&&i>=0&&mine()>=0&&(this.gg=(this.gg||12)-dt)<=0){this.gg=18+Math.random()*14;E.bell(.25);}}};};

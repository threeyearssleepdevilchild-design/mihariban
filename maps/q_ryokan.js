// 旅館の謎：消えた4体の人形を探し、正しい順に並べ直す
// 順番は監視カメラにだけ映る。出口の番号は、人形の足の裏に1桁ずつ書いてある
export default E=>{const{THREE,ZO,R,F0}=E,NAME=['傘の人形','鞠の人形','扇の人形','鈴の人形'],SLOT=[2.36,1.54,.72,-.1].map(x=>[x,ZO+2.55]),HINT=[15.4,.335,5.75],
 SP=[[4.9,.35,1.9],[-1.2,.24,-4.75],[18.8,.92,-3.4],[16.2,.57,-8.2],[20.6,.92,-3.6],[7.55,.0,-1.2],[8.5,.34,ZO-3.3],[13.8,.34,ZO-3.2],[8.1,.34,ZO+3.8],[15.2,.52,ZO+5.55],[19.9,.52,ZO+2.4],[.9,1.36,ZO-6.2],[17.2,0,ZO+5.5],[10.4,0,-6.2]];
 const icon=(g,k,x,y,s,c)=>{g.save();g.translate(x,y);g.scale(s/100,s/100);g.strokeStyle=g.fillStyle=c;g.lineWidth=9;g.lineCap='round';g.beginPath();
  if(k===0){g.arc(0,0,44,Math.PI,0);for(let i=0;i<4;i++)g.arc(33-i*22,0,11,0,Math.PI,true);g.fill();g.beginPath();g.moveTo(0,-4);g.lineTo(0,42);g.arc(10,42,10,Math.PI,0,true);g.stroke();}
  if(k===1){g.arc(0,0,40,0,7);g.stroke();g.beginPath();g.ellipse(0,0,16,40,0,0,7);g.moveTo(-40,0);g.lineTo(40,0);g.stroke();}
  if(k===2){g.moveTo(0,40);g.arc(0,40,82,-Math.PI*.8,-Math.PI*.2);g.closePath();g.stroke();for(let i=1;i<4;i++){const a=-Math.PI*(.8-.15*i);g.beginPath();g.moveTo(0,40);g.lineTo(Math.cos(a)*82,40+Math.sin(a)*82);g.stroke();}}
  if(k===3){g.arc(0,2,34,0,7);g.fill();g.beginPath();g.moveTo(0,-32);g.lineTo(0,-46);g.stroke();g.globalCompositeOperation='destination-out';g.beginPath();g.moveTo(-22,14);g.lineTo(22,14);g.stroke();}g.restore();};
 const mk=k=>{const G=new THREE.Group(),kM=E.mat([0x5a0e12,0x1c2740,0x4c340e,0x28341d][k]),po=E.mat(0x8f897c,{roughness:.4}),bk=E.mat(0x0c0b0b,{roughness:.35}),go=E.mat(0xa07c34,{roughness:.35,metalness:.6}),m=(g,mt,x,y,z,a,b,c)=>E.mesh(G,g,mt,x,y,z,a,b,c);
  E.stIn(G,'dhb',0xffffff,.33);E.stIn(G,'dhk',[0x9a2024,0x3a4e78,0xa87028,0x4e6238][k],.33);
  if(k===0){m(new THREE.ConeGeometry(.17,.08,12,1,true),E.mat(0x9a2a20,{side:2}),.1,.47,.02,0,0,-.3);m(new THREE.CylinderGeometry(.005,.005,.3,6),bk,.12,.34,.04,0,0,-.3);}if(k===1)m(new THREE.SphereGeometry(.055,16,12),E.mat(0xc9503a),0,.16,.13);if(k===2)m(new THREE.CircleGeometry(.12,14,.5,2.1),E.mat(0xc9b06a,{side:2}),0,.13,.125);if(k===3)m(new THREE.SphereGeometry(.04,14,10),go,.1,.2,.09);return G;};
 const D=[0,1,2,3].map(mk);for(const g of D)E.scene.add(g);E.paper(HINT);
 const br=E.board(1,3.3,.62,1.13,1.12,ZO+2.86,Math.PI,(g,w,h,o)=>{g.fillStyle='rgba(8,6,6,.8)';g.fillRect(0,0,w,h);[...o].forEach((k,i)=>icon(g,+k,w*(.125+.25*i),h*.5,h*.72,'#f4f0dc'));});br.visible=false;
 const st=()=>(E.Q.d||'').split(','),me=()=>E.W.crew.indexOf(E.ME()),held=i=>st().findIndex(v=>v==='h'+i);
 const put=(i,v)=>{const a=st();a[i]=v;E.Q.d=a.join();},pos=id=>{const o=E.arukis().find(q=>q.id===id);return o?[o.p.x,o.p.z]:[1,ZO];};let lost={};
 return{evs:{doll:{t:'人形がひとつ、段に戻された',s:'unlock',near:9},bad:{t:'並びが違う。人形たちが、一斉に笑った',s:'neck'},good:{t:'人形たちが静かになった。段の裏から、配電室の鍵が出てきた',s:'unlock'}},
  init(){const p=SP.map((v,i)=>i).sort(()=>Math.random()-.5),up=p.filter(i=>E.flo(SP[i][2])),dn=p.filter(i=>!E.flo(SP[i][2])),o=[0,1,2,3].sort(()=>Math.random()-.5),n=o.map(()=>1+R(9));lost={};
   return{q:{d:[dn[0],dn[1],up[0],up[1]].sort(()=>Math.random()-.5).map(i=>'s'+i).join(),o:o.join(''),n:n.join('')},code:+o.map(k=>n[k]).join('')};},
  guide(a){const F=E.F,v=st();if(v.length<4)return;v.forEach((w,k)=>{const j=[...E.Q.o].map(Number).indexOf(k),h=w[0]==='h'?E.arukis().find(o=>o.i===+w.slice(1)):0,ok=w==='p'+j;if(w[0]==='s')a(NAME[k]+'を拾う（左から'+(j+1)+'番目へ）',SP[+w.slice(1)][0],SP[+w.slice(1)][2],F.key);else a(NAME[k]+'を、左から'+(j+1)+'番目に置く'+(h?'（持っている人）':''),h?h.p.x:SLOT[j][0],h?h.p.z:SLOT[j][1],ok||F.key);});a('配電盤で電源を入れる',E.BK[0],E.BK[1],F.power,F.key);},
  targets(add){const a=st(),i=me(),h=held(i),F=E.F;
   add(HINT[0],HINT[2],'帳面を読む',()=>E.act('q',900)||E.note('帳場の帳面',E.noMi()?[...E.Q.o].map((k,j)=>(j+1)+'．'+NAME[k]).join('\n'):'人形が4体、\nひとりでに出歩いている','人形の間の段に、左から正しい順に戻すこと。'+(E.noMi()?'':'並びは、監視カメラにだけ映る'),1));
   a.forEach((v,k)=>{if(v[0]==='s'){const q=SP[+v.slice(1)];add(q[0],q[2],NAME[k]+'を拾う',()=>{if(h>=0){E.say('両手がふさがっている。先に'+NAME[h]+'を戻す');return;}E.act('q',k);E.note(NAME[k],E.Q.n[k],'足の裏に、数字がひとつ書いてある');});}});
   SLOT.forEach((q,j)=>{const w=a.indexOf('p'+j);if(w>=0){if(!F.key&&h<0)add(q[0],q[1]-.1,NAME[w]+'を手に取る',()=>{E.act('q',w);E.note(NAME[w],E.Q.n[w],'足の裏に、数字がひとつ書いてある');},1.5);else if(h>=0&&!F.key)add(q[0],q[1]-.1,NAME[w]+'と入れ替える',()=>{E.act('q',100+j);E.note(NAME[w],E.Q.n[w],'足の裏に、数字がひとつ書いてある');},1.5);else add(q[0],q[1]-.1,NAME[w]+'の足の裏を見る',()=>E.note(NAME[w],E.Q.n[w],'左から'+(j+1)+'番目'),1.5);}else if(h>=0)add(q[0],q[1]-.1,'左から'+(j+1)+'番目に'+NAME[h]+'を置く',()=>E.act('q',100+j),1.5);});
   if(!F.power)add(E.BK[0],E.BK[1],'電源を入れる',()=>E.act('power',0));},
  act(k,i,id){const c=E.W.crew.indexOf(id),a=st(),F=E.F;if(i===900||k!=='q'){F.safe=1;return;}if(F.key)return;
   if(i<4){if(held(c)<0&&(a[i][0]==='s'||a[i][0]==='p')){put(i,'h'+c);F.card=1;}}
   else if(i>=100&&i<104){const h=held(c);if(h<0)return;const w=a.indexOf('p'+(i-100));if(w>=0)put(w,'h'+c);put(h,'p'+(i-100));const b=st(),[x,z]=SLOT[i-100];if(b.every(v=>v[0]==='p')){if([0,1,2,3].every(j=>b[+E.Q.o[j]]==='p'+j)){F.key=1;E.ev('good',x,z);}else{E.ev('bad',x,z);E.hearNoise(x,z,17);}}else E.ev('doll',x,z);}},
  tick(){// 運んでいる人が脱落したり抜けたりしたら、人形は元の場所のどこかへ戻る
   const a=st(),act=E.arukis();a.forEach((v,k)=>{if(v[0]!=='h')return;const o=act.find(q=>q.i===+v.slice(1));if(o){lost[k]=0;return;}if((lost[k]=(lost[k]||0)+1)>40){lost[k]=0;const f=SP.map((q,i)=>i).filter(i=>!a.includes('s'+i));put(k,'s'+f[R(f.length)]);}});},
  goal(){const F=E.F,a=st(),n=a.filter(v=>v[0]==='p').length,h=held(me());if(F.power)return'玄関の電子錠に、人形の数字を左から順に入れる';if(F.key)return'配電室の配電盤で電源を入れる';if(h>=0&&E.view==='walk')return NAME[h]+'を、2階の「人形の間」の段へ運ぶ';if(F.card||F.safe||n)return'消えた人形を探して、人形の間に正しい順で並べる　'+n+'/4'+(E.noMi()?'':'（順番はカメラに映る）');return F.look?'電源を入れる方法を探す。帳場に帳面があるらしい':'玄関の引き戸を調べる';},
  frame(T){const on=E.playing(),a=st();br.visible=on&&E.view==='cam'&&!E.F.key;if(on&&E.Q.o)br.draw(E.Q.o);const cy=E.pl.yaw;
   D.forEach((g,k)=>{const v=a[k]||'';g.visible=on&&!!v;if(!g.visible)return;g.scale.setScalar(1);{const c=E.arukis().find(q=>q.i===+v.slice(1)),dm=v[0]==='h'&&c&&c.id===E.EYE()&&E.view==='walk'?.22:1;if(g.dm!==dm){g.dm=dm;g.traverse(m=>{if(m.isMesh){m.userData.c0=m.userData.c0||m.material.color.clone();m.material.color.copy(m.userData.c0).multiplyScalar(dm);}});}}if(v[0]==='s'){const q=SP[+v.slice(1)];g.position.set(...q);g.rotation.set(0,k*2.1+q[0],0);}else if(v[0]==='p'){const q=SLOT[+v.slice(1)];g.position.set(q[0],.52,q[1]);g.rotation.set(0,Math.PI,0);}
    else{const o=E.arukis().find(q=>q.i===+v.slice(1));if(!o){g.visible=false;return;}const mine=o.id===E.EYE()&&E.view==='walk',yw=o.p.yaw,f=[-Math.sin(yw),-Math.cos(yw)],s=[Math.cos(yw),-Math.sin(yw)],d=mine?.6:.32,e=mine?(innerWidth<innerHeight?.15:.33):0;g.position.set(o.p.x+f[0]*d+s[0]*e,mine?.98+.01*Math.sin(T*3):.95,o.p.z+f[1]*d+s[1]*e);g.rotation.set(0,yw+(mine?.35:Math.PI),0);if(mine)g.scale.setScalar(.62);if(mine&&o.p.hid)g.visible=false;}
    const c=E.view==='god'?-1:0;void c;});}};};

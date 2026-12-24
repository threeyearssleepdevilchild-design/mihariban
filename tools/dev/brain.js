// ===== 当たり判定と見通し =====
const doorsF=[0,1].map(f=>DOORS.filter(d=>flo(d.z)===f));
const blocks=f=>solids[f].concat(doorsF[f].filter(d=>!d.open).map(d=>d.box),shut[f]>0?[SHBOX[f]]:[]);
const WALLS=f=>thin[f].concat(doorsF[f].filter(d=>!d.open).map(d=>d.box),shut[f]>0?[SHBOX[f]]:[]);
function collide(o,r){for(const b of blocks(flo(o.z))){const cx=clamp(o.x,b[0],b[2]),cz=clamp(o.z,b[1],b[3]),dx=o.x-cx,dz=o.z-cz,d=Math.hypot(dx,dz);if(d>=r)continue;if(d>1e-5){o.x=cx+dx/d*r;o.z=cz+dz/d*r;}else{const e=[o.x-b[0],b[2]-o.x,o.z-b[1],b[3]-o.z],i=e.indexOf(Math.min(...e));if(i===0)o.x=b[0]-r;if(i===1)o.x=b[2]+r;if(i===2)o.z=b[1]-r;if(i===3)o.z=b[3]+r;}}}
function clear(x1,z1,x2,z2,stop=0){if(flo(z1)!==flo(z2))return false;const L=Math.hypot(x2-x1,z2-z1),n=Math.ceil((L-stop)/0.1),X0=Math.min(x1,x2),X1=Math.max(x1,x2),Z0=Math.min(z1,z2),Z1=Math.max(z1,z2),w=WALLS(flo(z1)).filter(b=>b[2]>X0&&b[0]<X1&&b[3]>Z0&&b[1]<Z1);if(!w.length)return true;for(let i=1;i<n;i++){const k=i*0.1/L,x=x1+(x2-x1)*k,z=z1+(z2-z1)*k;for(const b of w)if(x>b[0]&&x<b[2]&&z>b[1]&&z<b[3])return false;}return true;}

// ===== ヒトミシリの頭脳 =====
// 音は「だいたいの場所」しか分からない。遠いほどズレる。階が違うと届きにくい
function hearNoise(x,z,r){const other=flo(x!==undefined?z:0)!==flo(mo.z);const d=other?Math.abs(mo.x-x)*.5+11:Math.hypot(mo.x-x,mo.z-z);if(mo.mode==='chase'||d>r||mo.mode==='wait'&&mo.hold>0)return;const e=Math.min(3,d*0.15),q=ROOMS[roomAt(x,z)].r;mo.mode='search';mo.look=0;mo.t=0;mo.balk=0;mo.tx=clamp(x+(Math.random()-.5)*2*e,q[0]+0.4,q[2]-0.4);mo.tz=clamp(z+(Math.random()-.5)*2*e,q[1]+0.4,q[3]-0.4);}
const sideX=x=>x<SX?-1:1;
// 部屋から部屋への道順。返すのは「次に通る扉」か「次に使う階段・はしご」
function route(from,to){if(from===to)return null;const prev={[from]:0},q=[from];while(q.length){const k=q.shift();const nb=[];for(const d of DOORS)if(!d.locked){const h=hub(d.room);if(d.room===k)nb.push([h,{d}]);else if(h===k)nb.push([d.room,{d}]);}
  LINKS.forEach((l,i)=>{if(i===1&&!F.lad)return;if(l.a===k)nb.push([l.b,{l,x:l.ax,z:l.az,tx:l.bx,tz:l.bz}]);if(l.b===k)nb.push([l.a,{l,x:l.bx,z:l.bz,tx:l.ax,tz:l.az}]);});
  for(const[n,via]of nb)if(!(n in prev)){prev[n]={k,via};if(n===to){let c=n;while(prev[c].k!==from)c=prev[c].k;return prev[c].via;}q.push(n);}}return undefined;}
// 巡回：プレイヤーの居場所は一切見ない。さっき行った部屋、明るい部屋、シャッターの向こうは避ける。ときどき別の階へ行く
function roam(){const here=roomAt(mo.x,mo.z),f=flo(mo.z),hb=hub(here),my=sideX(mo.x),sh=shut[f]>0;const near=k=>/^corr/.test(k)?k===hb:!sh||sideX(DR[k].x)===my;
 let ks=Object.keys(ROOMS).filter(k=>k!==here&&!lights[k]&&(flo(ROOMS[k].r[1])===f?near(k):!sh||my>0)&&route(here,k));if(!mo.flee&&lights[hb]&&here!==hb)ks=[];
 const same=ks.filter(k=>flo(ROOMS[k].r[1])===f),oth=ks.filter(k=>flo(ROOMS[k].r[1])!==f&&!/^st/.test(k));ks=(Math.random()<TUNE.floorCh&&oth.length)?oth:same.filter(k=>!/^st/.test(k));const fresh=ks.filter(k=>k!==mo.last);if(fresh.length)ks=fresh;
 const k=ks[R(ks.length)]||here;mo.last=here;const r=ROOMS[k].r;let a=r[0]+0.8,b=r[2]-0.8;if(/^corr/.test(k)&&sh&&k===hb){if(my<0)b=SX-0.8;else a=SX+0.8;}mo.mode='roam';mo.t=0;mo.look=0;mo.balk=0;mo.tx=a+Math.random()*(b-a);mo.tz=r[1]+0.8+Math.random()*(r[3]-r[1]-1.6);}
const eyeCam=new THREE.PerspectiveCamera(74,1,0.05,80);
// 映し続けると慣れられ、最後はカメラを止められる
let camOff={i:-1,t:0};
function watched(){if(mo.tr>0)return false;const w=net?Object.values(roster).filter(q=>q.r==='mihari'):[];if(net?role==='mihari':view==='cam')w.push({cam:camI,asp:camera.aspect});const rm=roomAt(mo.x,mo.z);
 for(const q of w){const c=CAMS[q.cam];if(!c||rm!==c.room||camOff.t>0&&camOff.i===q.cam)continue;eyeCam.aspect=q.asp;eyeCam.fov=q.asp<1?98:74;eyeCam.position.set(...c.p);eyeCam.lookAt(...c.l);eyeCam.updateProjectionMatrix();eyeCam.updateMatrixWorld();
  for(const y of[0.4,1.2,2.1]){const v=new THREE.Vector3(mo.x,y,mo.z).project(eyeCam);if(Math.abs(v.x)<1.02&&Math.abs(v.y)<1.02&&v.z<1)return true;}}return false;}
function think(dt){
 if(mo.hold>0){mo.hold-=dt;if(mo.hold<=0)resetMo();return;}
 if(mo.tr>0){mo.tr-=dt;if(mo.tr<=0){mo.x=mo.trTo[0];mo.z=mo.trTo[1];mo.tr=0;mo.sm={};if(mo.mode==='chase')mo.mode='search';}return;}
 const eye=watched(),ph=phase();frozen=eye&&ph===0;mo.slow=1;
 if(mo.mode==='wait'){mo.t+=dt;if(mo.t<TUNE.firstMove)return;}
 if(eye&&ph<2){mo.st+=dt/TUNE.stare*(ph?1.5:1);if(mo.st>=1){mo.st=.4;frozen=false;const k=roomAt(mo.x,mo.z);camOff={i:CAMS.findIndex(c=>c.room===k),t:TUNE.camDead};}else if(ph===0)return;else mo.slow=TUNE.slow1;}else mo.st=Math.max(0,mo.st-dt*TUNE.forget/TUNE.stare*2.5);
 if(mo.mode==='wait'){roam();return;}
 const here0=roomAt(mo.x,mo.z);if(!lights[here0])mo.flee=0;else if(!mo.flee){mo.flee=1;roam();} // 明るい部屋からは逃げ出す
 // アルキ全員について「見えているか・どれだけ怪しんでいるか」を調べる
 let prey=null,odd=null;mo.sus=0;
 for(const o of mo.flee?[]:arukis()){const p=o.p,d=Math.hypot(p.x-mo.x,p.z-mo.z);if(flo(p.z)!==flo(mo.z)){mo.sm[o.id]=Math.max(0,(mo.sm[o.id]||0)-dt*.5);if(mo.mode==='chase'&&mo.pid===o.id){mo.follow=[p.x,p.z];}continue;}
  const fwd=d<0.01?1:(Math.sin(mon.rotation.y)*(p.x-mo.x)+Math.cos(mon.rotation.y)*(p.z-mo.z))/d,saw=mo.mode==='chase'&&mo.pid===o.id&&mo.lost<.5;
  // 隠れた人は、入るところを見られていなければ気づかれない
  if(!p.hid)o.p.kn=0;else if(o.p.kn===0||o.p.kn===undefined)o.p.kn=saw?1:-1;if(p.hid&&o.p.kn<0){mo.sm[o.id]=0;continue;}
  const still=p.still>0.6&&mo.mode!=='chase'; // じっとしていると見つかりにくい
  const inView=p.hid?d<9:d<(still?TUNE.stillSight:TUNE.sight)&&(d<TUNE.feel||fwd>TUNE.sightCos)&&clear(mo.x,mo.z,p.x,p.z);
  const q=mo.sm[o.id]=clamp((mo.sm[o.id]||0)+(inView?dt/(TUNE.notice*(still?TUNE.stillNotice:1)*(0.35+d/TUNE.sight)):-dt*0.5),0,1);mo.sus=Math.max(mo.sus,q);
  if(!inView)continue;if((mo.mode==='chase'||q>=1)&&(!prey||d<prey.d))prey={o,d};if(q>0.45&&(!odd||q>odd.q))odd={p,q};}
 if(prey){const p=prey.o.p,h=p.hid?HIDES[p.hid-1]:null;if(mo.mode!=='chase')mo.ct=0;mo.mode='chase';mo.pid=prey.o.id;mo.follow=null;mo.lost=0;mo.tx=h?h.x:p.x;mo.tz=h?h.z:p.z;if((h?Math.hypot(h.x-mo.x,h.z-mo.z)<.6:prey.d<TUNE.catchDist)&&!lights[roomAt(p.x,p.z)]){grab(prey.o);return;}}
 else if(mo.mode==='chase'){mo.lost+=dt;if(mo.lost>0.6){mo.mode='search';mo.t=0;mo.look=0;if(mo.follow&&Math.random()<TUNE.followCh){mo.tx=mo.follow[0];mo.tz=mo.follow[1];}mo.follow=null;}}
 mo.t+=dt;
 if(!prey&&odd&&mo.mode!=='chase'){face(odd.p.x,odd.p.z,dt);return;} // 気配に気づいて立ち止まり、じっと見る
 // 目的地が別の部屋なら、道順の次の扉か階段へ向かう
 const here=roomAt(mo.x,mo.z),to=roomAt(mo.tx,mo.tz);let gx=mo.tx,gz=mo.tz,door=null,link=null;
 if(here!==to){const via=route(here,to);if(!via){roam();return;}
  if(via.d){door=via.d;const nx=here===door.room?hub(here):door.room;if(lights[nx]&&!mo.flee&&Math.abs(mo.x-door.x)<0.3&&Math.abs(mo.z-door.z)<0.95){mo.bang=0;mo.balk+=dt;face(door.x,door.z,dt);if(mo.balk>TUNE.giveUp)roam();return;} // 明るい部屋の手前で立ち止まり、あきらめる
   const side=Math.sign(mo.z-door.z)||1;const al=Math.abs(mo.x-door.x)<0.18;gx=door.x;gz=door.z+(al?-0.6:0.7)*side;
   if(!door.open&&Math.abs(mo.z-door.z)<0.85&&al){mo.bang+=dt;if(mo.bang>TUNE.doorBreak){door.open=true;mo.bang=0;}face(door.x,door.z,dt);return;}}
  else{link=via;gx=via.x;gz=via.z;if(Math.hypot(gx-mo.x,gz-mo.z)<.3){mo.tr=via.l.t;mo.trTo=[via.tx,via.tz];return;}}}
 // シャッターに行く手をふさがれたら、しばらく叩いてあきらめる
 if(shut[flo(mo.z)]>0&&/^corr/.test(here)&&sideX(mo.x)!==sideX(gx)&&Math.abs(mo.x-SX)<0.75){mo.bang+=dt;mo.balk+=dt;face(SX,mo.z,dt);if(mo.balk>TUNE.giveUp){mo.bang=0;roam();}return;}
 mo.bang=0;
 if(!door&&!link){const c=freeCell(flo(mo.z),gx,gz);if(mo.mode!=='chase'&&GRID[flo(mo.z)][cellOf(flo(gz),gx,gz).reduce((a,b)=>b*GW+a)]){gx=mo.tx=(c%GW+.5)*GC;gz=mo.tz=GZ[flo(mo.z)]+((c/GW|0)+.5)*GC;}}
 if(!(door&&Math.abs(mo.x-door.x)<.18&&Math.abs(mo.z-door.z)<.95))[gx,gz]=steer(gx,gz);
 const dx=gx-mo.x,dz=gz-mo.z,L=Math.hypot(dx,dz);
 if(!door&&!link&&Math.hypot(mo.tx-mo.x,mo.tz-mo.z)<0.25){if(mo.mode==='chase')return;mo.look=(mo.look||0)+dt;mon.rotation.y+=Math.sin(mo.look*1.6)*1.5*dt;if(mo.look>(mo.mode==='search'?4:2))roam();return;}if(L<1e-4)return;
 // 追いかけ始めは一瞬止まり、そのあとは「飛びつく・ためる」を繰り返す（平均の速さは同じ）
 mo.ct=(mo.ct||0)+dt;const beat=mo.mode!=='chase'||mo.flee?1:mo.ct<.45?0:Math.sin((mo.ct-.45)*8.5)>-.2?1.42:.45;
 const m=Math.min((mo.flee?TUNE.chase:TUNE[mo.mode])*beat*mo.slow*(1+.06*ph)*dt,L);mo.x+=dx/L*m;mo.z+=dz/L*m;face(gx,gz,dt);
}
// 家具をよけて歩くための経路探索（25cm のマス目）
const GC=.25,GW=100,GH=60,GZ=[-8,ZO-8],GRID=[0,1].map(f=>{const g=new Uint8Array(GW*GH),r=.21;for(let j=0;j<GH;j++)for(let i=0;i<GW;i++){const x=(i+.5)*GC,z=GZ[f]+(j+.5)*GC;if(!Object.values(ROOMS).some(({r})=>x>r[0]&&x<r[2]&&z>r[1]-.1&&z<r[3]+.1)){g[j*GW+i]=1;continue;}for(const b of solids[f])if(x>b[0]-r&&x<b[2]+r&&z>b[1]-r&&z<b[3]+r){g[j*GW+i]=1;break;}}return g;});
const cellOf=(f,x,z)=>[clamp(x/GC|0,0,GW-1),clamp((z-GZ[f])/GC|0,0,GH-1)];
function freeCell(f,x,z){const[ci,cj]=cellOf(f,x,z);let best=-1,bd=1e9;for(let r=0;r<8;r++){for(let j=cj-r;j<=cj+r;j++)for(let i=ci-r;i<=ci+r;i++){if(i<0||j<0||i>=GW||j>=GH||Math.max(Math.abs(i-ci),Math.abs(j-cj))!==r||GRID[f][j*GW+i])continue;const d=Math.hypot((i+.5)*GC-x,GZ[f]+(j+.5)*GC-z);if(d<bd){bd=d;best=j*GW+i;}}if(best>=0&&r>0)return best;if(best>=0)return best;}return cj*GW+ci;}
function gline(f,x1,z1,x2,z2){const L=Math.hypot(x2-x1,z2-z1),n=Math.ceil(L/.12);for(let i=0;i<=n;i++){const k=n?i/n:0,[a,b]=cellOf(f,x1+(x2-x1)*k,z1+(z2-z1)*k);if(GRID[f][b*GW+a])return false;}return true;}
const gD=new Float32Array(GW*GH),gP=new Int32Array(GW*GH);
function gpath(f,x1,z1,x2,z2){const s=freeCell(f,x1,z1),e=freeCell(f,x2,z2),g=GRID[f],ex=e%GW,ey=e/GW|0;gD.fill(1e9);gD[s]=0;gP[s]=-1;const open=[[0,s]];let it=0;
 while(open.length&&it++<4000){let m=0;for(let i=1;i<open.length;i++)if(open[i][0]<open[m][0])m=i;const c=open[m][1];open[m]=open[open.length-1];open.pop();if(c===e){const o=[];for(let q=e;q>=0;q=gP[q])o.push([(q%GW+.5)*GC,GZ[f]+((q/GW|0)+.5)*GC]);return o.reverse();}
  const x=c%GW,y=c/GW|0;for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){if(!dx&&!dy)continue;const a=x+dx,b=y+dy;if(a<0||b<0||a>=GW||b>=GH)continue;const n=b*GW+a;if(g[n]||dx&&dy&&(g[y*GW+a]||g[b*GW+x]))continue;const d=gD[c]+(dx&&dy?1.414:1);if(d<gD[n]-1e-4){gD[n]=d;gP[n]=c;open.push([d+Math.hypot(a-ex,b-ey),n]);}}}
 return null;}
// 目的地まで見通せれば直進。だめなら経路の、見通せるいちばん先の点へ向かう
function steer(gx,gz){const f=flo(mo.z);if(gline(f,mo.x,mo.z,gx,gz)){mo.path=null;return[gx,gz];}const key=(gx/GC|0)+','+(gz/GC|0);if(!mo.path||mo.pk!==key||mo.pt<=0){mo.path=gpath(f,mo.x,mo.z,gx,gz);mo.pk=key;mo.pt=20;}mo.pt--;if(!mo.path||!mo.path.length)return[gx,gz];
 for(let i=mo.path.length-1;i>0;i--)if(gline(f,mo.x,mo.z,...mo.path[i]))return mo.path[i];return mo.path[Math.min(1,mo.path.length-1)];}
function face(x,z,dt){const a=Math.atan2(x-mo.x,z-mo.z);let q=a-mon.rotation.y;q=Math.atan2(Math.sin(q),Math.cos(q));mon.rotation.y+=q*Math.min(1,dt*6);}
// ニセモノ：本物がいない部屋のカメラに、残像を映す。影がない
function decoy(dt){if(dec.t>0){dec.t-=dt;if(dec.t<=0||roomAt(mo.x,mo.z)===(CAMS[dec.i]||{}).room){dec.t=0;dec.i=-1;}return;}if((decT-=dt)>0)return;decT=80+Math.random()*60;const here=roomAt(mo.x,mo.z),occ=arukis().map(o=>roomAt(o.p.x,o.p.z)),c=CAMS.map((c,i)=>i).filter(i=>CAMS[i].room!==here&&!occ.includes(CAMS[i].room)&&!lights[CAMS[i].room]);if(!c.length)return;const i=c[R(c.length)],q=CAMS[i];dec={i,x:q.p[0]+(q.l[0]-q.p[0])*.8,z:q.p[2]+(q.l[2]-q.p[2])*.62,t:9};}

// ===== ウツシミの頭脳 =====
// 壁を抜けて、いちばん近いアルキへ一直線に漂う。見ても止まらない。明るい部屋には入れない。触れられるとライトが消え、悲鳴でヒトミシリを呼ばれる
function ghost(dt){if(!ut.on)return;if(ut.t>0){ut.t-=dt;return;}
 const l=arukis().filter(o=>!o.p.hid);let best=null,bd=1e9;for(const o of l){const d=Math.hypot(o.p.x-ut.x,o.p.z-ut.z)+(flo(o.p.z)!==flo(ut.z)?30:0);if(d<bd){bd=d;best=o;}}if(!best)return;
 if(bd>=30){ut.z+=flo(ut.z)?-ZO:ZO;ut.t=6;return;}
 if(lights[roomAt(best.p.x,best.p.z)]||lights[roomAt(ut.x,ut.z)]){const a=ut.x-best.p.x,b=ut.z-best.p.z,q=Math.hypot(a,b)||1;if(q<6){ut.x+=a/q*dt*1.2;ut.z=flo(ut.z)?clamp(ut.z+b/q*dt*1.2,ZO-6.5,ZO+7):clamp(ut.z+b/q*dt*1.2,-6.5,7);}return;}
 const dx=best.p.x-ut.x,dz=best.p.z-ut.z,q=Math.hypot(dx,dz);ut.yaw=Math.atan2(dx,dz);if(q<.7){W.U={n:(W.U?W.U.n:0)+1,w:best.id,x:best.p.x,z:best.p.z};hearNoise(best.p.x,best.p.z,16);ut.t=TUNE.utCool;const far=Object.values(ROOMS).map(r=>r.r).map(r=>[(r[0]+r[2])/2,(r[1]+r[3])/2]).sort((a,b)=>Math.min(...l.map(o=>Math.hypot(b[0]-o.p.x,b[1]-o.p.z)))-Math.min(...l.map(o=>Math.hypot(a[0]-o.p.x,a[1]-o.p.z))))[0];ut.x=far[0];ut.z=far[1];return;}
 ut.x+=dx/q*TUNE.ut*dt;ut.z+=dz/q*TUNE.ut*dt;}
// 触れられた本人だけが、一瞬その顔を見る
function spookBy(U){soundAt(U.x,U.z,1,'bang');if(U.w!==ME()){say(nameOf(U.w)+'のライトが消えた');return;}dark=TUNE.dark;spook={t:0,yaw:pl.yaw};closeKp();note();playS('attack_c',.8)||sting();if(!calm&&navigator.vibrate)try{navigator.vibrate(260);}catch(e){}say('何かに触られた。ライトがつかない……',4);}

// ===== 遭遇シーン =====
// 連れ去り先：カメラのない部屋
const LAIR=[['wc',20.4,4.2,Math.PI],['sto',18.4,ZO+4.2,Math.PI],['ma',10,ZO+4.8,Math.PI],['kitchen',15.4,5.4,0]];
// 進行役：誰をどの向きで捕まえたかを決める
function grab(o){const p=o.p;if(p.hid){const h=HIDES[p.hid-1];p.x=h.x;p.z=h.z;}const base=Math.atan2(mo.x-p.x,mo.z-p.z);let dir=base;for(let i=0;i<24;i++){const a=base+(i%2?1:-1)*Math.ceil(i/2)*Math.PI/12;if(clear(p.x,p.z,p.x+Math.sin(a)*2.7,p.z+Math.cos(a)*2.7)){dir=a;break;}}
 const here=roomAt(p.x,p.z),L=LAIR.filter(l=>l[0]!==here&&!DR[l[0]].locked),q=L[R(L.length)];if(W.bt[o.id])delete W.bt[o.id];
 W.c[o.id]=times(o.id)+1;mo.x=p.x+Math.sin(dir)*2.5;mo.z=p.z+Math.cos(dir)*2.5;mon.rotation.y=dir+Math.PI;mo.mode='wait';mo.hold=3.3;W.G={n:(W.G?W.G.n:0)+1,w:o.id,x:p.x,z:p.z,d:dir,q:LAIR.indexOf(q)};}
// 全端末：捕まった本人は遭遇シーン、ほかの人には怪異がその姿になって見える
function caughtBy(G){mo.x=mo.nx=G.x+Math.sin(G.d)*2.5;mo.z=mo.nz=G.z+Math.cos(G.d)*2.5;mon.rotation.y=mo.nyaw=G.d+Math.PI;fx={t:0};soundAt(mo.x,mo.z,1,'peta');
 if(G.w!==ME()){say(nameOf(G.w)+'が捕まった');return;}
 closeKp();note();if(pl.hid){pl.hid=0;$('hide').hidden=true;}fade=0;fadeF=null;spook=null;
 if(view!=='walk')view='walk';spin=0;$('hint').hidden=true;pl.x=G.x;pl.z=G.z;attackSound();if(!calm&&navigator.vibrate)try{navigator.vibrate([40,540,90,40,260,60,160]);}catch(e){}const q=G.d+Math.PI-pl.yaw;enc={t:0,from:pl.yaw,turn:Math.atan2(Math.sin(q),Math.cos(q)),pf:pl.pitch,hit:false,q:G.q};stick=look=null;$('pad').hidden=true;ui();}
let wake=0;function encEnd(){const L=LAIR[enc.q]||LAIR[0];enc=null;resize();$('blk').style.opacity=0;if(times(ME())>=LV()){if(net){view='god';if(document.pointerLockElement)document.exitPointerLock();say('もう動けない。ここからは、館内の電話を鳴らして仲間を助けられる',6);}ui();return;}pl.x=L[1];pl.z=L[2];pl.yaw=L[3];pl.pitch=0;pl.still=0;wake=1.7;say(ROOMS[L[0]].n+'に連れ去られた……ライトが弱くなっている',5);ui();}


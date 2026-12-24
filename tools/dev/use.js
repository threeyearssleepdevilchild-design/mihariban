// ===== 調べる =====
// 番号の入力盤。開いている間も怪異は来る
let kp=null,kpV='';
function kpUI(){$('kpD').textContent=kpV.padEnd(kp.n,'・').split('').join(' ');}
function openKp(k,n,t){kp={k,n};kpV='';$('kpT').textContent=t;$('kp').hidden=false;kpUI();if(document.pointerLockElement)document.exitPointerLock();for(const q in keys)delete keys[q];}
function closeKp(){if(!kp)return;kp=null;$('kp').hidden=true;if(playing&&!touch&&view==='walk')lock();}
function kpKey(c){if(!kp)return;if(c==='x'){closeKp();return;}if(c==='<')kpV=kpV.slice(0,-1);else if(kpV.length<kp.n)kpV+=c;kpUI();if(kpV.length===kp.n){act(kp.k,+kpV);closeKp();}}
for(const c of['1','2','3','4','5','6','7','8','9','x','0','<']){const b=document.createElement('button');b.textContent=c==='x'?'やめる':c==='<'?'1字消す':c;b.onclick=()=>{b.blur();kpKey(c);};$('kpB').append(b);}
// 紙を読む。離れると閉じる
let noteAt=null;
function note(t,big,sub){if(!t){noteAt=null;$('note').hidden=true;return;}$('nT').textContent=t;$('nB').textContent=big;$('nS').textContent=sub||'';$('note').hidden=false;noteAt=[pl.x,pl.z];}
const go=(x,z,yaw,t)=>{if(fade>0)return;say(t,2);fade=.9;fadeF=()=>{pl.x=x;pl.z=z;if(yaw!==null)pl.yaw=yaw;};soundAt(pl.x,pl.z,.8,'creak');};
function hideIn(i){const h=HIDES[i];pl.ox=pl.x;pl.oz=pl.z;pl.hid=i+1;pl.hidT=0;pl.x=h.ix;pl.z=h.iz;pl.yaw=h.yaw;pl.pitch=0;$('hide').hidden=false;soundAt(pl.x,pl.z,.5,'door');say('息をひそめる。長くは続かない');}
function unhide(){const h=HIDES[pl.hid-1];pl.hid=0;pl.x=h.x;pl.z=h.z;$('hide').hidden=true;soundAt(pl.x,pl.z,.5,'door');}
const LT={key:'鍵がかかっている',sw:'電子ロックがかかっている',lev:'シャッターが下りている'},LS={key:'鍵がかかっている。倉庫の鍵がいる',sw:'電子ロックだ。どこかのスイッチで開くらしい',lev:'シャッターが下りている。どこかのレバーで上がるらしい'};
function targets(){if(pl.hid)return[{x:pl.x,z:pl.z,t:'外に出る',any:1,f:unhide}];
 const a=DOORS.map((d,i)=>({x:d.x,z:d.z,t:d.locked?(d.lk==='key'&&F.key?'鍵を開ける':LT[d.lk]):d.open?'扉を閉める':'扉を開ける',f(){if(d.locked&&!(d.lk==='key'&&F.key))say(LS[d.lk]);else act('door',i);}}));
 const add=(x,z,t,f,r)=>a.push({x,z,t,f,r});
 if(!F.key)add(8.8,-2.2,'金庫を調べる',()=>{act('see',FK.indexOf('safe'));openKp('safe',3,'金庫　3桁の番号');});
 if(!F.sw)add(13.85,-3.3,'スイッチを押す（音楽室 解錠）',()=>act('sw',0));
 if(!F.power)add(19.8,-3,'電源を入れる',()=>act('power',0));
 if(!F.lev)add(19.8,ZO-2.2,'レバーを引く（給湯室 シャッター）',()=>act('lev',0));
 add(9.9,ZO-1.2,'貸出カードを読む',()=>{act('see',FK.indexOf('card'));note('貸出カード','No. '+NUM[0],'「事務室の金庫」と走り書きがある');});
 add(17,5.2,'メモを読む',()=>{act('see',FK.indexOf('fr'));note('給湯室のメモ',NUM[1]+' ＿＿','出口の番号。後ろの2桁は破れている');});
 add(3.5,ZO+6.45,'楽譜を読む',()=>{act('piano',0);note('ピアノの楽譜','＿＿ '+p2(NUM[2]),'鍵盤に手が触れて、音が鳴ってしまった');});
 if(!F.bat)add(17.8,ZO+5.9,'予備の電池を取る',()=>act('bat',0));
 const U=LINKS[0];add(U.ax,U.az,'2階へ上がる',()=>go(U.bx+.7,U.bz+1.2,Math.PI,'階段を上がる'));add(U.bx,U.bz,'1階へ下りる',()=>go(U.ax+.7,U.az+1.2,Math.PI,'階段を下りる'));
 const L=LINKS[1];add(L.bx-.3,L.bz,F.lad?'はしごで下りる':'はしごを下ろして、ホールへ下りる',()=>{act('lad',0);go(L.ax+.5,L.az,-Math.PI/2,'はしごを下りる');});if(F.lad)add(L.ax-.3,L.az,'はしごを上る',()=>go(L.bx+.5,L.bz,-Math.PI/2,'はしごを上る'));
 HIDES.forEach((h,i)=>add(h.ix,h.iz,h.n+'に隠れる',()=>{if(arukis().some(o=>o.id!==ME()&&o.p.hid===i+1))say('先に誰かが入っている');else hideIn(i);},1.5));
 add(14.6,Z2,'屋上への扉',()=>say('開かない。外から風の音がする'));
 add(10,7.1,F.open?'脱出する':'出口を調べる',()=>{if(F.open)act('exit',0);else if(F.power)openKp('code',4,'電子錠　4桁の番号');else{say('電子錠の電源が落ちている。どこかに配電盤があるはず');act('see',FK.indexOf('look'));}},2);return a;}
function findUse(){let best=null,bd=1.75;for(const t of targets()){if(t.any)return t;const dx=t.x-pl.x,dz=t.z-pl.z,d=Math.hypot(dx,dz);if(d>(t.r||1.75)||d>bd)continue;if(view==='walk'&&d>0.5&&(-Math.sin(pl.yaw)*dx-Math.cos(pl.yaw)*dz)/d<0.55)continue;if(!clear(pl.x,pl.z,t.x,t.z,0.55))continue;best=t;bd=d;}return best;}
const canPlay=()=>playing&&!enc&&!(fade>0)&&active(ME())&&(net?view==='walk':view!=='cam');
function doUse(){if(noteAt){note();return;}if(canPlay()&&!kp){use=findUse();if(use)use.f();}}
function act(k,i){if(auth())apply(k,i,ME(),running);else{net.a.push([++net.an,k,i,running?1:0]);if(net.a.length>6)net.a.shift();}}
// 音つきの出来事を全員に知らせる
const ev=(k,x,z)=>{W.V={n:(W.V?W.V.n:0)+1,k,x,z};};
function apply(k,i,id,loud){if(!playing)return;const r0=id===ME()?role:(roster[id]||{}).r;
 if(k==='light'||k==='shut'){if(net&&r0!=='mihari')return;
  if(k==='light'){const c=CAMS[i];if(!c||!LITR.includes(c.room))return;if(lights[c.room])delete lights[c.room];else if(!pwLock&&nLit()<TUNE.maxLights)lights[c.room]=1;}
  else{const f=i?1:0;if(shut[f]>0||pwLock||pw<TUNE.shutCost)return;const at=o=>flo(o.z)===f&&/^corr/.test(roomAt(o.x,o.z))&&Math.abs(o.x-SX)<.6;if(at(mo)&&!mo.tr||arukis().some(o=>at(o.p)))return;pw-=TUNE.shutCost;shut[f]=TUNE.shutTime;}
  return;}
 if(!W.crew.includes(id))return;
 if(k==='ring'){if(times(id)<2||ringH>0)return;const p=PHP[PHONES[i]];if(!p)return;ringH=8;ev('ring',p[0],p[1]);hearNoise(p[0],p[1],24);return;}
 if(!active(id))return;
 if(k==='door'){const d=DOORS[i];if(!d)return;if(d.locked){if(d.lk!=='key'||!F.key)return;d.locked=false;}if(d.open&&arukis().some(o=>Math.abs(o.p.x-d.x)<0.75&&Math.abs(o.p.z-d.z)<0.38))return;d.open=!d.open;hearNoise(d.x,d.z,loud?TUNE.noiseDoorRun:TUNE.noiseDoor);}
 if(k==='see'&&['look','safe','card','fr'].includes(FK[i]))F[FK[i]]=1;
 if(k==='safe'&&!F.key){if(i===NUM[0]){F.key=1;F.safe=1;ev('safe',8.8,-2.2);}else{ev('ng',8.8,-2.2);hearNoise(8.8,-2.2,TUNE.noiseNg);}}
 if(k==='sw'&&!F.sw){F.sw=1;DR.mu.locked=false;ev('sw',13.8,-3.3);}
 if(k==='lev'&&!F.lev){F.lev=1;DR.kitchen.locked=false;DR.kitchen.open=true;ev('lev',15.7,2.6);hearNoise(15.7,2.6,TUNE.noiseNg);}
 if(k==='piano'){F.bk=1;ev('piano',3.5,ZO+6.4);hearNoise(3.5,ZO+6.4,TUNE.noisePiano);}
 if(k==='lad'&&!F.lad){F.lad=1;ev('lad',.75,-1.3);}
 if(k==='bat'&&!F.bat){F.bat=1;W.bt[id]=1;}
 if(k==='power'&&!F.power){F.power=1;ev('power',19.8,-3);hearNoise(19.8,-3,TUNE.noisePower);}
 if(k==='code'&&F.power&&!F.open){if(i===NUM[1]*100+NUM[2]){F.open=1;ev('open',10,7);hearNoise(10,7,TUNE.noiseNg);}else{ev('ng',10,7);hearNoise(10,7,TUNE.noiseNg);}}
 if(k==='exit'&&F.open)W.esc[id]=1;}
let ringH=0;
const EVS={ring:'館内の電話が鳴っている',ng:'番号が違う。ブザーが鳴ってしまった',safe:'金庫が開いた。倉庫の鍵を手に入れた',sw:'電子ロックの外れる音がした（2階の音楽室）',lev:'1階でシャッターの上がる音がした（給湯室）',lad:'ホールのはしごが下りた。上り下りできる',power:'電源が入った。大きな音が響いた……',open:'出口の鍵が開いた！',piano:''};
// 世界の変化に気づいて、音と文字で知らせる（全端末共通）
function news(){
 for(const d of DOORS){if(d.was!==d.open){d.was=d.open;soundAt(d.x,d.z,0.6,'door');}if(d.wl!==d.locked){d.wl=d.locked;if(d.lk==='key')say('倉庫の鍵が開いた');}}
 if(W.V&&W.V.n!==seen.V){seen.V=W.V.n;const v=W.V,d=Math.hypot(v.x-pl.x,v.z-pl.z);evSound(v.k,v.x,v.z);if(EVS[v.k]&&(v.k!=='ng'||view!=='walk'||d<4))say(EVS[v.k],4);ui();}
 for(const k of FK)if(!!F[k]!==!!seen.F[k]){seen.F[k]=F[k];ui();}
 for(const id in W.bt)if(!seen.bt[id]){seen.bt[id]=1;if(id===ME())say('電池を替えた。ライトが元の明るさに戻る');}
 const li=Object.keys(lights).join();if(li!==seen.li){const was=seen.li.split(',');for(const k of LITR)if(!!lights[k]!==was.includes(k)){const r=ROOMS[k].r;soundAt((r[0]+r[2])/2,(r[1]+r[3])/2,0.9,'step');}seen.li=li;ui();}
 shut.forEach((s,f)=>{if((s>0)!==seen.sh[f]){seen.sh[f]=s>0;soundAt(SX,SHZ[f]+1.3,1.6,'bang');if(view==='walk'&&roomAt(pl.x,pl.z)===(f?'corr2':'corr'))say(s>0?'廊下の中央でシャッターが下りた':'シャッターが上がった');}});
 if(phase()!==seen.ph){seen.ph=phase();chime();say(seen.ph===1?'館内放送「まもなく、閉館のお時間です」……見られることに、慣れはじめている':'館内放送「閉館まで、あと3分です」……もう、見ても止まらない',7);ui();}
 for(const id in W.esc)if(!seen.esc[id]){seen.esc[id]=1;if(net){say(id===ME()?'脱出した！ ここからは観戦です':nameOf(id)+'が脱出した');if(id===ME()){view='god';if(document.pointerLockElement)document.exitPointerLock();ui();}}}
 if(W.G&&W.G.n!==seen.G){seen.G=W.G.n;caughtBy(W.G);}
 if(W.U&&W.U.n!==seen.U){seen.U=W.U.n;spookBy(W.U);}
 batM.visible=!F.bat;ladder.visible=!!F.lad;exitLamp.material.color.set(F.open?0x4be08a:F.power?0xe0a030:0x5a1512);swL.material.color.set(F.sw?0x4be08a:0x5a1512);levA.rotation.z=F.lev?.7:-.5;dial.rotation.x=F.key?1:0;exitDoor.position.x=F.open?11.3:10;
}


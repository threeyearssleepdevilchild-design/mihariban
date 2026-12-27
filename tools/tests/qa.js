window.solveA=(seed,qz)=>{const S=proto,M=S.M,log=[];document.getElementById('go').click();if(window.CR>1)S.newWorld(['me','a','b','c','d','e','f','g'].slice(0,CR));S.setView('walk');Object.assign(S.TUNE,{firstMove:1e9,ngFirst:1e9,tEnd:1e9,t1:1e9,t2:1e9,hibi:0,hara:0,boo:0});S.ex.on={};
 const Q=()=>S.Q,E=S.QU;if(!E||E.alt!==qz)throw Error('謎の番号が違う '+(E&&E.alt));
 const near=(re,pos)=>{for(const t of S.targets()){if(!re.test(t.t)||pos&&Math.hypot(t.x-pos[0],t.z-pos[1])>.02)continue;for(let r=.4;r<1.6;r+=.12)for(let a=0;a<6.28;a+=.35){const x=t.x+Math.cos(a)*r,z=t.z+Math.sin(a)*r;if(S.flo(z)!==S.flo(t.z)||!S.roomAt(x,z))continue;Object.assign(S.pl,{x,z,hid:0});S.collide(S.pl,.27);if(Math.hypot(S.pl.x-x,S.pl.z-z)>.02)continue;S.pl.yaw=Math.atan2(-(t.x-x),-(t.z-z));const u=S.findUse();if(u&&re.test(u.t)&&(!pos||Math.hypot(u.x-pos[0],u.z-pos[1])<.02))return u;}}return null;};
 const go=(re,pos)=>{const u=near(re,pos);if(!u)throw Error('できない: '+re+' 目的='+S.goal()+' 候補='+S.targets().map(t=>t.t).filter(t=>!/扉|隠れ|階段/.test(t)).join('/'));S.doUse();S.step(3);const n=document.getElementById('note'),m=document.getElementById('msg').textContent;log.push(u.t+' → '+(n.hidden?m:n.innerText.replace(/\s+/g,' ')).slice(0,120)+' ｜'+S.goal());if(!n.hidden)S.doUse();};
 const B=E.spots.BOOK,D=E.spots.DST,m=()=>[...Q().m].map(Number);go(/を読む/,[B[0],B[1]]);
 const names=S.targets().filter(t=>/を拾う$/.test(t.t)).map(t=>t.t);const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const NM=E.NM||[];const take=k=>go(new RegExp('^'+esc(NM[k])+'.*(を拾う|と持ち替える|を持つ|に持ち替える)$'));
 if(E.mode==='flame'){for(let j=0;j<Q().n;j++){if(!Q().h[0])go(/種火/);go(/灯す/,D[j]);}}
 else if(E.mode==='pour'){let n=0;while(!S.F.key&&n++<9){go(/を汲む/);S.step(150);if(n===1&&Q().h[0]>=100)throw Error('こぼれない');go(/を注ぐ/);}log.push('往復'+n);}
 else if(E.mode==='feed'){const N=NM;take((m()[0]+1)%3);go(/入れる/,D[0]);if(Q().s[0]==='2')throw Error('誤答で通る');for(let j=0;j<Q().n;j++){take(m()[j]);go(/入れる/,D[j]);}}
 else{if(names.length!==(E.mode==='gather'?NM.length:Q().n))throw Error('拾える物'+names.length);const one=E.mode!=='match',bad=E.mode==='gather'?NM.map((_,i)=>i).find(i=>!m().includes(i)):m()[1];take(bad);go(/(に|へ).*を/,D[0]);if(Q().s[bad]==='2')throw Error('誤答で通る');
  if(E.mode==='gather'){if(Q().s[bad]!=='0')throw Error('偽物が戻らない');take(bad);take(m()[0]);go(/(に|へ).*を/,D[0]);}else if(E.mode==='match')go(/(に|へ).*を/,D[1]);else if(Q().s[bad]!=='0'||+Q().h[bad]>=0)throw Error('順番違いで戻らない');
  for(let j=0;j<m().length;j++){const k=m()[j];if(Q().s[k]==='2')continue;take(k);go(/(に|へ).*を/,D[one?0:j]);}}
 if(!S.F.key)throw Error('鍵が出ない '+JSON.stringify(Q()));go(/鍵を開ける/);go(/電源を入れる/);S.step(150);if(!S.F.open)throw Error('出口が開かない');go(/脱出/);return{log,res:document.getElementById('oT').textContent+S.W.end};};

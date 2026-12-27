// でたらめに遊ぶ人。window.BOT={sp:倍速}
(()=>{const S=proto,R=Math.random,pick=a=>a[Math.floor(R()*a.length)],$=i=>document.getElementById(i);
const M=window.MK={n:0,f:0,acts:{},log:[],goal:null};const note=k=>{M.acts[k]=(M.acts[k]||0)+1;M.last=k;};
const sp=window.SP||8;
setInterval(()=>{M.f++;if(S.playing)for(let i=0;i<sp;i++){try{S.stepU(.05)}catch(e){console.error('update '+(e.stack||e))}}},250);
const vis=b=>b&&!b.hidden&&!b.disabled&&b.offsetParent!==null&&getComputedStyle(b).visibility!=='hidden';
const NO=/^(vcB|bMic|inv|cfgB|wfB|multi|go|begin|oB|setX)$/;
function walk(){ // 道に沿って歩く
 const p=S.pl;if(!M.goal||R()<.03){const T=S.targets();const t=T.length&&R()<.7?pick(T):null;const r=pick(Object.values(S.ROOMS)).r;M.goal=t?[t.x,t.z]:[(r[0]+r[2])/2,(r[1]+r[3])/2];M.path=null;M.k=0;}
 M.path=S.gpath?S.gpath(p.x,p.z,M.goal[0],M.goal[1]):null;return M.path;}
function tel(){const T=S.targets().filter(t=>t.f);if(!T.length)return;const w=T.filter(t=>!/扉を閉める|隠れる/.test(t.t));const t=R()<.8&&w.length?pick(w):pick(T);const fx=[[0,.7],[.7,0],[0,-.7],[-.7,0]].map(d=>[t.x+d[0],t.z+d[1]]).filter(q=>{const f=S.flo(q[1]),[a,b]=S.cellOf(f,q[0],q[1]),W=S.cellOf(0,1e5,0)[0]+1;return S.roomAt(q[0],q[1])&&!S.GRID[f][b*W+a]});const q=fx.length?pick(fx):null;if(!q)return;Object.assign(S.pl,{x:q[0],z:q[1],yaw:Math.atan2(q[0]-t.x,q[1]-t.z),pitch:0});note('use');M.lt=t.t;t.f();}
setInterval(()=>{try{M.n++;
 const note_=$('note');if(note_&&!note_.hidden&&R()<.7){S.doUse();return;}
 if(!S.playing){const a=[...document.querySelectorAll('#vtL button,[data-vt]')].filter(vis);if(a.length&&R()<.5){pick(a).click();note('vote');return;}
  if(M.rep&&R()<.3){const b=$('repX');if(vis(b)){b.click();return;}}const r=$('repB');if(vis(r)&&R()<.15){r.click();M.rep=1;note('rep');return;}if(vis($('rdB'))&&R()<.3){$('rdB').click();note('ready');}
  if(R()<.1){const b=[...document.querySelectorAll('#rep button')].filter(vis);if(b.length)pick(b).click();}return;}
 const v=S.s.view;
 if(S.enc){if(R()<.5&&S.doUse)S.doUse();return;}
 if(v==='walk'){
  if(S.pl.hid){if(R()<.12){S.tryHide&&S.doUse();note('unhide');}return;}
  const r=R();
  if(r<(window.TP||.4))tel();
  else if(r<.43){const h=S.HIDES.length?Math.floor(R()*S.HIDES.length):-1;if(h>=0){const q=S.HIDES[h];Object.assign(S.pl,{x:q.x,z:q.z,yaw:q.yaw+Math.PI});const u=S.findUse();if(u)S.doUse();note('hide');}}
  else if(r<.56){const b=[0,1,2].map(i=>$('wf'+i)).filter(vis);if(b.length){pick(b).click();note('wolf');}}
  else if(r<.6){S.pl.yaw+=R()*3;S.doUse();}
  else if(r<.63){const b=$('bRun');b&&b.click();}
  else if(r<.66){S.hearNoise&&0;const b=$('bBack');vis(b)&&b.click();}
  else {const W=S.pl;const a=R()*6.28;for(let i=0;i<4;i++){const nx=W.x+Math.cos(a)*.3,nz=W.z+Math.sin(a)*.3;W.x=nx;W.z=nz;S.collide&&S.collide(W,.28);}note('walk');}
 }else{const b=[...document.querySelectorAll('button')].filter(q=>vis(q)&&!NO.test(q.id)&&!q.dataset.r&&!q.dataset.df&&!q.hasAttribute('data-set')&&!q.dataset.q&&!q.closest('#set'));if(b.length){const q=pick(b);note('ui:'+(q.id||q.textContent.slice(0,6)));q.click();}
  if(R()<.1){const c=$('map')||$('plan');}}
 }catch(e){console.error('monkey '+(e.stack||e));}},window.MS||420);
})();

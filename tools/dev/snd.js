// 仕掛けの音と、館内の気配
function evSound(k,x,z){if(!ac)return;const far=view!=='walk',d=Math.hypot(x-pl.x,z-pl.z)+(flo(z)!==flo(pl.z)?14:0),n={ring:'ring',ng:'ng',safe:'unlock',sw:'unlock',lev:'lever',lad:'lever',power:'power',open:'unlock',piano:'piano'}[k],loud={ring:1.2,power:1.6,piano:1.3,ng:1.1}[k]||.8;if(view==='cam')return;const v=far?.25:Math.min(1,loud*1.15/(1+d*d*.022));if(n&&!playS(n,v,far?6:d))soundAt(x,z,1,'bang');}
function chime(){playS('chime',.4,3);}
let ambG=null,crT=8,hbT=0;
function ambience(dt){if(!ac)return;if(!ambG&&SND.amb){const q=ac.createBufferSource();q.buffer=SND.amb;q.loop=true;ambG=ac.createGain();ambG.gain.value=0;q.connect(ambG).connect(ac.destination);q.start();}
 if(ambG)ambG.gain.setTargetAtTime(view==='walk'?(phase()?.34:.24):.08,ac.currentTime,.8);
 if(view!=='walk')return;if((crT-=dt)<=0){crT=9+Math.random()*16;playS('creak'+(1+(Math.random()*3|0)),.1+Math.random()*.14,4+Math.random()*8);}
 // 怪異が近いほど、自分の鼓動が速く大きくなる
 const d=flo(mo.z)===flo(pl.z)&&!(mo.tr>0)?Math.hypot(mo.x-pl.x,mo.z-pl.z):99;if((hbT-=dt)<=0&&d<8&&!enc){const n=1-d/8;hbT=mix(1.15,.5,n);playS('heart',.12+.6*n);}
 if(ut.on&&!(ut.t>0)&&(uT-=dt)<=0){const q=Math.hypot(ut.x-pl.x,ut.z-pl.z);uT=1.6;if(q<4.5)bell(.05*(1-q/4.5)+.01);}}
function bell(v){const t=ac.currentTime;for(const[f,a]of[[2093,1],[4210,.5],[5590,.25]]){const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=f;g.gain.setValueAtTime(v*a,t);g.gain.exponentialRampToValueAtTime(.0001,t+1.1/a**.3);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+1.4);}}

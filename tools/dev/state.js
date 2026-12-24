// ===== 状態 =====
// 世界（怪異・扉・仕掛けなど）を動かすのは「進行役」の端末1台だけ。ほかの端末は受け取って表示する
const pl={x:10,z:5.8,yaw:0,pitch:0,step:0,bob:0,still:0,hid:0,hidT:0,ox:0,oz:0};
const NEST=[4,-4.6];
const mo={x:4,z:-4.6,mode:'wait',tx:4,tz:-4.6,t:0,step:0,bang:0,lost:0,sus:0,look:0,last:'',hold:0,sm:{},st:0,tr:0,trTo:null,slow:1};
const ut={on:0,x:0,z:0,yaw:0,t:0,nx:0,nz:0,nyaw:0}; // 2体目「ウツシミ」：カメラにだけ映る
const MODES=['wait','roam','search','chase'],ROLE={aruki:'アルキ',mihari:'ミハリ',watch:'観戦'};
// 難しさ。進行役が選ぶ
const DF=[{n:'やさしい',d:'3回まで捕まれる。怪異は気づくのが遅い',lives:3,roam:.95,search:1.3,chase:1.75,notice:1.7,sight:5.5,stare:9,firstMove:45},{n:'ふつう',d:'2回捕まると脱落',lives:2,roam:1.05,search:1.45,chase:1.95,notice:1.25,sight:6.5,stare:7,firstMove:35},{n:'こわい',d:'1回で脱落。怪異は速く、目がいい',lives:1,roam:1.2,search:1.7,chase:2.15,notice:.9,sight:7.5,stare:5.5,firstMove:20}];
let df=0;try{const v=+localStorage.getItem('mihari-df');if(DF[v])df=v;}catch(e){}
const setDf=i=>{for(const k of['roam','search','chase','notice','sight','stare','firstMove'])TUNE[k]=DF[i][k];};
let net=null,roster={},role='aruki',W={g:0,play:0,end:'',c:{},esc:{},crew:[],G:null,U:null,V:null,bt:{}};
// 仕掛けの状態（1ビットずつ）と、毎回変わる番号 [金庫3桁, 出口の前半, 出口の後半]
const FK=['key','power','look','safe','card','sw','lev','fr','bk','open','lad','bat'];let F={},NUM=[0,0,0];
const p2=n=>String(n).padStart(2,'0');
// ミハリの設備：点いている部屋、シャッターの残り秒（階ごと）、電力
const LITR=['hall','corr','wa','corr2'];
let lights={},shut=[0,0],pw=100,pwLock=false;const pwMax=()=>F.power?TUNE.powerMax2:TUNE.powerMax,nLit=()=>Object.keys(lights).length;
let view='walk',playing=false,time=0,enc=null,fx=null,gSeen=0,camI=0,use=null,frozen=false,msgT=0,moving=false,running=false,seen={},fade=0,fadeF=null,spook=null,dark=0,dec={i:-1,x:0,z:0,t:0};
const ME=()=>net?net.id:'me',auth=()=>!net||net.host,times=id=>W.c[id]||0,LV=()=>DF[W.df||0].lives,active=id=>times(id)<LV()&&!W.esc[id];
const lampK=id=>W.bt[id]?1:times(id)?.5:1;
const nameOf=id=>id===ME()?(net?net.name:'アルキ'):roster[id]?roster[id].n:'だれか';
// 今動いているアルキの一覧
const arukis=()=>W.crew.map((id,i)=>({id,i})).filter(o=>active(o.id)&&(o.id===ME()||roster[o.id])).map(o=>Object.assign(o,{p:o.id===ME()?pl:roster[o.id]}));
// 0=見られると止まる　1=慣れてきて、ゆっくり動く　2=もう止まらない
const phase=()=>time>=TUNE.t2?2:time>=TUNE.t1?1:0,left=()=>Math.max(0,TUNE.tEnd-time),mmss=s=>(s/60|0)+':'+p2(s%60|0);
const CAMS=[{n:'玄関',room:'entry',p:[7.4,2.4,3],l:[10.6,0.7,6]},{n:'事務室',room:'office',p:[8.4,2.4,-0.4],l:[11.6,0.7,-3]},{n:'1階廊下',room:'corr',p:[23.6,2.4,1.3],l:[15,0.5,1.3]},{n:'大ホール',room:'hall',p:[7.6,2.4,-0.4],l:[3.6,0.6,-4.4]},{n:'和室',room:'wa',p:[6,2.4,3],l:[2.8,.5,6]},
 {n:'図書室',room:'lib',p:[8.4,2.4,ZO-.4],l:[11.6,.7,ZO-3]},{n:'会議室B',room:'mb',p:[14.4,2.4,ZO-.4],l:[17.6,.6,ZO-3]},{n:'2階廊下',room:'corr2',p:[.4,2.4,ZO+1.3],l:[9,.5,ZO+1.3]}];
CAMS.forEach((c,i)=>{const b=document.createElement('button');b.onclick=()=>{b.blur();camI=i;ui();};$(i<5?'cam1':'cam2').append(b);c.b=b;});
const say=(t,s=3)=>{$('msg').textContent=t;$('msg').hidden=false;msgT=s;};
// 次にやることは、分かっている範囲だけを出す（番号そのものは、読んだ人にしか見えない）
function goal(){const up=view==='walk'&&flo(pl.z);if(F.open)return'玄関から脱出する';
 if(F.fr&&F.bk&&F.power)return'玄関の電子錠に4桁を入れる（読んだ番号を持ち寄る）';
 if(F.power)return'出口の番号を探す　前半：'+(F.fr?'見つけた':F.lev?'給湯室':'給湯室（2階のレバーで開く）')+'　後半：'+(F.bk?'見つけた':F.sw?'音楽室':'音楽室（事務室のスイッチで開く）');
 if(F.key)return'倉庫の配電盤で電源を入れる';
 if(F.card&&F.safe)return'図書室で見つけた3桁で、事務室の金庫を開ける';
 if(F.safe)return'金庫の3桁を探す。2階の図書室があやしい';if(F.card)return up?'3桁の番号を1階の仲間に伝える':'2階で見つかった3桁を使う場所を探す';
 return up?'図書室で手がかりを探す':F.look?'電源を入れる方法を探す（事務室？）':'玄関の出口を調べる';}
function ui(){
 document.querySelectorAll('[data-v]').forEach(b=>{b.hidden=!!net;b.setAttribute('aria-pressed',b.dataset.v===view);});
 CAMS.forEach((c,i)=>{c.b.setAttribute('aria-pressed',i===camI);c.b.textContent=c.n+(lights[c.room]?'（灯）':'');});$('ops').hidden=!playing||view!=='cam';opsUI();
 $('cams').hidden=view!=='cam';document.body.classList.toggle('cam',view==='cam');
 $('act').hidden=!playing||!!enc||!touch||(net?view!=='walk':view==='cam');$('top').hidden=!playing;$('bSens').hidden=view!=='walk';
 $('ring').hidden=!(playing&&net&&view==='god'&&W.crew.includes(ME())&&times(ME())>=LV());
 goalUI(true);
 $('guide').hidden=!playing||touch||(view==='cam'&&!net)||(net&&view==='god');
 $('guide').style.bottom=view==='cam'?'124px':'';$('guide').textContent=view==='cam'?'1〜8 カメラ / F 照明 / G シャッター':'WASD 移動 / マウス 見回す / Shift 走る / E 調べる / Q 振り向く'+(net?'':' / 1・2・3 視点');
 resize();
}
function goalUI(force){const ck=view==='walk'?'':'閉館まで '+mmss(left())+'　';const t=view==='cam'?(net?ck+'アルキの目的：'+goal():ck+'アルキは立ち止まっています。映すと怪異は止まりますが、長く映すと慣れられます'):view==='god'?ck+(net?'目的：'+goal():'全体が見えます（このままアルキも動かせます）'):'目的：'+goal();if(force||goalUI.t!==t){goalUI.t=t;$('goal').textContent=t;}}
function opsUI(){if($('ops').hidden)return;const c=CAMS[camI],can=LITR.includes(c.room),on=!!lights[c.room],f=flo(ROOMS[c.room].r[1]),p=Math.round(pw),q=Math.ceil(shut[f]);
 const k=[p,on,q,f,nLit(),pwLock,camI,F.power].join();if(opsUI.k===k)return;opsUI.k=k;$('bar').style.width=pw/pwMax()*100+'%';$('bar').style.background=pwLock||pw<20?'#ff7a6b':'#e8b04a';$('pNum').textContent=p;
 $('bLight').setAttribute('aria-pressed',on);$('bLight').textContent=!can?'この部屋の照明は切れている':on?c.n+'の照明を消す':pwLock?'充電中…':nLit()>=TUNE.maxLights?'照明は2か所まで':c.n+'の照明を点ける';$('bLight').disabled=!can||!on&&(pwLock||nLit()>=TUNE.maxLights);
 $('bShut').textContent=q>0?`${f+1}階シャッター閉鎖中 ${q}秒`:`${f+1}階のシャッターを下ろす（電力${TUNE.shutCost}）`;$('bShut').disabled=q>0||pwLock||pw<TUNE.shutCost;}
$('bLight').onclick=()=>{$('bLight').blur();if(view==='cam'&&playing)act('light',camI);};
$('bShut').onclick=()=>{$('bShut').blur();if(view==='cam'&&playing)act('shut',flo(ROOMS[CAMS[camI].room].r[1]));};
PHONES.forEach((k,i)=>{const b=document.createElement('button');b.textContent=ROOMS[k].n;b.onclick=()=>{b.blur();if(ringT<=0&&playing){act('ring',i);ringT=TUNE.ringWait;}};$('ringB').append(b);});let ringT=0;
function setView(v){if(enc||!playing||net)return;if(pl.hid)unhide();closeKp();view=v;if(v!=='walk'&&document.pointerLockElement)document.exitPointerLock();ui();}
document.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{b.blur();setView(b.dataset.v);});
const R=n=>Math.random()*n|0;
const resetMo=()=>Object.assign(mo,{x:NEST[0],z:NEST[1],mode:'wait',t:0,bang:0,lost:0,sus:0,look:0,last:'',hold:0,sm:{},flee:0,balk:0,st:0,tr:0,trTo:null,slow:1});
// 進行役だけが呼ぶ：世界を最初の状態に戻して始める
function newWorld(crew){setDf(df);resetMo();DOORS.forEach(d=>{d.open=false;d.locked=!!d.lk;});time=0;camOff={i:-1,t:0};dec={i:-1,x:0,z:0,t:0};decT=70;F={};NUM=[100+R(900),10+R(90),R(100)];lights={};shut=[0,0];pw=TUNE.powerMax;pwLock=false;
 const n=crew.length+(net?members().filter(m=>m.r==='mihari').length:0);Object.assign(ut,{on:n>=5||wantUt?1:0,x:ROOMS.ma.r[0]+3,z:ROOMS.ma.r[1]+2.6,yaw:0,t:TUNE.utFirst});
 W={g:W.g+1,play:1,end:'',c:{},esc:{},crew,G:null,U:null,V:null,bt:{},df};begin();}
const wantUt=new URLSearchParams(location.search).has('u');let decT=70;
const startAt=i=>i%2?{x:10.6+(i>1?1.2:0),z:ZO-1.9,yaw:Math.PI*.55}:{x:10+(i>1?-1.2:0),z:5.6,yaw:0};
// 全員の端末で呼ばれる：自分の画面をゲーム開始にする
function begin(){gSeen=W.g;const i=W.crew.indexOf(ME());if(net&&i<0&&role==='aruki')role='watch';Object.assign(pl,{pitch:0,still:0,hid:0,hidT:0},startAt(Math.max(0,i)));DOORS.forEach(d=>{d.a=d.open?1.9:0;d.was=d.open;d.wl=d.locked;});seen={li:Object.keys(lights).join(),sh:shut.map(v=>v>0),F:Object.assign({},F),G:W.G?W.G.n:0,U:W.U?W.U.n:0,V:W.V?W.V.n:0,esc:Object.assign({},W.esc),ph:phase(),bt:Object.assign({},W.bt)};enc=fx=spook=null;fade=dark=wake=0;fadeF=null;spin=0;stick=look=null;$('pad').hidden=true;camI=0;run=false;closeKp();note();$('hide').hidden=true;$('bRun').setAttribute('aria-pressed','false');for(const k in keys)delete keys[k];
 view=!net||i>=0&&active(ME())?'walk':role==='mihari'?'cam':'god';snap=true;$('msg').hidden=true;$('ov').hidden=true;playing=true;ui();if(view==='walk'&&time<5)say(i%2?'2階の図書室で目を覚ました。もう閉館している':'1階の玄関ホール。扉が開かない',5);if(!touch&&view==='walk')lock();}
function finish(){playing=false;enc=fx=spook=null;$('msg').hidden=$('hint').hidden=$('hide').hidden=true;closeKp();note();$('pad').hidden=true;if(document.pointerLockElement)document.exitPointerLock();$('blk').style.opacity=0;
 const ok=Object.keys(W.esc),win=W.end==='win';
 $('oT').textContent=win?'脱出成功':W.end==='late'?'閉館時間':net?'全員捕まった':'捕まった';
 $('oB').textContent=(W.end==='late'?'15分たって、出口が完全に閉まった。':mmss(time).replace(':','分')+'秒。')+(win?net?`脱出：${ok.map(nameOf).join('、')}（${W.crew.length}人中${ok.length}人）`:`捕まった回数は${times('me')}回。`:'');$('oC').textContent=win?'':'出口の番号は毎回変わります。';
 $('go').textContent='もう一度';$('go').hidden=$('multi').hidden=!!net;$('lobby').hidden=!net;$('ov').hidden=false;ui();lobbyUI();}
$('go').onclick=()=>{audio();newWorld(['me']);};


# 「見続けると慣れられる」ルール。mkr.py の後に実行する
exec(open('/tmp/t/mkr.py').read())
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const TUNE={","const TUNE={stare:7,forget:.4,camDead:12,",)
r("function watched(){","// 映し続けると慣れられ、最後はカメラを止められる\nlet camOff={i:-1,t:0};\nfunction watched(){")
r("if(!c||roomAt(mo.x,mo.z)!==c.room)continue;","if(!c||roomAt(mo.x,mo.z)!==c.room||camOff.t>0&&camOff.i===q.cam)continue;")
r(" frozen=watched();if(frozen)return;"," frozen=watched();if(mo.mode==='wait'&&mo.t<TUNE.firstMove){mo.t+=dt;return;}\n if(frozen){mo.st+=dt/TUNE.stare;if(mo.st<1)return;mo.st=.4;frozen=false;const k=roomAt(mo.x,mo.z);camOff={i:CAMS.findIndex(c=>c.room===k),t:TUNE.camDead};}else mo.st=Math.max(0,mo.st-dt*TUNE.forget/TUNE.stare*2.5);")
r("time=0;hasKey=power=sawExit=false;lights={};shut=0;","time=0;mo.st=0;camOff={i:-1,t:0};hasKey=power=sawExit=false;lights={};shut=0;")
r("if(shut>0)shut=Math.max(0,shut-dt);","if(shut>0)shut=Math.max(0,shut-dt);if(camOff.t>0)camOff.t=Math.max(0,camOff.t-dt);")
r("mo.bang>0?1:0],d:","mo.bang>0?1:0,+(mo.st||0).toFixed(2),camOff.t>0?camOff.i:-1,Math.ceil(camOff.t)],d:")
r("mo.knock=!!m[6];","mo.knock=!!m[6];mo.st=num(m[7],0);camOff={i:num(m[8],-1),t:num(m[9],0)};")
r("frozen?'見られて固まっている'","frozen?(mo.st>.5?'見られるのに慣れてきた':'見られて固まっている')")
r("映している間、怪異は動けません'","映すと怪異は止まりますが、長く映すと慣れられます'")
r("カメラに映っている間、怪異は動けません。","カメラに映ると怪異は止まります。ただし映し続けると慣れられ、カメラを止められます。")
r(" if(frozen&&!E&&!snap)return;T+=dt;",""" if(frozen&&!E&&!snap){const c=CAMS.find(q=>q.room===roomAt(mo.x,mo.z)),g=clamp((mo.st-.45)/.55,0,1);if(c&&g>0){T+=dt;const a=Math.atan2(c.p[0]-mo.x,c.p[2]-mo.z)-mon.rotation.y,y=clamp(Math.atan2(Math.sin(a),Math.cos(a)),-1.5,1.5);head.rotation.y+=(y-head.rotation.y)*(1-Math.exp(-dt*2.2*g));head.rotation.z=head.rotation.z*.98+Math.sin(T*47)*Math.sin(T*3.1)*.05*g;mouth.scale.y=.6+1.1*g;}return;}T+=dt;""")
r('<div id="scan"></div>','<div id="scan"></div><canvas id="nz" width="160" height="100"></canvas><div id="nzt" role="status"></div>')
r("\n#scan{","\n#nz{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;opacity:0;image-rendering:pixelated}#nzt{position:fixed;left:50%;top:44%;transform:translate(-50%,-50%);text-align:center;font-size:18px;font-weight:700;color:#e9f3ea;background:rgba(0,0,0,.72);padding:8px 16px;border-radius:6px;pointer-events:none;max-width:86vw}#nzt:empty{display:none}#nzt.w{top:auto;bottom:178px;color:#ffb3a6;font-size:15px}\n#scan{")
r("function hdFrame(dt,raw){","""// 監視カメラの砂嵐：慣れられるほど濃くなり、止められると何も見えない
const nzG=$('nz').getContext('2d'),nzI=nzG.createImageData(160,100);let nzT=0,nzOff=false;
function camNoise(dt){const on=playing&&view==='cam',off=on&&camOff.t>0&&camOff.i===camI,here=on&&!off&&frozen&&roomAt(mo.x,mo.z)===CAMS[camI].room,a=off?1:here?Math.pow(clamp(mo.st,0,1),1.6)*.5:0;$('nz').style.opacity=a;
 const t=off?'カメラを止められた　復旧まで'+Math.ceil(camOff.t)+'秒':here&&mo.st>.5?'こちらに気づきはじめた。目を離して':'';if($('nzt').textContent!==t){$('nzt').textContent=t;$('nzt').className=off?'':'w';}
 if(off&&!nzOff&&ac)nz(ac.currentTime,.9,'bandpass',2600,1200,.5,.16,ac.destination);if(nzOff!==off)nzT=0;nzOff=off;nzT-=dt;if(a>0&&nzT<=0){nzT=calm?1e9:.08;const d=nzI.data;for(let i=0;i<d.length;i+=4){const v=Math.random()*(off?74:200);d[i]=v*.55;d[i+1]=v;d[i+2]=v*.65;d[i+3]=255;}nzG.putImageData(nzI,0,0);}if(a===0)nzT=0;}
function hdFrame(dt,raw){camNoise(raw);""")
r("get pose(){return{mode:mo.mode,","stepU(dt){update(dt)},get cam(){return camOff},get pose(){return{st:mo.st,mode:mo.mode,")
open('/home/claude/mihariban/index.html','w').write(s)

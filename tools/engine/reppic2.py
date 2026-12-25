import sys;sys.path.insert(0,'/tmp/d')
import shot
_R=shot.R
shot.R=lambda p:(_R(p).replace("lab('ヒトミシリ'+","lab('？'+").replace("'ヒビワレ'],[s.a,'ハラワタ']","'？'],[s.a,'？']") if p.endswith('index.html') else _R(p))
import sys;sys.path.insert(0,'/tmp/d')
from shot import *
import json
with sync_playwright() as p:
    b=launch(p);g=page(b,390,844,q='?x',has_touch=True,is_mobile=True);start(g);J=g.evaluate;J("window.RT=(a,b)=>{const S=proto,t=S.ROOMS[b].z[0];let z=S.zoneAt(S.pl.x,S.pl.z),n=0;while(n++<9){if(z===t)return null;const v=S.route(z,t);if(!v||!v.d||!v.d.gap)return v;z=v.d.za===z?v.d.zb:v.d.za;}};0")
    J("""window.sim=(watch,seed,df)=>{document.querySelector('[data-df="'+df+'"]').click();const S=proto;S.fr0=null;S.see0=0;document.getElementById('go').click();S.setView('walk');const log=[];let t=0,cap=0,capAt=[];
     // 1人で全部まわる自動プレイ（走らない・逃げない）
     const T=[['office',9.7,-2.2,'see'],['st1',22.7,-1.7,'up'],['lib',9.9,-18.45,'card'],['mb',19,-20.2,'lev'],['st2',22.7,-19.7,'down'],['office',9.7,-2.2,'safe'],['office',13.1,-3.3,'sw'],['store',19.2,-2.6,'power'],['kitchen',16.2,4.9,'fr'],['st1',22.7,-1.7,'up'],['mu',2.3,-11.9,'piano'],['st2',22.7,-19.7,'down'],['entry',10,6,'code'],['entry',10,6,'exit']];
     let k=0,wait=0,path=null,look=true;const cams=document.querySelectorAll('#cams button'),rm=['entry','office','corr','hall','wa','lib','mb','corr2'];
     const near=(r,x,z)=>{const f=S.flo(z);return S.gpath(f,S.pl.x,S.pl.z,x,z)};
     while(S.s.playing&&t<900){t+=.05;const P=S.pl;
      if(S.me.held>0){S.doUse();S.stepU(.05);S.stepU(.05);S.stepU(.05);t+=.1;continue;}if(S.s.enc||S.s.fade>0){S.stepU(.05);path=null;continue;}
      if(S.s.caught>cap){cap=S.s.caught;capAt.push(Math.round(t));}
      if(watch){/* 見張り：怪異のいる部屋を映し、警告が出たら目を離す（反応0.5秒） */const i=rm.indexOf(S.roomAt(S.mo.x,S.mo.z));if(S.pose.st>.85)look=false;if(S.pose.st<.25)look=true;S.fakeCam=look&&i>=0&&S.mo.tr<=0&&!(S.cam.t>0&&S.cam.i===i)?i:-1;}else S.fakeCam=-1;
      if(wait>0){wait-=.05;S.stepU(.05);continue;}
      const[room,tx0,tz0,a0]=T[k],here=S.roomAt(P.x,P.z);let tx=tx0,tz=tz0,a=a0,run=false;
      {const M=S.mo,d=Math.hypot(M.x-P.x,M.z-P.z),same=S.flo(M.z)===S.flo(P.z)&&!(M.tr>0);const fx=-Math.sin(P.yaw),fz=-Math.cos(P.yaw),front=d<.1||((M.x-P.x)*fx+(M.z-P.z)*fz)/d>.4;const vis=same&&d<8&&(front||d<3)&&S.clear(P.x,P.z,M.x,M.z);
       if(vis&&!S.fr0&&!S.s.frozen){S.see0=(S.see0||0)+.05;if(S.see0>.35){let best=null,bs=-1e9;for(const n in S.ROOMS){const r=S.ROOMS[n].r;if(S.flo(r[1])!==S.flo(P.z)||n===here)continue;const x=(r[0]+r[2])/2,z=(r[1]+r[3])/2,v=RT(here,n);if(!v||v.l)continue;const s=(/^st/.test(n)?6:0)+Math.hypot(x-M.x,z-M.z)-Math.hypot(x-P.x,z-P.z)*.9+(n.startsWith('corr')?-3:0);if(s>bs){bs=s;best=[x,z];}}S.fr0=best;S.ft=9;}}else S.see0=0;
       if(S.fr0){S.ft-=.05;if(S.ft<=0||Math.hypot(S.fr0[0]-P.x,S.fr0[1]-P.z)<.7&&!vis&&S.ft<4)S.fr0=null;else{tx=S.fr0[0];tz=S.fr0[1];a='';run=S.ft>4.5;}}}
      if(S.fr0&&/^st/.test(here)&&S.mo.tr<=0){const up=here==='st1';if(Math.hypot(P.x-22.7,P.z-(up?-1.7:-19.7))<.35){Object.assign(P,up?{x:22.7,z:-19.9}:{x:22.7,z:-1.9});S.fr0=null;wait=7;continue;}tx=22.7;tz=up?-1.7:-19.7;S.ft=Math.max(S.ft,5);}
      let gx=tx,gz=tz;
      const sameF=S.flo(P.z)===S.flo(tz);let door=null;
      if(!sameF){const up=S.flo(tz)===1;const L=[22.7,up?-1.7:-19.7];const r=S.roomAt(P.x,P.z);if(r===(up?'st1':'st2')&&Math.hypot(P.x-L[0],P.z-L[1])<.3){Object.assign(P,up?{x:22.7,z:-19.9}:{x:22.7,z:-1.9});wait=1;continue;}gx=L[0];gz=L[1];}
      const dest=S.roomAt(gx,gz);if(here!==dest){const v=RT(here,dest);if(v&&v.d){door=v.d;const s=Math.sign(P.z-door.z)||1,al=Math.abs(P.x-door.x)<.2;gx=door.x;gz=door.z+(al?-.7:.75)*s;if(!door.open&&Math.abs(P.z-door.z)<.95&&al){S.apply('door',door.i,'me',false);wait=.4;continue;}}else if(!v){/* 閉まっている */k=Math.max(0,k-1);continue;}}
      if(!door&&!a&&Math.hypot(gx-P.x,gz-P.z)<.5){S.stepU(.05);P.still+=.05;continue;}if(!door&&Math.hypot(gx-P.x,gz-P.z)<.15){if(a==='see'){S.apply('see',3,'me');wait=3;}if(a==='card'){S.apply('see',4,'me');wait=5;}if(a==='lev'||a==='sw'||a==='power'||a==='piano'){S.apply(a,0,'me');wait=a==='piano'?4:1.5;}if(a==='safe'){wait=4;S.apply('safe',S.NUM[0],'me');S.DOORS[2].locked=false;}if(a==='fr'){S.apply('see',7,'me');wait=4;}if(a==='code'){S.apply('code',S.NUM[1]*100+S.NUM[2],'me');wait=5;}if(a==='exit'){S.apply('exit',0,'me');S.stepU(.05);}k=Math.min(k+1,T.length-1);continue;}
      const al=door&&Math.abs(P.x-door.x)<.2;let q=[gx,gz];if(!al){const pa=near(0,gx,gz);if(pa&&pa.length>2)q=pa[Math.min(3,pa.length-1)];}
      const dx=q[0]-P.x,dz=q[1]-P.z,L=Math.hypot(dx,dz)||1,m=Math.min(L,(run?3.5:2.1)*.05);if(run&&(S.nz=(S.nz||0)-.05)<=0){S.nz=.3;S.noise(P.x,P.z,10);}const _u=0;P.x+=dx/L*m;P.z+=dz/L*m;P.yaw=Math.atan2(-dx,-dz);P.still=0;S.stepU(.05);P.still=0;}
     return {t:Math.round(S.time),end:document.getElementById('oT').textContent,cap:S.s.caught,capAt,k};};0""")
    print(J("sim(1,3,0)"));print(J("[proto.REC.f.length,proto.REC.ev.map(e=>Math.round(e.t)+' '+e.big+' '+e.s),JSON.stringify(proto.awards())]"));g.screenshot(path='/tmp/h/r0.png')
    J("""(()=>{const R=proto.REC;// 3人分に見せかけて表示を確かめる
     R.ids=['me','b','c'];R.names={me:'はる',b:'みお',c:'そら'};R.f.forEach((f,i)=>{const g=R.f[Math.max(0,i-60)],h=R.f[Math.max(0,i-160)];f.p=[f.p[0],g.p[0]&&g.p[0].slice(),h.p[0]&&h.p[0].slice()];});})()""");print(J("JSON.stringify(proto.awards())"))
    J("window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),50)")
    J("document.getElementById('repB').click()");g.wait_for_timeout(6000);g.screenshot(path='/tmp/h/r1.png');J("document.getElementById('repN').click()");g.wait_for_timeout(2600);g.screenshot(path='/tmp/h/r2.png');print(J("document.getElementById('repT').textContent"))
    g.set_viewport_size({'width':1280,'height':720});J("proto.rp.t=proto.rp.a+60;proto.rp.on=true");g.wait_for_timeout(2500);g.screenshot(path='/tmp/h/r3.png');J("document.getElementById('repX').click()");print('閉じた',J("document.getElementById('rep').hidden"));b.close()

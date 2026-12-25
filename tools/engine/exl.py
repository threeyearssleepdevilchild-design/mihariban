import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in ['kominkan','ryokan','hospital','school','aqua']:
        g=page(b,400,300,q='?m='+m+'&k=hibi,kabe,hara');start(g);print(m,g.evaluate("""()=>{const S=proto,o={},E=S.ex;S.setL(0);const t0=S.pl,run=(n,f)=>{for(let i=0;i<n;i++){S.stepU(.05);if(f&&f(i))return i*.05;}return null;};
        S.TUNE.firstMove=1e9;S.TUNE.ngFirst=1e9;S.TUNE.tEnd=1e9;S.TUNE.t1=S.TUNE.t2=1e9;S.DOORS.forEach(d=>{d.locked=false;});
        // ヒビワレ：廊下で背を向けていると来る、見ると止まる
        const c=S.ZONES.filter(q=>S.ROOMS[q.k].hub&&q.f===0).sort((a,b)=>Math.max(b.r[2]-b.r[0],b.r[3]-b.r[1])-Math.max(a.r[2]-a.r[0],a.r[3]-a.r[1]))[0].r,X=c[2]-c[0]>c[3]-c[1],A=X?[c[0]+.8,(c[1]+c[3])/2]:[(c[0]+c[2])/2,c[1]+.8],B=X?[Math.min(c[2]-.8,A[0]+7),A[1]]:[A[0],Math.min(c[3]-.8,A[1]+7)];
        E.hara.x=E.hara.tx=900;E.kabe.cool=1e9;Object.assign(S.pl,{x:B[0],z:B[1],yaw:X?Math.PI/2:0,hid:0});Object.assign(E.hibi,{x:A[0],z:A[1],cool:0,path:null});run(60);o.見ている間に動いた距離=+Math.hypot(E.hibi.x-A[0],E.hibi.z-A[1]).toFixed(2);
        S.pl.yaw+=Math.PI;const T=run(400,()=>S.me.crack>0);o.背を向けて触られるまで=T;o.ヒビ=+S.me.crack.toFixed(1);run(60);o.そのあとの場所=S.ROOMS[S.roomAt(E.hibi.x,E.hibi.z)].n;
        // カベガオ
        E.hibi.cool=1e9;const i=S.KSPOT.findIndex(s=>s.f===0),s=S.KSPOT[i],nx=s.ax==='z'?0:s.s,nz=s.ax==='z'?s.s:0;Object.assign(E.kabe,{i,cool:0,t:0,p:0});Object.assign(S.pl,{x:s.x+nx*1.5,z:s.z+nz*1.5});run(60);const p0=E.kabe.p;Object.assign(S.pl,{x:s.x+nx*.6,z:s.z+nz*.6});const t1=run(60,()=>S.me.held>0);const x0=S.pl.x;let k=0;const t2=run(200,()=>{if(++k%5===0)S.doUse();return S.me.held<=0;});o.カベガオ=['離れていれば',+p0.toFixed(2),'つかむまで',t1,'連打で脱出',t2,'候補',S.KSPOT.length].join(' ');
        // ハラワタ
        E.kabe.cool=1e9;E.kabe.hold=0;Object.assign(E.hara,{x:B[0],z:B[1],tx:B[0],tz:B[1],p:1,cool:0});Object.assign(S.pl,{x:B[0]+.3,z:B[1]});run(3);o.ハラワタ='走れない '+S.me.tang.toFixed(1);
        // 3体を30分動かす
        S.me.tang=0;document.getElementById('go').click();S.TUNE.firstMove=1;S.TUNE.sight=S.TUNE.feel=0;S.TUNE.ngFirst=1e9;S.TUNE.tEnd=1e9;S.TUNE.t1=S.TUNE.t2=1e9;S.DOORS.forEach(d=>d.locked=false);const n={hibi:0,kabe:0,hara:0};let last=0,rooms=new Set(),hp=[E.hara.x,E.hara.z],hd=0,spots=new Set(),bad=0;const st=performance.now();
        for(let i=0;i<36000;i++){if(i%200===0){const q=S.ZONES[(i/200*7)%S.ZONES.length|0].r;Object.assign(S.pl,{x:(q[0]+q[2])/2,z:(q[1]+q[3])/2,yaw:i,hid:0});}S.stepU(.05);if(S.W.T&&S.W.T.n!==last){last=S.W.T.n;n[S.W.T.k]++;}rooms.add(S.roomAt(E.hibi.x,E.hibi.z));spots.add(E.kabe.i);hd+=Math.hypot(E.hara.x-hp[0],E.hara.z-hp[1]);hp=[E.hara.x,E.hara.z];if(!S.ROOMS[S.roomAt(E.hara.x,E.hara.z)].hub)bad++;}
        o.回数30分=JSON.stringify(n)+' 部屋'+rooms.size+' 壁'+spots.size+' ハラワタ移動'+hd.toFixed(0)+'m 廊下の外'+bad+' '+Math.round(performance.now()-st)+'ms';return JSON.stringify(o);}"""));g.close()
    b.close()

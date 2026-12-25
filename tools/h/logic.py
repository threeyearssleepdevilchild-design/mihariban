import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate
    J("""window.S=proto;S.NUM[3]=0;S.setLay(0);S.TUNE.firstMove=99999;
    window.at=(x,z,tx,tz)=>{Object.assign(S.pl,{x,z,yaw:Math.atan2(-(tx-x),-(tz-z))});for(let i=0;i<40;i++)S.stepU(.03);return S.s.use};
    window.use=(x,z,tx,tz)=>{const u=at(x,z,tx,tz);S.doUse();for(let i=0;i<50;i++)S.stepU(.03);return u+' → '+document.getElementById('msg').textContent.slice(0,40)+' ['+S.roomAt(S.pl.x,S.pl.z)+']'}""")
    U=lambda n,*a:print(n,'|',J(f"use({','.join(map(str,a))})"),'| 目的:',J("S.goal()"))
    U('出口',10,5.9,10,7.1);U('金庫',9.6,-2.2,8.8,-2.2);J("for(const c of '000')S.kpKey(c)");J("for(let i=0;i<20;i++)S.stepU(.03)");print('誤番号',J("[document.getElementById('msg').textContent,S.mo.mode,S.s.hasKey]"))
    U('階段上',22,-1.7,22,-3.1);U('図書室',9.9,-19.0+1,9.9,-19.2)
    print(' 紙:',J("document.getElementById('note').innerText.replace(/\\n+/g,'/')"),J("S.NUM"));J("S.doUse()")
    U('レバー',19,-20.2,19.8,-20.2);U('階段下',22,-19.7,22,-21.1)
    U('給湯室メモ',16.2,5.2,17,5.2);J("S.doUse()")
    U('金庫',9.6,-2.2,8.8,-2.2);J("for(const c of String(S.NUM[0]))S.kpKey(c);for(let i=0;i<20;i++)S.stepU(.03)");print('正番号',J("[document.getElementById('msg').textContent,S.s.hasKey,S.goal()]"))
    U('スイッチ',13.1,-3.3,13.85,-3.3);U('倉庫扉',17,.8,17,0);U('倉庫扉開',17,.8,17,0);U('電源',19,-3,19.8,-3)
    U('音楽室扉',3.5,-16.2,3.5,-15.4);U('楽譜',2.3,-11.9,3.5,-11.55);print(' 紙:',J("document.getElementById('note').innerText.replace(/\\n+/g,'/')"));J("S.doUse()")
    U('電池',17.8,-13.2,17.8,-12.1);U('はしご',1.4,-19.3,.45,-19.3);U('はしご上',1.3,-1.3,.45,-1.3)
    U('ロッカー',19.1,-12.8,19.9,-12.8);print(' 隠れた',J("[S.s.hid,S.pl.x]"));J("S.doUse()");print(' 出た',J("[S.s.hid,S.pl.x]"))
    U('出口入力',10,5.9,10,7.1);J("for(const c of String(S.NUM[1])+String(S.NUM[2]).padStart(2,'0'))S.kpKey(c);for(let i=0;i<20;i++)S.stepU(.03)");print('暗号',J("[document.getElementById('msg').textContent,S.goal()]"))
    U('脱出',10,5.9,10,7.1);print(J("[document.getElementById('oT').textContent,document.getElementById('oB').textContent]"))
    # 怪異だけを30分歩かせる
    print(J("""(()=>{document.getElementById('go').click();const m=S.mo;S.TUNE.firstMove=1;S.TUNE.tEnd=1e9;S.TUNE.t1=1e9;S.TUNE.t2=1e9;S.TUNE.sight=0;S.TUNE.feel=0;Object.assign(S.pl,{x:21.4,z:5.6});S.F.lad=1;S.DOORS.forEach(d=>d.locked=false);const vis={},n={},stuck=[];let last=[m.x,m.z],lt=0,tr=0;
     for(let t=0;t<1800;t+=.05){S.stepU(.05);const k=m.tr>0?'移動中':S.roomAt(m.x,m.z);vis[k]=(vis[k]||0)+.05;if(m.tr>0&&!n.p)tr++;n.p=m.tr>0;if(Math.hypot(m.x-last[0],m.z-last[1])>.4||m.tr>0){last=[m.x,m.z];lt=t;}else if(t-lt>9){stuck.push([k,m.x.toFixed(1),m.z.toFixed(1),m.mode,m.tx.toFixed(1),m.tz.toFixed(1)].join(' '));lt=t;}
      for(const q of S.solids[S.flo(m.z)])if(m.x>q[0]+.05&&m.x<q[2]-.05&&m.z>q[1]+.05&&m.z<q[3]-.05&&Math.min(q[2]-q[0],q[3]-q[1])>.2)n.in=(n.in||0)+.05;}
     return JSON.stringify({滞在秒:Object.fromEntries(Object.entries(vis).map(([k,v])=>[(S.ROOMS[k]||{n:k}).n,Math.round(v)])),階移動:tr,詰まり:stuck.length,例:stuck.slice(0,8),家具内秒:n.in})})()"""))
    b.close()

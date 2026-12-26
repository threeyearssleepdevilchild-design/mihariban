import sys;sys.path.insert(0,'/tmp/d')
import shot;from shot import *
M='/home/claude/mihariban/maps/';R0=shot.R
V=dict(kominkan=(2.5,3.0,-2.62,.03,lambda t:t.replace("hina(4.6,6.92);","hina(4.6,6.92);shroudAt(4.75,5.75,3.14);",1)),ryokan=(3.55,-23.3,1.5,.0,lambda t:t.replace("for(let k=0;k<3;k++)for(let j=0;j<9;j++)stDoll","shroudAt(.55,ZO+.0,1.57);for(let k=0;k<3;k++)for(let j=0;j<9;j++)stDoll",1)),
 aqua=(4.5,-5.0,.95,0,lambda t:t.replace("for(let k=0;k<3;k++)jelly(","for(let k=0;k<0;k++)jelly(",1)),depart=(26.4,-33.1,-.35,-.02,lambda t:t))
with sync_playwright() as p:
    b=launch(p);out=[]
    for m,(x,z,y,pt,f) in V.items():
        src=open(M+m+'.js').read()
        for v in(0,1):
            s=f(src) if v else src
            if m=='depart':s=src.replace("export default {","for(const m of MAN)if(m[1]<ZO-3&&m[1]>ZO-9)m[2]="+("PI+.3*Math.sin(m[0]*9)" if v==0 else "Math.atan2(26.4-m[0],ZO-3.1-m[1])")+";\nexport default {",1)
            elif v:assert s!=src,m
            open('/tmp/h/tmpmap.js','w').write(s);shot.R=lambda q:R0('/tmp/h/tmpmap.js') if q.endswith(f'maps/{m}.js') else R0(q)
            g=page(b,1000,625,q=f'?k=0&m={m}');shot.R=R0;start(g);J=g.evaluate
            J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.ngFirst=1e9;proto.setView('walk');for(const m of [proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait'});for(const i of ['msg','top','guide','hint','act','goal','lv'])document.getElementById(i).style.display='none'");g.wait_for_timeout(5000)
            J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:{pt},hid:0}});proto.step(25);proto.hdFrame(.4,.4);proto.render()");fn=f'/tmp/h/in_{m}{v}.png';g.screenshot(path=fn);out.append(fn);g.close()
    sheet(out,'/tmp/h/in_new.png',2,1000,625,.7);b.close()

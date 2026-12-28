import sys;sys.path.insert(0,'/tmp/d')
import shot;from shot import *
exec(open('/tmp/h/pf2.py').read().split('with sync')[0].split('import Image')[1].replace("M=sys.argv[1:]or['kominkan']",""))
R0=shot.R
with sync_playwright() as p:
    for m in('kominkan','yuen'):
        for name,f,lv in(('前の版 最高(PCの初期設定)','/tmp/h/old.html',2),('前の版 しっかり3D','/tmp/h/old.html',1),('今回 最高',0,2),('今回 ふつう',0,1),('今回 軽い',0,0)):
            shot.R=(lambda q,f=f:R0(f if f and q.endswith('dev/index.html') else q))
            b=launch(p);g=page(b,640,360,q='?m='+m);start(g);g.wait_for_timeout(4000);g.evaluate("()=>{const S=proto;S.newWorld(['me']);S.TUNE.firstMove=1e9;S.ex.on={};S.pl.yaw+=.4;S.step(3,.03)}")
            g.evaluate(f"proto.setLv({lv})");x=g.evaluate(MS,3);print(m,name,x,g.evaluate("proto.q?proto.q.cul:0"),flush=True);b.close()

# 2つ目の謎を、進行役でない人が操作する
import re
s=open('/tmp/h/gdnet.py').read();i=s.index("    opn('M','mihari')");s=s[:i].replace('?qz=0','?qz=1&m=school')
s+='''    opn('M','mihari');W=lambda ms:P['M'].wait_for_timeout(ms);W(3500);opn('A','aruki');W(1500);opn('B','aruki');W(4000)
    H=P['M'];H.evaluate("document.getElementById('begin').click()");W(6000);H.evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;proto.TUNE.sight=0;proto.TUNE.boo=0;0")
    print({n:g.evaluate("[proto.QU&&proto.QU.alt,JSON.stringify(proto.Q)]") for n,g in P.items()})
    N=['3番','8番','14番','21番'];m=H.evaluate("proto.Q.m")
    def do(g,re_):
        r=g.evaluate("""re=>{const S=proto,R=new RegExp(re);for(const t of S.targets()){if(!R.test(t.t))continue;for(let r=.5;r<1.5;r+=.2)for(let a=0;a<6.28;a+=.4){const x=t.x+Math.cos(a)*r,z=t.z+Math.sin(a)*r;if(!S.roomAt(x,z))continue;Object.assign(S.pl,{x,z});S.collide(S.pl,.27);if(Math.hypot(S.pl.x-x,S.pl.z-z)>.02)continue;S.pl.yaw=Math.atan2(-(t.x-x),-(t.z-z));const u=S.findUse();if(u&&R.test(u.t)){S.doUse();return u.t}}}return null}""",re_);W(2500);return r
    KD=['あおい','けんた','みさき','ゆうと']
    for j in range(4):
        g=P['AB'[j%2]];k=int(m[j]);print(do(g,'^'+N[k]+'.*拾う'),P['B'].evaluate("proto.Q.s"),end=' → ');print(do(g,KD[j]+'の靴箱に'),P['M'].evaluate("proto.Q.s"))
    print('鍵',{n:g.evaluate("[proto.F.key,document.getElementById('goal').textContent]") for n,g in P.items()});b.close()
'''
open('/tmp/h/altnet_.py','w').write(s);exec(compile(s,'altnet','exec'))

import sys,time,re
from playwright.sync_api import sync_playwright
F=sys.argv[1]
TH=open('/tmp/t/node_modules/three/build/three.module.js').read();D='/home/claude/mihariban/';H={'Access-Control-Allow-Origin':'*'}
open('/tmp/t/app.html','w').write(open(D+F).read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':780,'height':360});c.set_default_timeout(90000);c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-wf','1');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),120)")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H));c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H));c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open(D+'maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P=[];U='http://127.0.0.1:9001/app?m=kominkan'
    for i in range(4):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');g.fill('#nm','S%d'%i);U=g.url;P.append(g)
        if i==0:g.wait_for_timeout(4000)
    h=P[0];W=h.wait_for_timeout;W(4000);h.evaluate("document.getElementById('begin').click()");W(5000)
    h.evaluate("()=>{const S=proto;S.TUNE.firstMove=1e9;const id=S.W.crew[1];S.W.wf=[id];S.W.wc={[id]:[30,30,30,0]};S.net.acc=9}");W(2500);w=P[1];id=w.evaluate("proto.ME()")
    B=lambda:w.inner_text('#wf1')+('｜押せない' if w.evaluate("document.getElementById('wf1').disabled") else '｜押せる')
    ST=lambda t:print(t,B(),'進行役',h.evaluate("[proto.W.wc[proto.W.crew[1]].map(x=>+x.toFixed(1)),proto.W.sd]"),'msg',w.inner_text('#msg'))
    GO=lambda d:(w.evaluate("d=>{const S=proto,D=S.DOORS[d];Object.assign(S.pl,{x:D.x,z:D.z+(D.z>-9?1:-1)*(d<3?1:-1)*.9})}",d),W(1800))
    GO(0);ST('開始直後')
    h.evaluate("()=>{const c=proto.W.wc[proto.W.crew[1]];c[1]=.5}");W(3000);ST('1回たまる')
    h.evaluate("()=>{const c=proto.W.wc[proto.W.crew[1]];c[1]=.5}");W(3000);ST('2回たまる');w.screenshot(path='/tmp/h/sd1.png')
    # 人が扉の間に立つ
    h.evaluate("()=>{const S=proto,D=S.DOORS[0];D.open=true;Object.assign(S.pl,{x:D.x,z:D.z});S.net.acc=9}");W(2500);w.evaluate("document.getElementById('wf1').click()");W(1500);ST('人が立っている')
    h.evaluate("()=>{const S=proto,D=S.DOORS[0];Object.assign(S.pl,{x:D.x+4,z:D.z+1.2})}");W(2000);w.evaluate("document.getElementById('wf1').click();document.getElementById('wf1').click()");W(1800);ST('1枚目(連打)');print('閉まった',h.evaluate("proto.DOORS[0].open"))
    GO(1);ST('次の扉の前');w.evaluate("document.getElementById('wf1').click()");W(1800);ST('2枚目');w.evaluate("document.getElementById('wf1').click()");W(1000);ST('空で押す');w.screenshot(path='/tmp/h/sd2.png')
    print('ほかの人が開ける',h.evaluate("(()=>{const S=proto,g=S.roster;S.apply('door',1,S.ME());return S.DOORS[1].open})()"))
    h.evaluate("()=>{const S=proto,c=S.W.wc[S.W.crew[1]];c[1]=.5;S.W.sd.forEach(v=>v[1]=.5)}");W(3000);ST('回復と解除');print('開く',h.evaluate("(()=>{const S=proto;S.apply('door',1,S.ME());return S.DOORS[1].open})()"),h.evaluate("proto.W.lg"));b.close()

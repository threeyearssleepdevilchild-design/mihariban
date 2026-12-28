import sys,time,re
from playwright.sync_api import sync_playwright
F=sys.argv[1]
TH=open('/tmp/t/node_modules/three/build/three.module.js').read();D='/home/claude/mihariban/';H={'Access-Control-Allow-Origin':'*'}
open('/tmp/t/app.html','w').write(open(D+F).read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':200,'height':300});c.set_default_timeout(90000);c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-wf','1');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),120)")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H));c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H));c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open(D+'maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P=[];U='http://127.0.0.1:9001/app'
    for i in range(4):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');g.fill('#nm','V%d'%i);U=g.url;P.append(g)
        if i==0:g.wait_for_timeout(4000)
    h=P[0];W=h.wait_for_timeout;W(5000);h.evaluate("document.getElementById('begin').click()");W(6000);print('試合',[g.evaluate("[proto.playing,proto.W.wm]") for g in P])
    ids=h.evaluate("proto.W.crew");h.evaluate("proto.W.esc[proto.W.crew[0]]=1");W(2500);print('出口の残り',h.evaluate("proto.W.vl"),h.inner_text('#goal'))
    h.evaluate("()=>{for(const i of proto.W.crew)proto.W.esc[i]=1}");W(4000);T=lambda:[g.inner_text('#vtT')[:40] for g in P]
    print('投票',T());V=lambda g:g.evaluate("document.querySelector('#vtL button').click()")
    for g in P[:3]:V(g)
    W(12000);print('3人だけ投票して12秒後',h.evaluate("[proto.W.vp,proto.W.vl]"),T()[0])
    P[3].evaluate("Object.defineProperty(document,'hidden',{get:()=>window.__hd||false});window.__hd=true;document.dispatchEvent(new Event('visibilitychange'))");W(10000);print('4人目が画面を離れて10秒',h.evaluate("[proto.W.vp,proto.W.vl]"));P[3].evaluate("window.__hd=false;document.dispatchEvent(new Event('visibilitychange'))");W(2500)
    V(P[3]);W(3000);print('全員投票の3秒後',h.evaluate("[proto.W.vp,proto.W.vl]"),T()[1]);W(9000);print('その9秒後',[g.evaluate("[proto.W.vp,document.getElementById('oT').textContent,proto.net.host]") for g in P])
    h.evaluate("document.getElementById('begin').click()");W(6000);print('次の試合',[g.evaluate("[proto.playing,proto.W.vp]") for g in P])
    h.evaluate("()=>{for(const i of proto.W.crew)proto.W.esc[i]=1}");W(4000)
    for g in P[:3]:V(g)
    P[3].close();W(42000);print('1人が抜けて42秒後',h.evaluate("[proto.W.vp,proto.W.wr]"));b.close()

from playwright.sync_api import sync_playwright
import json,re,sys
TH=open('/tmp/t/node_modules/three/build/three.module.js').read()
HTML=open('/home/claude/mihariban/dev/index.html').read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t')
assert '127.0.0.1:9000' in HTML
open('/tmp/t/app.html','w').write(HTML);H={'Access-Control-Allow-Origin':'*'}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':200,'height':300},has_touch=True,is_mobile=True);c.set_default_timeout(90000)
    c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-df','1');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),70)")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H))
    c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H))
    c.route(re.compile('/mdl/'),lambda r:r.fulfill(body=open('/home/claude/mihariban/mdl/'+r.request.url.split('/mdl/')[-1],'rb').read(),content_type='image/webp' if r.request.url.endswith('webp') else 'application/octet-stream'))
    c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open('/home/claude/mihariban/maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P={};U0=['http://127.0.0.1:9001/app']
    def opn(n,role):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',n,str(e)[:400]))
        g.goto(U0[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U0[0]=g.url;g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={role}]').click()");P[n]=g
    opn('A','aruki');P['A'].wait_for_timeout(3500);opn('B','aruki');P['A'].wait_for_timeout(1500);opn('D','mihari');W=lambda ms:P['A'].wait_for_timeout(ms);W(5000);ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    h=[n for n in P if P[n].evaluate("proto.net.host")][0];H1=P[h];o=[n for n in 'AB' if n!=h][0];O=P[o];print('進行役',h)
    H1.evaluate("document.getElementById('begin').click()");W(4500);H1.evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;proto.TUNE.boo=0;0")
    ALL("proto.TUNE.boo=0")
    H1.evaluate("proto.MA.kd=3;Object.assign(proto.mo,{mode:'roam',x:4,z:1.4,hold:0});0");W(1500);J1="[proto.mo.kd,proto.mon.children.filter(c=>c.visible).length,!!(proto.rigs.warai&&proto.rigs.warai.ok),proto.rigs.warai&&proto.rigs.warai.g.visible]"
    print('種類',ALL(J1));W(6000);print('種類2',ALL(J1))
    O.evaluate("(()=>{const S=proto;for(let i=0;i<4000;i++){const z=S.ZONES[Math.random()*S.ZONES.length|0],r=z.r;Object.assign(S.pl,{x:r[0]+.5+Math.random()*(r[2]-r[0]-1),z:r[1]+.5+Math.random()*(r[3]-r[1]-1),yaw:Math.random()*6.28,hid:0});if(S.jpStart(S.SIG))break;}})()")
    for _ in range(3):W(350);print('仕掛け',ALL("[proto.SIG,!!proto.jp.on,proto.jp.on&&+proto.jp.on.t.toFixed(2)]"))
    W(2500);H1.evaluate(f"(()=>{{const S=proto,o=S.arukis().find(a=>a.id==='{O.evaluate('proto.ME()')}');S.mo.x=o.p.x;S.mo.z=o.p.z+.5;S.grabO(o);}})()");W(1500);print('捕獲',ALL("[proto.s.caught,proto.s.enc,document.getElementById('msg').textContent]"));O.screenshot(path='/tmp/h/kn.png')
    W(16000);print('その後',ALL("[proto.s.enc,document.getElementById('msg').textContent]"));b.close()

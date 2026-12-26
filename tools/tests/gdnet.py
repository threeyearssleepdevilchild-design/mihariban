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
    c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open('/home/claude/mihariban/maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P={};U0=['http://127.0.0.1:9001/app']
    def opn(n,role):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',n,str(e)[:400]))
        g.goto(U0[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U0[0]=g.url;g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={role}]').click()");P[n]=g
    opn('M','mihari');W=lambda ms:P['M'].wait_for_timeout(ms);W(3500);opn('A','aruki');W(1500);opn('B','aruki');W(1500);opn('W','watch');W(4000)
    P['W'].set_viewport_size({'width':844,'height':390});P['M'].evaluate("document.getElementById('begin').click()");W(6000);H=P['M'];H.evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;proto.TUNE.sight=0;proto.TUNE.feel=0;proto.TUNE.boo=0;0")
    gd="[proto.s.view,!document.getElementById('gd').hidden,document.querySelectorAll('#gdL li').length]"
    print('案内が出るか',{n:g.evaluate(gd) for n,g in P.items()});print(P['W'].inner_text('#gdL').replace('\n',' ')[:260])
    P['A'].evaluate("(()=>{const S=proto,l=S.guideL()[1];Object.assign(S.pl,{x:l.x+(l.x>10?-2.4:2.4),z:l.z,hid:0});S.pl.yaw=Math.atan2(S.pl.x-l.x,S.pl.z-l.z)})()");W(1500)
    P['W'].evaluate("[...document.getElementById('eyes').children].find(b=>b.textContent.startsWith('A')).click()");W(4000);P['W'].screenshot(path='/tmp/h/eye.png');print('視点',P['W'].evaluate(gd))
    H.evaluate("(()=>{proto.F.key=1})()");W(2500);print('進むと更新',P['W'].inner_text('#gdL').replace('\n',' ')[:260])
    H.evaluate("(()=>{const S=proto,o=S.arukis().find(o=>o.id!==S.arukis()[0].id);S.W.c[o.id]=9;S.grabO(o)})()");W(12000);print('脱落した人',P['A'].evaluate(gd),P['B'].evaluate(gd),'電話欄',P['B'].evaluate("document.getElementById('ops').hidden"));b.close()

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
    opn('A','aruki');P['A'].wait_for_timeout(3500)
    for n,r in(('B','aruki'),('C','aruki'),('D','mihari'),('E','mihari')):opn(n,r)
    A=P['A'];W=lambda ms:A.wait_for_timeout(ms);W(3500)
    ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    print('ロビー',A.inner_text('#who').replace('\n',' '),'|',A.inner_text('#wait'))
    ST="[new URLSearchParams(location.search).get('m'),new URLSearchParams(location.search).get('mv'),!document.getElementById('lobby').hidden&&!!window.proto&&!!proto.net,proto.net&&proto.net.name,proto.s.role,proto.net&&proto.net.host]"
    print('最初',ALL(ST));first=U0[0]
    for idx,mm in((1,'ryokan'),(4,'aqua')):
        A.evaluate(f"document.querySelectorAll('#dfRow .mapB button')[{idx}].click()");W(14000);print('選んだあと',mm,ALL(ST))
        print(' ',A.inner_text('#who').replace('\n',' '),'|',A.inner_text('#wait'),'|',A.inner_text('#oT'))
    U0[0]=first;opn('F','aruki');W(12000);print('古いリンクで来た人',P['F'].evaluate(ST));print(' ',A.inner_text('#who').replace('\n',' '))
    host=[n for n,v in ALL('proto.net.host').items() if v];print('進行役',host)
    P[host[0]].evaluate("document.getElementById('begin').click()");W(5000);print('開始',ALL("[proto.s.playing,proto.s.view,proto.M.exit.join(),proto.ROOMS[proto.roomAt(proto.pl.x,proto.pl.z)].n,proto.LAY.safe.join()]"))
    b.close()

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
    c.route(re.compile('/img/tex/'),lambda r:r.fulfill(body=open('/home/claude/mihariban/img/tex/'+r.request.url.split('/')[-1],'rb').read(),content_type='image/jpeg'))
    U0[0]+='?m=hospital&an=3'
    opn('A','aruki');P['A'].wait_for_timeout(3500);opn('B','aruki');opn('D','mihari');W=lambda ms:P['B'].wait_for_timeout(ms);W(3000);A=P['A'];B=P['B'];ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    A.evaluate("proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;document.querySelectorAll('#dfRow button[data-df]')[1].click();document.getElementById('begin').click()");W(4500);print('異変',ALL("[proto.an,document.getElementById('rule').textContent,document.getElementById('anN').textContent]"))
    for k in range(16):
        A.evaluate(f"Object.assign(proto.pl,{{x:{8+k*.8},z:1.3,yaw:-1.57}})");B.evaluate(f"Object.assign(proto.pl,{{x:{6+k*.7},z:{-24.8}}})");W(900)
    B.evaluate("Object.assign(proto.pl,{x:15,z:-24.8,yaw:0})");A.evaluate("Object.assign(proto.mo,{x:16,z:-24.8,mode:'chase',tx:15,tz:-24.8,hold:0,ct:1})");W(6000)
    A.evaluate("proto.W.esc[proto.net.id]=1;proto.W.esc[Object.keys(proto.roster).find(k=>proto.roster[k].n==='B')]=1");W(3500)
    print('賞が全員同じ',len(set(ALL("document.getElementById('awd').innerText").values()))==1,A.evaluate("document.getElementById('awd').innerText").replace('\n',' / '))
    print('記録',ALL("[proto.REC.f.length,proto.REC.ev.filter(e=>e.big).map(e=>e.s).join('、'),document.getElementById('repB').hidden]"))
    P['D'].evaluate("document.getElementById('repB').click()");W(1500);print('再生中',P['D'].evaluate("!document.getElementById('rep').hidden"));A.evaluate("document.getElementById('begin').click()");W(4000);print('次の試合で閉じる',P['D'].evaluate("document.getElementById('rep').hidden"),'送信サイズ',max(ALL("JSON.stringify(proto.net.room.peers()[0].presence).length").values()))
    b.close()

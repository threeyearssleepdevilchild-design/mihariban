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
    U0[0]+='?m=ryokan&k=0'
    opn('A','aruki');P['A'].wait_for_timeout(3500);opn('C','aruki');opn('E','watch');W=lambda ms:P['C'].wait_for_timeout(ms);W(3000);A=P['A'];E=P['E'];C=P['C']
    A.evaluate("proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;document.getElementById('begin').click()");W(4500);A.evaluate("proto.TUNE.ngFirst=1e9")
    B="[...document.querySelectorAll('#eyes button')].map(b=>b.textContent+(b.getAttribute('aria-pressed')=='true'?'*':'')).join(' / ')"
    print('観戦の切替',E.evaluate(B),'| アルキには出ない',A.evaluate("document.getElementById('eyes').hidden"))
    E.set_viewport_size({'width':390,'height':844});E.evaluate("proto.setL(1)");E.evaluate("document.querySelectorAll('#eyes button')[1].click()")
    A.evaluate("Object.assign(proto.pl,{x:10,z:2,yaw:-1.57,pitch:-.2})");W(2500);A.evaluate("Object.assign(proto.mo,{x:14,z:2,tx:14,tz:2,mode:'roam'})");W(2500);print('視点',E.evaluate("[proto.s.view,proto.pl.x,proto.pl.z,+proto.pl.yaw.toFixed(2),+proto.pl.pitch.toFixed(2)]"),E.evaluate(B));E.screenshot(path='/tmp/h/eye1.png')
    A.evaluate("proto.Q.d='h0,s1,s2,s3'");W(1500);E.screenshot(path='/tmp/h/eye2.png')
    A.evaluate("Object.assign(proto.pl,{x:.8,z:1.6,yaw:3.1});for(let i=0;i<3;i++)proto.stepU(.03);proto.doUse()");W(1500);print('隠れる',A.evaluate("proto.s.hid"),'隙間表示',E.evaluate("!document.getElementById('hide').hidden"));E.screenshot(path='/tmp/h/eye3.png');A.evaluate("proto.doUse()")
    W(1000);A.evaluate("proto.W.c[proto.net.id]=9");W(2500);print('脱落したら',E.evaluate(B),E.evaluate("document.getElementById('msg').textContent"),'| 脱落者',A.evaluate("proto.s.view"),A.evaluate(B))
    E.evaluate("document.querySelectorAll('#eyes button')[0].click()");W(500);print('全体へ',E.evaluate("proto.s.view"));E.evaluate("document.querySelectorAll('#eyes button')[1].click()");A.evaluate("proto.W.esc[Object.keys(proto.roster).find(k=>proto.roster[k].n==='C')]=1");W(3000);print('終了後',E.evaluate("[document.getElementById('oT').textContent,document.getElementById('lobby').hidden]"))
    b.close()

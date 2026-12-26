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
    opn('M','mihari');W=lambda ms:P['M'].wait_for_timeout(ms);W(3500);opn('A','aruki');W(1500);opn('B','aruki');W(1500);opn('C','aruki');W(1500);opn('W','watch');W(4000)
    for n in'BC':P[n].set_viewport_size({'width':390,'height':740})
    H=P['M'];H.evaluate("document.getElementById('begin').click()");W(6000);H.evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;proto.TUNE.sight=0;proto.TUNE.feel=0;proto.TUNE.boo=0;0")
    st="[proto.s.view,proto.spec,document.getElementById('eyes').hidden,[...document.getElementById('eyes').children].map(b=>b.textContent+(b.getAttribute('aria-pressed')==='true'?'*':'')).join(' / '),proto.pl.x.toFixed(1)+','+proto.pl.z.toFixed(1)]"
    def kill(n):
        H.evaluate("id=>{const S=proto,o=S.arukis().find(o=>o.id===id);S.W.c[id]=9;S.grabO(o)}",P[n].evaluate("proto.ME()"))
        for i in range(60):
            W(1000);r=P[n].evaluate("[proto.s.view,!!proto.enc0,proto.enc0?+proto.enc0.t.toFixed(1):0]")
            if i>1 and r[0]!='walk':break
        print(n,'演出終了まで',i+1,'秒',r);W(1500)
    gd="[!document.getElementById('gd').hidden,[...document.querySelectorAll('.tag.gd')].filter(e=>!e.hidden&&!e.parentNode.hidden).length]"
    kill('B');print('B脱落直後',P['B'].evaluate(st),P['B'].inner_text('#msg'));P['B'].screenshot(path='/tmp/h/dead0.png')
    P['B'].evaluate("document.getElementById('eyes').children[0].click()");W(1500);print('全体へ',P['B'].evaluate(st));P['B'].screenshot(path='/tmp/h/dead2.png');print('案内[一覧,目印] 脱落B',P['B'].evaluate(gd),'観戦W',P['W'].evaluate(gd))
    P['A'].evaluate("Object.assign(proto.pl,{x:14,z:1.3,yaw:1.5})");W(800)
    r=P['B'].evaluate("(()=>{const b=[...document.getElementById('eyes').children].find(b=>/A/.test(b.textContent));if(!b)return 'なし';const q=b.getBoundingClientRect(),e=document.elementFromPoint(q.x+q.width/2,q.y+q.height/2);return [q.width,q.height,e===b,e&&e.id]})()");print('ボタンは押せるか',r)
    P['B'].evaluate("(()=>{const b=[...document.getElementById('eyes').children].find(b=>/A/.test(b.textContent));b&&b.click()})()");W(2500);print('Aの視点',P['B'].evaluate(st),'A本人',P['A'].evaluate("proto.pl.x.toFixed(1)+','+proto.pl.z.toFixed(1)"));P['B'].screenshot(path='/tmp/h/dead1.png');print('案内(A視点) 脱落B',P['B'].evaluate(gd))
    H.evaluate("id=>{proto.W.esc[id]=1}",P['C'].evaluate('proto.ME()'));W(2500);print('案内 脱出C',P['C'].evaluate(gd));print('C脱出後',P['C'].evaluate(st),P['C'].evaluate("document.body.classList.contains('enc')"))
    kill('A');print('Aも脱落→',P['B'].evaluate(st),P['A'].evaluate(st));b.close()

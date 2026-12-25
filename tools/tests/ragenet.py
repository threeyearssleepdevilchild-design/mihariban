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
    opn('A','aruki');P['A'].wait_for_timeout(3500);opn('B','aruki');P['A'].wait_for_timeout(1500);opn('D','mihari');W=lambda ms:P['A'].wait_for_timeout(ms);W(5000);ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    h=[n for n in P if P[n].evaluate("proto.net.host")][0];H1=P[h];o=[n for n in 'AB' if n!=h][0];O=P[o];print('進行役',h)
    H1.evaluate("document.getElementById('begin').click()");W(4500);H1.evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;proto.TUNE.boo=0;0")
    ALL("proto.TUNE.boo=0")
    H1.evaluate("Object.assign(proto.mo,{mode:'roam',x:4,z:1.4,hold:0});proto.rage()");W(700)
    print('怒り',ALL("[proto.mo.rg>0,document.getElementById('msg').textContent,proto.snuffT>0]"))
    for hold in(1,0):
        H1.evaluate("proto.mo.rg=0;proto.mo.roar=0;Object.assign(proto.mo,{mode:'roam',x:19,z:1.4,hold:0});proto.TUNE.sight=0;proto.TUNE.feel=0")
        i=O.evaluate("""(()=>{const S=proto,i=S.HIDES.findIndex((h,i)=>S.flo(h.z)===0&&!S.arr);const h=S.HIDES[i];S.pl.hid&&S.doUse();Object.assign(S.pl,{x:h.x,z:h.z});S.tryHide(i);return i})()""");W(900)
        H1.evaluate(f"(()=>{{const h=proto.HIDES[{i}];Object.assign(proto.mo,{{x:h.x,z:h.z,ck:{{id:'{O.evaluate('proto.ME()')}',t:0,bad:0,w:0}},ckT:0,mode:'search',t:0}});}})()")
        r=[];
        for k in range(12):
            W(500);r.append(O.evaluate("[!!proto.mo.ck,proto.pl.hid,document.getElementById('bm').hidden,!!proto.pl.br]"))
            if hold and k==0:O.evaluate("document.getElementById('bRun').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));document.getElementById('bRun').getAttribute('aria-pressed')!=='true'&&document.getElementById('bRun').click()")
        print('息を止めた' if hold else '止めない',r[0],r[3],r[-1],'捕まった',ALL("[proto.s.caught,JSON.stringify(proto.W.c),proto.s.enc]"),H1.evaluate("[proto.mo.mode,!!proto.mo.ck]"))
    W(6000);print('その後',ALL("[proto.s.enc,proto.roomAt(proto.pl.x,proto.pl.z)]"))
    H1.evaluate("proto.TUNE.sight=9;proto.TUNE.feel=9;Object.assign(proto.mo,{hold:0,mode:'roam',tr:0,x:proto.pl.x,z:proto.pl.z});0")
    W(100);b.close()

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
    opn('A','aruki');P['A'].wait_for_timeout(3500);opn('B','aruki');P['A'].wait_for_timeout(1500);opn('C','aruki');P['A'].wait_for_timeout(1500);opn('D','mihari');W=lambda ms:P['A'].wait_for_timeout(ms);W(5000);ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    h=[n for n in P if P[n].evaluate("proto.net.host")][0];P[h].evaluate("document.querySelectorAll('#dfRow .mapB button')[5].click()");W(22000)
    h=[n for n in P if P[n].evaluate("proto.net.host")][0];H1=P[h];print('進行役',h,ALL("proto.M.exit"))
    ALL("proto.TUNE.boo=0");H1.evaluate("document.getElementById('begin').click()");W(6000);H1.evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;proto.TUNE.sight=0;proto.TUNE.feel=0;0")
    pos="[proto.pl.x,proto.pl.z,proto.mo===proto.MA?'1階':'2階',[proto.MA,proto.MB].map(m=>[+m.x.toFixed(1),+m.z.toFixed(1),m.mode,m.rg>0])]"
    H1.evaluate("(()=>{const k=proto.MA;Object.assign(proto.MA,{x:10,z:-1.3,mode:'chase',hold:0});Object.assign(proto.MB,{x:10,z:-31.3,mode:'search',hold:0});})()");W(900);print('位置',ALL(pos))
    H1.evaluate("proto.useMo(proto.MB);proto.rage();0");W(900);print('2階だけ怒り',ALL(pos))
    # 忘れ物を拾って、そのまま捕まる
    use="""()=>{const S=proto,t=S.targets().filter(t=>/を拾う/.test(t.t))[0];Object.assign(S.pl,{x:t.x,z:t.z,hid:0});t.f();return t.t}"""
    w=[n for n in 'ABC' if n!=h]
    print(P[w[0]].evaluate(use));W(1200);print('持った',ALL("[proto.Q.s,proto.Q.h]"))
    q=P[w[0]].evaluate("[proto.pl.x,proto.pl.z,proto.ME()]")
    H1.evaluate(f"(()=>{{const S=proto,m={q[1]}<-13?S.MB:S.MA;S.useMo(m);const o=S.arukis().find(a=>a.id==='{q[2]}');m.x=o.p.x;m.z=o.p.z+.5;S.grabO(o);}})()");W(1500);print('捕まった',ALL("[proto.s.caught,proto.s.enc,proto.Q.s,proto.Q.h]"));print('位置',ALL(pos));P[w[0]].screenshot(path='/tmp/h/dn.png')
    W(9000);print('その後',ALL("[proto.s.enc,proto.roomAt(proto.pl.x,proto.pl.z),proto.s.playing]"))
    b.close()

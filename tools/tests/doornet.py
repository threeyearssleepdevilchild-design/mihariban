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
    opn('M','mihari');P['M'].wait_for_timeout(3500);opn('A','aruki');P['M'].wait_for_timeout(1500);opn('B','aruki');W=lambda ms:P['M'].wait_for_timeout(ms);W(5000);ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    host=lambda:[n for n in P if P[n].evaluate("proto.net.host")][0]
    P[host()].evaluate("document.querySelectorAll('#dfRow .mapB button')[5].click()");W(22000);h=host();H=P[h];print('部屋主',h)
    H.evaluate("document.getElementById('begin').click()");W(6000);H.evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;proto.TUNE.sight=0;proto.TUNE.feel=0;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,z:-90,hold:1e9});0")
    st="proto.DOORS.map(d=>(d.open?1:0)+(d.locked?2:0)).join('')"
    def door(n,i):
        P[n].evaluate("i=>{const S=proto,d=S.DOORS[i],z=d.ax==='z';Object.assign(S.pl,{hid:0,x:d.x+(z?0:.8),z:d.z+(z?.8:0)});S.pl.yaw=Math.atan2(S.pl.x-d.x,S.pl.z-d.z);}",i);W(500)
        t=P[n].evaluate("(()=>{const u=proto.findUse();proto.doUse();return u&&u.t})()");W(900);return t
    print('Aが2階の扉40を開ける:',door('A',40));r=ALL(st);print('全員の扉が一致:',len(set(r.values()))==1);print(r)
    for i in(2,10,30,46):print('B 扉',i,door('B',i),'| 開いた(全員):',ALL(f"proto.DOORS[{i}].open"));print('  一致',len(set(ALL(st).values()))==1)
    # ② 電話
    print('電話ボタン',ALL("[!document.getElementById('ops').hidden,document.getElementById('bRing').textContent]"))
    P['M'].evaluate("document.getElementById('bRing').click()");P['M'].screenshot(path='/tmp/h/ring_m.png');n0=H.evaluate("proto.W.V?proto.W.V.n:0");P['M'].evaluate("document.querySelector('#ringB button').click()");W(1200);print('鳴った',ALL("proto.W.V&&proto.W.V.k"),P['M'].evaluate("document.getElementById('bRing').textContent"))
    H.evaluate("(()=>{const S=proto,o=S.arukis()[1];S.W.c[o.id]=9;})()");W(1500);print('脱落者に電話が出ない',P['B'].evaluate("[document.getElementById('ops').hidden,proto.s.view]"));P['B'].evaluate("proto.act&&proto.act('ring',0)");b.close()

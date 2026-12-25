from playwright.sync_api import sync_playwright
import json,re,sys
TH=open('/tmp/t/node_modules/three/build/three.module.js').read()
HTML=open('/home/claude/mihariban/dev/index.html').read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t')
assert '127.0.0.1:9000' in HTML
open('/tmp/t/app.html','w').write(HTML);H={'Access-Control-Allow-Origin':'*'}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream','--autoplay-policy=no-user-gesture-required'])
    c=b.new_context(viewport={'width':200,'height':300},has_touch=True,is_mobile=True);c.set_default_timeout(90000)
    c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-df','1');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),70)")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H))
    c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H))
    c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open('/home/claude/mihariban/maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P={};U0=['http://127.0.0.1:9001/app']
    def opn(n,role):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',n,str(e)[:400]))
        g.goto(U0[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U0[0]=g.url;g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={role}]').click()");P[n]=g
    c.grant_permissions(['microphone'])
    c.on('console',lambda m:('voice' in m.text or 'room' in m.text) and print('C',m.text[:200]))
    W=lambda ms:P['A'].wait_for_timeout(ms);ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    for n,r in(('A','aruki'),('B','aruki'),('D','mihari')):opn(n,r);P[n].wait_for_timeout(2500)
    A,B,D=P['A'],P['B'],P['D'];W(1500)
    print('別タブで別人',len(set(ALL("proto.net.id").values()))==3)
    print('準備前',A.evaluate("document.getElementById('begin').textContent"));B.evaluate("document.getElementById('rdB').click()");D.evaluate("document.getElementById('rdB').click()");W(1500);print('準備後',A.evaluate("document.getElementById('begin').textContent"))
    A.set_viewport_size({'width':390,'height':844});W(500);A.screenshot(path='/tmp/h/w0.png');A.evaluate("document.getElementById('cfgB').click()");W(400);A.screenshot(path='/tmp/h/w1.png');A.evaluate("document.querySelectorAll('#dfRow button[data-df]')[1].click();document.getElementById('ov').scrollTop=0")
    W(300);print('始めるボタンの下端',A.evaluate("[document.getElementById('begin').getBoundingClientRect().bottom,innerHeight]"))
    for g in P.values():g.evaluate("document.getElementById('vcB').click()")
    W(6000);A.evaluate("document.getElementById('begin').click()");W(3000);A.evaluate("proto.TUNE.firstMove=1e9;proto.mo.hold=1e9;proto.mo.mode='wait';proto.ex.on={}");print('開始',ALL("proto.s.view"),A.evaluate("proto.an"))
    st="(()=>{const S=proto;return {id:S.net.id,view:S.s.playing?S.s.view:'ロビー',g:S.W.g,x:+S.pl.x.toFixed(1),z:+S.pl.z.toFixed(1),host:S.net.host,crew:S.W.crew.length,c:JSON.stringify(S.W.c),msg:document.getElementById('msg').textContent,vc:S.VO.on?1:0}})()"
    B.evaluate("Object.assign(proto.pl,{x:16,z:-20.2})");A.evaluate("proto.W.c[Object.keys(proto.roster).find(k=>proto.roster[k].n==='B')]=1");W(1800);b0=B.evaluate(st);print('B読み直し前',b0)
    B.reload();W(1500);print('Aから見て',A.evaluate("document.getElementById('msg').textContent"));W(9000);b1=B.evaluate(st);print('B復帰',b1,'同じ人',b0['id']==b1['id'])
    B.evaluate("Object.assign(proto.pl,{x:10.9,z:-15});proto.act?0:0");n0=A.evaluate("proto.DOORS.map(d=>+d.open).join('')")
    print('復帰後の操作',B.evaluate("(()=>{const S=proto;const d=S.DOORS.findIndex(d=>!d.locked&&!d.open);const q=S.DOORS[d];Object.assign(S.pl,{x:q.x,z:q.z+1.1,yaw:0});const u=S.findUse();u&&S.doUse();return u&&u.t})()"));W(1500);print('扉が動いた',n0!=A.evaluate("proto.DOORS.map(d=>+d.open).join('')"))
    a0=A.evaluate(st);A.reload();W(12000);print('進行役Aが読み直し',a0['id']==A.evaluate("proto.net&&proto.net.id"),ALL(st))
    D.reload();W(9000);print('ミハリ復帰',D.evaluate(st),'声',D.evaluate("Object.values(proto.VO.pc).filter(q=>q.ok).length"))
    h=[g for g in P.values() if g.evaluate("proto.net.host")][0]
    h.evaluate("proto.W.an=7;proto.mo.hold=0;proto.mo.mode='roam';proto.TUNE.sight=0;proto.TUNE.feel=0");W(1500);print('声を聞く',A.evaluate("[proto.an,!document.getElementById('vm').hidden,proto.SH2.base,proto.SH2.lv]"))
    A.evaluate("(()=>{const c=new AudioContext(),o=c.createOscillator(),g=window.G9=c.createGain(),d=c.createMediaStreamDestination();c.resume();o.frequency.value=300;o.connect(g).connect(d);o.start();g.gain.value=.045;proto.VO.mic=d.stream.getAudioTracks()[0];proto.SH2.cd=0})()")
    def lv(t,sec):
        m='';mx=0
        for _ in range(sec*4):
            W(250);v=A.evaluate("[document.getElementById('msg').textContent,proto.SH2.lv]");mx=max(mx,v[1]);m=m or('響いた' if '声が' in v[0] else '')
        print(t,'最大',round(mx,2),'反応',m or 'なし','怪異',h.evaluate("proto.mo.mode"))
    lv('ふつうの声',6);A.evaluate("G9.gain.value=.018");lv('小声',3);A.evaluate("G9.gain.value=.045");lv('ふつうの声',3);A.evaluate("G9.gain.value=.3");lv('大声',2);A.evaluate("G9.gain.value=0")
    A.screenshot(path='/tmp/h/w2.png')
    ids=ALL("proto.net.id");k=[n for n in('A','B') if P[n] is not h][0]
    h.evaluate(f"proto.TUNE.sight=0;proto.mo.hold=0;proto.W.c['{ids['A' if k=='B' else 'B']}']=9");W(500);print('残りは',k,'だけ。閉じる');P.pop(k).close()
    W=lambda ms:h.wait_for_timeout(ms);W(8000);print('8秒後も続行',h.evaluate("proto.s.playing"),h.evaluate("document.getElementById('msg').textContent"));W(26000);print('その後終了',h.evaluate("!proto.s.playing"))
    b.close()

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
    c.on('console',lambda m:'voice' in m.text and print('C',m.text[:200]))
    for n,r in(('A','aruki'),('B','aruki'),('D','mihari'),('E','watch')):opn(n,r);P[n].wait_for_timeout(2500)
    W=lambda ms:P['A'].wait_for_timeout(ms);ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()};ID={n:g.evaluate("proto.net.id") for n,g in P.items()};NM={v:k for k,v in ID.items()}
    for g in P.values():g.evaluate("document.getElementById('vcB').click()")
    ST="""async()=>{const o={};for(const id in proto.VO.pc){const q=proto.VO.pc[id];let e=0;(await q.pc.getStats()).forEach(r=>{if(r.type==='inbound-rtp')e=r.totalAudioEnergy||0;});o[id]=[e,q.pc.connectionState,q.au?q.au.muted:null];}return o}"""
    def hear(t,exp=None):
        a=ALL(ST);W(4000);z=ALL(ST);o={n:''.join(sorted(NM[i] for i in z[n] if i in a[n] and i in NM and z[n][i][0]-a[n][i][0]>1e-4 and not z[n][i][2])) for n in P};leak={n:''.join(sorted(NM[i] for i in z[n] if i in a[n] and i in NM and z[n][i][0]-a[n][i][0]>1e-4 and z[n][i][2])) for n in P}
        print(t,'聞こえる相手',o,'OK' if exp is None or o==exp else 'NG 期待'+str(exp),'届いてしまう声',{k:v for k,v in leak.items() if v})
    W(9000);P['A'].set_viewport_size({'width':390,'height':844});W(600);P['A'].evaluate("document.getElementById('vcB').scrollIntoView({block:'center'})");W(400);print('状態',P['A'].evaluate("document.getElementById('who').innerText").replace('\n',' '));P['A'].screenshot(path='/tmp/h/v0.png')
    F={'A':'BDE','B':'ADE','D':'ABE','E':'ABD'};hear('ロビー',F)
    h=P['A'];h.evaluate("proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;document.querySelectorAll('#dfRow button[data-df]')[1].click();document.getElementById('begin').click()");W(4000);h.evaluate("proto.TUNE.firstMove=1e9;proto.mo.hold=1e9;proto.ex.on={}")
    hear('プレイ中',{'A':'BD','B':'AD','D':'AB','E':'ABD'})
    h.evaluate(f"proto.W.c['{ID['B']}']=2");W(800);hear('脱落直後(3秒は残る)');W(500)
    hear('B脱落',{'A':'D','B':'ADE','D':'A','E':'ABD'});print(ALL("document.getElementById('spk').textContent"));P['B'].screenshot(path='/tmp/h/v1.png');P['A'].screenshot(path='/tmp/h/v2.png')
    P['D'].evaluate("document.getElementById('bMic').click()");W(700);hear('D消音',{'A':'','B':'AE','D':'A','E':'AB'});P['D'].evaluate("document.getElementById('bMic').click()")
    h.evaluate(f"proto.mo.hold=0;proto.W.esc['{ID['A']}']=1");W(5000);print('結果',ALL("!document.getElementById('ov').hidden"));hear('結果画面',F)
    P['E'].reload();W(12000);print('読み直し');ID['E']=P['E'].evaluate("proto.net&&proto.net.id");print('E',ID['E'])
    h.evaluate("document.querySelectorAll('#dfRow .mapB button')[2].click()");W(16000);[NM.update({g.evaluate("proto.net?proto.net.id:'?'"):n}) for n,g in P.items()];P.pop('E');hear('マップ替え後',{'A':'BD','B':'AD','D':'AB'})
    print('Firebase上の大きさ',P['A'].evaluate("proto.net.room.peers().map(p=>JSON.stringify(p.presence.vc||0).length)"))
    b.close()

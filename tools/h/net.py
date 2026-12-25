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
    P={};U0=['http://127.0.0.1:9001/app']
    def opn(n,role):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',n,str(e)[:400]))
        g.goto(U0[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U0[0]=g.url;g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={role}]').click()");P[n]=g
    opn('A','aruki');P['A'].wait_for_timeout(3500)
    for n,r in(('B','aruki'),('C','aruki'),('D','mihari'),('E','mihari')):opn(n,r)
    A=P['A'];W=lambda ms:A.wait_for_timeout(ms);W(3500)
    ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    print('ロビー',A.inner_text('#who').replace('\n',' '),'|',A.inner_text('#wait'))
    A.evaluate("proto.TUNE.firstMove=9999;proto.TUNE.t1=1e9;proto.TUNE.t2=1e9;document.getElementById('begin').click()");W(3500)
    print('配置番号',ALL('proto.NUM[3]'),ALL('proto.LAY.safe.join()'));A.evaluate('proto.NUM[3]=0;proto.setLay(0)');W(1200);print('配置同期',ALL('proto.LAY.safe.join()'))
    print('視点/位置',ALL("[proto.s.view,Math.round(proto.pl.x),Math.round(proto.pl.z)]"));print('番号一致',ALL("proto.NUM.join('-')"));print('ウツシミ',ALL("proto.ut.on"))
    def use(n,x,z,tx,tz,w=2200):
        g=P[n];g.evaluate(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:Math.atan2(-({tx}-({x})),-({tz}-({z})))}})");W(900);u=g.evaluate("(()=>{const u=proto.findUse();proto.doUse();return u&&u.t})()");W(w);return u
    print('B 図書室',use('B',9.9,-18,9.9,-19.2),'紙が見える人',ALL("!document.getElementById('note').hidden"))
    print('B レバー',use('B',19,-20.2,19.8,-20.2),ALL("!!proto.F.lev"))
    n0=A.evaluate("String(proto.NUM[0])");print('A 金庫',use('A',9.6,-2.2,8.8,-2.2));A.evaluate("for(const q of '%s')proto.kpKey(q)"%n0);W(1500);print(' 鍵',ALL("!!proto.F.key"))
    print('A スイッチ',use('A',13.1,-3.3,13.85,-3.3),'音楽室の鍵',ALL("proto.DOORS[12].locked"))
    print('C 給湯室',use('C',16.2,5.2,17,5.2),ALL("!!proto.F.fr"));print('B 楽譜',use('B',2.3,-11.9,3.5,-11.55),ALL("!!proto.F.bk"))
    use('A',17,.8,17,0);print('A 電源',use('A',19,-3,19.8,-3),ALL("!!proto.F.power"))
    P['D'].evaluate("document.querySelectorAll('#cams button')[7].click()");W(600);P['D'].evaluate("document.getElementById('bShut').click();document.getElementById('bLight').click()");W(1800);print('2階シャッター/灯',ALL("[proto.u.shut>0,proto.u.shut2>0,proto.u.lights.join()]"))
    print('C 隠れる',use('C',1.8,5.2,1.1,5.2),ALL("proto.arukis().map(o=>o.p.hid||0).join()"))
    A.evaluate("proto.TUNE.utFirst=0;Object.assign(proto.ut,{t:0,x:8,z:1.3});Object.assign(proto.pl,{x:10,z:1.3})");W(7000);print('ウツシミ接触',ALL("[proto.W.U&&proto.W.U.w===proto.net.id,proto.s.dark>0]"))
    # B を2回捕まえる → 電話
    for i in(1,2):
        P['B'].evaluate("Object.assign(proto.pl,{x:12,z:1.3})");W(900);A.evaluate("Object.assign(proto.pl,{x:10,z:5});proto.ut.t=999;Object.assign(proto.mo,{x:11.2,z:1.3,mode:'chase',tx:12,tz:1.3,hold:0,ct:1})");W(6500);print('捕獲',i,ALL("[proto.s.caught,proto.s.view,proto.roomAt(proto.pl.x,proto.pl.z)]")['B'],ALL("Object.values(proto.W.c).join()"));W(2500)
    print('B 電話UI',P['B'].evaluate("[document.getElementById('ring').hidden,document.getElementById('ringT').textContent]"));A.evaluate("Object.assign(proto.mo,{x:4,z:-4.6,mode:'roam',tx:4,tz:-3,t:0,look:0,hold:0});Object.assign(proto.pl,{x:21,z:5})");P['B'].evaluate("document.querySelectorAll('#ringB button')[1].click()");W(1500);print(' 鳴った',ALL("proto.W.V.k"),'怪異',A.evaluate("[proto.mo.mode,proto.roomAt(proto.mo.tx,proto.mo.tz)]"))
    A.evaluate("Object.assign(proto.pl,{x:21,z:5});Object.assign(proto.mo,{x:4,z:-23,mode:'roam',tx:4,tz:-23});Object.assign(proto.TUNE,{ngFirst:0,ngWait:1,ngCome:5});proto.ng.cool=0;proto.ng.a={}");P['C'].evaluate("proto.s.hid&&proto.doUse()");W(1500)
    seen=None
    for k in range(40):
        W(500);v=ALL('[proto.ng.w===proto.net.id,+proto.ng.p.toFixed(2)]')
        if v['D'][1]>.4 and not seen:seen=v;print('ナガクビ接近',v)
        if A.evaluate('!!proto.W.N'):break
    W(4500);print('運ばれた',ALL("[proto.W.N&&proto.W.N.w===proto.net.id,proto.roomAt(proto.pl.x,proto.pl.z)]"));A.evaluate("proto.TUNE.ngFirst=1e9;proto.ng.w=''")
    # 進行役が抜ける
    P.pop('A').close();W=lambda ms:P['B'].wait_for_timeout(ms);W(9000);print('引き継ぎ',ALL("[proto.net.host,proto.s.playing,!!proto.F.power,Math.round(proto.time)]"))
    P['C'].evaluate("proto.doUse()");W(1200);g=P['C'];print('C 出口',use('C',10,5.9,10,7.1));g.evaluate("for(const q of String(proto.NUM[1])+String(proto.NUM[2]).padStart(2,'0'))proto.kpKey(q)");W(2000);print(' 開いた',ALL("!!proto.F.open"));print('C 脱出',use('C',10,5.9,10,7.1,4000));print({n:q.inner_text('#oT')+' '+q.inner_text('#oB') for n,q in P.items()})
    print('送信サイズ',max(ALL("JSON.stringify(proto.net.room.peers()[0].presence).length").values()));b.close()

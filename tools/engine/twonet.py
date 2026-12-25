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
    opn('A','aruki');P['A'].wait_for_timeout(3500);opn('D','mihari');A=P['A'];W=lambda ms:P['A'].wait_for_timeout(ms);W(3000);print(A.evaluate("document.getElementById('wait').textContent"));ALL=lambda js:{n:g.evaluate(js) for n,g in P.items()}
    for mm,idx in(('ryokan',1),('school',3),('kominkan',0)):
        h=[n for n in P if P[n].evaluate("proto.net.host")][0];P[h].evaluate(f"document.querySelectorAll('#dfRow .mapB button')[{idx}].click()");W(13000)
        h=[n for n in P if P[n].evaluate("proto.net.host")][0];P[h].evaluate("proto.TUNE.firstMove=1e9;proto.TUNE.ngFirst=1e9;document.getElementById('begin').click()");W(4500);P[h].evaluate("proto.ex.on={};proto.TUNE.firstMove=1e9");print(mm,'進行役',h,'答え一致',len(set(ALL('JSON.stringify([proto.Q.o,proto.Q.s,proto.Q.t,proto.NUM])').values()))==1,ALL("proto.s.view"))
        def use(n,re):
            g=P[n];u=g.evaluate("""(re)=>{const S=proto,R=new RegExp(re);for(const t of S.targets().filter(t=>R.test(t.t)))for(let d=.6;d<1.5;d+=.3)for(let a=0;a<24;a++){const x=t.x+Math.cos(a/12*Math.PI)*d,z=t.z+Math.sin(a/12*Math.PI)*d;if(S.flo(z)!==S.flo(t.z)||S.solids[S.flo(z)].some(b=>x>b[0]-.27&&x<b[2]+.27&&z>b[1]-.27&&z<b[3]+.27))continue;Object.assign(S.pl,{x,z,yaw:Math.atan2(-(t.x-x),-(t.z-z)),pitch:0});const u=S.findUse();if(u&&R.test(u.t)){S.doUse();return u.t+' → '+(document.getElementById('note').hidden?'':document.getElementById('note').innerText.replace(/\\s+/g,' '));}}return null}""",re);W(1300);g.evaluate("document.getElementById('note').hidden||proto.doUse()");return u
        if mm=='school':
            print(use('A','放送を流す'));A.evaluate("Object.assign(proto.pl,{x:5,z:-19.5})");L=[]
            for _ in range(24):W(1000);L.append(A.evaluate("document.getElementById('msg').textContent"))
            print('放送',sorted({x for x in L if '♪' in x}))
            for c in A.evaluate("proto.Q.s"):use('A',['ピアノを','^ベルを','ブザー','電話の'][int(c)])
            print(ALL("[proto.Q.g,proto.Q.k]"),use('A','主電源'));W(25000);print(use('A','補助'));W(5000);print('25秒あけても開いた',ALL("!!proto.F.open"))
        if mm=='ryokan':
            for k in ('A',):
                D=P['D']
        d=A.evaluate("proto.net.id");P[h].evaluate(f"proto.W.c['{d}']=2");W(1500);print('2回捕まっても続行',ALL("proto.s.playing"));P[h].evaluate(f"proto.mo.hold=0;proto.W.c['{d}']=3");W(4500);print('3回で終了',ALL("[proto.s.playing,document.getElementById('oT').textContent]"))
        if ALL('proto.s.playing')['A']:P[h].evaluate("proto.time=1e4;proto.TUNE.tEnd=1");W(3000);P[h].evaluate("proto.TUNE.tEnd=900");print('ロビーへ',ALL("!document.getElementById('lobby').hidden"))
    b.close()

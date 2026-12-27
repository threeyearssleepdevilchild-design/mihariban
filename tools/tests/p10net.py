from playwright.sync_api import sync_playwright
import json,re,sys,time
TH=open('/tmp/t/node_modules/three/build/three.module.js').read()
HTML=open('/home/claude/mihariban/dev/index.html').read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t')
assert '127.0.0.1:9000' in HTML
open('/tmp/t/app.html','w').write(HTML);H={'Access-Control-Allow-Origin':'*'}
def pr(*a):print(*a,flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':100,'height':140},has_touch=True,is_mobile=True);c.set_default_timeout(90000)
    c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-df','1');localStorage.setItem('mihari-an','0');localStorage.setItem('mihari-wf','1');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),90)")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H))
    c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H))
    c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open('/home/claude/mihariban/maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P={};U0=['http://127.0.0.1:9001/app?m=kominkan']
    for i,r in enumerate(['mihari']+['aruki']*4):
        n='P%d'%i;g=c.new_page();g.on('pageerror',lambda e:pr('ERR',str(e)[:200]));g.goto(U0[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U0[0]=g.url;g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={r}]').click()");P[n]=g
        if i==0:g.wait_for_timeout(3500)
    h=P['P0'];W=lambda ms:h.wait_for_timeout(ms);W(5000)
    def begin(wolf):
        h.evaluate("document.getElementById('begin').click()");W(6000)
        h.evaluate("(()=>{const S=proto;S.ex.on={};Object.assign(S.TUNE,{firstMove:1e9,ngFirst:1e9,sight:0,feel:0,boo:0});S.ut&&(S.ut.on=0)})()")
        ids={n:g.evaluate("proto.net.id") for n,g in P.items()}
        h.evaluate("id=>{const W=proto.W;W.wf=[id];W.wc={[id]:[0,0,0]}}",ids[wolf]);W(2500);return ids
    end="[proto.playing,proto.W.end,proto.W.vp,proto.W.xv.length,document.getElementById('oT').textContent]"
    ids=begin('P1');w=P['P1'];pr('start',h.evaluate("[proto.W.wm,proto.W.crew.length,proto.W.tm.length]"))
    # 近くに怪異 → 仲間のライトもちらつく
    n0=h.evaluate("proto.W.fk[0]");h.evaluate("id=>{const S=proto,o=S.arukis().find(a=>a.id===id);Object.assign(S.mo,{x:o.p.x+3,z:o.p.z,mode:'roam',tx:o.p.x+3,tz:o.p.z,hold:0})}",ids['P2']);W(2500)
    pr('近くの怪異でちらつく',h.evaluate("n=>[proto.W.fk[0]-n,proto.W.crew.indexOf(proto.W.fk[1])]",n0),P['P3'].evaluate("proto.W.fk[1]"),h.evaluate("proto.W.lg.length"))
    # 閉じ込め
    h.evaluate("(()=>{const S=proto;Object.assign(S.mo,{x:60,z:60,nx:60,nz:60,mode:'wait',hold:0})})()")
    h.evaluate("id=>{const S=proto;S.grabO(S.arukis().find(a=>a.id===id))}",ids['P2']);W(1500);pr('ほかの人の表示',P['P3'].inner_text('#msg'));h.evaluate("proto.mo.x=proto.mo.nx=60");W(9000)
    g=P['P2'];pr('本人',g.evaluate("[JSON.stringify(proto.W.jl),proto.roomAt(proto.pl.x,proto.pl.z),proto.s.view,document.getElementById('msg').textContent]"))
    D=h.evaluate("i=>{const k=proto.M.lair[i][0];return proto.DOORS.map((d,n)=>n).filter(n=>{const d=proto.DOORS[n];return proto.ZONES[d.za].k===k||proto.ZONES[d.zb].k===k})}",list(h.evaluate("proto.W.jl").values())[0][1])
    T="n=>{const d=proto.DOORS[n],t=proto.targets2().find(t=>t.x===d.x&&t.z===d.z);t.f();return[t.t,document.getElementById('msg').textContent]}"
    pr('本人が開ける',g.evaluate(T,D[0]));W(1500);pr(' 扉',h.evaluate("n=>proto.DOORS[n].open",D[0]))
    pr('仲間が開ける',P['P3'].evaluate(T,D[0]));W(1500);pr(' 扉',h.evaluate("n=>proto.DOORS[n].open",D[0]),h.evaluate("JSON.stringify(proto.W.jl)"),g.inner_text('#msg'))
    h.evaluate("id=>{proto.W.jl={[id]:[2,0]}}",ids['P3']);W(5000);pr('時間切れ',h.evaluate("JSON.stringify(proto.W.jl)"))
    # 勝敗：仲間4人中（ミハリ1＋アルキ3）
    for k in(1,2):
        h.evaluate("l=>{proto.W.c={};for(const i of l)proto.W.c[i]=9}",[ids[n] for n in ['P2','P3'][:k]]);pr('脱落',k,h.evaluate("proto.wfEnd()"))
    h.evaluate("(()=>{const G=proto.W;G.c={}})()");h.evaluate("a=>{const W0=proto.W,o=[W0.crew,W0.tm];W0.crew=[a[1],a[2],a[3]];W0.c={[a[2]]:9};window._r=proto.wfEnd();W0.c={[a[2]]:9,[a[3]]:9};window._r+='/'+proto.wfEnd();W0.c={};[W0.crew,W0.tm]=o}",[ids['P%d'%i] for i in range(4)]);pr('4人（3＋1）で1人/2人脱落',h.evaluate("_r"))
    h.evaluate("l=>{for(const i of l)proto.W.esc[i]=1}",[ids[n] for n in P if n!='P0']);h.wait_for_function('!proto.playing');W(2500);h.evaluate("proto.W.vl=.1");W(2500)
    ids=begin('P0');W(9000);pr('ミハリ人狼の画面',h.evaluate("[proto.s.view,document.getElementById('wf').hidden,[...document.querySelectorAll('#wf button')].map(b=>b.hidden?'-':b.textContent).join()]"))
    P['P0'].set_viewport_size({'width':390,'height':844});W(1500);P['P0'].screenshot(path='/tmp/h/mw.png')
    n0=h.evaluate("proto.W.fk[0]");h.evaluate("document.getElementById('wf0').click()");W(1000);pr(h.inner_text('#msg'));h.evaluate("document.getElementById('wf2').click()");W(2500);pr('記録',P['P1'].evaluate("proto.W.lg"),'ちらつき',h.evaluate("proto.W.fk[0]")-n0,'仕掛け',h.evaluate("JSON.stringify(proto.W.nb)"))
    h.evaluate("l=>{for(const i of l)proto.W.esc[i]=1}",[ids[n] for n in P if n!='P0']);h.wait_for_function('!proto.playing');W(2500);h.evaluate("proto.W.vl=.1");W(2500)
    P['P3'].evaluate("document.getElementById('repB').click()");s=set()
    for i in range(70):W(120);s.add(P['P3'].inner_text('#repT')[4:])
    pr(sorted(s));b.close()
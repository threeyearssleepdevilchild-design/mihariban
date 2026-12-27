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
    h.evaluate("id=>proto.wfAct(2,id)",ids['P1']);W(1500);h.evaluate("id=>proto.wfAct(0,id)",ids['P1']);W(4000)
    pr('試合中に漏れない',P['P3'].evaluate("(proto.W.lw||[]).length"))
    h.evaluate("l=>{for(const i of l)proto.W.esc[i]=1}",[ids[n] for n in P if n!='P0']);h.wait_for_function('!proto.playing');W(3000)
    pr('投票中',P['P3'].evaluate("(proto.W.lw||[]).length"));h.evaluate("proto.W.vl=.1");W(3000)
    g=P['P3'];pr('決着後',g.evaluate("JSON.stringify(proto.W.lw)"));g.evaluate("document.getElementById('repB').click()");s=set()
    for i in range(60):W(120);s.add(g.inner_text('#repT'))
    pr(sorted(s));b.close()
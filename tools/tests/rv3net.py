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
    # 1 隠れたまま妨害
    w.evaluate("(()=>{proto.pl.hid=1})()");W(1500)
    pr('T1 hid at host',h.evaluate("id=>proto.arukis().find(o=>o.id===id).p.hid",ids['P1']))
    w.evaluate("document.getElementById('wf0').click()");W(1500);pr('T1 記録',h.evaluate("[proto.W.lg,proto.W.fk[0],proto.W.nb.length]"));w.evaluate("(()=>{proto.pl.hid=0})()")
    # 2 脱落した仲間が人狼の視点を見る
    h.evaluate("id=>{proto.W.c[id]=9}",ids['P4']);W(2500);d=P['P4'];pr('T2 脱落者',d.evaluate("[proto.playing,proto.s?proto.s.view:0]"))
    LAMP="()=>{const m=[];proto.scene.traverse(o=>o.isSpotLight&&m.push(+o.intensity.toFixed(1)));return m}"
    for v in ('god','eye'):
        d.evaluate("id=>proto.setEye(id)",ids['P1'] if v=='eye' else '');h.evaluate("for(const k in proto.W.wc)proto.W.wc[k]=[0,0,0]");W(2500);b0=d.evaluate(LAMP)
        w.evaluate("document.getElementById('wf0').click()");S=[]
        for i in range(14):W(120);S.append(d.evaluate(LAMP))
        pr('T2',v,'前',b0,'最小',[min(s[i] for s in S) for i in range(len(b0))],'fk',d.evaluate("proto.W.fk[1]")==ids['P1'],'投票資格',d.evaluate("proto.W.tm.includes(proto.net.id)"))
    # 3 記録の上限
    for i in range(16):
        h.evaluate("id=>{proto.W.wc[id]=[0,0,0];proto.wfAct(0,id)}",ids['P1'])
    pr('T3 記録件数',h.evaluate("proto.W.lg.length"))
    # 4 切断＋1人遅れ（P4は生き返らせて対照も取る）
    def late(disc):
        h.evaluate("(()=>{proto.W.c={};proto.W.nb=[]})()");W(1500)
        if disc:P['P4'].close();P.pop('P4');W(31000)
        out=['P1','P2']+([] if disc else ['P4'])
        h.evaluate("l=>{for(const i of l)proto.W.esc[i]=1}",[ids[n] for n in out]);W(2500);h.evaluate("proto.W.vl=.2");h.wait_for_function('!proto.playing');W(2500);pr('T4 切断' if disc else 'T4 対照',h.evaluate(end))
    late(False)
    pr('T4 投票中の見出し',P['P3'].evaluate("[...document.querySelectorAll('#vtL button')].map(b=>b.textContent)"))
    # 早い決着：全員が押した瞬間
    ns=list(P);t0=time.time()
    for n in ns[:-1]:P[n].evaluate("document.querySelector('#vtL button').click()")
    W(2500);pr('T5 4/5票',h.evaluate("[proto.W.vp,Math.round(proto.W.vl),Object.keys(proto.W.vt).length]"));P[ns[-1]].evaluate("document.querySelector('#vtL button').click()");W(2000);pr('T5 5/5票',h.evaluate("[proto.W.vp,Math.round(proto.W.vl)]"))
    ids=begin('P1');late(True)
    if h.evaluate("proto.W.vp===1"):h.evaluate("proto.W.vl=.1");W(2500)
    # 6 ミハリが人狼
    ids=begin('P0');h.evaluate("proto.wfAct(0,proto.net.id)");W(1000);pr('T6 ミハリ人狼の妨害',h.evaluate("[proto.W.lg.length,proto.W.nb.length,document.getElementById('wf').hidden]"),h.inner_text('#wfC') if not h.evaluate("document.getElementById('wfC').hidden") else '')
    h.evaluate("l=>{for(const i of l)proto.W.esc[i]=1}",[ids[n] for n in P if n!='P0']);h.wait_for_function('!proto.playing');W(2500);pr('T6',h.evaluate(end),{n:g.evaluate("document.getElementById('vtG').hidden") for n,g in P.items()})
    b.close()

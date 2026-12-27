from playwright.sync_api import sync_playwright
import json,re,sys
STAY=0;M0=sys.argv[2] if len(sys.argv)>2 else 'kominkan'
R=sys.argv[1].split(',') if len(sys.argv)>1 else ['mihari']+['aruki']*7
TH=open('/tmp/t/node_modules/three/build/three.module.js').read()
HTML=open('/home/claude/mihariban/dev/index.html').read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t')
open('/tmp/t/app.html','w').write(HTML);H={'Access-Control-Allow-Origin':'*'}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':100,'height':140},has_touch=True,is_mobile=True);c.set_default_timeout(90000)
    c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-df','1');localStorage.setItem('mihari-an','0');localStorage.setItem('mihari-wf','1');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),%d)"%(220 if len(R)>5 else 90)+"")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H))
    c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H))
    c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open('/home/claude/mihariban/maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P={};U0=['http://127.0.0.1:9001/app?m='+M0]
    def opn(n,role):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',n,str(e)[:300]))
        g.goto(U0[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U0[0]=g.url;g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={role}]').click()");P[n]=g
    for i,r in enumerate(R):
        opn('P%d'%i,r)
        if i==0:P['P0'].wait_for_timeout(3500)
    h=P['P0'];W=lambda ms:h.wait_for_timeout(ms);W(5000)
    def allp(js):return {n:g.evaluate(js) for n,g in P.items()}
    def shot(n,name,w=390,hh=844):
        P[n].set_viewport_size({'width':w,'height':hh});W(1500);P[n].screenshot(path=f'/tmp/h/w_{name}.png');P[n].set_viewport_size({'width':100,'height':140})
    shot('P0','lobby');print('待合',h.inner_text('#wait'),'|',h.inner_text('#wfB'))
    def begin():
        h.evaluate("document.getElementById('begin').click()");W(5500)
        h.evaluate("(()=>{const S=proto;S.ex.on={};Object.assign(S.TUNE,{firstMove:1e9,ngFirst:1e9,sight:0,feel:0,boo:0});S.ut&&(S.ut.on=0)})()")
    def setup():
        begin();ids={n:g.evaluate("proto.net.id") for n,g in P.items()};wf=h.evaluate("proto.W.wf")
        if not all(i in h.evaluate("proto.W.crew") for i in wf):
            h.evaluate("(()=>{const W=proto.W,id=W.crew[W.crew.length-1];W.wf=[id];W.wc={[id]:[0,0,0]}})()");W(2500);wf=h.evaluate("proto.W.wf")
        inv={v:k for k,v in ids.items()};return [inv[i] for i in wf],[inv[i] for i in h.evaluate("proto.W.crew") if i not in wf],ids
    aw,gd,ids=setup();w0=P[aw[0]];g1=P[gd[0]]
    print('謎',h.evaluate("[proto.QU.alt||0,proto.QU.mode||'元の謎',!!proto.QU.carries]"),'人狼',aw,'仲間アルキ',gd)
    # 運搬中の表示
    print('拾う',g1.evaluate("""()=>{const S=proto;const t=S.targets().find(t=>/(を拾う|を持つ|を汲む|種火を取る)$/.test(t.t));if(!t)return 0;Object.assign(S.pl,{x:t.x,z:t.z});t.f();const n=document.getElementById('note');if(!n.hidden)S.doUse();return t.t}"""));W(3500);print('運搬表示',allp("document.getElementById('cry').textContent"))
    h.evaluate("for(const k in proto.W.wc)proto.W.wc[k]=[0,0,0]");W(2500)
    w0.evaluate("document.getElementById('wf2').click()");W(1200);print('ちらつき',allp("proto.W.fk[0]"));W(5000);print('停電',g1.inner_text('#msg'));w0.evaluate("document.getElementById('wf0').click()");W(1500);print('記録',h.evaluate("proto.W.lg"));shot(gd[0],'carry')
    # 人狼が脱落 → 仲間の勝ち
    for a in aw:h.evaluate("i=>{const S=proto,W=S.W,o=S.arukis().find(o=>o.id===i);W.c[i]=9;}",ids[a])
    h.wait_for_function('!proto.playing');W(4000);print('人狼脱落→',allp("[proto.W.end,proto.W.vp,document.getElementById('oT').textContent]"),g1.inner_text('#oB'))
    # 1人だけ残って処刑 → 投票
    aw,gd,ids=setup();late=gd[-1];esc=[ids[a] for a in aw+gd if a!=late];print('残す',late)
    h.evaluate("l=>{for(const i of l)proto.W.esc[i]=1}",esc);W(3500);print('秒読み',P[late].inner_text('#goal'),h.evaluate("proto.W.vl"));h.evaluate("proto.W.vl=9.5");W(2500);shot(late,'cd');print('大きい数字',allp("[document.getElementById('xcd').hidden,document.getElementById('xcd').textContent]"))
    h.evaluate("proto.W.vl=.2");h.wait_for_function("!!proto.exe");W(3000);print('処刑中',allp("proto.exe&&[proto.exe.me,proto.exe.i,+proto.exe.t.toFixed(1)]"));[P[n].set_viewport_size({'width':390,'height':700}) for n in (late,'P0')];h.wait_for_function('proto.exe&&proto.exe.t>2.6');P[late].screenshot(path='/tmp/h/w_x1.png');h.wait_for_function('proto.exe&&proto.exe.t>4.2');P['P0'].screenshot(path='/tmp/h/w_x2.png');h.wait_for_function('proto.exe&&proto.exe.t>7');P['P0'].screenshot(path='/tmp/h/w_x3.png');[P[n].set_viewport_size({'width':100,'height':140}) for n in (late,'P0')]
    h.wait_for_function('!proto.playing');W(3500);print('処刑後',allp("[proto.W.end,proto.W.vp,document.getElementById('oT').textContent,document.body.classList.contains('enc'),document.getElementById('blk').style.opacity]"),h.evaluate("proto.W.xv"));w0=P[aw[0]]
    shot(gd[0],'vote2');print(P[gd[0]].inner_text('#vtG') if P[gd[0]].evaluate("!document.getElementById('vtG').hidden") else '記録なし')
    [g.evaluate("n=>{const b=[...document.querySelectorAll('#vtL button')].find(b=>b.textContent.startsWith(n));(b||document.querySelector('#vtL button')).click()}",aw[0]) for g in P.values()];h.wait_for_function('proto.W.vp===2');W(3000);print('投票後',h.inner_text('#oT'),h.inner_text('#oB'))
    # 人狼だけ残って処刑 → 仲間の勝ち
    aw,gd,ids=setup();h.evaluate("l=>{for(const i of l)proto.W.esc[i]=1}",[ids[g] for g in gd]);W(3500);print('人狼だけ残る',h.evaluate("[proto.playing,proto.W.end]"));h.evaluate("proto.W.vl=.2");h.wait_for_function('!proto.playing');W(3500);print('→',h.evaluate("[proto.W.end,document.getElementById('oT').textContent,document.getElementById('oB').textContent]"))
    # 仲間の多くが間に合わない → 人狼の勝ち
    aw,gd,ids=setup();h.evaluate("i=>{proto.W.esc[i]=1}",ids[aw[0]]);W(3000);h.evaluate("proto.W.vl=.2");h.wait_for_function('!proto.playing');W(3500);print('全員遅れ→',h.evaluate("[proto.W.end,document.getElementById('oT').textContent,document.getElementById('oB').textContent]"));b.close()

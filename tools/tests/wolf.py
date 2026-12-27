from playwright.sync_api import sync_playwright
import json,re,sys
STAY=len(sys.argv)>2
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
    P={};U0=['http://127.0.0.1:9001/app']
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
    begin()
    w=h.evaluate("proto.W.wf.map(id=>id)");ids=allp("proto.net?proto.net.id:0") if h.evaluate("!!proto.net") else {}
    print('crew',h.evaluate("proto.W.crew.length"),'wf',h.evaluate("[proto.W.wm,proto.W.wf.length,proto.W.tm.length]"))
    print('役の札',allp("[proto.s.view,document.getElementById('wfN').textContent,document.getElementById('wf').hidden]"))
    wf=[n for n in P if P[n].evaluate("document.getElementById('wfN').textContent")=='あなたは人狼'];aw=[n for n in wf if R[int(n[1])]=='aruki'];gd=[n for n in P if n not in wf]
    shot(wf[0],'card')
    if not aw: print('人狼がミハリのみ。配役を差し替え');h.evaluate("(()=>{const W=proto.W,id=W.crew[W.crew.length-1];W.wf=[id];W.wc={[id]:[0,0,0]}})()");W(3000);wf=aw=[n for n in P if P[n].evaluate("proto.isWf(proto.W.crew[proto.W.crew.length-1])&&proto.arukis().some(o=>o.p===proto.pl&&proto.isWf(o.id))")];gd=[n for n in P if n not in wf]
    w0=P[aw[0]];g1=P[[n for n in gd if R[int(n[1])]=='aruki'][0]]
    print('開始直後の待ち',w0.evaluate("[0,1,2].map(i=>document.getElementById('wf'+i).textContent)"));h.evaluate("for(const k in proto.W.wc)proto.W.wc[k]=[0,0,0]");W(2500)
    shot(aw[0],'btn');shot(aw[0],'btnL',844,390)
    # 扉を閉ざす
    w0.evaluate("(()=>{const S=proto,d=S.DOORS.find(d=>!d.locked);Object.assign(S.pl,{x:d.x,z:d.z-.9})})()");W(2500);w0.evaluate("document.getElementById('wf1').click()");W(2500)
    sd=h.evaluate("proto.W.sd");print('閉ざした扉',sd,'仲間側',g1.evaluate("proto.W.sd"))
    i=sd[0][0];g1.evaluate("i=>{const S=proto,d=S.DOORS[i];Object.assign(S.pl,{x:d.x,z:d.z-.9,yaw:Math.PI})}",i);W(1500);g1.evaluate("proto.doUse()");W(300);print('仲間が開ける→',g1.inner_text('#msg'),'開いたか',h.evaluate("i=>proto.DOORS[i].open",i));shot([n for n in gd if P[n]==g1][0],'seal')
    # 停電と音
    w0.evaluate("document.getElementById('wf2').click()");W(1500);print('停電',allp("document.getElementById('msg').textContent"));
    w0.evaluate("document.getElementById('wf0').click()");W(1500);print('音',h.evaluate("proto.W.nb"),w0.evaluate("[0,1,2].map(i=>document.getElementById('wf'+i).textContent)"));h.evaluate("proto.W.nb.forEach(b=>b[2]=.05)");W(1500);print('鳴った',g1.evaluate("document.getElementById('msg').textContent"),h.evaluate("[proto.mo.mode,proto.W.nb.length]"))
    # 人狼が脱落しても続く→音だけ使える
    if not STAY:h.evaluate("i=>{const S=proto,W=S.W,o=S.arukis().find(o=>o.id===i);W.c[i]=9;S.grabO(o);for(const k in W.wc)W.wc[k]=[0,0,0]}",w0.evaluate("proto.net.id"));STAY or w0.wait_for_function("proto.s.view!=='walk'");W(6000)
    print('脱落後',h.evaluate("[proto.W.play,proto.W.end]"),w0.evaluate("[proto.s.view,document.getElementById('wf').hidden,[0,1,2].map(i=>document.getElementById('wf'+i).hidden)]"))
    w0.evaluate("[...document.getElementById('eyes').children][1]&&[...document.getElementById('eyes').children][1].click()");W(1500);w0.evaluate("document.getElementById('wf0').click()");W(1500);print('脱落した人狼の音',h.evaluate("proto.W.nb"),w0.inner_text('#msg'))
    # 仲間が脱出→投票
    h.evaluate("(()=>{const W=proto.W;W.crew.forEach(id=>{if(!W.wf.includes(id))W.esc[id]=1})})()");W(5000);print('人狼だけ残る' if STAY else '全員抜けた',allp("[proto.W.vp,proto.playing,document.getElementById('goal').textContent]"),g1.inner_text('#msg') if STAY else '');STAY and h.evaluate('proto.W.vl=1');h.wait_for_function('proto.W.vp===1');W(4000)
    print('投票',allp("[proto.W.vp,document.getElementById('oT').textContent,document.querySelectorAll('#vtL button').length,document.getElementById('lobby').hidden]"));shot(gd[0],'vote')
    wn=aw[0];[g.evaluate("n=>{const b=[...document.querySelectorAll('#vtL button')].find(b=>b.textContent.startsWith(n));(b||document.querySelector('#vtL button')).click()}",wn) for g in P.values()];W(4000)
    print('結果',allp("[proto.W.vp,proto.W.wr,document.getElementById('oT').textContent,document.getElementById('lobby').hidden]"));print(g1.inner_text('#oB'),g1.inner_text('#oC'));shot(gd[0],'res')
    # 2回目：半分脱落
    begin();print('2回目',h.evaluate("[proto.W.play,proto.W.vp,proto.W.wf.length,proto.QU?proto.QU.alt||0:-1]"),allp("proto.playing"));h.evaluate("(()=>{const W=proto.W,G=W.crew.filter(id=>!W.wf.includes(id));G.slice(0,Math.ceil(G.length/2)).forEach(id=>W.c[id]=9)})()");h.wait_for_function('!proto.playing');W(2500);print('半分脱落',h.evaluate("[proto.W.end,document.getElementById('oT').textContent,document.getElementById('oB').textContent]"),g1.evaluate("document.getElementById('oB').textContent"))
    begin();h.evaluate("proto.TUNE.tEnd=1");W(3500);print('時間切れ',h.evaluate("[proto.W.end,document.getElementById('oT').textContent,document.getElementById('oB').textContent]"));b.close()

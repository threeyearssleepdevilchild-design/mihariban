# 使い方: fuzz.py map wolf(0/1) 秒 役,役,... [chaos]
from playwright.sync_api import sync_playwright
import json,re,sys,time,random
M0,WF,SEC,R=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4].split(',');CH=len(sys.argv)>5
random.seed(int(sys.argv[6]) if len(sys.argv)>6 else 1)
TH=open('/tmp/t/node_modules/three/build/three.module.js').read();D='/home/claude/mihariban/'
HTML=open(D+'dev/index.html').read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t').replace("try{unpack(boss.w);}catch(e){}","try{unpack(boss.w);}catch(e){console.error('unpack '+(e.stack||e));}")
assert "console.error('unpack" in HTML
open('/tmp/t/app.html','w').write(HTML);H={'Access-Control-Allow-Origin':'*'};MK=open('/tmp/h/monkey2.js').read()
ST="""()=>{const S=proto,W=S.W,K=MK.f;const b=(S.net&&S.net.lost)?1:0;const ok=S.roomAt(S.pl.x,S.pl.z);return{h:!!(S.net&&S.net.host),hid:S.net&&S.net.hostId,id:S.net&&S.net.id,lost:b,g:W.g,play:S.playing,end:W.end||'',t:+S.time.toFixed(1),F:JSON.stringify(Object.entries(S.F).filter(e=>e[1]).sort()),Q:JSON.stringify(Object.entries(S.Q||{}).sort()),D:S.DOORS.map(d=>+!!d.open).join(''),L:S.DOORS.map(d=>+!!d.locked).join(''),c:JSON.stringify(Object.entries(W.c).sort()),esc:Object.keys(W.esc||{}).length,crew:W.crew.join(),tm:(W.tm||[]).join(),wf:(W.wf||[]).join(),vp:W.vp,wr:W.wr,n:Object.keys(S.roster).length,f:K,mk:MK.n,p:[S.pl.x,S.pl.z,S.pl.yaw],room:ok||'',mo:[S.mo.x,S.mo.z],moR:S.roomAt(S.mo.x,S.mo.z)||'',view:S.s.view,enc:!!S.enc,map:S.M&&location.search,last:MK.last,ti:document.getElementById('oT').textContent,ov:document.getElementById('ov').hidden}}"""
err={};bad={};
def E(k,t):
    t=re.sub(r'http://\S+?/app[^)\s]*','app',t)[:700];
    if 'bumpMap' in t or 'ERR_' in t or 'Failed to load' in t or 'favicon' in t:return
    if (k,t[:160]) not in err:print('ERR',k,t,flush=True)
    err[(k,t[:160])]=err.get((k,t[:160]),0)+1
def B(k,*a):
    bad[k]=bad.get(k,0)+1
    if bad[k]<4:print('NG',k,*[str(x)[:260] for x in a],flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':100,'height':140},has_touch=True,is_mobile=True);c.set_default_timeout(90000)
    c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-wf','%d');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),320)"%WF)
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H))
    c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H))
    c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open(D+'maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P={};U=['http://127.0.0.1:9001/app?m='+M0];RL={}
    def hook(g,n):
        g.on('pageerror',lambda e:E(n,'page '+str(e)+(e.stack or '')[:400]));g.on('console',lambda m:m.type=='error' and E(n,m.text))
    def opn(n,role,url=None):
        g=c.new_page();hook(g,n);g.goto(url or U[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U[0]=g.url;g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={role}]').click()");g.evaluate(MK);P[n]=g;RL[n]=role
    for i,r in enumerate(R):
        opn('P%d'%i,r)
        if i==0:P['P0'].wait_for_timeout(3500)
    w=lambda ms:list(P.values())[0].wait_for_timeout(ms);w(4000)
    DG="()=>[proto.playing,proto.W.play,proto.W.g,proto.net.skip,proto.net.met,proto.net.back,proto.net.ret,proto.s.role,proto.W.crew.includes(proto.net.id),proto.net.host,proto.net.lost,proto.W.end,document.getElementById('oT').textContent]"
    for g in P.values():g.evaluate("()=>{window.SP=0}")
    import itertools
    for k,(dl,how) in enumerate([(0,'reload'),(150,'reload'),(400,'reload'),(900,'close'),(2500,'reload'),(0,'reload'),(250,'reload'),(700,'reload')]):
        hs=[n for n,g in P.items() if g.evaluate("proto.net.host")]
        g=P[hs[0]];g.evaluate("document.getElementById('begin').click()");w(1) if False else time.sleep(dl/1000)
        if how=='close':P.pop(hs[0]).close();RR=None
        else:g.reload();g.wait_for_function("window.proto&&proto.net",timeout=60000)
        w(16000);q={n:x.evaluate(DG) for n,x in P.items()};pl=[v[0] for v in q.values()]
        print('回',k,dl,how,hs,'入れた人',sum(pl),'/',len(pl),'試合中' if any(v[1] for v in q.values()) else '始まらず',flush=True)
        if len(set(pl))>1 or len(set(v[1] for v in q.values()))>1 or sum(v[9] for v in q.values())!=1:
            for n,v in q.items():print('   ',n,v,flush=True)
        hs=[n for n,g in P.items() if g.evaluate("proto.net.host")]
        if hs:P[hs[0]].evaluate("()=>{if(proto.W.play)for(const i of proto.W.crew)proto.W.esc[i]=1}");w(9000);q={n:x.evaluate(DG) for n,x in P.items()};bad=[(n,v) for n,v in q.items() if v[0] or v[1]];bad and print('   終わらない',bad,flush=True)
    b.close()

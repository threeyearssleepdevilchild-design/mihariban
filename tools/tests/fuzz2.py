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
    prev={};t0=time.time();games=0;ends=[];last=0;still={};lob=0;nx=t0+25
    while time.time()-t0<SEC:
        w(2200);s={}
        for n,g in list(P.items()):
            try:s[n]=g.evaluate(ST)
            except Exception as e:print('読めない',n,str(e)[:100])
        hs=[n for n in s if s[n]['h']]
        if len(hs)!=1:
            still['h']=still.get('h',0)+1
            if still['h']>4:B('進行役が%d人'%len(hs),{n:(s[n]['id'],s[n]['hid']) for n in s})
            if not hs:prev=s;continue
        else:still['h']=0
        h=s[hs[0]]
        for n,q in s.items():
            if q['lost']:B('接続が切れた扱い',n)
            if n in prev and q['f']==prev[n]['f']:B('画面が止まった',n,q['last'])
            if any(v is None or v!=v for v in q['p']+q['mo']):B('位置が壊れた',n,q['p'],q['mo'],q['last'])
            if q['play'] and q['view']=='walk' and not q['room'] and not q['enc']:B('部屋の外に出た',n,q['p'],q['last'],M0)
            if q['play'] and h['play'] and not q['moR'] and n==hs[0]:B('怪異が部屋の外',q['mo'],M0)
            if n in prev and hs[0] in prev and prev[n]['play']==q['play']:
                ph=prev[hs[0]]
                for k in('g','play','end','F','Q','D','L','c','crew','tm','wf','vp','wr'):
                    key=(n,k)
                    if h[k]==ph[k] and q[k]!=h[k] and q[k]==prev[n][k]:
                        still[key]=still.get(key,0)+1
                        if still[key]>=2:B('ずれ '+k,n,q[k],'進行役',h[k])
                    else:still[key]=0
                if h['play'] and q['play'] and abs(h['t']-q['t'])>6:B('時計のずれ',n,q['t'],h['t'])
        if not h['play']:
            if prev.get(hs[0],{}).get('play'):ends.append((h['end'],round(h['t']),h['ti']));w(5000);tt={n:g.evaluate("[document.getElementById('oT').textContent,proto.W.vp,proto.W.end,proto.playing,proto.W.play]") for n,g in P.items()};print('決着',ends[-1],'題名',sorted(set(v[0] for v in tt.values())),flush=True);len(set(v[0] for v in tt.values()))>1 and B('題名が人で違う',tt);lob=0
            lob+=1
            if lob>4 and not(WF and h['vp']==1 and lob<30):
                g=P[hs[0]];ok=g.evaluate("(()=>{const b=document.getElementById('begin');if(b.hidden||b.disabled)return document.getElementById('wait')?document.getElementById('wait').textContent:'?';b.click();return 1})()")
                if ok==1:
                    games+=1;lob=0;w(7000);DG="()=>[proto.playing,proto.W.play,proto.W.g,proto.net.skip,proto.net.met,proto.net.back,proto.net.ret,proto.s.role,proto.W.crew.includes(proto.net.id),document.getElementById('begin').hidden?'':document.getElementById('begin').textContent,proto.net.lost,proto.net.hostId]"
                    q={n:x.evaluate(DG) for n,x in P.items()};bd={n:v for n,v in q.items() if not v[0]}
                    if bd:B('始まったのに入れていない',bd,'進行役',hs)
                elif lob>12:B('始められない',ok,hs)
        if CH and time.time()>nx:
            nx=time.time()+random.uniform(9,17);n=random.choice(list(P));a=random.choice(['reload','reload','drop','late','rot','host','hide']);
            if a=='host':n=hs[0];a='reload'
            print(' いじわる',a,n,'(進行役)' if n in hs else '',flush=True)
            try:
                if a=='reload':
                    P[n].reload();P[n].wait_for_function("window.proto&&proto.net",timeout=40000);P[n].evaluate(MK);prev.pop(n,None)
                elif a=='drop':
                    if len(P)>4:P.pop(n).close();prev.pop(n,None)
                elif a=='late':
                    if len(P)<8:opn('L%d'%int(time.time()-t0),random.choice(['aruki','aruki','mihari','watch']))
                elif a=='rot':P[n].set_viewport_size({'width':random.choice([100,160]),'height':random.choice([100,140])})
                elif a=='hide':P[n].evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'));setTimeout(()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))},9000)}")
            except Exception as e:print('  いじわる失敗',a,n,str(e)[:200],flush=True)
            still.clear()
        prev=s
    A={}
    for g in P.values():
        try:
            for k,v in g.evaluate("MK.acts").items():A[k]=A.get(k,0)+v
        except:pass
    print('まとめ',M0,'人狼' if WF else '通常','試合',games,'決着',ends,'NG',bad,'ERR',len(err),'操作',A,flush=True);b.close()

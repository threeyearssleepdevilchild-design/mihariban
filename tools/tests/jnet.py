import sys,time,re
from playwright.sync_api import sync_playwright
F=sys.argv[1]
TH=open('/tmp/t/node_modules/three/build/three.module.js').read();D='/home/claude/mihariban/';H={'Access-Control-Allow-Origin':'*'}
open('/tmp/t/app.html','w').write(open(D+F).read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':780,'height':360});c.set_default_timeout(90000);c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-wf','0');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),120)")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H));c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H));c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open(D+'maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    P=[];U='http://127.0.0.1:9001/app?m=ship'
    for i,r in enumerate(['aruki','aruki','mihari']):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');g.fill('#nm',['たぬき','ゆうひ','みかん'][i]);g.evaluate(f"document.querySelector('[data-r={r}]').click()");U=g.url;P.append(g)
        if i==0:g.wait_for_timeout(4000)
    a,d,m=P;a.wait_for_timeout(4000);a.evaluate("document.getElementById('begin').click()");a.wait_for_timeout(5000)
    m.set_viewport_size({'width':390,'height':760})
    a.evaluate("proto.TUNE.firstMove=1e9;proto.W.jl={[proto.W.crew[1]]:[25,2]}");a.wait_for_timeout(3500)
    for n,g in zip(('相棒','本人','ミハリ'),P):print(n,g.inner_text('#jb').replace('\n',' / '),g.evaluate("document.querySelectorAll('#plan rect.jl').length"));g.screenshot(path=f'/tmp/h/jn_{n}.png')
    a.evaluate("()=>{const j=proto.W.jl[proto.W.crew[1]];proto.DOORS.forEach((d,i)=>{const k=proto.M.lair[j[1]][0];if(proto.ZONES[d.za].k===k||proto.ZONES[d.zb].k===k)d.open=true})}");a.wait_for_timeout(3000);print('扉を開けた',[g.evaluate("[document.getElementById('jb').hidden,Object.keys(proto.W.jl).length,document.getElementById('msg').textContent]") for g in P])
    a.evaluate("proto.W.jl={[proto.W.crew[1]]:[5,2]}");a.wait_for_timeout(1200);a.evaluate("()=>{for(const i of proto.W.crew)proto.W.esc[i]=1}");a.wait_for_timeout(3000);print('終了後',[g.evaluate("[proto.playing,document.getElementById('jb').hidden]") for g in P]);b.close()

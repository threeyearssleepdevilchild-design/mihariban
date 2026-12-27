import re,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sys.argv=['x','mihari,aruki,aruki,aruki','ship']
src=open('/tmp/h/wolf2.py').read().split('\n')
TH=open('/tmp/t/node_modules/three/build/three.module.js').read();D='/home/claude/mihariban/'
HTML=open(D+'dev/index.html').read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t')
open('/tmp/t/app.html','w').write(HTML);H={'Access-Control-Allow-Origin':'*'}
def rb(f):
    try:return open(f,'rb').read()
    except:return b''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);c.set_default_timeout(90000)
    c.add_init_script("localStorage.setItem('mihari_q','lo');localStorage.setItem('mihari-df','1');localStorage.setItem('mihari-an','0');localStorage.setItem('mihari-wf','1');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),150)")
    c.route('**/three.module.js',lambda r:r.fulfill(body=TH,content_type='text/javascript',headers=H))
    c.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=open('/tmp/t/fb/node_modules/firebase/'+r.request.url.split('/')[-1]).read(),content_type='text/javascript',headers=H))
    c.route(re.compile('/maps/'),lambda r:r.fulfill(body=open(D+'maps/'+r.request.url.split('/')[-1].split('?')[0]).read(),content_type='text/javascript'))
    c.route(re.compile('/img/tex/'),lambda r:r.fulfill(body=rb(D+'img/tex/'+r.request.url.split('/')[-1]),content_type='image/jpeg'))
    P={};U=['http://127.0.0.1:9001/app?m=ship&qz=3'];n=[]
    def sh(g,w=390,h=844):
        g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(1500);f=f'/tmp/h/un{len(n)}.png';g.screenshot(path=f);n.append(f);g.set_viewport_size({'width':200,'height':300})
    for i,r in enumerate(['mihari','aruki','aruki','aruki']):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.on('console',lambda m:m.type=='error' and 'load' not in m.text and print('C',m.text[:200]))
        g.goto(U[0]);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden")
        if i==1:sh(g)
        g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');U[0]=g.url;g.fill('#nm','P%d'%i);g.evaluate(f"document.querySelector('[data-r={r}]').click()");P[i]=g
        if i==0:g.wait_for_timeout(3500)
    h=P[0];h.wait_for_timeout(4000);sh(P[1]);sh(P[1],844,390);sh(h,844,390)
    h.evaluate("document.getElementById('begin').click()");h.wait_for_timeout(5000)
    h.evaluate("(()=>{const S=proto;S.ex.on={};Object.assign(S.TUNE,{firstMove:1e9,ngFirst:1e9})})()")
    sh(P[1]);h.wait_for_timeout(9000);sh(P[1]);sh(P[1],844,390);sh(h)
    b.close()
import PIL
W=sum(Image.open(f).width for f in n);S=Image.new('RGB',(W,844));x=0
for f in n:a=Image.open(f);S.paste(a,(x,0));x+=a.width
S.resize((W*3//5,506)).save('/tmp/h/un.png')

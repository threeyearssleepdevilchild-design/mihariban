import re,sys
from playwright.sync_api import sync_playwright
R=lambda f:open(f).read();RB=lambda f:open(f,'rb').read()
H={'Access-Control-Allow-Origin':'*'};N='/tmp/t/'
def page(b,w=800,h=500,q='',**k):
    c=b.new_context(viewport={'width':w,'height':h},**k);g=c.new_page();g.set_default_timeout(120000)
    g.on('pageerror',lambda e:print('ERR',str(e)[:600]));g.on('console',lambda m:('GPU' in m.text or 'GL' in m.text) or print('C',m.text[:400]))
    g.route(re.compile('three.module.js'),lambda r:r.fulfill(body=R(N+'node_modules/three/build/three.module.js'),content_type='text/javascript',headers=H))
    g.route(re.compile('gstatic.com/firebasejs'),lambda r:r.fulfill(body=R(N+'fb/node_modules/firebase/'+r.request.url.split('/')[-1]),content_type='text/javascript',headers=H))
    g.route(re.compile('/snd/'),lambda r:r.fulfill(body=RB('/home/claude/mihariban/snd/'+r.request.url.split('/')[-1]),content_type='audio/mpeg',headers=H))
    g.route(re.compile('/img/art/'),lambda r:r.fulfill(body=RB('/home/claude/mihariban/img/art/'+r.request.url.split('/')[-1]),content_type='image/jpeg'))
    g.route(re.compile('/maps/'),lambda r:r.fulfill(body=R('/home/claude/mihariban/maps/'+r.request.url.split('/')[-1].split('?')[0]),content_type='text/javascript'))
    g.route(re.compile('/img/tex/'),lambda r:r.fulfill(body=RB('/home/claude/mihariban/img/tex/'+r.request.url.split('/')[-1]),content_type='image/jpeg'))
    g.route(re.compile('/prop/'),lambda r:r.fulfill(body=RB('/home/claude/mihariban/prop/'+r.request.url.split('/')[-1]),content_type='image/jpeg' if r.request.url.endswith('jpg') else 'application/octet-stream'))
    g.route(re.compile('/mdl/'),lambda r:r.fulfill(body=RB('/home/claude/mihariban/mdl/'+r.request.url.split('/')[-1]),content_type='application/octet-stream'))
    g.route(re.compile('^http://localhost/dev/(\\?.*)?$'),lambda r:r.fulfill(body=R('/home/claude/mihariban/dev/index.html'),content_type='text/html'))
    g.goto('http://localhost/dev/'+q);g.wait_for_function("window.proto&&!document.getElementById('go').hidden");return g
def launch(p):return p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
def start(g):g.evaluate("window.requestAnimationFrame=()=>0;document.getElementById('go').click()");g.wait_for_timeout(300)
def sheet(n,o,W=2,w=800,h=500,s=1):
    from PIL import Image
    S=Image.new('RGB',(w*W,h*((len(n)+W-1)//W)))
    for i,f in enumerate(n):S.paste(Image.open(f).convert('RGB').resize((w,h)),((i%W)*w,(i//W)*h))
    S.resize((int(S.width*s),int(S.height*s))).save(o)

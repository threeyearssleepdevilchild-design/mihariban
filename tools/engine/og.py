import base64,re,glob
from playwright.sync_api import sync_playwright
css=open('/tmp/t/node_modules/@fontsource/shippori-mincho-b1/800.css').read()
css=re.sub(r"url\(\./files/([^)]+\.woff2)\)",lambda m:"url(http://f/"+m[1]+")",css)
H='<style>'+css+'''body{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;background:#000;font-family:"Shippori Mincho B1";font-weight:800;color:#dcd5c3}img{position:absolute;width:1200px;height:750px;top:-40px}i{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 38%,rgba(0,0,0,.75))}h1{position:absolute;right:70px;top:46px;margin:0;writing-mode:vertical-rl;font-size:104px;line-height:1;text-shadow:0 0 20px #000,0 0 5px #000}p{position:absolute;left:60px;bottom:40px;margin:0;font-size:38px;line-height:1.6;text-shadow:0 0 12px #000,0 0 4px #000}</style><img src="http://f/bg.jpg"><i></i><h1>ミハリバン</h1><p>目を離すと、<br>近づいてくる。</p>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1200,'height':630})
    g.route(re.compile('^http://f/'),lambda r:r.fulfill(body=H,content_type='text/html; charset=utf-8') if r.request.url.endswith('/f/') else r.fulfill(path='/home/claude/mihariban/img/in/feed2w.jpg') if 'bg.jpg' in r.request.url else r.fulfill(path='/tmp/t/node_modules/@fontsource/shippori-mincho-b1/files/'+r.request.url.split('/')[-1],headers={'Access-Control-Allow-Origin':'*'}))
    g.goto('http://f/');g.evaluate("document.fonts.ready");g.wait_for_timeout(1500);g.screenshot(path='/home/claude/mihariban/img/og.jpg',type='jpeg',quality=86)

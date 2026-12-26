import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for k in sys.argv[1:]:
        g=b.new_page(viewport=dict(width=1500,height=900));g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:'GPU' in m.text or print('C',m.text[:600]))
        def rt(r):
            u=r.request.url.split('/')[-1]
            if u=='v.html':r.fulfill(body=open('v.html').read(),content_type='text/html')
            elif u=='hmx.js':r.fulfill(body=open('mat.js').read()+open('hm.js').read(),content_type='text/javascript')
            elif u.endswith('.js'):r.fulfill(body=open('/tmp/t/node_modules/three/build/'+u).read(),content_type='text/javascript')
            elif 'favicon' in u:r.fulfill(status=404)
            else:r.fulfill(body=open('out/'+u,'rb').read(),content_type='image/webp' if u.endswith('webp') else 'application/octet-stream',headers={'Access-Control-Allow-Origin':'*'})
        g.route('**/*',rt);g.goto('http://v/v.html');g.wait_for_function('window.ok');g.evaluate(f"shot('{k}')");g.screenshot(path=f'v_{k}.png');g.close()
    b.close()

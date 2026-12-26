import sys
from playwright.sync_api import sync_playwright
D={'ichi':"{one:1,h:[0,1.1,0],hc:.2}",'jintai':"{h:[0,1.5,0],s:[.2,1.4,0],p:[.09,.88],u:.3,t:.42,hc:.17}",'mane':"{h:[0,1.5,0],s:[.2,1.4,0],p:[.09,.88],u:.3,t:.42,hc:.17}",'kiki':"{h:[0,1.6,.02],s:[.2,1.5,-.02],p:[.09,.94],u:.42,t:.46,hc:.2}",'kage':"{h:[0,2.18,.02],s:[.24,2.08,-.02],p:[.07,1.33],u:.6,t:.66,hc:.2}",'warai':"{h:[0,1.18,0],s:[.2,1.05,0],p:[.12,.5],u:.5,t:.26,hc:.3}"}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=1500,height=900))
    g.on('pageerror',lambda e:print('ERR',e))
    def rt(r):
        u=r.request.url.split('/')[-1]
        if u=='v.html':r.fulfill(body=open('/tmp/k2/view.html').read(),content_type='text/html')
        elif u.endswith('.js'):r.fulfill(body=open('/tmp/t/node_modules/three/build/'+u).read(),content_type='text/javascript')
        else:r.fulfill(body=open('/tmp/k2/'+u,'rb').read(),content_type='application/octet-stream')
    g.route('**/*',rt);g.goto('http://v/v.html');g.wait_for_function('window.ok')
    for k in sys.argv[1:] or D:g.evaluate(f"shot('{k}',{D[k]})");g.screenshot(path=f'/tmp/k2/v_{k}.png')
    b.close()

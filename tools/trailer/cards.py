import re
from playwright.sync_api import sync_playwright
D='/tmp/t/node_modules/@fontsource/shippori-mincho-b1/'
css=re.sub(r"url\(\./files/([^)]+\.woff2)\)",lambda m:"url(http://f/"+m[1]+")",open(D+'800.css').read())
C={'a':'<p class=c>夜の建物に、閉じ込められた。</p>','c':'<p class=c>声だけが、頼り。</p>','d':'<p class=c>館内には、もうひとり、いる。</p>',
 'k1':'<p class=k>何もいないよ</p>','k2':'<p class=k>うしろの扉、さっきまで閉まってたよね</p>',
 't':'<h1>ミハリバン</h1><p class=s>2〜6人で遊ぶ、協力ホラー<br>ブラウザで無料</p>'}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1280,'height':720})
    cur=['']
    def rt(r):
        if r.request.url.split('//')[1]=='f/':r.fulfill(body=cur[0],content_type='text/html; charset=utf-8')
        else:r.fulfill(path=D+'files/'+r.request.url.split('/')[-1],headers={'Access-Control-Allow-Origin':'*'})
    g.route(re.compile('^http://f/'),rt)
    for k,h in C.items():
        H='<style>'+css+'''body{margin:0;width:1280px;height:720px;position:relative;font-family:"Shippori Mincho B1";font-weight:800;color:#dcd5c3}p,h1{margin:0;position:absolute;text-shadow:0 0 16px #000,0 0 5px #000}.c{inset:0;display:grid;place-items:center;font-size:46px;letter-spacing:.08em}.k{left:0;right:0;bottom:64px;text-align:center;font-size:40px;letter-spacing:.04em}h1{left:0;right:0;top:220px;text-align:center;font-size:150px;line-height:1.1;letter-spacing:.06em}.s{left:0;right:0;top:430px;text-align:center;font-size:32px;line-height:1.7}</style>'''+h
        cur[0]=H
        g.goto('http://f/');g.evaluate("document.fonts.ready.then(()=>0)");g.wait_for_timeout(500);g.screenshot(path=f'c_{k}.png',omit_background=True)
    b.close()

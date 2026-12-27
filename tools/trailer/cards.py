import re
from playwright.sync_api import sync_playwright
D='/tmp/t/node_modules/@fontsource/shippori-mincho-b1/'
css=re.sub(r"url\(\./files/([^)]+\.woff2)\)",lambda m:"url(http://f/"+m[1]+")",open(D+'800.css').read())
C={'a': '<p class=c>夜の建物に、閉じ込められた。</p>', 'c': '<p class=c>声だけが、頼り。</p>', 'm': '<p class=c>八つの、夜の建物。</p>', 'd': '<p class=c>館内には、もうひとり、いる。</p>', 'n': '<p class=c>そして、もうひとつの夜。</p>', 'w': '<p class=c>この中に、人狼がいる。</p>', 'x': '<p class=c>残った人は、助からない。</p>', 'y': '<p class=c>友達を、信じられるか。</p>', 't': '<h1>ミハリバン</h1><p class=s>2〜8人で遊ぶ、協力ホラー。人狼モードは4人から<br>ブラウザで無料</p>', 'v0': '<div class=v><b>だれが人狼か</b><i>残り 21秒</i><div><span>ハル</span><span>ナツ</span><span>アキ</span><span>フユ</span></div></div>', 'v1': '<div class=v><b>だれが人狼か</b><i>残り 20秒</i><div><span>ハル</span><span>ナツ</span><span class=on>アキ</span><span>フユ</span></div></div><p class=k>アキ、さっき近くにいたよね</p>', 'v2': '<div class=v><b>だれが人狼か</b><i>残り 19秒</i><div><span>ハル</span><span class=on>ナツ</span><span>アキ</span><span>フユ</span></div></div><p class=k>違うって。ナツでしょ</p>', 'k_corr': '<p class=k>何もいないよ</p>', 'k_cam': '<p class=k>うしろの扉、さっきまで閉まってたよね</p>', 'k_carry': '<p class=k>クマの頭、どこに戻せばいい？</p>', 'k_ans': '<p class=k>ゲームコーナー。走らないで</p>', 'k_run': '<p class=k>来てる、来てる</p>', 'k_hide': '<p class=k>……息、止めて</p>', 'k_jail': '<p class=k>捕まった。ここ、どこ</p>', 'k_jail2': '<p class=k>近くにいる。開けに行く</p>', 'k_w1': '<p class=k>いま、ライトちらついたの、だれ？</p>', 'k_w2': '<p class=k>停電。……ひとり、足りない</p>'}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1280,'height':720})
    cur=['']
    def rt(r):
        if r.request.url.split('//')[1]=='f/':r.fulfill(body=cur[0],content_type='text/html; charset=utf-8')
        else:r.fulfill(path=D+'files/'+r.request.url.split('/')[-1],headers={'Access-Control-Allow-Origin':'*'})
    g.route(re.compile('^http://f/'),rt)
    for k,h in C.items():
        H='<style>'+css+'''body{margin:0;width:1280px;height:720px;position:relative;font-family:"Shippori Mincho B1";font-weight:800;color:#dcd5c3}p,h1{margin:0;position:absolute;text-shadow:0 0 22px #000,0 0 14px #000,0 0 8px #000,0 0 4px #000,0 0 4px #000}.c{inset:0;display:grid;place-items:center;font-size:46px;letter-spacing:.08em}.k{left:0;right:0;bottom:64px;text-align:center;font-size:40px;letter-spacing:.04em}h1{left:0;right:0;top:220px;text-align:center;font-size:150px;line-height:1.1;letter-spacing:.06em}.s{left:0;right:0;top:430px;text-align:center;font-size:32px;line-height:1.7}.v{position:absolute;left:290px;right:290px;top:170px}.v b{display:block;font-size:58px;letter-spacing:.05em}.v i{font-style:normal;font-size:28px;color:#a49c8b;display:block;margin:10px 0 30px}.v div{display:grid;grid-template-columns:1fr 1fr;gap:16px}.v span{border:2px solid #4b463c;padding:20px 0;text-align:center;font-size:36px;background:#0d0c0a}.v span.on{border-color:#c0392b;background:#4a120d;color:#ffe9dc}</style>'''+h
        cur[0]=H
        g.goto('http://f/');g.evaluate("document.fonts.ready.then(()=>0)");g.wait_for_timeout(500);g.screenshot(path=f'c_{k}.png',omit_background=True)
    b.close()

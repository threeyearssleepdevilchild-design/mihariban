import re,sys
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch()
    for i,(w,h) in enumerate(((1280,800),(390,844))):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/mihariban/intro.html');g.wait_for_timeout(1500)
        print(g.evaluate("[document.documentElement.scrollWidth,document.documentElement.scrollHeight,[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).filter((v,i,a)=>a.indexOf(v)===i)]"))
        H=g.evaluate("document.documentElement.scrollHeight")
        for y in range(0,H,h//2):g.evaluate(f"scrollTo(0,{y})");g.wait_for_timeout(90)
        g.wait_for_timeout(900);print('入れ替わり',g.evaluate("[...document.querySelectorAll('.basho img')].map(i=>i.src.slice(-7))"))
        g.evaluate("scrollTo(0,0)");g.wait_for_timeout(800);g.screenshot(path=f'/tmp/h/ip{i}.png',full_page=True)
    a=Image.open('/tmp/h/ip0.png').convert('RGB');n=4;k=a.height//n+1;S=Image.new('RGB',(a.width*n+30,k))
    for i in range(n):S.paste(a.crop((0,i*k,a.width,min(a.height,(i+1)*k))),(i*(a.width+10),0))
    S.resize((S.width*2//5,S.height*2//5),Image.LANCZOS).save('/tmp/h/ipA.jpg')
    a=Image.open('/tmp/h/ip1.png').convert('RGB');n=8;k=a.height//n+1;S=Image.new('RGB',(a.width*n+70,k))
    for i in range(n):S.paste(a.crop((0,i*k,a.width,min(a.height,(i+1)*k))),(i*(a.width+10),0))
    S.resize((S.width*3//5,S.height*3//5),Image.LANCZOS).save('/tmp/h/ipB.jpg')

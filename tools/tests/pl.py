import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);n=0
    for m in['depart','kominkan']:
        for w,h in((390,740),(844,390)):
            g=page(b,w,h,q=f'?k=0&m={m}&o=0',has_touch=True,is_mobile=True);start(g);J=g.evaluate;J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.setView('cam');proto.step(3,.05);proto.render()")
            g.screenshot(path=f'/tmp/h/pl{n}.png');n+=1
            g.tap('#plan');g.wait_for_timeout(200);g.tap('#plan [data-t="1"]');J("proto.render()");g.screenshot(path=f'/tmp/h/pl{n}.png');n+=1
            r=g.locator('#plan rect[data-k="%s"].c'%('shingu' if m=='depart' else 'gal')).first.bounding_box();g.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2);print(m,w,J("[proto.M.cams[proto.camI].n,document.getElementById('plan').className,document.getElementById('plF').textContent]"))
            g.tap('#plan');g.tap('#plan .x');print(J("document.getElementById('plan').className"));g.close()
    b.close()
from PIL import Image
S=Image.new('RGB',(1640,1560))
for k,(x,y) in enumerate([(0,0),(400,0),(800,0),(800,400),(0,800),(400,800),(800,800),(800,1200)]):
    im=Image.open(f'/tmp/h/pl{k}.png').convert('RGB');S.paste(im.resize((390,int(im.height*390/im.width)) if im.width<im.height else (820,379)),(x,y))
S.save('/tmp/h/pl.png')

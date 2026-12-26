import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[]
    for m in['kominkan','ryokan','hospital','school','aqua','depart']:
        g=page(b,640,400,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate
        J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});proto.setView('cam');document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c):not(#scan){visibility:hidden!important}</style>')");g.wait_for_timeout(1500)
        C=J("proto.M.cams.map((c,i)=>[i,c.n,c.p[2]<-13||0])");up=[c for c in C if c[2]];dn=[c for c in C if not c[2]]
        for c in(dn[-1],up[-1]):
            J(f"document.querySelectorAll('#cam1 button,#cam2 button');[...document.querySelectorAll('#cams button')].find(b=>b.textContent.startsWith('{c[1]}')).click();proto.step(3,.05);proto.render()");print(m,c,J("proto.M.cams[proto.camI].n"));f=f'/tmp/h/nc_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        g.close()
    sheet(fs,'/tmp/h/nc.png',4,640,400,.6)
    g=page(b,1280,720,q='?k=0&m=hospital&o=0');start(g);J=g.evaluate;J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.setView('cam');proto.step(3,.05);proto.render()");g.keyboard.press('ArrowRight');print(J("proto.camI"));g.keyboard.press('0');print(J("proto.camI"));J("proto.step(1,.05);proto.render()");g.screenshot(path='/tmp/h/nc_pc.png');g.close()
    g=page(b,390,844,q='?k=0&m=hospital&o=0',has_touch=True,is_mobile=True,device_scale_factor=2);start(g);J=g.evaluate;J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.setView('cam');proto.step(3,.05)")
    r=g.locator('#plan rect[data-k="ray"]').bounding_box();g.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2);print('tap',J("proto.M.cams[proto.camI].n"));g.tap('#plan [data-t="1"]');r=g.locator('#plan rect[data-k="rei"]').bounding_box();print(r);g.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2);print('tap',J("proto.M.cams[proto.camI].n"));r=g.locator('#plan rect[data-k="karte"]').bounding_box();g.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2);print('カメラなし',J("[proto.M.cams[proto.camI].n,document.getElementById('msg').textContent]"));g.tap('#camX');print('次',J("proto.M.cams[proto.camI].n"));g.tap('#camP');J("proto.step(1,.05);proto.render()");g.screenshot(path='/tmp/h/nc_ph.png');b.close()

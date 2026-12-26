import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);fs=[]
    for w,h in((390,740),(844,390)):
        for v in('god','cam'):
            g=page(b,w,h,q='?k=0&m=depart&o=0',has_touch=True,is_mobile=True);start(g);J=g.evaluate;J(f"proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.setView('{v}');proto.step(20,.05)")
            if v=='cam':g.tap('#bRing')
            J("proto.step(12,.05);proto.render()");g.screenshot(path=f'/tmp/h/gs_{w}_{v}.png');g.close()
    # 通信中（脱落・観戦）と同じ条件：操作ボタンなし
    g=page(b,390,740,q='?k=0&m=hospital&o=0',has_touch=True,is_mobile=True);start(g);J=g.evaluate;J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.setView('god');proto.step(80,.05);document.getElementById('act').hidden=true;proto.render()");g.screenshot(path='/tmp/h/gs_net.png');g.close()
    b.close()
from PIL import Image
S=Image.new('RGB',(1660,1160));I=lambda f,s:(lambda i:i.resize((int(i.width*s),int(i.height*s))))(Image.open(f).convert('RGB'))
S.paste(I('/tmp/h/gs_390_god.png',1),(0,0));S.paste(I('/tmp/h/gs_390_cam.png',1),(395,0));S.paste(I('/tmp/h/gs_844_god.png',1),(800,0));S.paste(I('/tmp/h/gs_844_cam.png',1),(800,395))
S.paste(I('/tmp/h/gs_net.png',.55),(300,750));S.paste(I('/tmp/h/gd_ryokan.png',.64),(825,790));S.save('/tmp/h/gs.png')

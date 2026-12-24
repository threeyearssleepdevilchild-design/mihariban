import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate;J("proto.TUNE.firstMove=9999;proto.TUNE.sight=0")
    # 仲間役を2人、名簿に足して歩かせる
    J("""for(const[i,n]of[[1,'x'],[2,'y'],[3,'z']]){proto.roster[n]={n,r:'aruki',x:0,z:0,tx:0,tz:0,yaw:0,tyaw:0,step:0,still:0,a:[]};}proto.W.crew.push('x','y','z');Object.assign(proto.pl,{x:16,z:1.3,yaw:Math.PI/2});
     for(let i=0;i<30;i++){for(const[n,x,z]of[['x',13.6,.8],['y',13.1,1.9],['z',12.2,1.2]]){const q=proto.roster[n];q.x=q.tx=x-.06*(30-i);q.z=q.tz=z;q.yaw=q.tyaw=-Math.PI/2+(n==='y'?.4:0);q.mv=1;}proto.step(1,.033)}proto.render()""");g.screenshot(path='/tmp/d/b0.png')
    J("proto.setView('cam');document.querySelectorAll('#cams button')[2].click();proto.step(2);proto.render()");g.screenshot(path='/tmp/d/b1.png');J("document.getElementById('bPlan').click()");g.screenshot(path='/tmp/d/b2.png');g.set_viewport_size({'width':390,'height':780});g.wait_for_timeout(200);g.screenshot(path='/tmp/d/b3.png');b.close()
from PIL import Image
S=Image.new('RGB',(2000,1000));
for i,(x,y) in enumerate(((0,0),(800,0),(0,500))):S.paste(Image.open(f'/tmp/d/b{i}.png').convert('RGB'),(x,y))
S.paste(Image.open('/tmp/d/b3.png').convert('RGB'),(1605,0));S.save('/tmp/d/bs.png')

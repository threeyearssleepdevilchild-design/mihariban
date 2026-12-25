import sys;sys.path.insert(0,'/tmp/d')
from shot import *
from PIL import Image
with sync_playwright() as p:
    b=launch(p);g=page(b,390,844,has_touch=True,is_mobile=True);g.screenshot(path='s0.png');g.evaluate("document.querySelector('#card [data-set]').click()");g.wait_for_timeout(200);g.screenshot(path='s1.png');g.evaluate("document.getElementById('setX').click()")
    start(g);g.evaluate("proto.step(3);proto.hdFrame(.4,.4);proto.render();document.getElementById('vm').hidden=false;document.querySelector('#vm b').style.width='55%'");g.screenshot(path='s2.png')
    S=Image.new('RGB',(1180,844))
    for i in range(3):S.paste(Image.open(f's{i}.png').convert('RGB').resize((390,844)),(i*395,0))
    S.save('s.png')

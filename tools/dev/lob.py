import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b,390,780,has_touch=True,is_mobile=True);g.screenshot(path='/tmp/d/l0.png');g.evaluate("document.body.classList.add('net');for(const i of['lobby','dfRow','begin'])document.getElementById(i).hidden=false;document.getElementById('go').hidden=document.getElementById('multi').hidden=true");g.screenshot(path='/tmp/d/l1.png');b.close()
sheet(['/tmp/d/l0.png','/tmp/d/l1.png'],'/tmp/d/lob.png',2,390,780)

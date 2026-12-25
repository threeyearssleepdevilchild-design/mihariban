import sys;sys.path.insert(0,'/tmp/d')
from shot import *
import os
LV=os.environ.get('LV','2')
V=[("corrW",20.5,1.3,1.57),("hall",1,-1.2,-.5),("stage",4,-2.8,0),("office",9.6,-.7,-.5),("wa1",3,3.6,-2.6),("wa2",3.8,5.9,.55),("wc",21,3.4,2.9),("kit",15.2,3,3),("corrE2",16,-16.7,-1.57),("gal",1.4,-19.2,-.5),("mu",5.6,-14.6,2.6),("ma",10,-14.9,3.1),("st2",22.6,-18.6,.1),("entry",10,3.2,3.14),("corr2",9.5,-16.7,1.57)]
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate;J(f"proto.setL({LV})");J("proto.TUNE.firstMove=9999;proto.DOORS.forEach(d=>d.locked=false)")
    fs=[]
    for i,(n,x,z,y) in enumerate(V):
        J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:-.12}});proto.step(25);proto.render()");J("document.getElementById('msg').hidden=true");f=f'/tmp/h/s_{i}.png';g.screenshot(path=f);fs.append(f)
    J("proto.setView('god');proto.step(3);proto.render()");g.screenshot(path='/tmp/h/god.png')
    b.close()
sheet(fs,'/tmp/h/rooms.png',3,s=.62)

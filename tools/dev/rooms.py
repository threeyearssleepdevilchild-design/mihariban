import sys;sys.path.insert(0,'/tmp/d')
from shot import *
V=[("office",9.6,-.7,.15),("office",12.6,-2.6,-1.2),("wa",5.4,3.4,2.1),("wc",20.2,3.4,3.1),("st1",22.7,-.6,.35),("lib",10.8,-18.7,.35),("mb",15,-18.6,-.75),("mu",3.6,-14.6,3.1),("ma",10,-14.9,3.1),("sto",18.2,-14.9,3.4),("gal",1.2,-18.8,-.7),("corr2",1,-16.7,-1.57)]
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate;J("proto.TUNE.firstMove=9999;proto.DOORS.forEach(d=>d.locked=false)")
    fs=[]
    for i,(n,x,z,y) in enumerate(V):
        J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:-.12}});proto.step(25);proto.render()");f=f'/tmp/d/s_{i}.png';g.screenshot(path=f);fs.append(f)
    J("proto.setView('god');proto.step(3);proto.render()");g.screenshot(path='/tmp/d/god.png')
    b.close()
sheet(fs,'/tmp/d/rooms.png',3,s=.62)

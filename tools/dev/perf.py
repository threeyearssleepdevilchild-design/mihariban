import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate
    for v in('true','false'):
        J(f"proto.setQ({v})")
        for x,z,y in((10,5.6,0),(1,1.3,-1.57),(11,-1,.3),(10.8,-18.7,.35)):J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y}}});proto.step(3);proto.render()");print(v,(x,z),J("JSON.stringify(proto.info())"))
    J("proto.setQ(true)")
    b.close()

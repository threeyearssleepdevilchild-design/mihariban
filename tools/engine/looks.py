import sys;sys.path.insert(0,'/tmp/d')
from shot import *
V={'kominkan':[(20.5,1.3,1.57),(4,-.6,0),(9.6,-.7,-.5)],'ryokan':[(7,-3.8,-1.57),(5.4,-3.8,1.95),(15,-5.6,-.5)],'hospital':[(22.6,1.3,1.57),(10,3.3,2.8),(21,-24.8,1.57)],'school':[(28.6,1.5,1.57),(-4.8,1.7,1.95),(12.4,-.6,.8)],'aqua':[(5.6,-.2,-1.2),(11,1.7,2.6),(17.6,-6.2,-1.1)]}
ms=sys.argv[1:] or list(V);fs=[]
with sync_playwright() as p:
    b=launch(p)
    for m in ms:
        g=page(b,960,600,q='?k=0&m='+m);start(g);J=g.evaluate;J("proto.setL(2);proto.TUNE.firstMove=1e9;proto.DOORS.forEach(d=>d.locked=false);Object.assign(proto.mo,{x:99,nx:99,z:0})")
        for x,z,y in V[m]:
            J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:.02,hid:0}});proto.step(25);proto.hdFrame(.4,.4);proto.render();for(const i of ['msg','top','guide','hint'])document.getElementById(i).style.display='none'");f=f'/tmp/h/l_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        g.close()
    b.close()
sheet(fs,'/tmp/h/looks.png',3,960,600,.55)

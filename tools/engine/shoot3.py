import sys;sys.path.insert(0,'/tmp/d')
import shot
from shot import *
import os
O='/tmp/h/in2/'
HIDE="document.querySelectorAll('#top,#guide,#msg,#act,#hint,#anB,#cams,#goal,#rule,#ops,#nz,#nzt').forEach(e=>e.style.visibility='hidden');proto.setL(2);proto.TUNE.firstMove=1e9;0"
SET="""([px,pz,yaw,pitch])=>{const S=proto;for(let i=0;i<30;i++){Object.assign(S.pl,{x:px,z:pz,yaw,pitch,hid:0});Object.assign(S.mo,{x:999,nx:999,z:0,nz:0,hold:9});S.step(1);}S.hdFrame(.4,.4);S.render();}"""
V={'kominkan':(3,3.6,-2.6),'ryokan':(3.4,-23.9,1.75),'hospital':(8.4,-6.7,1.05),'school':(-4.8,1.7,1.95),'aqua':(3.9,-5.0,.75)}
SW={'kominkan':('hina(4.6,6.92)','hina(4.6,6.92);shroudAt(4.15,6.05,.35,.9,.86)'),'ryokan':('  litter(11,.012,.02);','  litter(11,.012,.02);shroudAt(1.1,-24.15,-Math.PI/2+Math.PI,.9,.88);'),'hospital':('body(6,.95,-8,PI);',''),'school':('shroudAt(-11.4+i*1.2,3.55-j*1.15-(j?0:0)+.6,PI,.72,.74)','shroudAt(-7.4-i*.55,3.0-j*.8-i*.12,-.95+Math.PI*0,.72,.74)'),'aqua':('jelly(x+','if(0)jelly(x+')}
R0=shot.R
def mk(k,m):
    def f(p):
        t=R0(p)
        if k and p.endswith('/'+m+'.js') and '/maps/' in p:
            a,b=SW[m];assert t.count(a)==1,(m,t.count(a));t=t.replace(a,b)
        return t
    return f
with sync_playwright() as p:
    b=launch(p)
    for m,(x,z,y) in V.items():
        for k in(0,1):
            shot.R=mk(k,m);g=page(b,1280,800,q='?k=0&m='+m);start(g);g.evaluate(HIDE);g.evaluate(SET,[x,z,y,-.06]);g.screenshot(path=f'{O}{m}{k}.png');g.close()
sheet([O+m+k+'.png' for m in V for k in '01'],'/tmp/h/sh2.png',4,640,400,.8)

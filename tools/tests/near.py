# 近景を、実際の明るさ（懐中電灯）で撮る
import sys;sys.path.insert(0,'/tmp/d')
from shot import *
V={'kominkan':[('廊下の扉',11,1.6,0,-.1),('給湯室の扉',15.7,1.2,3.14,-.1),('机',11.2,-1.6,.35,-.25),('棚',12.4,-.9,-1.2,-.15),('流し',15.2,3.6,-2.0,-.3)],'hospital':[('扉',13.8,2.2,0,-.05),('受付',15.9,3.0,3.3,-.25),('寝台',21.8,3.4,2.9,-.3),('エレベーター',22,-1.2,0,0)],
 'school':[('扉',5.5,2.4,0,-.05),('石膏',10.0,-15.0,3.2,-.1),('校長',16.4,-1.4,0,-.25)],'depart':[('扉',7,-.4,0,-.05),('案内',33.6,4.6,-.1,-.25),('食堂',8.6,-36.9,0,-.2)],'aqua':[('水槽',11,.5,0,.12),('調理',19,-34.4,-.6,-.3),('扉',2,-2.6,0,0)],'ryokan':[('座卓',8.4,-25.4,0,-.4),('板場',17.4,-.9,-.7,-.3),('木戸',7.5,-4,0,0)]}
with sync_playwright() as p:
    b=launch(p);fs=[]
    for m in(sys.argv[2:] or V):
        g=page(b,640,440,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate
        J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});proto.setView('walk');document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c){visibility:hidden!important}</style>')");g.wait_for_timeout(2500)
        for n,x,z,y,q in V[m]:
            J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:{q},hid:0}});proto.step(4,.05);proto.render()");f=f'/tmp/h/ne_{len(fs)}.png';g.screenshot(path=f);fs.append(f)
        g.close()
    sheet(fs,sys.argv[1],4,640,440,.72);b.close()

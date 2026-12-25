import sys;sys.path.insert(0,'/tmp/d')
from shot import *
import os,math
O='/tmp/h/in2/';os.makedirs(O,exist_ok=True)
HIDE="document.querySelectorAll('#top,#guide,#msg,#act,#hint,#anB,#cams,#goal,#rule,#ops,#pwr,#nz,#nzt').forEach(e=>e.style.visibility='hidden');proto.setL(2);proto.TUNE.firstMove=1e9;proto.DOORS.forEach(d=>d.locked=false);proto.M;0"
SET="""([px,pz,yaw,pitch])=>{const S=proto;for(let i=0;i<30;i++){Object.assign(S.pl,{x:px,z:pz,yaw,pitch,hid:0});Object.assign(S.mo,{x:999,nx:999,z:0,nz:0,hold:9});S.step(1);}S.hdFrame(.4,.4);S.render();}"""
# 変化：扉、手形、布をかぶった影、暗さ
PRE="""k=>{const S=proto,sc=S.scene;if(!window.HX){window.HX=[];sc.traverse(m=>{if(m.isInstancedMesh)HX.push(m);});}}"""
with sync_playwright() as p:
    b=launch(p)
    g=page(b,1600,1000,q='?m=kominkan&k=0');start(g);J=g.evaluate;J(HIDE)
    print(J("proto.DOORS.map((d,i)=>[i,d.x,d.z].join())"))
    V={0:[],1:[7],2:[7,1,3,5],3:[7,1,3,5,2,4]}
    for or_,w,h in(('w',1600,1000),('t',900,1500)):
        g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(500)
        for i in range(4):
            J("a=>proto.DOORS.forEach((d,i)=>{d.open=a.includes(i)})",V[i]);J(f"window.LK={[1,.8,.5,.2][i]}")
            J(SET,[22.4,1.35,1.57 if or_=='w' else 1.8,.03]);g.screenshot(path=f'{O}feed{i}{or_}.png')
    g.close()
sheet([O+f'feed{i}w.png' for i in range(4)],'/tmp/h/sh1.png',2,800,500,.8)

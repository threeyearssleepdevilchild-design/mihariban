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
    J("proto.DOORS.forEach((d,i)=>{d.open=[2,3,4].includes(i)});proto.setView('cam');document.querySelectorAll('#cams button')[2].click()");J(SET,[20.3,1.55,-1.57,0]);g.screenshot(path=O+'pm.png')
    g.close()

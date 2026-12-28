# 遠くの物を描かない仕組みで、見た目が変わっていないか：同じ場面を「外す/外さない」で撮って比べる
import sys;sys.path.insert(0,'/tmp/d')
from shot import *
from PIL import Image,ImageChops
import numpy as np
S=[]
with sync_playwright() as p:
    for m in sys.argv[1:]:
        b=launch(p);g=page(b,480,270,q='?m='+m);start(g);g.wait_for_timeout(5000)
        g.evaluate("()=>{const S=proto;S.setLv(0);S.newWorld(['me']);S.TUNE.firstMove=1e9;S.ex.on={};S.step(2,.02);window.__zs=S.ZONES.map(z=>[(z.r[0]+z.r[2])/2,(z.r[1]+z.r[3])/2])}")
        n=g.evaluate("__zs.length");bad=0;mx=0
        for i in range(0,n,max(1,n//14)):
            for yaw in(.6,3.7):
                P=[]
                for off in(1,0):
                    g.evaluate("([i,y,off])=>{const S=proto,z=__zs[i];Object.assign(S.pl,{x:z[0],z:z[1],yaw:y,pitch:0,bob:0,still:0});S.noCull=0;S.setCull(!off);Math.__r=Math.__r||Math.random;Math.random=()=>.5;S.draw1();}",[i,yaw,off]);f=f'/tmp/h/_v{off}.png';g.screenshot(path=f,style='body>*:not(#c){display:none!important}');P.append(np.asarray(Image.open(f).convert('RGB')).astype(int))
                d=np.abs(P[0]-P[1]).max();mx=max(mx,int(d))
                if d>12:bad+=1;print(m,'差',i,yaw,int(d),int((np.abs(P[0]-P[1]).max(2)>12).sum()));Image.open('/tmp/h/_v0.png').save(f'/tmp/h/_bad_{m}_{bad}.png')
        print(m,'部屋',n,'違い',bad,'最大差',mx,g.evaluate("proto.q.cul"),flush=True);b.close()

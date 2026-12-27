import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in('ship','depart'):
        g=page(b,200,150,q='?m='+m);start(g);g.wait_for_timeout(3000);J=g.evaluate;o=[]
        for i in range(8):
            J("i=>{const S=proto;S.newWorld(i%2?['me']:['me','a','b','c','d','e','f','g']);S.TUNE.firstMove=0;for(let k=0;k<260;k++){if(!S.playing)break;S.stepU(.05);if(k%60===0){S.grabMe&&k===120&&S.grabMe();S.render()}}if(S.playing){S.W.esc={me:1};for(const c of S.W.crew)S.W.esc[c]=1;S.step(3)}}",i);g.wait_for_timeout(400)
            J("proto.playing||0");o.append(J("(()=>{let n=0,h=0;proto.scene.traverse(o=>{n++;h+=(o.geometry&&1)||0});const i=proto.info();return[n,i.tex,i.prog,Math.round((performance.memory||{}).usedJSHeapSize/1e6)]})()"))
        print(m,'[物の数,絵,プログラム,メモリMB]',o);g.close()
    b.close()

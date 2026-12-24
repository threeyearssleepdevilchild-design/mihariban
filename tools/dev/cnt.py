import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b);start(g);J=g.evaluate
    print(J("""(()=>{Object.assign(proto.pl,{x:10.8,z:-18.7,yaw:.35});proto.step(3);proto.render();const o={};proto.scene.traverseVisible(m=>{if(!m.isMesh&&!m.isPoints)return;let q=m,p=[];while(q.parent&&q.parent.type!=='Scene'){q=q.parent;}const k=(q.type)+':'+q.children.length+(q===proto.stat.hi?' HI':'')+(m.userData.keep?' keep':'');o[k]=(o[k]||0)+1;});return JSON.stringify([o,proto.stat.hi.children.length,proto.stat.lo.children.length,proto.stat.hi.children.slice(0,60).map(m=>[m.userData.f,m.userData.up,m.material.type.slice(4,9),m.material.color.getHexString(),m.geometry.index.count/3]).join(' / ')])})()"""));b.close()

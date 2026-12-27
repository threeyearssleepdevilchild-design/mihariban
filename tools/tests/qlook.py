import sys;sys.path.insert(0,'/tmp/d')
from shot import *
m,z=sys.argv[1:3]
with sync_playwright() as p:
    b=launch(p);g=page(b,480,320,q='?m='+m+'&qz='+z);start(g);J=g.evaluate;g.wait_for_timeout(2500)
    J("(()=>{const S=proto;Object.assign(S.TUNE,{firstMove:1e9,ngFirst:1e9});S.ex.on={};S.setView('walk')})()")
    print(J("document.querySelectorAll('#anB').length")); 
    L=J("""(()=>{const E=proto.QU,Q=proto.Q,o=[];E.spots.DST.forEach((d,i)=>{if(i<4)o.push(['d'+i,d]);});const s=Q.p?Q.p.map(i=>E.spots.SRC[i]):E.spots.SRC;s.forEach((d,i)=>{if(i<4)o.push(['s'+i,d]);});o.push(['b',E.spots.BOOK]);return o})()""")
    n=[]
    for k,d in L:
        J("""([k,d])=>{const S=proto,D=k[0]==='d'?1.7:1.25,x=d[0]+d[2]*D+d[3]*.3,z=d[1]+d[3]*D+d[2]*.3;Object.assign(S.pl,{x,z,yaw:Math.atan2(x-d[0],z-d[1]),pitch:k[0]==='d'?-.28:-.5,hid:0});S.step(12);S.render();}""",[k,d]);J("for(const i of [\"msg\",\"top\",\"guide\",\"hint\",\"anB\"])document.getElementById(i).style.display=\"none\"")
        f=f'/tmp/h/ql_{k}.png';g.screenshot(path=f);n.append(f)
    J("proto.setView('cam')")
    R=J("""proto.QU.spots.DST.slice(0,4).map(d=>proto.M.cams.findIndex(c=>c.room===proto.roomAt(d[0],d[1])))""")
    for i in sorted(set(x for x in R if x>=0)):
        J("i=>{document.querySelectorAll('#cams button')[i].click();proto.step(12);proto.render();}",i);f=f'/tmp/h/ql_c{i}.png';g.screenshot(path=f);n.append(f)
    sheet(n,f'/tmp/h/ql_{m}{z}.png',W=4,w=480,h=320);b.close()

import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:] or ['kominkan','ryokan','hospital','school','aqua','depart']:
        g=page(b,300,200,q='?m='+m+'&qz=1');start(g);J=g.evaluate
        print(m,J("(()=>{const S=proto,E=S.QU;if(!E||!E.alt)return 'NO ALT';const q=E.spots,cam=k=>S.M.cams.some(c=>c.room===k)?'':'(cam無)';return JSON.stringify({D:q.DST.map(d=>S.roomAt(d[0],d[1])+cam(S.roomAt(d[0],d[1]))+[d[0],+(d[1]).toFixed(1),d[4]]),B:S.roomAt(q.BOOK[0],q.BOOK[1]),S:q.SRC.map(d=>S.roomAt(d[0],d[1])),goal:S.goal()})})()"))
        g.close()
    b.close()

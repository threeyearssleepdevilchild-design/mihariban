import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in ['kominkan','ryokan','hospital','school','aqua','depart']:
        g=page(b,300,200,q='?m='+m+'&qz=1')
        print(m,g.evaluate("""()=>{const S=proto,C=S.M.cams.map(c=>c.room);return JSON.stringify({cams:C.join(),bad:S.QS.map((q,i)=>q&&q.spots&&/match|order|gather/.test(q.mode)?i+':'+q.mode+':'+q.spots.DST.map(d=>S.roomAt(d[0],d[1])).filter(r=>!C.includes(r)):0).filter(Boolean)})}"""));g.close()
    b.close()

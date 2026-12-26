import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in'kominkan,ryokan,hospital,school,aqua,depart'.split(','):
        g=page(b,300,200,q=f'?k=0&m={m}&o=0');start(g)
        print(m,g.evaluate("""()=>{const D=proto.DOORS,enc=()=>D.reduce((v,d,i)=>v+((d.open?1:0)+(d.locked?2:0))*4**i,0),dec=w=>{const max=9e15;let q=typeof w==='number'&&w>=0?Math.min(w,max):0,o=[];for(const d of D){o.push([q%2===1,q%4>=2]);q=Math.floor(q/4);}return o;};
        const lk=D.map((d,i)=>d.lk?i+':'+d.lk:0).filter(Boolean),bad=[];for(let i=0;i<D.length;i++){const s=D.map(d=>[d.open,d.locked]);D[i].open=!D[i].open;const o=dec(enc());let n=0;D.forEach((d,j)=>{if(o[j][0]!==!!d.open||o[j][1]!==!!d.locked)n++;});if(n)bad.push([i,D[i].room,n]);D.forEach((d,j)=>{d.open=s[j][0];d.locked=s[j][1];});}
        return JSON.stringify({扉:D.length,鍵付き:lk,値:enc(),開けると壊れる扉:bad.length,例:bad.slice(0,6)})}"""));g.close()
    b.close()

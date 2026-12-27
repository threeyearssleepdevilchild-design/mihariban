import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in 'kominkan ryokan hospital school aqua depart ship yuen'.split():
        g=page(b,200,150,q='?m='+m);start(g)
        print(m,g.evaluate("""()=>{const S=proto,o=[];S.M.lair.forEach((l,i)=>{const D=S.DOORS.map((d,n)=>n).filter(n=>{const d=S.DOORS[n];return S.ZONES[d.za].k===l[0]||S.ZONES[d.zb].k===l[0]});const P=(S.PASS||[]).length;o.push(l[0]+':'+D.length+(D.some(n=>S.DOORS[n].locked)?'鍵':''))});
          // 扉を全部閉めた部屋から歩いて出られるか（格子で塗る）
          const W=S.cellOf(0,1e5,0)[0]+1;const bad=[];S.M.lair.forEach(l=>{const f=S.flo(l[2]),G=S.GRID[f],[a,b]=S.cellOf(f,l[1],l[2]);const seen=new Set([b*W+a]),q=[[a,b]];const R=S.roomAt(l[1],l[2]);bad.push(S.LINKS.some(k=>S.roomAt(k.ax,k.az)===R||S.roomAt(k.bx,k.bz)===R)?R+'に階段':'')});return[o.join(' '),bad.filter(Boolean).join()]}"""));g.close()
    b.close()

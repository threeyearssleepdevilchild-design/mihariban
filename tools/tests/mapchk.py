import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:]:
        g=page(b,300,200,q='?m='+m);start(g);print(m,g.evaluate("""()=>{const S=proto,G=S.GRID,W=S.cellOf(0,1e5,0)[0]+1,fr=(x,z)=>{const f=S.flo(z),[a,b]=S.cellOf(f,x,z);return !G[f][b*W+a]},o=[];S.DOORS.forEach((d,i)=>{for(const s of[-1,1])for(const n of[.4,.65,.9]){const x=d.ax==='z'?d.x:d.x+s*n,z=d.ax==='z'?d.z+s*n:d.z;if(!fr(x,z))o.push('扉'+i+'['+d.x+','+d.z+'] '+S.roomAt(x,z)+' '+n)}});
        const D=S.DOORS;for(let i=0;i<D.length;i++)for(let j=0;j<i;j++)if(Math.hypot(D[i].x-D[j].x,D[i].z-D[j].z)<1.25)o.push('扉が近い'+[D[i].x,D[i].z,D[j].x,D[j].z]);
        S.HIDES.forEach(h=>{if(!fr(h.x,h.z))o.push('隠れ場所の前 '+h.n+[h.x,h.z]);if(S.roomAt(h.x,h.z)!==S.roomAt(h.ix,h.iz))o.push('隠れ場所が別室'+h.n+[h.x,h.z])});S.M.lair.forEach(l=>{if(!fr(l[1],l[2])||S.roomAt(l[1],l[2])!==l[0])o.push('連れ去り先'+l)});S.M.start.forEach(l=>{if(!fr(l[0],l[1]))o.push('開始'+l)});for(const n of['nest','nest2'])if(S.M[n]&&!fr(...S.M[n]))o.push(n);for(const l of S.LINKS)for(const k of['oa','ob'])if(!fr(l[k][0],l[k][1]))o.push('階段の出口'+l[k]);if(!fr(S.M.breaker[0]-(S.M.breaker[0]>20?.5:-.5),S.M.breaker[1]))o.push('配電盤の前');
        const N={};for(const d of D){N[S.roomAt(d.x-(d.ax==='x'?.3:0),d.z-(d.ax==='z'?.3:0))]=1;N[S.roomAt(d.x+(d.ax==='x'?.3:0),d.z+(d.ax==='z'?.3:0))]=1}for(const k in S.ROOMS)if(!N[k])o.push('扉なし'+k);return o.join('\\n')||'問題なし'}"""));g.close()
    b.close()

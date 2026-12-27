import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in ['kominkan','ryokan','hospital','school','aqua','depart']:
        g=page(b,300,200,q='?m='+m+'&qz=1');start(g)
        print(m,g.evaluate("""()=>{const S=proto,GR=S.GRID,GW=GR[0].length?null:0;let W=0;{const a=S.cellOf(0,1e5,0)[0]+1;W=a}const H=GR[0].length/W,D=GR.map(g=>new Float64Array(g.length).fill(1e9)),q=[];
  const E=S.targets().find(t=>/出口|脱出|玄関|鍵がかかっている|調べる/.test(t.t));const ex=S.QU&&S.M.exit?S.M.exit:null;const X=ex?(ex.x??ex[0]):E.x,Z=ex?(ex.z??ex[1]):E.z,f0=S.flo(Z),run=S.TUNE.run,walk=S.TUNE.walk;let[c0,r0]=S.cellOf(f0,X,Z);
  for(let r=0;r<8&&!q.length;r++)for(let y=r0-r;y<=r0+r;y++)for(let x=c0-r;x<=c0+r;x++)if(GR[f0][y*W+x]===0&&!q.length){D[f0][y*W+x]=0;q.push([0,f0,x,y]);}
  let h0=0;while(h0<q.length){const[d,f,x,y]=q[h0++];if(d>D[f][y*W+x])continue;for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const a=x+i,b=y+j,k=b*W+a;if(a<0||b<0||a>=W||b>=H||GR[f][k])continue;const n=d+(i&&j?.354:.25);if(n<D[f][k]-1e-3){D[f][k]=n;q.push([n,f,a,b]);}}
   for(const l of S.LINKS)for(const[p,o]of[[['ax','az'],['bx','bz']],[['bx','bz'],['ax','az']]]){if(S.flo(l[p[1]])!==f)continue;const[u,v]=S.cellOf(f,l[p[0]],l[p[1]]);if(Math.abs(u-x)<4&&Math.abs(v-y)<4){const g2=S.flo(l[o[1]]);let[s,t]=S.cellOf(g2,l[o[0]],l[o[1]]);let ok=0;for(let r=0;r<6&&!ok;r++)for(let yy=t-r;yy<=t+r;yy++)for(let xx=s-r;xx<=s+r;xx++)if(!ok&&GR[g2][yy*W+xx]===0){ok=1;const n=d+2;if(n<D[g2][yy*W+xx]-1e-3){D[g2][yy*W+xx]=n;q.push([n,g2,xx,yy]);}}}}}
  let mx=0,un=0;const R={};D.forEach((g,f)=>g.forEach((v,k)=>{if(GR[f][k])return;if(v>1e8){un++;return;}if(v>mx)mx=v;}));return{最遠m:+mx.toFixed(1),走り秒:+(mx/run).toFixed(0),歩き秒:+(mx/walk).toFixed(0),run,walk,届かないマス:un,exit:[X,Z]}}"""));g.close()
    b.close()

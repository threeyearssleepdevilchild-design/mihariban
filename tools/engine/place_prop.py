import sys,json,re;sys.path.insert(0,'/tmp/d')
from shot import *
W={'kominkan':['bench corr','bench corr2','plant corr2','plant2 entry','sofa2 entry','armc gal','plant office','crate sto','cratel sto','crate store','cratel hall','lounge lib','tside lib','stool kitchen'],
'ryokan':['ttall+vaseb entry','bench corr','bench corr2','ttall+vasec corr2','ttall+vasec okami','armc okami','crate futon','cratel hai','crate hai','plant2 naka','cratel naka','crate store','stool kitchen','stool bath','ttall+vaseb hall'],
'hospital':['sofa3 entry','sofa2 entry','plant entry','plant2 corr','stool sin1','stool sin2','stool yaku','bench corr','bench corr2','cratel sen','crate karte','crate boi','cratel boi','tside ward','stool kaku','stool kai','plant office'],
'school':['sofa2 kou','armc kou','tround kou','plant kou','bench entry','plant2 entry','bench gym','bench gym','cratel tai','crate tai','plant office','tround lib','lounge lib','stool rika','stool rika','crate jun','stool zu','stool zu','stool hoken','bench corr2','crate store','cratel kyo'],
'aqua':['sofa2 entry','plant2 entry','tround cafe','dine cafe','dine cafe','plant cafe','tround shop','plant jimu','armc jimu','crate shiiku','stool shiiku','crate esa','stool hyo','bench touch','bench kura','bench deep','cratel store','crate ike','bench corr','cratel pool']}
C={'kominkan':[],'ryokan':[['bath',.8],['hall',.62],['entry',.62],['naka',.9]],'hospital':[['boi',.9],['entry',.7]],'school':[['gym',1.3],['gym',1.3],['entry',.6]],'aqua':[['entry',.9],['corr',.9],['corr',.9]]}
JS='''([req,cl])=>{const S=proto,M=S.M,V=[];S.setL(1);S.scene.updateMatrixWorld(true);
 S.stat.hi.children.forEach(m=>{const a=m.geometry.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i);if(y>.09&&y<1.9)V.push([a.getX(i),a.getZ(i)]);}});S.scene.traverse(m=>{if(m.isInstancedMesh&&m.userData.keep&&m.count<60){const e=m.instanceMatrix.array;for(let i=0;i<m.count;i++)V.push([e[i*16+12],e[i*16+14]]);}});
 const T=[],D=[];for(const h of S.HIDES){T.push([h.x,h.z,.8]);T.push([h.ix,h.iz,.5]);}for(const k in M.spots)for(const q of M.spots[k])T.push(q.length>2&&Math.abs(q[2])!==1||k==='card'||k==='bat'?[q[0],q[2],.6]:[q[0],q[1],.75]);for(const k in S.PHP)T.push([...S.PHP[k],.6]);for(const q of M.start)T.push([q[0],q[1],.8]);for(const l of S.LINKS){T.push([l.ax,l.az,1.3]);T.push([l.bx,l.bz,1.3]);}for(const q of S.LAIR||[])if(q)T.push([q[1],q[2],.8]);for(const q of S.KSPOT||[])T.push([q.x??q[0],q.z??q[1],.7]);T.push([...M.exit,1.6]);T.push([...M.breaker,.9]);T.push([M.nest[0],M.nest[1],.8]);
 for(let k=0;k<30;k++)for(const t of S.targets())if(t.x!==undefined)T.push([t.x,t.z,.62]);
 for(const d of S.DOORS)D.push([d.x,d.z,1.05]);for(const d of S.PASS)D.push([d.x,d.z,1.15]);for(const d of S.SH)D.push([d.x,d.z,1.1]);const all=[...T,...D];
 const out=[],bad=[],F=(a,q)=>{const x=Math.max(a[0]-q[0],0,q[0]-a[2]),z=Math.max(a[1]-q[1],0,q[1]-a[3]);return Math.hypot(x,z)};
 const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(77);
 for(const r of req){const[i0,room]=r.split(' '),id=i0.split('+')[0],d=S.PDIM[id];let best=null,bs=-1;
  for(const q of S.ZONES.filter(q=>q.k===room))for(let n=0;n<1500;n++){const[a,b,c,e]=q.r,w=rnd()*4|0,ry=[Math.PI,0,-Math.PI/2,Math.PI/2][w],dx=w<2?d[0]:d[2],dz=w<2?d[2]:d[0];if(c-a<dx+.2||e-b<dz+.2)continue;const corner=rnd()<.35;
   let x=a+dx/2+.06+rnd()*(c-a-dx-.12),z=b+dz/2+.06+rnd()*(e-b-dz-.12);if(w===0)z=b+dz/2+.08;if(w===1)z=e-dz/2-.08;if(w===2)x=a+dx/2+.08;if(w===3)x=c-dx/2-.08;if(corner){if(w<2)x=rnd()<.5?a+dx/2+.08:c-dx/2-.08;else z=rnd()<.5?b+dz/2+.08:e-dz/2-.08;}
   const R=[x-dx/2,z-dz/2,x+dx/2,z+dz/2];if(all.some(t=>F(R,t)<t[2]))continue;let ok=true,g=9;for(const s of S.solids[S.flo(z)]){const gx=Math.max(s[0]-R[2],R[0]-s[2]),gz=Math.max(s[1]-R[3],R[1]-s[3]),k=Math.max(gx,gz);if(k<.0){ok=false;break;}const wall=Math.min(s[2]-s[0],s[3]-s[1])<.25&&Math.max(s[2]-s[0],s[3]-s[1])>1;if(k>.1&&k<.68&&(gx<.02||gz<.02)){ok=false;break;}}
   if(!ok)continue;if(Math.min(w<2?e-b-dz:c-a-dx)<.95)continue;if(V.some(v=>v[0]>R[0]-.03&&v[0]<R[2]+.03&&v[1]>R[1]+.0&&v[1]<R[3]+.03&&!(Math.abs(v[0]-a)<.1||Math.abs(v[0]-c)<.1||Math.abs(v[1]-b)<.1||Math.abs(v[1]-e)<.1)))continue;
   const s=Math.min(...all.map(t=>F(R,t)),2.2)+rnd()*.8;if(s>bs){bs=s;best=[id,x,z,ry];}}
  if(!best){bad.push(r);continue;}const o=[id,+best[1].toFixed(2),+best[2].toFixed(2),+best[3].toFixed(4)];out.push(o);const dx=Math.abs(Math.sin(o[3]))>.5?d[2]:d[0],dz=Math.abs(Math.sin(o[3]))>.5?d[0]:d[2];S.solids[S.flo(o[2])].push([o[1]-dx/2,o[2]-dz/2,o[1]+dx/2,o[2]+dz/2]);if(i0.includes('+'))out.push([i0.split('+')[1],o[1],o[2],.4,1,.76]);}
 const nz={};for(const[k,s]of cl){const zs=S.ZONES.filter(q=>q.k===k),i=nz[k]=(nz[k]||0)+1,q=zs[(i-1)%zs.length].r,same=zs.length===1&&cl.filter(c=>c[0]===k).length>1;const f=same?i/3:.5;out.push(['lampi',+(q[0]+(q[2]-q[0])*f).toFixed(2),+((q[1]+q[3])/2).toFixed(2),i*.7,s,'c']);}
 return[out,bad];}'''
with sync_playwright() as p:
    b=launch(p)
    for m in W:
        f=f'/home/claude/mihariban/maps/{m}.js';t=open(f).read();t=re.sub(r" props:\[\[.*?\]\],\n","",t);open(f,'w').write(t)
        g=page(b,300,200,q='?m='+m);start(g);out,bad=g.evaluate(JS,[W[m],C[m]]);g.close();print(m,len(out),'置けない',bad)
        s=json.dumps(out,separators=(',',':')).replace('"',"'");t=t.replace("export default {\n","export default {\n props:"+s+",\n",1);assert 'props:' in t;open(f,'w').write(t)
    b.close()

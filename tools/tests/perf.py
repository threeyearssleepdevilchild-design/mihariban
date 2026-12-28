import sys;sys.path.insert(0,'/tmp/d')
from shot import *
JS="""()=>{const S=proto,R=[];const p6=['me','b','c','d','e','f'];S.newWorld(p6);S.TUNE.firstMove=1e9;S.step(5,.03);
 const r=S.rdr;if(!r)return 'no rdr';r.info.autoReset=false;const q=(n,f)=>{r.info.reset();f();return[n,r.info.render.calls,r.info.render.triangles]};
 const res=[];S.render();res.push(q('影つき',()=>S.render()));const a=r.shadowMap.enabled;r.shadowMap.autoUpdate=false;res.push(q('影の描画なし',()=>S.render()));r.shadowMap.autoUpdate=true;
 const T=(f,n=30)=>{const t=performance.now();for(let i=0;i<n;i++)f();return +((performance.now()-t)/n).toFixed(2)};
 const tm={step:T(()=>S.step(1,.016)),render:T(()=>S.render(),12)};
 let li=0;S.scene.traverseVisible(o=>{if(o.isLight)li++});const big=[];S.scene.traverseVisible(o=>{if(o.isMesh){const g=o.geometry,c=(g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:1);big.push([c|0,o.isInstancedMesh?'inst'+o.count:o.isSkinnedMesh?'skin':o.userData.f!==undefined?'まとめ':'mesh',o.castShadow?1:0])}});big.sort((a,b)=>b[0]-a[0]);const kinds={};for(const[c,k]of big){const t=k.replace(/\\d+/,'');(kinds[t]=kinds[t]||[0,0]);kinds[t][0]++;kinds[t][1]+=c;}
 return{res,tm,li,kinds,big:big.slice(0,8)}}"""
if __name__=='__main__':
  with sync_playwright() as p:
    b=launch(p)
    for m in sys.argv[1:]:
        g=page(b,320,200,q='?m='+m);start(g);g.wait_for_timeout(3000);print(m,g.evaluate(JS),flush=True);g.close()
    b.close()

import sys;sys.path.insert(0,'/tmp/d')
import shot
from shot import *
# 同じ場所で、描画回数・三角形・テクスチャを新旧で比べる
def run(b,m,html,tag):
    o=shot.R;shot.R=lambda f:o('/tmp/x/old19/'+f.split('/')[-1]) if tag=='旧' and '/maps/' in f else o(html) if f.endswith('dev/index.html') else o(f)
    g=page(b,844,390,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate;g.wait_for_timeout(2500);shot.R=o
    r=J("""()=>{const P=proto;P.setL(1);P.TUNE.firstMove=1e9;P.jp.t=1e9;P.setView('walk');let mc=0,mt=0,t=0,n=0;for(const k in P.ROOMS){const r=P.ROOMS[k].rs[0];P.pl.x=r[0]+.6;P.pl.z=r[3]-.6;for(const y of[-.8,-2.4,.8]){P.pl.yaw=y;P.step(1,.03);const c=P.scene;P.hdFrame(.01,.01);const i=P.info();}}return null;}""")
    r=J("""()=>{const P=proto,out=[];let S=0,T=0;P.scene.traverse(o=>{if(o.isMesh&&o.visible&&o.geometry&&o.geometry.attributes.position){S++;const g=o.geometry;T+=(g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:1);}});return[S,Math.round(T/1000),P.info().tex,P.info().prog];}""")
    print(m,tag,'部品数,三角形(千),画像,プログラム',r,flush=True);g.close()
with sync_playwright() as p:
    b=launch(p)
    for m in('kominkan','hospital','depart'):
        run(b,m,'/tmp/x/before19.html','旧');run(b,m,'/home/claude/mihariban/dev/index.html','新')
    b.close()

import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in'kominkan,ryokan,hospital,school,aqua,depart'.split(','):
        g=page(b,1280,720,q=f'?k=0&m={m}&o=0');start(g);J=g.evaluate;J("proto.setL(1);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.setView('god');proto.step(20,.05);proto.render()")
        g.screenshot(path=f'/tmp/h/gd_{m}.png')
        print('==',m)
        for r in J("""()=>{const S=proto,L=S.guideL(),T=[];const keep=[S.pl.x,S.pl.z];return L.map((o,i)=>{const near=S.targets().map(t=>[Math.hypot(t.x-o.x,t.z-o.z),t.t]).sort((a,b)=>a[0]-b[0])[0];return (o.d?'済':o.now?'今':'後')+' '+o.t+' @'+S.plc(o)+'  →最寄りの操作 '+near[0].toFixed(1)+'m '+near[1];});}"""):print('  ',r)
        g.close()
    b.close()

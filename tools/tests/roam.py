import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p)
    for m in'kominkan,ryokan,hospital,school,aqua,depart'.split(','):
        g=page(b,320,240,q=f'?k=0&m={m}&o=0');start(g)
        print(m,g.evaluate("""()=>{const P=proto;P.setL(1);P.jp.t=1e9;P.TUNE.firstMove=0;const out={移動:0,詰まり:0,区画:{},例:[]};const H=[P.MA,P.MB].filter((h,i)=>!i||P.M.two);for(const h of H){h.mode='roam';h.hold=0;}
          const sp=P.M.split,L=P.M.links[0];let last=H.map(h=>[h.x,h.z,0]);for(const d of P.DOORS)d.locked=false;
          // アルキは遠くの物陰に隠れさせておく
          for(let t=0;t<(m=>m==='depart'?1150:850)(new URLSearchParams(location.search).get('m'));t+=.05){P.jp.t=1e9;P.pl.x=-60;P.pl.z=t%600<300?5:-60;P.pl.hid=1;P.step(1,.05);H.forEach((h,i)=>{const q=last[i];const f=v=>v<sp?1:0;if(f(h.z)!==f(q[1]))out.移動++;if(h.mode==='wait')h.mode='roam';if(Math.hypot(h.x-q[0],h.z-q[1])>.4||h.tr>0||h.look>0&&0){last[i]=[h.x,h.z,0];}else if((q[2]+=.05)>14){out.詰まり++;if(out.例.length<4)out.例.push([+h.x.toFixed(1),+h.z.toFixed(1),h.mode,+(h.look||0).toFixed(1)]);q[2]=0;}});}
          return JSON.stringify(out);}"""),flush=True);g.close()
    b.close()

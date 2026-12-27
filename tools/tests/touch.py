import sys,re;sys.path.insert(0,'/tmp/d')
from shot import *
OV="""()=>{const e=[...document.querySelectorAll('button,#goal,#pmap,#mini,#hint,#msg,#pw,#cry,#wf,#top')].filter(b=>b.offsetParent!==null&&!b.closest('[hidden]')&&getComputedStyle(b).visibility!=='hidden').map(b=>{const r=b.getBoundingClientRect();return[b.id||b.textContent.slice(0,8),r.left,r.top,r.right,r.bottom,b.tagName,b]}).filter(r=>r[3]-r[1]>2&&r[4]-r[2]>2);const o=[];for(const r of e)if(r[5]==='BUTTON'&&(r[1]<-1||r[2]<-1||r[3]>innerWidth+1||r[4]>innerHeight+1)&&!r[6].closest('#ov'))o.push('はみ出し '+r[0]);for(let i=0;i<e.length;i++)for(let j=0;j<i;j++){const a=e[i],b=e[j];if(a[5]!=='BUTTON'||b[5]!=='BUTTON')continue;const w=Math.min(a[3],b[3])-Math.max(a[1],b[1]),h=Math.min(a[4],b[4])-Math.max(a[2],b[2]);if(w>4&&h>4)o.push('重なり '+a[0]+'×'+b[0])}for(const r of e)if(r[5]==='BUTTON'&&!r[6].closest('#ov')&&r[4]-r[2]<34)o.push('小さい '+r[0]+Math.round(r[4]-r[2]));return[...new Set(o)].join(' / ')||'問題なし'}"""
with sync_playwright() as p:
    b=launch(p)
    for w,h in((360,640),(390,844),(844,390),(667,375),(820,1180)):
        g=page(b,w,h,q='?m=ship&qz=3',has_touch=True,is_mobile=True);start(g);J=g.evaluate;g.wait_for_timeout(1500);J("(()=>{proto.TUNE.firstMove=1e9;proto.ex.on={};proto.jp.t=1e9})()")
        for v in('walk','cam','god'):
            J("v=>proto.setView(v)",v);g.wait_for_timeout(700);print(w,h,v,J(OV))
        J("(()=>{const W=proto.W;W.wm=1;W.wf=['me'];W.tm=['me'];W.wc={me:[30,0,0]};proto.setView('walk');proto.wfShow&&proto.wfShow(.1)})()");g.wait_for_timeout(700);print(w,h,'人狼',J(OV));g.screenshot(path=f'/tmp/h/tc{w}.png')
        if w in(390,844):
            c=g.context.new_cdp_session(g);J("(()=>{proto.W.wm=0;Object.assign(proto.pl,{x:20,z:-1.2,yaw:1.57})})()");x0=J("[proto.pl.x,proto.pl.z,proto.pl.yaw]")
            T=lambda t,pts:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[dict(x=a,y=d,id=i) for i,a,d in pts]})
            lx,ly=w*.2,h*.7;rx,ry=w*.75,h*.45
            T('touchStart',[(0,lx,ly)]);T('touchMove',[(0,lx,ly-50)]);T('touchStart',[(0,lx,ly-50),(1,rx,ry)])
            for k in range(10):T('touchMove',[(0,lx,ly-50),(1,rx+k*6,ry)]);g.wait_for_timeout(120)
            x1=J("[proto.pl.x,proto.pl.z,proto.pl.yaw]");T('touchEnd',[(0,lx,ly-50)]);g.wait_for_timeout(300);xa=J("[proto.pl.x,proto.pl.z]");T('touchEnd',[]);g.wait_for_timeout(700);x2=J("[proto.pl.x,proto.pl.z]");g.wait_for_timeout(600);x3=J("[proto.pl.x,proto.pl.z]")
            print('  二本指：動いた',round(((x1[0]-x0[0])**2+(x1[1]-x0[1])**2)**.5,2),'向き',round(x1[2]-x0[2],2),'離したら止まる',x2==x3)
            g.set_viewport_size({'width':h,'height':w});g.wait_for_timeout(900);print('  回転後',J("[document.getElementById('c').clientWidth,document.getElementById('c').clientHeight,innerWidth,innerHeight]"),J(OV))
        g.close()
    b.close()

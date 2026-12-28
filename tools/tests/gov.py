import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b,320,180);print('自動の試し描き',g.evaluate("proto.q"));g.wait_for_timeout(12000);print('そのあと',g.evaluate("proto.q"));start(g)
    for n,F,st in(('弱いPC',[4,5,9,12,30,38,48,55],0),('とても弱いPC',[2,2,4,5,14,18,24,31],2),('ふつうのPC',[22,30,52,58,60,60,60,60],0),('速いPC',[60]*8,0),('省電力で30固定のiPhone',[30]*8,2),('iPhone',[9,12,24,33,50,58,60,60],2)):
        print(n,g.evaluate("""([F,s])=>{const S=proto;S.govReset(s);const L=[S.q.rung];for(let i=0;i<30;i++){S.gov(F[S.q.rung]*(1+(i%3-1)*.02));if(L[L.length-1]!==S.q.rung)L.push(S.q.rung);}return L.join('→')+' 解像度 '+S.rdr.domElement.width+' 固定'+S.q.gvL}""",[F,st]))
    b.close()
    # スティック
    b=launch(p);g=page(b,780,360,has_touch=True,is_mobile=True);g.evaluate("proto.setLv(-1);document.getElementById('go').click()");g.wait_for_timeout(1500);g.evaluate("()=>{proto.TUNE.firstMove=1e9}")
    c=g.context.new_cdp_session(g);T=lambda t,*a:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(a)]})
    I=lambda:g.evaluate("[proto.stick&&[+proto.stick.dx.toFixed(2),+proto.stick.dy.toFixed(2),!!proto.stick.run],document.getElementById('pad').className,document.getElementById('pad').hidden]")
    g.wait_for_timeout(700);print('置いてあるだけ',I());g.screenshot(path='/tmp/h/st0.png')
    T('touchStart',(150,250));T('touchMove',(150,240));print('10px',I());T('touchMove',(150,218));print('32px',I());T('touchMove',(150,180));print('70px',I());T('touchMove',(150,60));print('190px',I());T('touchMove',(150,120));print('60px戻す→逆向き',I());g.screenshot(path='/tmp/h/st1.png');T('touchEnd');g.wait_for_timeout(500);print('離す',I());b.close()

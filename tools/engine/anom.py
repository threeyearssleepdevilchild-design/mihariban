import sys,re;sys.path.insert(0,'/tmp/d')
from shot import *
src=open('/tmp/h/reptest.py').read();i=src.index('J("window.RT');SIM=src[i:src.index("    print(J(\"sim(1,3,0)\"))")]
n=int(sys.argv[1]) if len(sys.argv)>1 else 14
with sync_playwright() as p:
    b=launch(p)
    for an in range(0,7):
        g=page(b,480,300,q=f'?an={an}');start(g);J=g.evaluate;exec(SIM.replace('\n    J(','\nJ('))
        J("proto.TUNE&&0")
        if an==0:J("document.querySelector('[data-df=\"1\"]').click();document.querySelector('.anS').click()")
        r=[J(f"sim({k%2},{k},1)") for k in range(n)]
        print(an,g.evaluate("proto.an"),J("document.getElementById('rule').textContent"),'脱出',sum('成功' in x['end'] for x in r),'/',n,'捕まった平均',round(sum(x['cap'] for x in r)/n,2),'平均秒',sum(x['t'] for x in r)//n);g.close()
    g=page(b,390,844,q='?an=1',has_touch=True,is_mobile=True);g.screenshot(path='a0.png');g.evaluate("document.querySelector('[data-df=\"1\"]').click()");g.wait_for_timeout(200);g.screenshot(path='a1.png');start(g);g.evaluate("for(let i=0;i<20;i++)proto.stepU(.05);proto.render&&proto.render()");g.wait_for_timeout(400);g.screenshot(path='a2.png')
    g=page(b,960,540,q='?an=6');g.evaluate("document.querySelector('[data-df=\"1\"]').click()");start(g);g.screenshot(path='a3.png')
    print('扉',g.evaluate("(()=>{const S=proto;S.DOORS.forEach(d=>{d.locked=false;d.open=true;});S.TUNE.firstMove=1e9;const n=()=>S.DOORS.filter(d=>d.open).length,a=n();for(let i=0;i<4000;i++)S.stepU(.05);return[a,n()]})()"))
    g=page(b,960,540,q='?an=3');g.evaluate("document.querySelector('[data-df=\"1\"]').click()");start(g);print('電話',g.evaluate("(()=>{const S=proto;let c=0,l=S.V;const seen=new Set();for(let i=0;i<4000;i++){S.stepU(.05);const m=document.getElementById('msg').textContent;if(/電話/.test(m)&&!l)c++;l=/電話/.test(m)}return c})()"))
    from PIL import Image
    S=Image.new('RGB',(1640,844));x=0
    for q in(0,1,2):S.paste(Image.open(f'a{q}.png').convert('RGB').resize((390,844)),(x,0));x+=395
    S.paste(Image.open('a3.png').convert('RGB').resize((450,253)),(x,0));S.save('anom.png')

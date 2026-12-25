import sys;sys.path.insert(0,'/tmp/d')
from shot import *
src=open('/tmp/h/reptest.py').read();i=src.index('J("window.RT');SIM=src[i:src.index("    print(J(\"sim(1,3,0)\"))")].replace('\n    J(','\nJ(')
with sync_playwright() as p:
    b=launch(p)
    for df in(0,1,2):
        g=page(b,200,120);start(g);J=g.evaluate;exec(SIM);J("document.querySelector('[data-df=\"1\"]').click();document.querySelector('.anS').click()")
        for w in(0,1):
            r=[J(f"sim({w},{k},{df})") for k in range(40)]
            print('難しさ',df,'見張り',w,'脱出',sum('成功' in x['end'] for x in r),'/40 平均捕まり',round(sum(x['cap'] for x in r)/40,2),'平均秒',sum(x['t'] for x in r)//40,'脱出時の秒',sorted(x['t'] for x in r if '成功' in x['end'])[:3])
        g.close()

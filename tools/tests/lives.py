import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=launch(p);g=page(b,200,300);start(g)
    for solo in(0,1):
        for df in(0,1,2):
            print('1人' if solo else '4人','難しさ',df,g.evaluate("""a=>{const S=proto,[df,solo]=a;S.newWorld(solo?['me']:['me','b','c','d']);S.W.df=df;S.TUNE.firstMove=1e9;S.ex.on={};const o=[];for(let i=1;i<=8;i++){S.W.jl={};S.grabMe();S.step(220,.05);const lv=document.getElementById('lv').textContent;const dead=!S.playing||S.s.view!=='walk'||S.W.c.me>=S.LVV;o.push(S.W.c.me+'回目:'+(S.playing&&S.s.view==='walk'?lv:'終了/'+S.s.view));if(!S.playing||S.s.view!=='walk')break}return o.join('　')}""",[df,solo]))
    b.close()

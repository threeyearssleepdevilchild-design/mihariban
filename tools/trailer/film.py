import sys,subprocess,time,io;sys.path.insert(0,'/tmp/d')
from shot import *
from PIL import Image
FPS=24
W="const e=t=>t<0?0:t>1?1:t*t*(3-2*t),P=proto,L=P.pl;"
walk="L.bob+=.24;L.pitch=-.03+.012*Math.sin(T*1.7);"
FR="const fr=(id,x,z,yaw,mv,p=0)=>{const o=P.roster[id];const d=mv?1.25/24:0;Object.assign(o,{x,z,tx:x,tz:z,yaw,tyaw:yaw,mv:!!mv,rn:false,pitch:p,tp:p,hid:0,step:(o.step||0)+d});};"
CREW="for(const [i,n] of [['b','ハル'],['c','ナツ'],['d','アキ']])P.roster[i]={n,r:'aruki',x:0,z:0,yaw:0,tx:0,tz:0,tyaw:0,mv:false,rn:false,hid:0,br:false,tp:0,pitch:0,step:0,cam:0,asp:1,a:[]};P.newWorld(['me','b','c','d']);P.TUNE.firstMove=1e9;P.jp.t=1e9;"
RUN="L.bob+=.46;L.pitch=-.05+.03*Math.sin(T*9);"
S=dict(
 ball=dict(m='ship',q=2,n=2.4,i="",f="L.x=13.3-.45*T;L.z=-27.8+.45*T;L.yaw=Math.atan2(L.x-8.6,L.z+22.9)+.03*Math.sin(T*2);"+walk),
 moku=dict(m='yuen',q=2,n=2.4,i="",f="L.x=24.9-.1*T;L.z=5.0-.6*T;L.yaw=Math.atan2(L.x-20,L.z-1.6);"+walk),
 carry=dict(m='yuen',q=1,n=3.0,i="{const Q=P.Q;Q.m='0123';Q.s='1000'+Q.s.slice(4);Q.s=Q.s.split('').map((c,k)=>k===0?'1':k<4?'0':'3').join('');Q.h[0]=0;}",f="L.x=34.5-1.2*T;L.z=-5.2;L.yaw=1.57+.09*Math.sin(T*1.2);"+walk),
 ans=dict(m='yuen',q=1,n=3.0,cam=3,i="{const Q=P.Q;Q.m='0123';Q.s=Q.s.split('').map((c,k)=>k===0?'1':k<4?'0':'3').join('');Q.h[0]=0;}",f="L.x=36.4-.35*T;L.z=5.6-.25*T;L.yaw=1.1;L.bob+=.2;"),
 run=dict(m='ship',q=2,n=3.0,i="",f="L.x=44.5-3.4*T;L.z=-1.2+.12*Math.sin(T*3);{const b=e((T-1.1)/.25)*(1-e((T-1.75)/.3));L.yaw=1.57+.1*Math.sin(T*5)-2.6*b;}"+RUN),
 hide=dict(m='ship',q=2,n=3.8,hide=1,i="",f="L.bob+=.02;L.yaw=HY+.03*Math.sin(T*.8);{const k=e((T-1.5)/.35)*(1-e((T-2.7)/.4));document.getElementById('fk').style.opacity=.97*k;}",amb=2.0),
 jail=dict(m='ship',q=2,n=4.2,crew=1,i="",f="",jail=1),
 w1=dict(m='hospital',n=4.0,crew=1,i="",f="{const x=2.2+1.15*T;L.x=x;L.z=1.35;L.yaw=-1.57+.05*Math.sin(T*1.3);fr('b',x+4.4,.95,-1.57+.1*Math.sin(T),1);fr('c',x+2.9,1.6,-1.6,1);fr('d',x+6,1.45,-1.6,1);if(T>1.75&&!P.ff){P.ff=1;P.W.fk=[P.W.fk[0]+1,'c'];}}"+walk),
 w2=dict(m='depart',q=2,n=4.0,crew=1,cam=0,i="",f="fr('b',18.2,10.4,2.4,0);fr('c',19.6,11.6,.9,0);if(T<2.2)fr('d',18.7,9.2,1.9,0);else fr('d',-60,-60,0,0);L.x=-50;L.z=-50;document.getElementById('fk').style.opacity=T<1.5?0:T<1.58?.8:T<1.7?.2:T<2.5?.96:.45;"),
 w3=dict(m='school',n=3.6,crew=1,i="",f="L.x=1;L.z=1.5;L.yaw=-1.57;L.bob+=.02;{const a=T<1.7?5.6:T<2.45?-60:2.1;fr('b',a<0?-60:1+a,1.5,1.57,0);fr('c',-60,-60,0,0);fr('d',-60,-60,0,0);P.FE.lamp=T<1.55?1:T<1.62?.2:T<1.7?.8:T<2.4?0:T<2.47?.5:T<3.35?1:.0;}"),
 out=dict(m='hospital',n=4.0,i="P.F.open=1;P.F.power=1;P.F.key=1;",f="",exit=1),
)
def run(b,k,stills=None,lvl=1):
    s=S[k];g=page(b,914,514,q=f"?k=0&m={s['m']}&qz={s.get('q',0)}",device_scale_factor=1.4);start(g);J=g.evaluate
    J("proto.setL(%d);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.tEnd=1e9;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c):not(#grain):not(#scan):not(#nz):not(#fk):not(#xcd.on):not(#red.on):not(#hide.on){visibility:hidden!important}#fk{position:fixed;inset:0;background:#000;opacity:0;z-index:3}#xcd.on{display:block!important;top:86px;font-size:110px}</style>');document.body.insertAdjacentHTML('beforeend','<div id=fk></div>')".replace('%d',str(lvl)))
    J('proto.step(2)');s.get('crew') and J('()=>{const P=proto;'+CREW+'}');g.wait_for_timeout(6000);J("()=>{"+W+"for(let i=0;i<20;i++)P.step(1,.04);"+s['i']+";}")
    if 'cam' in s:J("i=>{proto.setView('cam');document.querySelectorAll('#cams button')[i].click()}",s['cam'])
    if s.get('hide'):J("""()=>{const P=proto,h=P.HIDES[5];P.setView('cam');document.querySelectorAll('#cams button')[5].click();document.getElementById('bLight').click();P.setView('walk');Object.assign(P.pl,{hid:6,x:h.ix,z:h.iz,yaw:h.yaw,pitch:-.05});window.HY=h.yaw;const e=document.getElementById('hide');e.hidden=false;e.classList.add('on');}""")
    if s.get('jail'):J("""()=>{const P=proto,l=P.M.lair[1],d=P.DOORS.find(d=>[d.za,d.zb].some(z=>P.ZONES[z].k===l[0]));window.JD=d;const r=P.ROOMS[l[0]].r,cx=(r[0]+r[2])/2,cz=(r[1]+r[3])/2,ax=d.ax==='x'?1:0,s=ax?Math.sign(cx-d.x):Math.sign(cz-d.z);window.JP={x:d.x+(ax?s*2.3:.15),z:d.z+(ax?.15:s*2.3),fx:d.x-(ax?s*1.0:0),fz:d.z-(ax?0:s*1.0),s,ax};}""")
    if s.get('exit'):J("""()=>{const P=proto;P.EXIT={x:10,z:7.9,nx:0,nz:-1,sx:0};for(const d of P.DOORS)if(Math.abs(d.x-10)<1.3)d.open=true;document.getElementById('xcd').className='on';document.getElementById('red').className='on';}""")
    if s.get('jail'):s['f']="{const j=window.JP,y0=Math.atan2(j.x-JD.x,j.z-JD.z),u=e(T/1.5);L.x=j.x;L.z=j.z;L.yaw=y0+.5*(1-u);L.pitch=-.35*(1-u);L.bob+=.02;JD.open=T>2.9;for(const k of['c','d'])fr(k,-60,-60,0,0);fr('b',j.fx,j.fz,y0+Math.PI,0,-.03);}"
    if s.get('exit'):s['f']="{const n=Math.max(1,Math.ceil(4-T*1.02)),x=document.getElementById('xcd');x.hidden=false;x.textContent=n;document.getElementById('red').style.opacity=.25+.3*Math.max(0,Math.sin(T*(8+T*3)));const E=P.EXIT;L.x=E.x+E.nx*(15.5-3.3*T)+E.sx*0;L.z=E.z+E.nz*(15.5-3.3*T);L.yaw=Math.atan2(L.x-E.x,L.z-E.z)+.05*Math.sin(T*6);}"+RUN
    if 0:J("a=>{const P=proto;P._r=P._r||P.render;const o=P.scene;P.render=()=>{};P.am=a}",amb)
    JS="(T)=>{"+W+FR+s['f']+"P.step(1,1/24);P.render();}"
    J("()=>{for(let i=0;i<14;i++)(%s)(0);}"%JS);J("proto.ff=0")
    N=round(s['n']*FPS);t0=time.time()
    if stills:
        out=[]
        for i in range(N):
            hit=any(abs(i-round(q*FPS))<1 for q in stills)
            J("(T)=>{"+W+FR+s['f']+"P.step(1,1/24);"+("P.render();" if hit else "")+"}",i/FPS)
            if hit:out.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))))
        print(k,out[0].size,J("[document.getElementById('c').width,document.getElementById('c').height].join()"));g.close();return out
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=1280:720:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','14','-preset','veryfast',f'tmp_{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(N):J(JS,i/FPS);p.stdin.write(g.screenshot(type='jpeg',quality=92))
    p.stdin.close();assert p.wait()==0
    import os;os.rename(f'tmp_{k}.mp4',f's_{k}.mp4');g.close();print(k,N,'f',round(time.time()-t0),'s',flush=True)
CAM=(2,18.6,-1,'true')
if __name__=='__main__':
    with sync_playwright() as p:
        b=launch(p)
        if sys.argv[1]=='still':
            fs=[]
            for k in sys.argv[2:] or S:
                n=S[k]['n'];t=time.time();o=run(b,k,([1.6,1.92,2.05] if k=='w1' else [.2,n*.45,n-.25]));print(round(time.time()-t,1));fs+=o[:3]
            A=Image.new('RGB',(1500,282*(len(fs)//3)))
            for i,f in enumerate(fs):A.paste(f.convert('RGB').resize((500,281)),(i%3*500,i//3*282))
            A.save('still.jpg',quality=88)
        else:
            for k in sys.argv[2:]:run(b,k)
        b.close()

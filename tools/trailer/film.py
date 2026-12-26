import sys,subprocess,time,io;sys.path.insert(0,'/tmp/d')
from shot import *
from PIL import Image
FPS=24
W="const e=t=>t<0?0:t>1?1:t*t*(3-2*t),P=proto,L=P.pl;"
walk="L.bob+=.24;L.pitch=-.03+.012*Math.sin(T*1.7);"
S=dict(
 corr=dict(m='hospital',n=4.2,i="Object.assign(P.pl,{x:1.2,z:1.35,yaw:-1.57})",f="L.x=1.2+1.25*T;L.z=1.35;L.yaw=-1.57+.07*Math.sin(T*1.1)+.03*Math.sin(T*2.7);"+walk),
 cam=dict(m='hospital',n=4.6,cam=1,i="P.setView('cam')",f="L.x=X0+DX*T*.8;L.z=1.3;L.yaw=DX>0?-1.57:1.57;L.bob+=.2;P.DOORS.forEach(d=>{if(d.vv&&T>1.7)d.open=true;});"),
 ope=dict(m='hospital',n=2.6,i="Object.assign(P.pl,{x:6,z:-5.6,yaw:0})",f="L.x=6;L.z=-5.6-.5*T;L.yaw=.08-.05*T;"+walk),
 hall=dict(m='ryokan',n=2.6,i="Object.assign(P.pl,{x:2,z:2.2,yaw:0})",f="L.x=2;L.z=2.3-.55*T;L.yaw=.3-.24*T;"+walk),
 kura=dict(m='aqua',n=2.6,i="Object.assign(P.pl,{x:-.2,z:-6.5,yaw:-1.57})",f="L.x=-.4+.6*T;L.z=-6.5;L.yaw=-1.57+.1*Math.sin(T);"+walk),
 doll=dict(m='ryokan',n=2.8,i="Object.assign(P.pl,{x:1.2,z:-23.5,yaw:1.57})",f="L.x=2.9-.35*T;L.z=-23.6;L.yaw=1.57+.45-.33*T;"+walk),
 hina=dict(m='kominkan',n=2.6,i="Object.assign(P.pl,{x:3.5,z:4.9,yaw:0})",f="L.x=5.2-.3*T;L.z=5;L.yaw=1.9-.3*T;"+walk),
 turn=dict(m='hospital',n=4.0,i="Object.assign(P.pl,{x:13.4,z:1.5,yaw:1.57});for(let k=0;k<40&&P.prints.filter(q=>q.visible).length<11;k++){L.x=13.4;L.z=1.5;L.yaw=1.57+.25*(k%3-1);P.FE.pl=['a','b','c','d','e','f','g'];P.PRS.hand();}{const v=P.prints.filter(q=>q.visible);let a=0,b=0;for(const q of v){a+=q.position.x/v.length;b+=q.position.z/v.length;}P.ty=Math.atan2(-(a-13.4),-(b-1.5));let d=P.ty-1.57;d=Math.atan2(Math.sin(d),Math.cos(d));P.dy=d;}",f="L.x=13.4-(T<1?0:0);L.z=1.5;L.yaw=1.57+P.dy*e((T-1.1)/.55);L.pitch=-.02-.02*e((T-1.1)/.55);L.bob+=.05;"),
 end=dict(m='school',n=5.2,i="Object.assign(P.pl,{x:1,z:1.5,yaw:-1.57})",f="L.x=1+.9*Math.min(T,2.2);L.z=1.5;L.yaw=-1.57;if(T<2.2){"+walk+"}P.FE.lamp=T<2.4?1:T<2.52?.15:T<3.1?.8:T<3.25?.1:T<3.9?.6:T<4.1?.05:T<4.35?.35:0;"))
def run(b,k,stills=None,lvl=1):
    s=S[k];g=page(b,914,514,q=f"?k=0&m={s['m']}",device_scale_factor=1.4);start(g);J=g.evaluate
    J("proto.setL(%d);proto.TUNE.firstMove=1e9;proto.jp.t=1e9;proto.TUNE.tEnd=1e9;for(const m of[proto.MA,proto.MB])Object.assign(m,{x:-90,nx:-90,z:-90,nz:-90,mode:'wait',hold:0});document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c):not(#grain):not(#scan):not(#nz){visibility:hidden!important}</style>')"%lvl)
    J('proto.step(2)');g.wait_for_timeout(6000);J("()=>{"+W+"for(let i=0;i<20;i++)P.step(1,.04);"+s['i']+";}")
    if s.get('cam'):
        print(J("JSON.stringify([document.querySelectorAll('#cams button').length,[...document.querySelectorAll('#cams button')].map(b=>b.textContent)])"))
        J("()=>{const P=proto,B=[...document.querySelectorAll('#cams button')];B[%d].click();P.X0=%s;P.DX=%s;P.DOORS.forEach(d=>d.vv=Math.abs(d.z-1.3)<2&&%s)}"%CAM)
    JS="(T)=>{"+W+"const X0=P.X0,DX=P.DX;"+s['f']+"P.step(1,1/24);P.render();}"
    J("()=>{for(let i=0;i<14;i++)(%s)(0);}"%JS)
    N=round(s['n']*FPS);t0=time.time()
    if stills:
        out=[]
        for i in range(N):
            hit=any(abs(i-round(q*FPS))<1 for q in stills)
            J("(T)=>{"+W+"const X0=P.X0,DX=P.DX;"+s['f']+"P.step(1,1/24);"+("P.render();" if hit else "")+"}",i/FPS)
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
                n=S[k]['n'];t=time.time();o=run(b,k,[.2,n*.45,n-.25]);print(round(time.time()-t,1));fs+=o[:3]
            A=Image.new('RGB',(1500,282*(len(fs)//3)))
            for i,f in enumerate(fs):A.paste(f.convert('RGB').resize((500,281)),(i%3*500,i//3*282))
            A.save('still.jpg',quality=88)
        else:
            for k in sys.argv[2:]:run(b,k)
        b.close()

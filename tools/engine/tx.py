# 壁・床・天井の質感を、凹凸から計算して作る（すべて自作。外部素材なし）
import numpy as np,os,sys,cv2
from PIL import Image
OUT='/home/claude/mihariban/img/tex/';os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(7)
def N(h,w,b=2.,lo=1,hi=1e9,ax=1.,ay=1.):# 継ぎ目のない雑音。b=大きなうねりの強さ、ax/ay=横縦の引き伸ばし
    fx=np.fft.rfftfreq(w)*w*ax;fy=np.fft.fftfreq(h)*h*ay;r=np.hypot(fx[None],fy[:,None]);r[0,0]=1
    a=np.where((r>=lo)&(r<=hi),r**(-b/2),0);a[0,0]=0;p=np.exp(2j*np.pi*rng.random(a.shape));n=np.fft.irfft2(a*p,(h,w));n-=n.mean();return n/(n.std()+1e-9)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
C=lambda *c:np.array(c,float)/255
mx=lambda a,b,t:a+(b-a)*(t[...,None] if np.ndim(t)==2 else t)
def crack(h,w,s=3.,wd=.02,dens=.5):n=N(h,w,s,2,60);g=N(h,w,2.5,1,6);return (1-ss(0,wd,abs(n)))*ss(dens,dens+.5,g)
def blur(a,k):return cv2.GaussianBlur(a.astype('f4'),(0,0),k,borderType=cv2.BORDER_WRAP if False else cv2.BORDER_REFLECT101)
def ao(H,k=6,s=1.):return np.clip(1-s*np.clip(blur(H,k)-H,0,None),0.25,1)
def save(n,c,H,r,px,st=1.,nq=74):# px=1mあたりの画素数、H=凹凸(m)
    c=np.clip(c,0,1)*ao(H*px/6,5,.9)[...,None]
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2*px*st;gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2*px*st;z=1/np.sqrt(gx*gx+gy*gy+1);nm=np.stack([-gx*z,gy*z,z],-1)*.5+.5
    sv=lambda a,f,q:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(OUT+f+'.jpg',quality=q,subsampling=0 if f.endswith('_n') else 2)
    sv(c,n,84);sv(blur(nm,.55),n+'_n',nq);sv(cv2.resize(np.asarray(r,'f4'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),n+'_r',76);print(n,c.shape,[os.path.getsize(OUT+n+x+'.jpg')//1024 for x in('','_n','_r')])
def grain(h,w,seed=0,k=1.):# 木目：縦に長い繊維と、ゆがんだ年輪
    y,x=np.mgrid[0:h,0:w].astype('f4');wx=N(h,w,3.2,1,12,1,.0+.25)*w*.012;wy=N(h,w,3,1,8)*h*.01
    f1=N(h,w,1.0,8,1e9,.35,9.);f2=N(h,w,1.6,3,200,.5,7.);m=lambda a:cv2.remap(a.astype('f4'),(x+wx.astype('f4'))%w,(y+wy.astype('f4'))%h,cv2.INTER_LINEAR);return m(f1),m(f2)
def planks(h,w,n,cols,vert=True,ends=0,gap=.006,px=512):# 板張り。色むら・継ぎ目・釘・面取り
    if not vert:a=planks(w,h,n,cols,True,ends,gap,px);return [np.swapaxes(q,0,1) for q in a]
    f1,f2=grain(h,w);y,x=np.mgrid[0:h,0:w];u=x*n/w;i=u.astype(int)%n;fr=u-np.floor(u);pw=w/n/px;dg=np.minimum(fr,1-fr)*pw
    of=rng.integers(0,h,n);f1=np.take_along_axis(f1,(y+of[i])%h,0);f2=np.take_along_axis(f2,(y+of[i])%h,0)
    H=-.004*(1-ss(0,gap,dg));tone=rng.normal(0,1,n)[i]
    if ends:# 板の継ぎ
        eo=rng.random(n);v=((y/h*ends+eo[i])%1)*h/ends/px;de=np.minimum(v,h/ends/px-v);H=np.minimum(H,-.004*(1-ss(0,.004,de)));tone=rng.normal(0,1,(n,ends+1))[i,((y/h*ends+eo[i]).astype(int))%ends];nail=np.hypot(de-.025,(np.abs(fr-.5)-.28)*pw);H-=.0015*(1-ss(.002,.0045,nail))
    c=mx(C(*cols[0]),C(*cols[1]),ss(-1.6,1.6,f2*.8+tone*.75));c=mx(c,C(*cols[2]),.62*ss(.5,2.1,f1));c*=(1+.05*f1+.10*tone)[...,None]
    H=H+.0004*f2-.0005*ss(.7,2.2,f1);return c,H,f1
def dirt(c,H,h,w,low=1.,col=(20,16,10),s=.8):# くぼみと下のほうに汚れをためる
    n=N(h,w,2.4,1,80);cav=np.clip(-(H-blur(H,7))*900,0,1);y=np.linspace(0,1,h)[:,None];m=np.clip(s*(.75*cav+(.45 if h==w else .13)*ss(.2 if h==w else .9,1.9 if h==w else 2.6,n)+low*.6*ss(.93,1.,y+.035*n)),0,.92);return mx(c,C(*col),m),m
def streak(h,w,d=.9):
    d*=.72# 上から垂れた雨漏りの跡
    a=N(1,w,1.1,2,90)[0];b=N(h,w,2.,1,60,1.4,.12);y=np.linspace(0,1,h)[:,None];ln=ss(-.4,1.8,a)*.95+.12;return ss(.0,.9,(ln[None]-y)*2.2+b*.22)*ss(.3,1.4,a[None]+b*.35)*d
def stain(h,w,t=.9):n=N(h,w,2.8,1,40)+.25*N(h,w,1.6,20,200);e=np.exp(-((n-t)/.09)**2);k=.42 if h==w else .4;return ss(t-.1,t+.5,n)*k,e*k
W,HH=1024,1344;PW=512 # 壁：横2m×縦2.6m
def paint(h,w,base,under,peel=.9,big=1.):# 塗装壁：浮いてはがれた塗膜と、下地
    n=N(h,w,2.7,1,90)*big+.18*N(h,w,1.3,40,400);p=ss(peel,peel+.035,n);lift=np.exp(-np.clip(peel-n,0,None)/.11)*(1-p);f=N(h,w,1.2,60,1e9);l=N(h,w,2.6,1,18)
    c=C(*base)*(1+.035*f+.055*l)[...,None];u=C(*under)*(1+.09*f+.13*N(h,w,2,3,120))[...,None];H=.0011*lift+.00018*f+.0007*N(h,w,2.2,6,60)*.35;H=np.where(p>.5,-.0017+.0004*f,H);cr=crack(h,w,2.6,.028,.35);H-=.0016*cr*(1-p);c=mx(c,u,p);c=mx(c,C(30,25,18),.75*cr*(1-p));c=mx(c,C(235,230,215),.22*lift*(lift>.72));return c,H,p
def split(y0,a,b):# y0(m)より下をbに
    y=(HH-np.arange(HH))/HH*2.6;return np.where((y>y0)[:,None,None] if np.ndim(a)==3 or np.ndim(b)==3 else (y>y0)[:,None],a,b)
def band(H,c,y,t,d,col):# 横木
    Y=(HH-np.arange(HH)-.5)/HH*2.6;q=np.abs(Y-y);m=(q<t/2);g,_=grain(W,HH);g=g.T;H=np.where(m[:,None],d-d*.6*ss(t/2-.012,t/2,q)[:,None]+.0003*g,H);c=np.where(m[:,None,None],C(*col)*(1+.09*g)[...,None],c);return H,c
def w_komin():
    c,H,p=paint(HH,W,(176,166,132),(120,104,80),1.25);s=streak(HH,W);c=mx(c,C(74,56,28),.72*s);b,e=stain(HH,W,1.0);c=mx(c,C(98,82,48),.4*b+.35*e)
    d,G,g=planks(HH,W,8,[(112,78,46),(84,56,32),(38,23,13)]);c=split(.98,c,d);H=split(.98,H,G);H,c=band(H,c,1.0,.075,.012,(86,56,32));H,c=band(H,c,.07,.14,.009,(58,38,24));c,m=dirt(c,H,HH,W);save('w_komin',c,H,split(.98,.86-.12*s,.5+.16*ss(-1,2,g))+.2*m,PW,1.3)
def w_ryokan():# 聚楽壁：砂と藁すさ。落ちた所に竹小舞
    f=N(HH,W,.5,120,1e9);l=N(HH,W,2.7,1,16);c=C(150,128,82)*(1+.10*f+.07*l)[...,None];H=.0004*f
    im=np.zeros((HH,W),'f4')
    for _ in range(1500):
        x,y,a,L=rng.integers(0,W),rng.integers(0,HH),rng.random()*3.14,rng.uniform(5,17);cv2.line(im,(x,y),(int(x+np.cos(a)*L),int(y+np.sin(a)*L)),float(rng.uniform(.4,1)),1,cv2.LINE_AA)
    c=mx(c,C(196,172,112),im*.7);H+=.0004*im
    n=N(HH,W,3.,1,60)+.12*N(HH,W,1.4,40,300);p=ss(1.55,1.58,n);y,x=np.mgrid[0:HH,0:W]/PW;vb=np.abs((x/.05)%1-.5);hb=np.abs((y/.055)%1-.5);bv=np.sqrt(np.clip(1-(vb/.32)**2,0,1));bh=np.sqrt(np.clip(1-(hb/.3)**2,0,1));B=np.maximum(bh*.9,bv);G=-.018+.011*B;bc=mx(C(16,11,7),C(134,104,58),B**.8)*(1+.12*N(HH,W,1,8,1e9,.3,6.))[...,None];c=mx(c,bc,p);H=np.where(p>.5,G,H);ed=ss(1.3,1.55,n)*(1-p);c=mx(c,C(92,72,42),.6*ed);cr=crack(HH,W,2.5,.02,.5)*(1-p);H-=.002*cr;c=mx(c,C(48,36,20),.8*cr)
    s=streak(HH,W,.8);c=mx(c,C(58,42,20),.7*s);b,e=stain(HH,W,.8);c=mx(c,C(92,72,36),.35*b+.5*e);H,c=band(H,c,.06,.12,.012,(38,23,14));c,m=dirt(c,H,HH,W,.6);save('w_ryokan',c,H,.94-.15*s,PW,1.2)
def tiles(h,w,nx,ny,col,grout,px,miss=.03,jit=.05,round_=.004,g=.0025):
    y,x=np.mgrid[0:h,0:w];u,v=x*nx/w,y*ny/h;i,j=u.astype(int)%nx,v.astype(int)%ny;R=lambda:rng.random((ny,nx))[j,i];dx=np.minimum(u%1,1-u%1)*w/nx/px;dy=np.minimum(v%1,1-v%1)*h/ny/px;d=np.minimum(dx,dy);t=ss(g*.5,g*.5+round_,d);ms=R()<miss;tilt=((u%1-.5)*(R()-.5)+(v%1-.5)*(R()-.5))*.0016;H=np.where(ms,-.006+.0009*N(h,w,1.5,10,400),-.003+.003*t+tilt)
    c=C(*col)*(1+jit*(R()-.5)*2+.02*N(h,w,2,2,60))[...,None];c=mx(C(*grout)*(1+.12*N(h,w,1.4,20,400))[...,None],c,t);c=np.where(ms[...,None],C(112,104,90)*(1+.13*N(h,w,1.6,8,400))[...,None],c);n=N(h,w,3,2,50);ck=(1-ss(0,.016,np.abs(n+R()*3-1.5)))*(R()<.14)*t;H-=.0008*ck;c=mx(c,C(30,26,20),.8*ck);r=np.where(ms,.95,.9-.72*t);return c,H,r,t
def w_hosp():# 腰まで陶器タイル、上は大きくめくれた塗装
    c,H,p=paint(HH,W,(158,166,150),(104,98,82),.95,1.);s=streak(HH,W);c=mx(c,C(78,62,34),.65*s);hh=int(HH*1.3/2.6);d,G,r,t=tiles(hh,W,20,13,(132,156,140),(62,60,50),PW,.025);D=np.zeros_like(c);D[-hh:]=d;Q=np.zeros_like(H);Q[-hh:]=G;R=np.full_like(H,.85);R[-hh:]=r;c=split(1.3,c,D);H=split(1.3,H,Q);H,c=band(H,c,1.31,.05,.008,(74,96,84));ru=streak(HH,W,.55)*ss(.4,.75,np.linspace(0,1,HH))[:,None];c=mx(c,C(84,46,20),ru*.7);c,m=dirt(c,H,HH,W,1.,(26,24,15),.95);save('w_hosp',c,H,R+.45*m,PW,1.1)
def w_conc():# 打ちっぱなし：型枠の目地、セパ穴、錆、白華
    y,x=np.mgrid[0:HH,0:W]/PW;f=N(HH,W,.9,60,1e9);l=N(HH,W,2.5,1,40);c=C(118,117,110)*(1+.05*f+.11*l)[...,None];H=.0004*f+.0009*N(HH,W,2.4,2,30);pr=N(HH,W,.6,60,220);pit=ss(2.3,2.9,pr);H-=.003*pit;c=mx(c,C(44,42,38),.7*pit)
    sm=np.minimum(np.abs((x%1.)-.0),1-(x%1.));sy=np.abs(y-1.3);jd=np.minimum(sm,sy);H-=.0035*(1-ss(.002,.007,jd));c=mx(c,C(52,50,45),.55*(1-ss(.0,.02,jd)))
    for a in(.25,.75,1.25,1.75):
        for b in(.35,.95,1.65,2.25):
            q=np.hypot(x-a,y-b);H=np.where(q<.017,-.012,H);c=mx(c,C(26,24,22),1-ss(.013,.019,q));dr=np.exp(-((x-a)/.012)**2)*ss(b,b+.02,y)*np.exp(-np.clip(y-b,0,None)/.35)*rng.random();c=mx(c,C(104,58,26),.8*dr)
    s=streak(HH,W);c=mx(c,C(40,38,33),.7*s);b,e=stain(HH,W,1.1);c=mx(c,C(176,172,160),.45*e);cr=crack(HH,W,2.7,.016,.6);H-=.003*cr;c=mx(c,C(22,20,18),.85*cr);c,m=dirt(c,H,HH,W);save('w_conc',c,H,.9-.35*s,PW,1.2)
def w_school():# 上は白い塗装に手あか、下は細い羽目板
    c,H,p=paint(HH,W,(190,186,166),(140,128,104),1.55);s=streak(HH,W,.6);c=mx(c,C(96,80,48),.6*s);Y=((HH-np.arange(HH))/HH*2.6)[:,None];hnd=ss(.4,1.8,N(HH,W,2.,3,70))*np.exp(-((Y-1.25)/.28)**2);c=mx(c,C(104,92,66),.5*hnd)
    for _ in range(7):# はがした貼り紙とテープの跡
        a,b=rng.integers(0,W-190),int(rng.uniform(.22,.44)*HH);w,h=rng.integers(90,180),rng.integers(110,200);c[b:b+h,a:a+w]*=1.10
        for q,r in((0,0),(w-26,0),(0,h-12),(w-26,h-12)):c[b+r:b+r+12,a+q:a+q+26]=c[b+r:b+r+12,a+q:a+q+26]*.55+C(188,162,96)*.45
    d,G,g=planks(HH,W,20,[(172,124,70),(140,96,50),(82,50,24)],gap=.005);c=split(1.02,c,d);H=split(1.02,H,G);H,c=band(H,c,1.04,.07,.014,(140,96,52));H,c=band(H,c,.06,.12,.010,(96,64,34));H,c=band(H,c,2.02,.05,.012,(140,96,52));c,m=dirt(c,H,HH,W,1.,(30,22,12));save('w_school',c,H,split(1.02,.8,.42+.14*ss(-1,2,g))+.25*m,PW,1.2)
def w_aqua():# 濃紺の縦リブ。塩で白く浮いた下端
    x=np.arange(W)/PW;u=(x/.0625)%1;rb=np.sqrt(np.clip(1-((u-.5)/.42)**2,0,1))[None]*np.ones((HH,1));f=N(HH,W,1,40,1e9);l=N(HH,W,2.4,1,30);H=-.02+.02*rb+.00015*f;c=mx(C(6,10,15),C(24,44,64),rb)*(1+.06*f+.10*l)[...,None];Y=((HH-np.arange(HH))/HH*2.6)[:,None];n=N(HH,W,2.2,2,120);sl=ss(.2,.9,n*.45+(1-Y/.55))*(Y<1.2);c=mx(c,C(112,126,128),.42*sl);s=streak(HH,W,.8);c=mx(c,C(6,9,11),.55*s);ch=ss(1.9,2.0,N(HH,W,2.3,4,120));c=mx(c,C(92,86,76),.8*ch);H,c=band(H,c,.09,.18,.004,(12,18,24));save('w_aqua',c,H,.42+.4*sl+.3*ch-.1*s,PW,.9)
F=1024
def f_check():
    c,H,r,t=tiles(F,F,6,6,(112,106,88),(24,22,18),512,.0,.03,.0012,.0012);y,x=np.mgrid[0:F,0:F]*6//F;c*=np.where((x+y)%2,1.,.70)[...,None];H=H*.25;w=N(F,F,2.6,1,30);sc=ss(1.7,2.3,N(F,F,1.2,20,300,.18,2.4));c=mx(c,C(150,144,126),.18*ss(0,1.6,w)+.18*sc);b,e=stain(F,F,1.1);c=mx(c,C(36,28,18),.55*b+.4*e);cr=crack(F,F,2.6,.02,.7);H-=.001*cr;c=mx(c,C(16,13,10),.8*cr);c,m=dirt(c,H,F,F,0,s=.6);save('f_check',c,H+.0001*N(F,F,1,60,1e9),.34+.28*ss(-.5,1.6,w)+.3*b+.1*sc,512)
def f_plank():c,H,g=planks(F,F,9,[(92,60,34),(62,38,21),(26,15,8)],True,2,.005);w=N(F,F,2.6,1,24);c=mx(c,C(118,88,56),.2*ss(.2,1.8,w));c,m=dirt(c,H,F,F,0);c,H=c.swapaxes(0,1),H.T;save('f_plank',c,H,(.36+.2*ss(-1,2,g)+.2*ss(0,2,w)).T,512,1.2)
def f_gym():c,H,g=planks(F,F,26,[(178,128,70),(150,102,52),(96,60,28)],True,2,.002);w=N(F,F,2.6,1,20);sc=ss(1.8,2.4,N(F,F,1.1,20,300,2.2,.2));c=mx(c,C(70,48,26),.35*ss(.4,2,w)+.3*sc);H=H*.4;save('f_gym',c.swapaxes(0,1),H.T,(.24+.12*ss(-1,2,g)+.25*ss(.2,2,w)).T,512)
def f_parq():# 学校の寄せ木：30cm角、向きを交互に
    k=F//6;c=np.zeros((k*6,k*6,3));H=np.zeros((k*6,k*6));R=H.copy();a,b,g=planks(k*6,k*6,36,[(168,112,60),(128,80,40),(72,42,20)],True,0,.0022)
    for i in range(6):
        for j in range(6):
            s=(slice(i*k,i*k+k),slice(j*k,j*k+k));q=(a[s],b[s],g[s]);
            if(i+j)%2:q=[np.swapaxes(z,0,1) for z in q]
            c[s]=q[0];H[s]=q[1]*.5;R[s]=q[2]
    n=k*6;w=N(n,n,2.6,1,24);ms=np.zeros((n,n));c=mx(c,C(60,42,24),.42*ss(.2,1.8,w));c,m=dirt(c,H,n,n,0,s=.6);f=lambda z:cv2.resize(z.astype('f4'),(F,F),interpolation=cv2.INTER_AREA);save('f_parq',f(c),f(H),f(.3+.2*ss(-1,2,R)+.25*ss(0,2,w)),512)
def f_lino():w=N(F,F,2.6,1,26);sp=N(F,F,.2,150,1e9);c=C(104,116,100)*(1+.05*sp+.06*w)[...,None];H=.0001*sp;y,x=np.mgrid[0:F,0:F]/512;d=np.abs(x-1.0);H-=.0012*(1-ss(.001,.004,d));c=mx(c,C(34,34,28),.75*(1-ss(.002,.012,d)));p=ss(1.75,1.79,N(F,F,2.8,1,60));c=mx(c,C(88,80,66)*(1+.1*sp)[...,None],p);H-=.0016*p;b,e=stain(F,F,.9);c=mx(c,C(42,36,22),.5*b+.45*e);sc=ss(1.9,2.4,N(F,F,1.1,16,300,.22,2.2));c=mx(c,C(26,26,22),.4*sc);cr=crack(F,F,2.6,.018,.6);H-=.0012*cr;c=mx(c,C(18,17,13),.8*cr);save('f_lino',c,H,.3+.3*ss(-.4,1.7,w)+.45*p+.2*b,512)
def f_tile():c,H,r,t=tiles(F,F,20,20,(150,158,150),(54,50,42),512,.012,.09,.004);w=N(F,F,2.4,1,40);b,e=stain(F,F,.8);c=mx(c,C(58,46,24),.45*b+.35*e);c,m=dirt(c,H,F,F,0,(24,22,14),1.1);save('f_tile',c,H,r+.4*m+.15*ss(0,2,w),512,1.1)
def f_conc():
    f=N(F,F,.8,60,1e9);l=N(F,F,2.5,1,50);c=C(104,102,95)*(1+.06*f+.13*l)[...,None];H=.0004*f+.0012*N(F,F,2.4,2,40);pit=ss(2.2,2.8,N(F,F,.7,50,260));H-=.002*pit;c=mx(c,C(48,46,42),.6*pit);b,e=stain(F,F,.7);c=mx(c,C(30,28,24),.6*b+.4*e);cr=crack(F,F,2.8,.02,.3);H-=.003*cr;c=mx(c,C(14,13,11),.9*cr);save('f_conc',c,H,.88-.55*b,512,1.1)
def f_navy():# 磨いた濃色コンクリート
    f=N(F,F,.5,120,1e9);l=N(F,F,2.7,1,30);c=C(34,44,56)*(1+.08*f+.18*l)[...,None];ag=ss(1.3,1.7,N(F,F,.4,60,220));c=mx(c,C(66,78,88),.45*ag);H=.00008*f;y,x=np.mgrid[0:F,0:F]/512;d=np.minimum(np.minimum(x%1,1-x%1),np.minimum(y%1,1-y%1));H-=.0022*(1-ss(.001,.004,d));c=mx(c,C(8,10,13),.9*(1-ss(.001,.006,d)));b,e=stain(F,F,1.2);c=mx(c,C(92,104,108),.3*e);save('f_navy',c,H,.14+.22*ss(-.6,1.8,l)+.3*e,512)
def f_carpet():
    y,x=np.mgrid[0:F,0:F];k=F/10;u,v=x/k,y/k;a=np.abs(((u+v)/1.)%2-1);b=np.abs(((u-v)/1.)%2-1);d=np.maximum(a,b);t=N(F,F,.0,200,1e9);wv=.5+.5*np.sin(x*2*np.pi/6)*np.sin(y*2*np.pi/6);c=C(92,20,26)*np.ones((F,F,1));c=mx(c,C(150,112,54),ss(.86,.9,d));c=mx(c,C(44,12,18),1-ss(.3,.34,d));c=mx(c,C(150,112,54),1-ss(.1,.14,d));c*=(.72+.4*wv+.10*t)[...,None];H=.0016*wv+.0008*t;l=N(F,F,2.5,1,30);c=mx(c,C(26,14,10),.55*ss(.2,1.9,l));save('f_carpet',c,H,np.full((F,F),.97),512)
def f_tat():# 畳：い草の目と、へり
    y,x=np.mgrid[0:F,0:F];p=8;row=(y//p);H=.0011*np.sqrt(np.abs(np.sin(np.pi*y/p)))*(.75+.25*np.sin(2*np.pi*(x/ (F/64)+.5*(row%2))));t=N(F,F,.8,30,1e9,.12,5);c=mx(C(126,114,66),C(168,152,96),ss(-1.5,1.5,t))*(.78+.26*np.abs(np.sin(np.pi*y/p)))[...,None];l=N(F,F,2.6,1,24);c=mx(c,C(92,66,34),.5*ss(.2,1.9,l));b,e=stain(F,F,1.1);c=mx(c,C(58,42,22),.5*b+.4*e)
    X=(x/F)%.5;ed=(X<.028)|(X>.472);dd=np.minimum(np.abs(X-.028),np.abs(X-.472));m=((x//5+y//5)%2);hc=C(24,34,30)*(1+.3*m+.1*t)[...,None];dot=(np.hypot((y%48)-24,(np.where(X<.25,X,X-.5)*F)*1.)<9);hc=np.where(dot[...,None],C(96,84,44),hc);c=np.where(ed[...,None],hc,c);H=np.where(ed,.002+.0003*m,H);g=np.minimum(X,.5-X)*2.;H-=.004*(1-ss(.0,.003,g));c=mx(c,C(8,7,5),1-ss(.0,.0025,g));save('f_tat',c,H,np.where(ed,.9,.62+.2*ss(0,2,l)),512)
def c_board(n,col,holes,nx,ny,drop,rough=.95,bar=None):
    y,x=np.mgrid[0:F,0:F]/512;f=N(F,F,.7,60,1e9);l=N(F,F,2.6,1,20);c=C(*col)*(1+.04*f+.05*l)[...,None];H=.0002*f;u,v=(x*nx/2)%1,(y*ny/2)%1;d=np.minimum(np.minimum(u,1-u)*2/nx,np.minimum(v,1-v)*2/ny)
    if holes=='worm':
        q=ss(1.7,2.0,N(F,F,.9,40,170,.55,1.3));H-=.0035*q;c=mx(c,C(30,27,22),.75*q)
    if holes=='dot':q=np.hypot((x/.033)%1-.5,(y/.033)%1-.5)*.033;h=(1-ss(.0032,.0048,q))*(d>.03);H-=.005*h;c=mx(c,C(14,12,10),.9*h)
    if bar:H=np.where(d<.013,.004,H);c=np.where((d<.013)[...,None],C(*bar)*(1+.05*f)[...,None],c)
    else:H-=.003*(1-ss(.001,.004,d));c=mx(c,C(26,23,18),.8*(1-ss(.001,.006,d)))
    b,e=stain(F,F,.75);c=mx(c,C(92,66,30),.5*b+.6*e);b2,e2=stain(F,F,1.3);c=mx(c,C(20,20,14),.75*b2);
    if drop:
        i,j=(x*nx/2).astype(int)%nx,(y*ny/2).astype(int)%ny;m=(rng.random((ny,nx))<drop)[j,i]&(d>.013);H=np.where(m,-.03,H);c=np.where(m[...,None],C(9,9,8)*(1+.3*l)[...,None],c)
    save(n,c,H,np.full((F,F),rough),512)
def c_ryokan():c,H,g=planks(F,F,5,[(104,72,42),(76,50,28),(34,20,11)],True,0,.004);b,e=stain(F,F,.9);c=mx(c,C(24,16,9),.6*b+.4*e);save('c_ryokan',c,H,.62+.15*ss(-1,2,g),512)
def c_aqua():f=N(F,F,1,30,1e9);l=N(F,F,2.5,1,20);c=C(15,20,26)*(1+.12*f+.2*l)[...,None];save('c_aqua',c,.0006*f+.002*l*.3,.8+.05*l,512)
def rivets(h,w,px,xs,ys,r=.009):# 鋲。xs,ys は(m)
    y,x=np.mgrid[0:h,0:w]/px;H=np.zeros((h,w));
    for a,b in [(a,b) for a in xs for b in ys]:
        d=np.hypot(x-a,y-b);H=np.maximum(H,.005*np.sqrt(np.clip(1-(d/r)**2,0,1)))
    return H
def rust(h,w,c,H,k=1.):# 塗膜の下から広がる錆と、垂れた錆水
    n=N(h,w,2.5,2,120);r=ss(1.05-.25*k,1.5-.25*k,n);s=streak(h,w,.8);f=N(h,w,1.2,30,1e9);c=mx(c,C(92,48,22)*(1+.16*f)[...,None],.9*r);c=mx(c,C(70,34,14),.55*s*k);return c,H-.0016*r+.0006*r*f,r,s
def w_ship():# 船の隔壁：溶接した鋼板と鋲、腰の帯
    y,x=np.mgrid[0:HH,0:W]/PW;f=N(HH,W,1.2,40,1e9);l=N(HH,W,2.6,1,14);c=C(170,172,160)*(1+.03*f+.06*l)[...,None];dx=np.minimum(x%1,1-x%1);dy=np.abs(y-1.32);d=np.minimum(dx,dy);H=.0035*(1-ss(.008,.02,d))+.0010*l*.5
    H=H+rivets(HH,W,PW,[.05,.95,1.05,1.95],list(np.arange(.07,2.6,.125)))+rivets(HH,W,PW,list(np.arange(.06,2,.125)),[1.27,1.37]);lo=(2.6-y)<1.05;c=np.where(lo[...,None],c*C(150,165,150)/C(170,172,160),c)
    H,c=band(H,c,1.05,.05,.010,(120,112,88));H,c=band(H,c,.07,.14,.006,(40,42,40));p=ss(1.35,1.38,N(HH,W,2.5,2,120));c=mx(c,C(120,96,74),.75*p);c,H,r,s=rust(HH,W,c,H,.9);c,m=dirt(c,H,HH,W);save('w_ship',c,H,.55+.35*r+.2*p-.12*s,PW,1.)
def w_yuen():# 見世物小屋の板壁：色あせた塗装、星、電球の並ぶ横木
    d,G,g=planks(HH,W,10,[(214,204,180),(188,176,150),(120,104,80)],gap=.005);y,x=np.mgrid[0:HH,0:W]/PW;Y=2.6-y;c=d;H=G
    p=ss(.9,.95,N(HH,W,2.5,2,140)+.25*g);c=mx(c,C(104,82,58)*(1+.10*g)[...,None],.85*p);H=H-.0012*p
    for a,b,R in [(.5,2.0,.20),(1.5,1.72,.15),(1.0,2.28,.09)]:
        q=np.arctan2(Y-b,x-a)-np.pi/2;rr=np.hypot(x-a,Y-b);e=R*(.62+.38*np.cos(5*q))*.9;t=1-ss(-.004,.004,rr-e);c=mx(c,C(236,226,190)*.98,.55*t*(1-p))
    H,c=band(H,c,1.05,.13,.016,(150,60,46))
    for k in range(8):
        r=np.hypot(x-(.125+.25*k),Y-1.05);b=np.sqrt(np.clip(1-(r/.026)**2,0,1));H=np.maximum(H,.018+.02*b*(b>0));c=mx(c,C(226,206,150) if k%3 else C(60,54,44),(b>0)*1.)
    H,c=band(H,c,.07,.14,.010,(70,40,30));s=streak(HH,W);c=mx(c,C(56,40,24),.75*s);b,e=stain(HH,W,.9);c=mx(c,C(80,64,40),.4*b+.35*e);c,m=dirt(c,H,HH,W);save('w_yuen',c,H,.8+.1*p-.15*s,PW,1.1)
def c_ship():# 船の天井：鋼板と梁
    n=1024;px=512;y,x=np.mgrid[0:n,0:n]/px;f=N(n,n,1.2,40,1e9);l=N(n,n,2.6,1,14);c=C(150,152,144)*(1+.03*f+.07*l)[...,None];u=np.abs(((x+.25)%.5)-.25);H=.012*(1-ss(.028,.034,u));H=np.maximum(H,.0035*(1-ss(.008,.02,np.minimum(y%1,1-y%1))));H=H+rivets(n,n,px,[.06,.44,.56,.94,1.06,1.44,1.56,1.94],list(np.arange(.0625,2,.125)),.008);c,H,r,s=rust(n,n,c,H,.8);c,m=dirt(c,H,n,n);save('c_ship',c,H,.6+.3*r,px,1.)
def f_steel():# 縞鋼板
    n=1024;px=512;y,x=np.mgrid[0:n,0:n]/px;H=np.zeros((n,n))
    P=.0625;i=np.floor(x/P).astype(int);j=np.floor(y/P).astype(int);u=(x/P)%1-.5;v=(y/P)%1-.5;s=np.where((i+j)%2==0,1,-1);a=(u+s*v)*.7071;b=(u-s*v)*.7071;q=(a/.52)**2+(b/.13)**2;H=.0028*np.sqrt(np.clip(1-q,0,1));f=N(n,n,1.2,30,1e9);l=N(n,n,2.6,1,16);w=ss(0,.6,q<1)*1.;c=C(92,96,96)*(1+.05*f+.10*l)[...,None];c=mx(c,C(150,152,150),.45*(q<.8)*ss(-1,1,l));H=np.minimum(H,H-.002*(1-ss(.004,.010,np.minimum(np.minimum(x%1,1-x%1),np.minimum(y%1,1-y%1)))));c,H,r,st=rust(n,n,c,H,.8);c,m=dirt(c,H,n,n);save('f_steel',c,H,np.clip(.42+.4*r+.1*l*.3,0,1),px,1.)
A=dict(w_ship=w_ship,w_yuen=w_yuen,c_ship=c_ship,f_steel=f_steel,w_komin=w_komin,w_ryokan=w_ryokan,w_hosp=w_hosp,w_conc=w_conc,w_school=w_school,w_aqua=w_aqua,f_check=f_check,f_plank=f_plank,f_gym=f_gym,f_parq=f_parq,f_lino=f_lino,f_tile=f_tile,f_conc=f_conc,f_navy=f_navy,f_carpet=f_carpet,f_tat=f_tat,c_komin=lambda:c_board('c_komin',(168,162,142),'worm',4,2,0),c_hosp=lambda:c_board('c_hosp',(158,160,150),'worm',3,3,.13,bar=(150,152,146)),c_school=lambda:c_board('c_school',(186,182,166),'dot',4,4,0),c_ryokan=c_ryokan,c_aqua=c_aqua)
if __name__=='__main__':
    for k in(sys.argv[1:] or A):rng=np.random.default_rng(abs(hash(k))%1000 if 0 else sum(map(ord,k)));A[k]()
    L=sorted(f for f in os.listdir(OUT) if f.endswith('.jpg') and not f.endswith(('_n.jpg','_r.jpg')));S=Image.new('RGB',(7*270,((len(L)+6)//7)*300))
    for i,f in enumerate(L):S.paste(Image.open(OUT+f).resize((264,294 if f[0]=='w' else 264)),((i%7)*270,i//7*300))
    S.save('/tmp/tx/sheet.jpg')

import numpy as np,cv2
from scipy.ndimage import gaussian_filter as G
rng=np.random.default_rng(5);N=768;OUT='/home/claude/mihariban/img/tex/'
def nz(sy,sx,seed=None):
    a=G(rng.standard_normal((N,N)),(sy,sx),mode='wrap');return (a-a.mean())/a.std()
def sm(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def mixc(a,b,t):return np.array(a)[None,None]*(1-t[...,None])+np.array(b)[None,None]*t[...,None]
def save(n,col,h,r,st):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*st;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*st
    v=np.dstack([-dx,dy,np.ones_like(h)]);v/=np.linalg.norm(v,axis=2,keepdims=True)
    cv2.imwrite(OUT+n+'.jpg',np.clip(col,0,255).astype('u1')[...,::-1],[1,84]);cv2.imwrite(OUT+n+'_n.jpg',((v*.5+.5)*255).astype('u1')[...,::-1],[1,80]);cv2.imwrite(OUT+n+'_r.jpg',cv2.resize((np.clip(r,0,1)*255).astype('u1'),(384,384),interpolation=cv2.INTER_AREA),[1,78])
# 木：縦に木目。年輪のうねり＋導管＋黒ずみ＋擦れ
X,Y=np.meshgrid(np.arange(N)/N,np.arange(N)/N)
w=nz(150,60)*.045+nz(90,16)*.007
ring=.5+.5*np.sin(2*np.pi*(16*X)+w*2*np.pi*16);ring=.75*ring**1.6+.25*(.5+.4*nz(120,5))
fine=nz(40,.8);pore=sm(nz(9,.7),1.5,2.4);blot=sm(nz(46,30),.4,2.);wear=sm(nz(24,16)+.5*nz(3,1),1.2,2.2)
col=mixc((206,172,128),(128,88,54),np.clip(ring*.55+.16+.11*fine,0,1));col*=(1-.45*pore)[...,None];col*=(1-.14*blot)[...,None];col=col*(1-.3*wear[...,None])+np.array((214,190,156))*.3*wear[...,None]
scr=np.zeros((N,N),np.float32)
for i in range(46):
    x,y=rng.integers(0,N,2);a=rng.normal(np.pi/2,.7);l=rng.uniform(20,130);cv2.line(scr,(int(x),int(y)),(int(x+np.cos(a)*l),int(y+np.sin(a)*l)),float(rng.uniform(.3,1)),1,cv2.LINE_AA)
col=col*(1-.35*scr[...,None])+np.array((225,205,170))*.35*scr[...,None]
save('t_wood',col,-ring*.35-pore*.9+fine*.12-scr*.8,.5+.22*ring+.18*blot-.12*wear+.03*fine,1.6)
# 塗装鉄板：むら、はげ、錆の垂れ、擦り傷
lo=nz(90,90);md=nz(20,20);hi=nz(3,3);rn=lo*.7+md*.55+nz(7,7)*.55+hi*.35;rust=sm(rn,2.25,2.9)*.8;edge=sm(rn,2.05,2.3)*.6*(1-rust)
drip=np.zeros((N,N));acc=np.zeros(N)
for k in range(2):
    for y in range(N):acc=np.maximum(acc*.985,rust[y]);drip[y]=acc
drip=G(drip,(3,1.2),mode='wrap')*(1-rust)
col=np.ones((N,N,3))*np.array((214,216,210))*(1+.045*lo+.03*md+.012*hi)[...,None]
col*=1-.3*sm(nz(60,8),1.,3.2)[...,None];col=col*(1-.55*drip[...,None])+np.array((136,84,44))*.55*drip[...,None]
rc=mixc((150,92,54),(96,62,42),np.clip(.5+.4*hi,0,1));col=col*(1-rust[...,None])+rc*rust[...,None];col=col*(1-.5*edge[...,None])+np.array((236,236,230))*.5*edge[...,None]
scr[:]=0
for i in range(90):
    x,y=rng.integers(0,N,2);a=rng.uniform(0,6.3);l=rng.uniform(8,90);cv2.line(scr,(int(x),int(y)),(int(x+np.cos(a)*l),int(y+np.sin(a)*l)),float(rng.uniform(.2,1)),1,cv2.LINE_AA)
col=col*(1-.3*scr[...,None])+np.array((120,116,108))*.3*scr[...,None]
save('t_metal',col,-rust*2.2+hi*rust*.7+md*.08-scr*.6,.42+.4*rust+.1*drip+.05*md,1.5)
import os
from PIL import Image
S=Image.new('RGB',(1536,768))
for i,n in enumerate(['t_wood','t_metal']):S.paste(Image.open(OUT+n+'.jpg'),(i*768,0));print([os.path.getsize(OUT+n+s+'.jpg')//1024 for s in('','_n','_r')])
S.save('/tmp/h/t.png')

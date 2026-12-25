# 足跡・手形の合成（廊下カメラの向きから床の位置を計算）
import numpy as np,cv2,math
O='/tmp/h/in2/';rng=np.random.default_rng(7)
def proj(w,h,fov,yaw=1.57):
    c=np.array([22.4,1.5,1.35]);pit=.03;f=h/2/math.tan(math.radians(fov/2))
    fw=np.array([-math.sin(yaw)*math.cos(pit),math.sin(pit),-math.cos(yaw)*math.cos(pit)]);rt=np.array([math.cos(yaw),0,-math.sin(yaw)]);up=np.cross(rt,fw)
    def P(x,z):
        d=np.array([x,0,z])-c;zz=d@fw;return (w/2+f*(d@rt)/zz,h/2-f*(d@up)/zz) if zz>.12 else None
    return P
def foot(left):
    m=np.zeros((400,200),np.float32);s=-1 if left else 1
    cv2.ellipse(m,(100,300),(46,66),0,0,360,1,-1);cv2.ellipse(m,(100-int(s*-14),205),(26,80),0,0,360,1,-1);cv2.ellipse(m,(100,125),(58,50),0,0,360,1,-1)
    for i,(dx,dy,r) in enumerate(((-44,60,19),(-17,46,14),(6,46,12),(27,52,11),(45,64,10))):cv2.circle(m,(100+s*dx,dy),r,1,-1)
    n=cv2.resize(rng.random((25,13)).astype(np.float32),(200,400),interpolation=cv2.INTER_CUBIC);return np.clip(cv2.GaussianBlur(m,(0,0),4)*np.clip(.35+n*1.1,0,1),0,1)
def draw(img,P,steps,a):
    h,w=img.shape[:2];A=np.zeros((h,w),np.float32)
    for x,z,l,ang in steps:
        L,Wd=.5,.25;q=[]
        for u,v in((-1,-1),(1,-1),(1,1),(-1,1)):  # つま先が手前（+x）
            dx,dz=-v*L/2,u*Wd/2;c,s=math.cos(ang),math.sin(ang);q.append(P(x+dx*c-dz*s,z+dx*s+dz*c))
        if None in q:continue
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[200,0],[200,400],[0,400]]),np.float32(q));A=np.maximum(A,cv2.warpPerspective(foot(l),M,(w,h)))
    A=(A*a)[...,None];f=img.astype(np.float32);return np.clip(f*(1-A)+f*np.array([.05,.05,.12],np.float32)*A+np.array([6,5,34],np.float32)*A,0,255).astype(np.uint8)
def dim(img,k,cx=.5,cy=.62,r=.55):
    h,w=img.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot((x/w-cx)*w/max(w,h)*1.2,(y/h-cy)*h/max(w,h)*1.2)/r;g=k*(.22+.95*np.exp(-d*d*2.2))
    return np.clip(img.astype(np.float32)*g[...,None],0,255).astype(np.uint8)
def hand(img,cx,cy,s,rot,al):
    N=900;m=np.zeros((N,N),np.float32);c=(450,560)
    cv2.ellipse(m,c,(135,150),0,0,360,1,-1)
    for ang,L,t,ox in((-46,250,38,-95),(-15,400,31,-70),(0,440,32,-10),(13,405,30,50),(29,320,27,98)):
        a=math.radians(ang-90);p0=(c[0]+ox,c[1]-60);p1=(int(p0[0]+math.cos(a)*L),int(p0[1]+math.sin(a)*L));cv2.line(m,p0,p1,1,int(t*2.5))
    # 指が長すぎる手。関節のところだけ薄くする
    n=sum(cv2.resize(rng.random((k,k)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*w for k,w in((9,.5),(40,.35),(160,.3)))
    m=cv2.GaussianBlur(m,(0,0),11)*np.clip(n*.95+.02,.2,1);sm=cv2.GaussianBlur(np.roll(m,90,0),(0,0),26)*.35;m=np.maximum(m,sm)
    h,w=img.shape[:2];M=cv2.getRotationMatrix2D((450,450),rot,s*h/900);M[0,2]+=cx*w-450;M[1,2]+=cy*h-450
    A=(cv2.warpAffine(m,M,(w,h))*al)[...,None];f=img.astype(np.float32);return np.clip(f*(1-A*.55)+np.array([96,112,118],np.float32)*A,0,255).astype(np.uint8)
S=lambda n,x0=20.3,far=0:[(x0-far+0,0,0,0)]
for o,w,h,fov in(('w',1600,1000,72),('t',900,1500,82)):
    P=proj(w,h,fov,1.57 if o=='w' else 1.8);im=lambda i:cv2.imread(f'{O}feed{i}{o}.png')
    walk=[]
    z=2.25
    for i in range(16):  # 右の扉（トイレ）から出て、こちらへ向かう
        t=i/9;x=19.35+min(1,max(0,t-.35))*0+i*.0;break
    pts=[(20.35,2.45),(20.2,2.1),(19.95,1.8),(19.6,1.62),(19.25,1.5)]
    # いったん奥へ行き、向きを変えて戻ってくる足跡だけを見せる
    line=[(14.6+i*.44,1.62+(.17 if i%2 else -.17)+.05*math.sin(i),i%2==0,.06*math.sin(i*1.7)) for i in range(15)]
    cv2.imwrite(f'{O}F0{o}.png',im(0));cv2.imwrite(f'{O}F1{o}.png',im(1))
    a=draw(im(1),P,line[:13],.95);cv2.imwrite(f'{O}F2{o}.png',dim(a,.86,.5,.66,.62))
    a=draw(im(1),P,line,.95);b=dim(a,.5,.5,.8,.36);cv2.imwrite(f'{O}F3{o}.png',b)
    b=dim(a,.3,.5,.6,.5);b=hand(b,.34 if o=='w' else .3,.52,.62 if o=='w' else .46,9,.62);b=hand(b,.68 if o=='w' else .74,.6,.62 if o=='w' else .46,-13,.46);cv2.imwrite(f'{O}F4{o}.png',b)

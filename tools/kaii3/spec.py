from mkh import *
mu=lambda a,b,t:a*(1-t[...,None])+np.array(b)*t[...,None]
E=lambda k,w:{f'expression/units/caucasian/{k}':w}
LR=lambda n,w:{n.replace('*','l'):w,n.replace('*','r'):w}
# 皮膚の共通の作り。tone:地の色 / live:死斑 / vein:血管 / wr:しわ
def skin(M,sp):
    o=sp['sk'];P,N,m=M['P'],M['N'],M['m'];q=P[m];n=N[m];hd=M['part']=='head';F=lambda f,oc=4,s=0,r=0,p=q:fbm(p,f,oc,s,r)
    big=F(.55,4,1);mid=F(1.7,5,2);fine=F(9.,4,3);wp=q+np.c_[F(1.1,3,11),F(1.1,3,12),F(1.1,3,13)]*1.2-.6
    c=np.tile(np.array(o['tone'],'f4'),(len(q),1))*(.72+.56*mid)[:,None]*(.9+.2*fine)[:,None]
    c=mu(c,o.get('live',[.13,.045,.06]),ss(.5,.72,big)*o.get('livek',.55))
    c=mu(c,o.get('yel',[.3,.24,.1]),ss(.55,.75,F(.9,4,21))*.35)
    vr=F(1.25,2,31,1,wp);vr2=F(2.6,2,33,1,wp);v=np.maximum(ss(.93,.985,vr),ss(.945,.985,vr2)*.6)*ss(.35,.6,F(.6,3,35));vk=o.get('vein',.6)
    c=mu(c,o.get('veinc',[.07,.05,.1]),v*vk)
    d1,d2=wor(q,22.,5);por=ss(.0,.45,d1);d3,d4=wor(q*np.array([1,1.7,1])+(F(3.,2,6)[:,None]-.5)*.3,24.,7);cr=ss(.0,.3,d4-d3)
    ao_=M['ao'][m];h=por*.006*o.get('pore',1)+cr*.0035*o.get('wr',1)+(fine-.5)*.02+(mid-.5)*.07*o.get('lump',1)+v*.03*vk
    wrk=F(1.,4,41,1,q*np.array([.9,5.5,.9])+wp*.5);h=h-ss(.8,.95,wrk)*.03*o.get('wr',1);c*=(1-ss(.82,.96,wrk)*.28*min(1.5,o.get('wr',1)))[:,None]
    w2=F(1.,3,43,1,q*np.array([2.4,17.,2.4])+wp*1.6);w3=F(1.,3,45,1,q*np.array([15.,4.,9.])+wp*1.8);h=h-(ss(.72,.96,w2)*.016+ss(.8,.97,w3)*.012)*o.get('wr',1)*ss(.35,.6,F(.8,3,46));ro=.52-.14*mid+.1*(1-por)+o.get('ro',0)
    # あばら・骨ばり
    if not hd and o.get('rib',0):
        J=M['J'];yt,yb=J['neck01'][0][1],J['spine04'][0][1] if 'spine04' in J else 0;y=q[:,1];x=q[:,0];z=q[:,2]
        tr=(1-ss(1.45,1.8,abs(x)))*ss(yb+.1,yb+.9,y)*(1-ss(yt-.55,yt-.15,y));s=np.sin((y-.55*abs(x)*(np.where(n[:,2]>0,1,-.4)))*2*np.pi/.42);side=ss(.12,.45,abs(x));h+=s*.05*tr*side*o['rib'];c*=(1-(.34*ss(.1,-.9,s))*tr*side*o['rib'])[:,None]
        sp_=np.exp(-(x/.07)**2)*(n[:,2]<-.2);h+=sp_*.06*(.5+.5*np.sin(y*2*np.pi/.36))*o['rib']
    # 指先・足先の黒ずみ
    if not hd:
        f=np.clip(M['fin'][m]+M['foot'][m]*.55,0,1);c=mu(c,o.get('tip',[.05,.025,.03]),ss(.35,1.05,f+.35*(big-.5))*o.get('tipk',.75));ro-=.05*f
        kn=ss(.2,.8,M['hand'][m]+M['fin'][m]);h+=kn*(F(4.5,3,44,1)-.5)*.02
    # ただれ
    if o.get('sore',0):
        s=ss(.62,.66,F(1.15,4,51))*o['sore'];e=ss(.585,.63,F(1.15,4,51))*o['sore'];c=mu(c,[.17,.03,.025],s);h-=s*.05;h+=(e-s)*.035;ro-=s*.2;h+=s*(F(12.,3,52)-.5)*.05
    if hd:
        ey=M['eye'];de=np.minimum(*[np.linalg.norm((q-e-np.array([0,-.02,.12]))*[1,1.15,.8],axis=1) for e in ey]);k=1-ss(.17,o.get('eyer',.5),de+.12*(mid-.5));c=mu(c,o.get('eyec',[.045,.018,.022]),k*o.get('eyek',.85));ro-=k*.1
        rim=1-ss(.13,.2,de);c=mu(c,[.2,.03,.025],rim*.6);ro-=rim*.15
        mo=M['mouth'];dm=np.linalg.norm((q-mo)*np.array([.62,1.15,.6]),axis=1);k=1-ss(.16,.4,dm+.2*(mid-.5));c=mu(c,o.get('mouc',[.12,.02,.022]),k*o.get('mouk',.7));ro-=k*.18
        if o.get('blood',0):
            dr=F(2.2,3,61,0,q*np.array([1.6,.16,1.6]));k=ss(.5,.62,dr)*(abs(q[:,0])<.75*M['blw'] if 'blw' in M else 1-ss(.35,.8,abs(q[:,0])))*(1-ss(mo[1]-.05,mo[1]+.25,q[:,1]))*ss(-.2,.5,n[:,2]+.4);k=np.clip(k*o['blood'],0,1);c=mu(c,[.09,.004,.004],k*.92);ro-=k*.25;h+=k*.012
        if o.get('tear',0):
            for e in ey:
                w=.05+.035*F(2.,3,63,0,q*np.array([0,1,0]));dx=abs(q[:,0]-e[0]-.03*np.sign(e[0])-(F(1.4,3,64,0,q*np.array([0,1,0]))-.5)*.22);k=(1-ss(w*.4,w,dx))*(1-ss(e[1]-.08,e[1]-.02,q[:,1]))*ss(e[1]-1.3,e[1]-.5,q[:,1]+.3*mid)*ss(0,.3,n[:,2]);c=mu(c,o.get('tearc',[.03,.004,.004]),k*o['tear']);ro-=k*.2
    if hd and o.get('scalp',0):
        ey0=M['eye'][0];H0=M['J']['head'][0];top=M['V'][:,1].max();hh=q[:,1].max()-ey0[1];X=q-np.array([0,ey0[1],H0[2]]);zf=q[:,2].max()-H0[2];k=ss(-.08,.1,X[:,1]/hh-(.56-1.2*np.clip(.35-X[:,2]/zf,0,1))+.18*(F(5.,3,66)-.5))*(X[:,1]>-.45*hh);c=mu(c,[.012,.01,.009],k*o['scalp']);ro+=k*.2
    im=M['inm'][m]>.5
    if im.any():c[im]=np.array([.11,.018,.018])*(.5+.8*mid[im])[:,None];ro[im]=.25;h[im]=(mid[im]-.5)*.08
    if 'fx' in o:c,h,ro=o['fx'](M,q,n,c,h,ro,F)
    a=ao_[:,None]*np.ones(3);a=a**np.array([.8,1.15,1.2])*o.get('aok',1)+(1-o.get('aok',1));c=c*np.clip(a,.02,1)
    C=np.zeros(P.shape,'f4');C[m]=c;Hh=np.zeros(P.shape[:2],'f4');Hh[m]=h;Ro=np.full(P.shape[:2],.6,'f4');Ro[m]=np.clip(ro,.12,.95);return C,Hh,Ro
def clothcol(base,blood=0,dirt=.8,chest=0):
    def f(v,t,i):
        a=fbm(v,.5,4,71);b=fbm(v,2.2,4,72);c=np.tile(np.array(base),(len(v),1))*(.7+.5*b)[:,None];lo=1-ss(0,5.,v[:,1]-i['hem']+2.5*(a-.5));c=mu(c,[.05,.035,.022],np.clip(lo*dirt+ss(.55,.75,a)*.5*dirt,0,.95));dr=fbm(v*np.array([1.5,.12,1.5]),1.6,4,73)
        if blood:c=mu(c,[.075,.006,.005],np.clip(ss(.5,.64,dr)*ss(.42,.6,a+.2)*blood,0,.93))
        if chest:k=(1-ss(.2,1.2,abs(v[:,0])+.5*(b-.5)))*ss(-.2,.3,np.cos(t))*ss(i['yn']-5.5+2*b,i['yn']-1.5,v[:,1]);c=mu(c,[.08,.005,.005],np.clip(k*1.3*chest,0,.95))
        return c
    return f
def U_(sex,age,kind='minmuscle-minweight',w=1.):return {f'macrodetails/universal-{sex}-{age}-{kind}':w,f'macrodetails/asian-{sex}-{age}':w}
FR=lambda ang:(lambda b:rot([0,0,0.0001],0))
SPEC={}
def eyelid_fill(k=1.,it=60,r=.42,mouth=0):
    def f(V):
        ey=[joint(V,'eye.'+s,'head') for s in'LR'];d=np.minimum(*[np.linalg.norm((V-e-np.array([0,0,.1]))*[.9,1.2,.7],axis=1) for e in ey]);m=(1-ss(r*.6,r,d))*k;m[~np.isin(np.arange(NV),np.unique(FB))]=0;return relax(V,m,it,.9)
    return f
# 0 ヒトミシリ：顔をおおう、背の高い女
SPEC['hito']=dict(tg={**U_('female','old'),**LR('eyes/*-eye-scale-incr',.9),**E('eye-left-opened-up',1.),**E('eye-right-opened-up',1.),'mouth/mouth-scale-horiz-incr':1.3,'head/head-scale-vert-incr':.7,**LR('cheek/*-cheek-volume-decr',1.),**LR('cheek/*-cheek-inner-decr',1.),'head/head-fat-decr':1.,'neck/neck-scale-horiz-decr':1.},
 st={r'(upperarm|lowerarm)0.*':(1.42,.8),r'finger[2-5].*':(1.75,.86),r'finger1.*':(1.4,.86),r'metacarpal.*':(1.3,.9),r'(upperleg|lowerleg)0.*':(1.22,.82),r'spine0[2-4]':(1.12,.9),r'neck0.':(1.7,.72)},jaw=.62,scale=1.24,
 eye=dict(iris=.3,pupil=.11,ic=[.22,.2,.17],r=1.03),teeth=dict(col=[.3,.22,.1],gap=.14,vl=.35,jt=.05,tilt=.16,len=.13),
 hair=dict(n=130,len=6.,face=.3,over=.3,w=.13,vl=.3),gown=dict(col=clothcol([.2,.17,.13],.8,1.,.8),hem=1.0,flare=.03,fold=.36),sk=dict(scalp=.55,tone=[.40,.40,.36],vein=.9,wr=1.3,sore=.5,rib=1.,blood=.8,tear=.8,livek=.6))
# 1 キキミミ：目がなく、耳だらけの男
def ears(c):
    # 耳の形を写し取って、頭のあちこちに植える
    V=c['V'];J=c['J'];N=c['N'];r=(abs(V[:,0])>0)&(W1[:,1]>.8);
    return
def kpre(V):
    V=eyelid_fill(1.,160,.52)(V);return V
def kikiear(V):return V
SPEC['kiki']=dict(ears=[((-.7,.62,.35),1.5,.5,0),((.45,.85,.3),1.8,-.7,0),((.85,.45,.42),1.2,.3,1),((-.2,.95,.05),1.6,1.2,0),((-.72,.05,.7),.75,-.4,1),((.1,.66,.75),.85,1.7,0),((.72,-.25,.62),.7,.4,0),((-.35,.75,-.6),1.2,2.2,1),((.6,.5,-.65),1.1,.9,0),((-.8,.3,-.5),1.,-.6,0)],tg={**U_('male','old'),**E('eye-left-closure',1.),**E('eye-right-closure',1.),**LR('ears/*-ear-scale-incr',2.4),**LR('ears/*-ear-wing-incr',1.6),**LR('ears/*-ear-scale-vert-incr',1.2),'head/head-fat-decr':1.,**LR('cheek/*-cheek-volume-decr',1.),'mouth/mouth-scale-vert-incr':.6,'head/head-scale-vert-incr':.4},pre=kpre,
 st={r'(upperarm)0.*':(1.2,.85),r'(lowerarm)0.*':(1.45,.82),r'finger[2-5].*':(2.0,.95),r'finger1.*':(1.6,.95),r'metacarpal.*':(1.35,1.1),r'neck0.':(1.35,.8),r'(upperleg|lowerleg)0.*':(1.0,.8)},scale=1.12,jaw=.8,teeth=dict(col=[.33,.25,.12],gap=.3,vl=.3,jt=.06,tilt=.2,len=.11),
 gown=dict(top=0,col=clothcol([.2,.19,.16],.5,1.),hem=4.2,flare=.02,fold=.25),sk=dict(tone=[.42,.36,.32],vein=1.,veinc=[.12,.05,.09],wr=1.5,sore=.75,rib=1.2,livek=.5,eyek=.35,eyec=[.16,.05,.05],eyer=.6,blood=.0))
# 2 カゲボウシ：焼けたように黒い、のっぽ
def charred(M,q,n,c,h,ro,F):
    d1,d2=wor(q+(F(2.,3,81)[:,None]-.5)*.8,3.2,83);cr=1-ss(.02,.16,d2-d1);e=ss(.3,.62,F(.8,4,84));c=np.array([.017,.016,.017])*(.6+1.1*F(3.,4,85))[:,None];c=mu(c,[.11,.014,.008],cr*e*.42);h=h*1.2-cr*.09*(.35+e);ro=.42-.22*F(1.2,4,86)+cr*.1;return c,h,ro
SPEC['kage']=dict(tg={**U_('male','young'),'head/head-fat-decr':1.,**LR('cheek/*-cheek-volume-decr',1.),**E('eye-left-opened-up',.8),**E('eye-right-opened-up',.8),'mouth/mouth-scale-horiz-incr':1.2,'head/head-scale-vert-incr':1.2},
 st={r'(upperarm|lowerarm)0.*':(1.78,.72),r'finger[2-5].*':(2.2,.8),r'finger1.*':(1.7,.8),r'metacarpal.*':(1.5,.85),r'(upperleg|lowerleg)0.*':(1.5,.72),r'spine0[2-4]':(1.25,.82),r'neck0.':(1.9,.66)},jaw=1.05,scale=1.13,
 eye=dict(iris=.16,pupil=.07,ic=[.9,.86,.75],sc=[.75,.72,.62],r=1.05),teeth=dict(col=[.55,.5,.36],dark=.8,len=.15,vl=.4,sharp=.55,jt=.03,tilt=.12,gap=.06,n=16),
 sk=dict(tone=[.02,.02,.02],vein=0,wr=1.6,rib=1.3,eyek=0,mouk=0,livek=0,aok=.6,fx=charred))
# 3 ワライジョウゴ：笑い顔が戻らなくなった、小さな男
def grin(V):
    # 口の端を耳のほうへ引っぱる
    jm=(joint(V,'oris05','tail')+joint(V,'oris01','tail'))/2 if 1 else 0
    V=V.copy();hd=(W0[:,[bi[b] for b in bones if b in JAW]].sum(1)+W1[:,1])>.5
    d=V-jm;k=np.exp(-(d[:,1]/.32)**2)*ss(.1,.34,abs(d[:,0]))*(1-ss(.5,1.15,abs(d[:,0])))*ss(.2,.75,V[:,2])*hd
    V[:,1]+=k*.17;V[:,0]+=np.sign(V[:,0])*k*.05;return V
SPEC['warai']=dict(tg={**U_('male','old','averagemuscle-averageweight'),'mouth/mouth-scale-horiz-incr':2.6,'mouth/mouth-angles-up':1.6,'mouth/mouth-laugh-lines-in':1.6,**E('mouth-parling',1.),**E('mouth-retraction',1.3),**E('mouth-corner-puller',1.2),**LR('cheek/*-cheek-volume-incr',.9),**LR('cheek/*-cheek-trans-up',1.),**LR('eyes/*-eye-scale-incr',.6),**E('eye-left-opened-up',.7),**E('eye-right-opened-up',.7),'mouth/mouth-lowerlip-volume-decr':1.,'mouth/mouth-upperlip-volume-decr':1.},pre=grin,
 st={r'(upperleg|lowerleg)0.*':(.62,1.),r'(upperarm|lowerarm)0.*':(1.15,.8),r'finger[2-5].*':(1.5,.9),r'spine0[2-4]':(.82,1.),r'neck0.':(.7,.9)},scale=1.1,big=1.35,jaw=.35,
 eye=dict(iris=.24,pupil=.13,ic=[.09,.05,.03],r=1.),teeth=dict(col=[.5,.42,.24],n=20,len=.15,wx=1.35,curve=.12,jt=.015,vl=.1,tilt=.05,dark=.35),
 gown=dict(col=clothcol([.3,.33,.37],.5,.9,1.),hem=2.0,flare=.04,fold=.3),sk=dict(tone=[.46,.43,.38],vein=.7,wr=1.5,rib=.3,livek=.5,blood=.5,mouk=.85,eyer=.42))
# マネキン・遺体
def plastic(M,q,n,c,h,ro,F):
    s=ss(.6,.8,F(.7,4,91));c=np.tile(np.array([.42,.33,.26]),(len(q),1))*(.93+.14*F(1.2,4,92))[:,None];sc=ss(.955,.975,F(1.6,2,293,1));c=mu(c,[.1,.08,.06],sc*.8);c=mu(c,[.12,.1,.08],s*.5);return c,-sc*.02,.24+.2*s+.1*F(3.,3,94)
SPEC['mane2']=dict(tg={**U_('female','young','averagemuscle-minweight'),**E('eye-left-closure',.25),**E('eye-right-closure',.25)},st={},gown=dict(col=clothcol([.23,.2,.27],0,.7),hem=4.6,flare=.03,fold=.22,rag=1.2,slv=.02,neck=.1),jaw=.1,tongue=0,hres=(640,1184),eye=dict(iris=.02,pupil=.01,sc=[.42,.33,.26],r=1.0),
 sk=dict(tone=[.5,.4,.3],vein=0,wr=0,pore=0,lump=0,rib=0,eyek=0,mouk=0,livek=0,aok=.7,tipk=0,fx=plastic))
SPEC['shitai']=dict(tg={**U_('male','old'),**LR('cheek/*-cheek-volume-decr',1.),'head/head-fat-decr':1.},st={},jaw=.8,hres=(640,1184),
 eye=dict(iris=.34,pupil=.2,ic=[.34,.36,.36],sc=[.5,.48,.42]),teeth=dict(col=[.35,.27,.13],gap=.1,len=.1),gown=dict(col=clothcol([.33,.38,.38],.5,.6,.4),hem=3.2,flare=.02,fold=.2),
 sk=dict(tone=[.38,.4,.36],live=[.12,.06,.12],vein=.9,wr=1.2,sore=.3,rib=.8,livek=.8,eyek=.8))
# 人体模型：右半分は皮がない
def anat(M,q,n,c,h,ro,F):
    c0,h0,r0=plastic(M,q,n,c,h,ro,F);k=ss(-.012,.012,q[:,0]);d=q*np.array([5.5,.8,5.5]);s=F(1.6,3,95,1,d+F(1.,2,96)[:,None]*.8);s2=F(5.,2,97,1,d);t=ss(.6,.75,F(.75,3,98));cm=mu(np.tile(np.array([.27,.028,.02]),(len(q),1))*(.55+.8*s)[:,None],[.42,.36,.27],np.clip(t*ss(.35,.8,s2)+ss(.9,.97,F(1.4,2,99,1)),0,.9));v=ss(.95,.985,F(1.1,2,100,1));cm=mu(cm,[.03,.05,.13],v*.8);h1=s*.06+s2*.02+v*.04;c=c0*(1-k[:,None])+cm*k[:,None];h=h0*(1-k)+(h1-.05)*k;return c,h,r0*(1-k)+.26*k
SPEC['jintai2']=dict(tg={**U_('male','young','averagemuscle-minweight'),**E('eye-left-opened-up',1.),**E('eye-right-opened-up',1.)},st={},jaw=.45,hres=(640,1184),eye=dict(iris=.4,pupil=.17,ic=[.06,.035,.02],sc=[.62,.58,.5],r=1.06),teeth=dict(col=[.6,.55,.42],dark=.2,len=.09),
 sk=dict(tone=[.5,.4,.3],vein=0,wr=0,pore=0,lump=0,rib=0,eyek=0,mouk=0,livek=0,aok=.8,tipk=0,fx=anat))
# 濡れた髪で顔の隠れた女（どのマップでも使う、鬼とは別の影）
SPEC['onna']=dict(tg={**U_('female','young'),'head/head-fat-decr':1.,**LR('cheek/*-cheek-volume-decr',1.),**E('eye-left-opened-up',1.),**E('eye-right-opened-up',1.),**LR('eyes/*-eye-scale-incr',.5)},st={r'finger[2-5].*':(1.25,.9),r'neck0.':(1.15,.9)},jaw=1.1,hres=(768,1424),
 eye=dict(iris=.0,pupil=.0,sc=[.42,.4,.37],r=1.),teeth=dict(col=[.3,.24,.14],gap=.08,len=.1,dark=.8),hair=dict(n=360,len=7.6,face=.13,over=.62,w=.13),
 gown=dict(col=clothcol([.36,.37,.36],.15,1.),hem=1.6,flare=.025,fold=.3,slv=.6),sk=dict(scalp=.95,tone=[.38,.41,.42],live=[.11,.09,.15],vein=1.1,wr=.5,sore=0,rib=.6,livek=.7,eyek=1.,eyec=[.02,.012,.016],eyer=.55,mouk=.5,ro=-.14,tipk=.9))
# 市松人形
def porc(M,q,n,c,h,ro,F):
    d1,d2=wor(q+(F(2.,3,81)[:,None]-.5)*1.2,1.1,87);cr=(1-ss(0,.022,d2-d1))*ss(.45,.6,F(.7,3,88));c=np.tile(np.array([.62,.57,.5]),(len(q),1))*(.9+.2*F(1.,4,92))[:,None];c=mu(c,[.03,.02,.018],cr);c=mu(c,[.2,.15,.1],ss(.55,.8,F(1.6,4,89))*.5)
    if M['part']=='head':
        mo=M['mouth'];dm=np.linalg.norm((q-mo)*np.array([1.,2.2,.6]),axis=1);c=mu(c,[.3,.012,.012],(1-ss(.13,.17,dm))*.95)
        for e in M['eye']:
            c=mu(c,[.012,.01,.009],(1-ss(.02,.05,abs(q[:,1]-e[1]-.32-.05*np.cos((q[:,0]-e[0])*6))))*(1-ss(.13,.2,abs(q[:,0]-e[0])))*ss(0,.3,n[:,2])*.9);c=mu(c,[.02,.004,.004],(1-ss(.02,.05,abs(q[:,0]-e[0]-.02*np.sin(q[:,1]*7))))*(q[:,1]<e[1]-.05)*ss(e[1]-1.1,e[1]-.3,q[:,1])*ss(0,.3,n[:,2])*.85)
        k=ss(-.08,.1,(q[:,1]-M['eye'][0][1])/(q[:,1].max()-M['eye'][0][1])-.62)*1.;c=mu(c,[.01,.009,.008],k)
    return c,-cr*.03,.2+.25*F(1.2,3,90)
def kimono(v,t,i):
    a=fbm(v,.8,3,75);b=fbm(v,2.2,4,72);c=np.tile(np.array([.2,.014,.018]),(len(v),1))*(.6+.7*b)[:,None];d1,d2=wor(v*np.array([1,1,1]),1.15,76);c=mu(c,[.5,.42,.3],(1-ss(.2,.27,d1))*.8);c=mu(c,[.4,.25,.05],(1-ss(.07,.11,d1)));y=(v[:,1]-i['ys'])/(i['yn']-i['ys']);c=mu(c,[.05,.035,.06],ss(-.02,.02,y-.08)*(1-ss(.38,.42,y))*(1-ss(.1,.3,i['arm'])));return mu(c,[.04,.03,.02],ss(.5,.8,a)*.5)
SPEC['ichi2']=dict(tg={**U_('female','child','averagemuscle-averageweight'),**LR('eyes/*-eye-scale-incr',.7),'mouth/mouth-scale-horiz-decr':.6},st={},big=1.12,jaw=.9,scale=.62,hres=(640,1184),eye=dict(iris=.62,pupil=.5,ic=[.012,.01,.01],sc=[.5,.46,.38],r=1.),teeth=dict(col=[.5,.44,.3],sharp=.8,len=.09,vl=.4,jt=.03,n=16),
 hair=dict(n=300,len=2.7,vl=.05,face=.52,over=.0,w=.15,line=.62,bangs=1),gown=dict(col=kimono,hem=.7,flare=.03,fold=.12,slv=.9,neck=.3),sk=dict(tone=[.6,.55,.5],vein=0,wr=0,pore=0,lump=0,rib=0,eyek=0,mouk=0,livek=0,aok=.85,tipk=0,fx=porc))
SK[0]=skin
if __name__=='__main__':
    for n in sys.argv[1:]:build(n,SPEC[n])

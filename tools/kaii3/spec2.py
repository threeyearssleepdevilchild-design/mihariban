from spec import *
def crackp(M,q,n,c,h,ro,F):
    c,h,ro=porc(M,q,n,c,h,ro,F);d1,d2=wor(q+(F(2.,3,281)[:,None]-.5)*1.4,.85 if M['part']!='head' else 1.7,187);k=ss(.36,.5,F(.5,3,288)+(.25 if M['part']=='head' else 0)*(q[:,0]>0));cr=(1-ss(0,.035,d2-d1))*k;c=mu(c,[.015,.008,.008],cr);h=h-cr*.06
    # 右の頬が割れ落ちて、中の肉が見える
    if M['part']=='head':
        e=M['eye'][0];d=np.linalg.norm((q-e-np.array([.08,-.18,0]))*[1,.8,.5],axis=1)+.16*(F(2.4,3,289)-.5)+.1*(d1-.5);b=1-ss(.36,.375,d);r=(1-ss(.375,.42,d))*(1-b);m=np.array([.2,.012,.01])*(.4+1.1*F(5.,4,290))[:,None];c=c*(1-b[:,None])+m*b[:,None];c=mu(c,[.75,.7,.6],r*.6);h=h*(1-b)-b*(.1-.09*F(4.,3,291));ro=ro*(1-b)+.14*b
    return c,h,ro
SPEC['hibi2']=dict(tg={**U_('female','young','averagemuscle-minweight'),**LR('eyes/*-eye-scale-incr',.9),**E('eye-left-opened-up',.8),**E('eye-right-opened-up',.8),'mouth/mouth-scale-horiz-decr':.5},st={r'finger[2-5].*':(1.35,.9),r'neck0.':(1.35,.85)},scale=1.06,jaw=.9,eye=dict(iris=.5,pupil=.36,ic=[.05,.02,.012],sc=[.55,.5,.42],r=1.04),teeth=dict(col=[.45,.38,.25],sharp=.6,len=.11,vl=.4,n=16),
 hair=dict(n=330,len=5.4,vl=.05,face=.36,over=.02,w=.15,line=.62),gown=dict(col=kimono,hem=.5,flare=.035,fold=.18,slv=.55,neck=.25),sk=dict(tone=[.6,.55,.5],vein=0,wr=0,pore=0,lump=0,rib=0,eyek=0,mouk=0,livek=0,aok=.85,tipk=0,fx=crackp))
SPEC['naga2']=dict(tg={**U_('female','old'),**LR('eyes/*-eye-scale-incr',1.2),**E('eye-left-opened-up',1.),**E('eye-right-opened-up',1.),'mouth/mouth-scale-horiz-incr':2.2,'head/head-scale-vert-incr':1.2,**LR('cheek/*-cheek-volume-decr',1.),'head/head-fat-decr':1.},st={r'neck0.':(1.2,.7)},scale=1.,hide=lambda v,w:w[:,1]+w[:,2]<.35,jaw=1.0,parts=('head','bits','hair'),
 eye=dict(iris=.26,pupil=.1,ic=[.3,.3,.24],r=1.06),teeth=dict(col=[.32,.24,.12],gap=.1,vl=.35,len=.14,jt=.04,tilt=.12),hair=dict(n=380,len=9.5,up=1,face=.0,over=1.,w=.14,off=.06,stick=0),
 sk=dict(scalp=.95,tone=[.44,.43,.37],vein=1.1,wr=1.4,sore=.3,rib=0,blood=.6,livek=.6,eyek=.95,mouk=.9))
def flayed(M,q,n,c,h,ro,F):
    if M['part']=='head':return c,h,ro
    J=M['J'];y=q[:,1];t=J['neck01'][0][1];arm=M['arm'] if 'arm' in M else 0;k=(1-ss(t-1.6,t-.55,y+.5*(F(1.6,3,301)-.5)))*(abs(q[:,0])<2.0);m=np.array([.26,.02,.016])*(.4+1.1*F(4.,4,302))[:,None];c=c*(1-k[:,None])+m*k[:,None];h=h+k*(F(5.,3,303)-.5)*.09;return c,h,ro*(1-k)+.16*k
SPEC['hara2']=dict(tg={**U_('male','old'),'head/head-fat-decr':1.,**LR('cheek/*-cheek-volume-decr',1.),**E('eye-left-opened-up',.8),**E('eye-right-opened-up',.8)},st={r'(upperarm|lowerarm)0.*':(1.5,.8),r'finger[2-5].*':(1.7,.9),r'neck0.':(1.5,.75)},scale=1.12,jaw=1.15,
 hide=lambda v,w:(w[:,gi['th0']]+w[:,gi['th1']]+w[:,gi['sh0']]+w[:,gi['sh1']]>.02)|((w[:,0]>.5)&(v[:,1]+.5*(fbm(v,1.5,3,7)-.5)*2<HC[0])),
 eye=dict(iris=.3,pupil=.12,ic=[.3,.28,.2],r=1.05),teeth=dict(col=[.3,.22,.1],gap=.2,vl=.4,len=.13,jt=.05,tilt=.2),hair=dict(n=90,len=5.,face=.25,over=.35,w=.12,vl=.4),sk=dict(scalp=.3,tone=[.42,.36,.3],vein=1.2,wr=1.4,sore=.7,rib=1.2,blood=1.,livek=.6,fx=flayed))
HC=[11.6]
def alive(M,q,n,c,h,ro,F):
    return c,h*.6,ro
SPEC['aruki']=dict(tg={**U_('male','young','averagemuscle-averageweight')},st={},jaw=.2,hres=(512,948),eye=dict(iris=.42,pupil=.18,ic=[.06,.03,.018],sc=[.6,.56,.5],r=1.),teeth=None,hair=dict(n=250,seg=8,len=.95,vl=.35,face=.0,over=1.,w=.14,line=.55,off=.05,stick=0,col=[.016,.011,.009]),wear=dict(on=1),
 hide=lambda v,w:(w[:,0]+w[:,gi['th0']]+w[:,gi['th1']]+w[:,gi['sh0']]+w[:,gi['sh1']]+w[:,gi['ua0']]+w[:,gi['ua1']]+w[:,gi['fa0']]*.9+w[:,gi['fa1']]*.9>.86),
 sk=dict(scalp=.9,tone=[.52,.33,.24],live=[.42,.17,.13],livek=.3,vein=.08,wr=.12,pore=.6,lump=.2,rib=0,sore=0,eyek=.18,eyer=.4,mouk=.35,mouc=[.4,.13,.11],tipk=0,fx=alive))
if __name__=='__main__':
    for n in sys.argv[1:]:build(n,SPEC[n])

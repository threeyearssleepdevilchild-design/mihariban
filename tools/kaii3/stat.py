# 置き物（動かない人形・マネキン・着物）と、壁から出てくる顔。頂点の色だけで仕上げる
import sys;sys.path.insert(0,'/tmp/k3')
from spec2 import *
import fast_simplification as fs
sys.path.insert(0,'/tmp/k2')
def pose(tg,st={},rt={},pre=None,big=0):
    V=morph(BS['V'],tg)
    if pre:V=pre(V)
    V=repose(V,st,rt)
    if big:H0=joint(V,'head','head');V=V+(V-H0)*((big-1)*np.clip(W1[:,1]+W1[:,2],0,1)**1.5)[:,None]
    V[:,1]-=V[np.unique(FB)][:,1].min();return V
AR=lambda l,r,fl=0,fr=0:{'upperarm01.L':rot([0,0,1],-l),'upperarm01.R':rot([0,0,1],r),'lowerarm01.L':rot([1,0,0],-fl),'lowerarm01.R':rot([1,0,0],-fr)}
def ctx(V):
    J={b:(joint(V,b,'head'),joint(V,b,'tail')) for b in bones};return dict(V=V,N=vnormals(V,FB),J=J,rng=np.random.default_rng(3),sp={})
def dec(v,f,n):
    v=v.astype('f4');f=f.astype('i4')
    # 継ぎ目の重なった点をまとめる
    q,iv=np.unique(np.round(v,3),axis=0,return_inverse=True);f=iv.reshape(-1)[f];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
    return fs.simplify(q.astype('f4'),f.astype('i4'),target_count=n,agg=6) if len(f)>n else (q,f)
def near(src,col,v):return col[cKDTree(src).query(v)[1]]
def sph(c,r,col,nu=10,nv=7,sc=(1,1,1)):
    th,ph=np.meshgrid(np.linspace(0,np.pi,nv),np.linspace(0,2*np.pi,nu,endpoint=False),indexing='ij');v=np.stack([np.sin(th)*np.cos(ph)*sc[0],np.cos(th)*sc[1],np.sin(th)*np.sin(ph)*sc[2]],-1).reshape(-1,3)*r+c;f=[]
    for i in range(nv-1):
        for j in range(nu):a=i*nu+j;b=i*nu+(j+1)%nu;f+=[[a,b,a+nu],[b,b+nu,a+nu]]
    return v,np.tile(np.array(col,float),(len(v),1)),np.array(f)
def cat(L):
    o=0;V,C,F=[],[],[]
    for v,c,f in L:V.append(v);C.append(c);F.append(f+o);o+=len(v)
    return np.concatenate(V),np.concatenate(C),np.concatenate(F)
def fixwind(v,f,c0=None):
    t=v[f];n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);c=v.mean(0) if c0 is None else c0
    return f if (n*(t.mean(1)-c)).sum()>0 else f[:,::-1]
SC=.1;parts=[]
def put(name,L,s=SC,org=(0,0,0)):
    from mk import save as _s
    v,c,f=cat(L);assert len(v)<65536;parts.append((name,(0,0,0),[('S',(v-np.array(org))*s,c,f)]));print(name,len(f))
def body(V,keep,n,colf):
    f=tri(FB[keep]);u=np.unique(f);mp=np.zeros(NV,int);mp[u]=np.arange(len(u));v,g=dec(V[u],mp[f],n);return v,near(V[u],colf(V[u]),v),fixwind(v,g)
HEAD=W1[FB].mean(1)[:,1]+W1[FB].mean(1)[:,2]
plc=lambda v:np.tile([.42,.36,.3],(len(v),1))*(.82+.36*fbm(v,.9,4,92))[:,None]*(1-.6*ss(.62,.8,fbm(v,.7,4,91)))[:,None]
# --- マネキン 4 つの構え ---
def mannequins():
    tg={**U_('female','young','averagemuscle-minweight'),**E('eye-left-closure',.25),**E('eye-right-closure',.25)}
    for i,rt in enumerate([AR(.5,.5,.1,.1),AR(.45,-1.5,.2,.5),AR(.3,.42,1.3,.2),AR(-.45,-.5,.2,.2)]):
        rt=dict(rt);rt['neck02']=rot([0,0,1],[.1,-.16,.2,.0][i])@rot([0,1,0],[.2,-.3,.0,.35][i])
        V=pose(tg,rt=rt);hd=HEAD>.45;c=ctx(V)
        put(f'mq{i}',[body(V,~hd&~INM,4200,plc)]);put(f'mh{i}',[body(V,hd&~INM,3000,plc)])
        g=gown(c,dict(col=lambda v,t,i:np.ones((len(v),3))*(.5+.6*fbm(v,1.4,4,72))[:,None],hem=4.4,flare=.035,fold=.24,rag=.5,slv=.05,neck=-.15),'x');v,f=dec(g['V'],g['F'],3600);put(f'md{i}',[(v,near(g['V'],g['C'],v),fixwind(v,f))])
# --- 市松人形（顔は磁器、体は着物。着物の色は並べるときに付ける） ---
def dolls():
    tg={**U_('female','child','averagemuscle-averageweight'),**LR('eyes/*-eye-scale-incr',.8),'mouth/mouth-scale-horiz-decr':.8};V=pose(tg,rt=AR(.42,.42,.15,.15),big=1.42);c=ctx(V);J=c['J'];ey=[J['eye.L'][0],J['eye.R'][0]];hd=HEAD>.35;bx=W1[FB].mean(1);hand=sum(bx[:,gi[n]] for n in GN if n[:2]in('ha',)or len(n)==4 and n[1].isdigit())>.4;feet=V[FB].mean(1)[:,1]<.9
    por=lambda v:np.tile([.66,.61,.53],(len(v),1))*(.86+.28*fbm(v,1.2,4,92))[:,None]*(1-.35*ss(.6,.75,fbm(v,1.7,4,89)))[:,None]
    H=J['head'][0];U=np.unique(FB[hd]);top=V[U][:,1].max();zc=H[2]+.05;p=V[U];y0=J['jaw'][1][1]-.05
    # 髪：おかっぱ。頭の外形を少しふくらませ、あごの高さで切りそろえる
    nt,ny=46,16;R=np.zeros((ny,nt));ys=np.linspace(y0,top,ny);pt=np.arctan2(p[:,0],p[:,2]-zc);pr=np.hypot(p[:,0],p[:,2]-zc)
    for a in range(len(U)):
        i=(p[a,1]-y0)/(top-y0)*(ny-1);j=(pt[a]/(2*np.pi)*nt)%nt
        for di in(-1,0,1):
            for dj in(-2,-1,0,1,2):
                k=int(round(i))+di
                if 0<=k<ny:q=(int(round(j))+dj)%nt;R[k,q]=max(R[k,q],pr[a])
    for k in range(ny-2,-1,-1):R[k]=np.maximum(R[k],R[k+1]*.985)
    R=cv2.GaussianBlur(np.concatenate([R]*3,1).astype('f4'),(0,0),1.3)[:,nt:2*nt];th=np.arange(nt)/nt*2*np.pi;brow=ey[0][1]+.3
    hv=[];
    for k in range(ny):
        u=k/(ny-1);r=(R[k]+.14)*(1 if u<.8 else np.sqrt(max(0,1-((u-.8)/.2)**2*.96)));hv.append(np.c_[np.sin(th)*r,np.full(nt,ys[k]+(.13*ss(.6,1,u))),zc+np.cos(th)*r])
    hv=np.array(hv).reshape(-1,3);hf=[]
    for k in range(ny-1):
        for j in range(nt):
            a=th[j]+np.pi/nt;a=(a+np.pi)%(2*np.pi)-np.pi
            if abs(a)<.86 and ys[k]<brow:continue
            A=k*nt+j;B=k*nt+(j+1)%nt;hf+=[[A,B,A+nt],[B,B+nt,A+nt]]
    hf=np.array(hf);hc=np.tile([.012,.01,.01],(len(hv),1));hair_=[(hv,hc,fixwind(hv,hf,H+[0,.4,0]))]
    fz=lambda x,y:V[U][np.argmin(((V[U][:,:2]-[x,y])**2).sum(1)-(V[U][:,2]>H[2])*9)][2]
    face=[]
    for e in ey:face+=[sph(e+[0,0,.03],.185,[.008,.006,.006],12,8,(1.05,.8,.75)),sph(e+[.03,.05,.17],.022,[.8,.78,.7],6,4)]
    m=(J['oris05'][1]+J['oris01'][1])/2;face.append(sph(np.array([0,m[1],fz(0,m[1])-.03]),.13,[.32,.012,.012],12,7,(1,.5,.5)))
    for e in ey:face.append(sph(np.array([e[0],e[1]+.36,fz(e[0],e[1]+.36)-.02]),.17,[.02,.016,.014],10,6,(1,.13,.25)))
    g=gown(c,dict(col=lambda v,t,i:dollcol(v,t,i),hem=.35,flare=.03,fold=.1,rag=.1,slv=.8,neck=.2),'x')
    for nm,a,b in(('dl',520,1000),('dh',4200,7000)):
        v,f=dec(g['V'],g['F'],b);put(nm+'k',[(v,near(g['V'],g['C'],v),fixwind(v,f))],org=(0,0,0))
        if nm=='dl':
            fl=[(q[0],q[1],q[2]) for q in face];v0,f0=dec(hair_[0][0],hair_[0][2],460);hr_=[(v0,np.tile([.012,.01,.01],(len(v0),1)),fixwind(v0,f0,H+[0,.4,0]))]
        put(nm+'b',[body(V,(hd|hand|feet)&~INM,a,por)]+(hr_ if nm=='dl' else hair_)+fl)
def dollcol(v,t,i):
    a=fbm(v,.8,3,75);c=np.ones((len(v),3))*(.55+.7*fbm(v,2.2,4,72))[:,None];d1,_=wor(v,.95,76);c=mu(c,[2.2,1.9,1.4],(1-ss(.2,.27,d1))*.7);c=np.minimum(c,1);y=(v[:,1]-i['ys'])/(i['yn']-i['ys']);ob=ss(-.02,.02,y-.02)*(1-ss(.42,.46,y))*(1-ss(.1,.3,i['arm']));return mu(c,[.24,.2,.13],ob)
# --- 衣紋掛けの着物：中身がない ---
def kim():
    V=pose(U_('female','young','averagemuscle-minweight'),st={r'(upperarm|lowerarm)0.*':(1.05,2.1)},rt=AR(-.02,-.02,0,0));g=gown(ctx(V),dict(col=lambda v,t,i:np.ones((len(v),3))*(.5+.6*fbm(v,1.4,4,72))[:,None]*(1-.6*(1-ss(0,4,v[:,1]))[:,None]),hem=.3,flare=.05,fold=.3,rag=1.6,slv=.9,neck=.1),'x');v,f=dec(g['V'],g['F'],7000);put('kim',[(v,near(g['V'],g['C'],v),fixwind(v,f))])
# --- 頭だけ ---
def headonly():
    sp=SPEC['shitai'];V=pose(sp['tg']);v,c,f=body(V,(HEAD>.6)&~INM,5000,lambda v:np.tile([.4,.45,.42],(len(v),1))*(.6+.7*fbm(v,1.6,4,5))[:,None]);J=ctx(V)['J'];e=[J['eye.L'][0],J['eye.R'][0]];cc=c.copy()
    for q in e:k=1-ss(.2,.45,np.linalg.norm(v-q-[0,0,.1],axis=1));cc=mu(cc,[.02,.015,.02],k*.9)
    put('hd',[(v,cc,f)]+[sph(q,.14,[.6,.6,.55]) for q in e],org=J['head'][0])
# --- 壁の向こうから押しつける顔と手。布のように張った面を、形に沿って押し出す ---
def relief():
    W_,H_,st=1.9,2.1,.0068;nx,ny=int(W_/st),int(H_/st);D=np.full((ny,nx),0,'f4')
    SK=[];EY=[]
    def ras(v,f,col=None):
        v0,f0=v,f
        # v:(x,y,z)[m]。z が手前。z バッファ
        uv=np.c_[(v[:,0]+W_/2)/W_,1-(v[:,1])/H_].astype('f4');t=v[f];n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);f=f[n[:,2]>0];o=np.argsort(v[f][:,:,2].mean(1));f=f[o];img=np.zeros((ny,nx,1),'f4');m=np.zeros((ny,nx),'u1');u2=np.c_[uv[:,0],1-(1-uv[:,1])];L.rast(P_(np.ascontiguousarray(np.c_[uv[:,0],1-uv[:,1]],'f4')),P_(np.ascontiguousarray(v[:,2:3],'f4')),1,np.ascontiguousarray(f,'i4').ctypes.data_as(ctypes.c_void_p),len(f),nx,ny,P_(img),m.ctypes.data_as(ctypes.c_void_p));D[:]=np.maximum(D,np.where(m>0,img[...,0],0));u=np.unique(f0);mp=np.zeros(len(v0),int);mp[u]=np.arange(len(u));g=mp[f0];vv=v0[u];g=g[vv[g][:,:,2].max(1)>-.02];SK.append((vv,None,g))
    sp=SPEC['hito'];F3=tri(FB[~INM])
    def face(cx,cy,z,s,rz,jaw,tg):
        V=morph(BS['V'],{**tg,**E('mouth-open',jaw)});e=joint(V,'eye.L','head');H=np.array([0,e[1]-.2,0]);v=(V-H)*.1*s;fc=F3[(HEAD[~INM][np.r_[np.arange(len(FB[~INM]))]*1]>.3).repeat(1)[np.tile(np.arange(len(FB[~INM])),2)]];zm=v[np.unique(fc)][:,2].max();c,s_=np.cos(rz),np.sin(rz);x,y=v[:,0]*c-v[:,1]*s_,v[:,0]*s_+v[:,1]*c;ras(np.c_[x+cx,y+cy,v[:,2]-zm+z],fc);er=[joint(V,'eye.'+q,'head') for q in'LR'];[EY.append((((q-H)[0]*c-(q-H)[1]*s_)*.1*s+cx,((q-H)[0]*s_+(q-H)[1]*c)*.1*s+cy,(q-H)[2]*.1*s-zm+z,.0145*s)) for q in er]
    def hand(cx,cy,z,s,rz,mir):
        V=repose(morph(BS['V'],U_('female','old')),{r'finger[2-5].*':(1.35,.95)},{r'finger[2-5]-1.L':rot([0,0,1],.12),r'finger[2-5]-2.L':rot([0,0,1],.18)});w=joint(V,'wrist.L','head');m3=joint(V,'finger3-1.L','head');d=nrm(m3-w);a=joint(V,'finger2-1.L','head')-joint(V,'finger5-1.L','head');n=nrm(np.cross(d,a));
        if np.dot(n,joint(V,'finger3-3.L','tail')-m3)<0:n=-n
        x=np.cross(d,n);h=sum(W1[:,gi[k]] for k in GN if k=='ha1' or(len(k)==4 and k[1]=='1'))+W1[:,gi['fa1']]*.6;fc=F3[h[F3].mean(1)>.3];v=np.c_[(V-w)@x,(V-w)@d,(V-w)@n]*.1*s
        if mir:v[:,0]*=-1;fc=fc[:,::-1]
        t=v[fc];nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
        if (nn[:,2]*(t[:,:,2].mean(1)-np.median(v[fc][:,:,2]))).sum()<0:fc=fc[:,::-1]
        zm=np.percentile(v[np.unique(fc)][:,2],97);c,s_=np.cos(rz),np.sin(rz);ras(np.c_[v[:,0]*c-v[:,1]*s_+cx,v[:,0]*s_+v[:,1]*c+cy,v[:,2]-zm+z],fc)
    old={**U_('male','old'),**LR('cheek/*-cheek-volume-decr',1.)};yo={**U_('female','old')}
    face(0,1.42,.36,1.75,.12,1.4,old);hand(-.42,1.42,.36,1.35,.25,0);hand(.4,1.18,.38,1.35,-.35,1);face(.4,.66,.24,1.3,-.5,1.2,yo);hand(-.3,.78,.27,1.2,.7,0);hand(-.62,1.0,.2,1.15,.1,1);hand(.12,.95,.24,1.1,.0,0)
    D=cv2.GaussianBlur(D,(0,0),1.0);D0=D;D=np.minimum(D*.62,.16);h=np.zeros_like(D);k=np.array([[0,.25,0],[.25,0,.25],[0,.25,0]],'f4')
    # 濡れた紙が張りつくように、ゆるい傾きで裾を引く
    def cone(h,sl,it):
        h=h.copy()
        for _ in range(it):
            for dy,dx,w in((0,1,1),(0,-1,1),(1,0,1),(-1,0,1),(1,1,1.414),(-1,-1,1.414),(1,-1,1.414),(-1,1,1.414)):
                m=np.roll(h,(dy,dx),(0,1))-sl*st*w
                h=np.maximum(h,m)
        return h
    h=np.maximum(cone(D,1.5,34),cv2.GaussianBlur(cone(cv2.GaussianBlur(D,(0,0),5)*.72,.62,60),(0,0),9)*.9);h[:3]=h[-3:]=0;h[:,:3]=h[:,-3:]=0;h=cv2.GaussianBlur(np.maximum(h,0),(0,0),1.3)
    yy,xx=np.mgrid[0:ny,0:nx];X=(xx+.5)*st-W_/2;Y=H_-(yy+.5)*st;P3=np.stack([X,Y,h],-1).reshape(-1,3);
    wr=(fbm(P3*np.array([14,14,4]),1.,4,3,1).reshape(ny,nx)-.6)*.012*ss(.02,.12,h);h=h+wr;v=np.stack([X,Y,h],-1).reshape(-1,3).astype('f4');q=lambda i,j:(i*nx+j);i,j=np.mgrid[0:ny-1,0:nx-1];a,b,c,d=q(i,j),q(i,j+1),q(i+1,j),q(i+1,j+1);f=np.r_[np.stack([a,c,b],-1).reshape(-1,3),np.stack([b,c,d],-1).reshape(-1,3)].astype('i4')
    f=f[v[f][:,:,2].max(1)>.004];u=np.unique(f);mp=np.zeros(len(v),int);mp[u]=np.arange(len(u));v,f=fs.simplify(v[u],mp[f].astype('i4'),target_count=26000,agg=4)
    sm=cv2.GaussianBlur(h,(0,0),7);ao_=np.clip(1-(sm-h)*9,.25,1.25);ii=np.clip(((H_-v[:,1])/st).astype(int),0,ny-1);jj=np.clip(((v[:,0]+W_/2)/st).astype(int),0,nx-1);c=np.ones((len(v),3))*(ao_[ii,jj]*.62)[:,None]
    
    L_=[]
    for vv,_,g in SK:
        z=vv[:,2];cc=np.tile([.40,.37,.32],(len(vv),1))*(.55+.8*fbm(vv*10,1.3,4,5))[:,None];cc=mu(cc,[.13,.05,.055],ss(.5,.72,fbm(vv*10,.8,4,1))*.6);cc=mu(cc,[.2,.17,.12],(1-ss(.0,.12,z))*.85);d1,d2=wor(vv*10,.9,7);cc=mu(cc,[.03,.02,.02],(1-ss(0,.04,d2-d1))*.7);vv,g=dec(vv,g,5200 if len(g)>6000 else 2600);src=[q for q in SK if 1];L_.append((vv,None,g,cc,_))
    L2=[]
    for (vv,_,g,cc,_2),(v0,_3,g0) in zip(L_,SK):L2.append((vv,near(v0,cc,vv),g))
    for cx,cy,z,r in EY:L2.append(sph(np.array([cx,cy,z]),r,[.5,.46,.38],16,12))
    sv,sc_,sf=cat(L2);import mk;mk.save('out/kabe2.bin',[('body',(0,0,0),[('PAPER',v,c,f),('SKIN',sv,sc_,sf)])],dict(h=[]));print('skin',len(sf));cv2.imwrite('rel.png',(h/h.max()*255).astype('u1'))
if __name__=='__main__':
    import os
    if 'st' in sys.argv:
        mannequins();dolls();kim();headonly();import mk;mk.save('out/stat.bin',parts,{})
    if 'kabe' in sys.argv:relief()

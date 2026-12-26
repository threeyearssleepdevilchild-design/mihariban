from hb import *
import time
IDX=lambda pat:[bi[b] for b in bones if re.fullmatch(pat,b)]
wsum=lambda pat:W0[:,IDX(pat)].sum(1)
def tri(F):return np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]])
SK=[None]
# 口の内側の面（手の指の UV と近いので、骨の重みでも分ける）
INM=(BS['T'][TB].mean(1)[:,0]>.74)&(BS['T'][TB].mean(1)[:,1]<.14)&((W1[:,1]+W1[:,2])[FB].mean(1)>.5)
def pack(V,N,UV,W,C,F,mat):
    k=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,k,1);w/=np.maximum(w.sum(1,keepdims=True),1e-6)
    wi=np.round(w*255).astype(int);wi[:,0]+=255-wi.sum(1)
    return dict(mat=mat,V=V,N=N,UV=UV,J=k.astype('u1'),W=wi.astype('u1'),C=C,F=F.astype('u4'))
def split(V,N,W,Fv,Ft,T):
    key=Fv.astype('i8').ravel()*100000+Ft.ravel();u,ix,iv=np.unique(key,return_index=True,return_inverse=True)
    v=Fv.ravel()[ix];t=Ft.ravel()[ix];return V[v],N[v],T[t],W[v],iv.reshape(Fv.shape),v
def merge(ms):
    o={k:np.concatenate([m[k] for m in ms]) for k in('V','N','UV','J','W','C')};c=0;f=[]
    for m in ms:f.append(m['F']+c);c+=len(m['V'])
    o['F']=np.concatenate(f);o['mat']=ms[0]['mat'];return o
def ao(V,N,occV,occF,n=96,dist=6.):
    m=trimesh.Trimesh(occV,occF,process=False);R=trimesh.ray.ray_pyembree.RayMeshIntersector(m) if hasattr(trimesh.ray,'ray_pyembree') else m.ray
    rng=np.random.default_rng(1);acc=np.zeros(len(V))
    for i in range(n):
        d=nrm(N+nrm(rng.normal(size=N.shape))*.999);o=V+N*.03
        hit=R.intersects_first(o,d);t=np.ones(len(V))
        acc+=(hit<0)
    return acc/n
UVH=(.632,1.004,.140,.832) # 頭の島（u0,u1,v0,v1）
def build(name,sp):
    t0=time.time();rng=np.random.default_rng(sp.get('seed',3))
    V=morph(BS['V'],sp['tg'])
    if 'pre' in sp:V=sp['pre'](V)
    V=repose(V,sp.get('st',{}),sp.get('rt',{}))
    if 'post' in sp:V=sp['post'](V)
    # 口の内側が、こけた頬を突き抜けないように細くする
    im_=np.setdiff1d(np.unique(FB[INM]),np.unique(FB[~INM]));V[im_,0]*=1-.45*ss(.16,.4,abs(V[im_,0]))
    if sp.get('big'):
        H0=joint(V,'head','head');V=V+(V-H0)*((sp['big']-1)*np.clip(W1[:,1]+W1[:,2],0,1)**1.5)[:,None]
    V[:,1]-=V[FB.max() and np.unique(FB)][:,1].min();sc=sp.get('scale',1.)*.1
    J={b:(joint(V,b,'head'),joint(V,b,'tail')) for b in bones}
    N=np.zeros_like(V);N[:]=[0,0,1];nb=vnormals(V,FB);N=nb
    # --- 骨 ---
    rest={};H=J['head'][0]
    hip=(J['upperleg01.L'][0]+J['upperleg01.R'][0])/2;o_=np.array([0,hip[1],H[2]])
    rest['body']=(o_,np.eye(3));rest['head']=(H,np.eye(3));rest['jaw']=(J['jaw'][0],np.eye(3))
    def fr(a,b,z):
        d=nrm(b-a);x=nrm(np.cross(d,z));return np.stack([x,d,np.cross(x,d)],1)
    D={}
    for i,s in((0,'R'),(1,'L')):
        S=J['upperarm01.'+s][0];E=J['lowerarm01.'+s][0];Wr=J['wrist.'+s][0];K=J['lowerleg01.'+s][0];A=J['foot.'+s][0];Hp=J['upperleg01.'+s][0]
        m3=J['finger3-1.'+s][0];p=np.cross(m3-Wr,J['finger2-1.'+s][0]-J['finger5-1.'+s][0])*(1 if s=='L' else -1)
        p=nrm(p);
        if np.dot(p,J['finger3-3.'+s][1]-m3)<0:p=-p
        fw=np.array([0,0,1.])
        rest[f'ua{i}']=(S,fr(S,E,p));rest[f'fa{i}']=(E,fr(E,Wr,p));rest[f'ha{i}']=(Wr,fr(Wr,m3,p));rest[f'th{i}']=(Hp,fr(Hp,K,fw));rest[f'sh{i}']=(K,fr(K,A,fw))
        for f in range(1,6):
            a,b=J[f'finger{f}-1.{s}'][0],J[f'finger{f}-2.{s}'][0];c=J[f'finger{f}-3.{s}'][1];rest[f'f{i}{f}a']=(a,fr(a,b,p));rest[f'f{i}{f}b']=(b,fr(b,c,p))
        D.update(u=np.linalg.norm(E-S)*sc,f=np.linalg.norm(Wr-E)*sc,t=np.linalg.norm(K-Hp)*sc,s=np.linalg.norm(A-K)*sc)
        if i:D.update(by=o_[1]*sc,nk=(H-o_)[1]*sc,sh=list((S-o_)*sc),px=Hp[0]*sc,hz=(Hp-o_)[2]*sc,an=A[1]*sc,hc=(J['eye.L'][0]-H)[1]*sc,fd=(V[np.unique(FB)][:,2][W1[np.unique(FB),1]>.5].max()-H[2])*sc)
    rl=[]
    for n,p in zip(GN,GP):
        P,R=rest[n]
        if p>=0:q,Q=rest[GN[p]];P2=Q.T@(P-q);R2=Q.T@R
        else:P2,R2=P,R
        from scipy.spatial.transform import Rotation as RR
        rl.append([n,p,[round(float(x)*sc,5) for x in P2],[round(float(x),5) for x in RR.from_matrix(R2).as_quat()],[round(float(x)*sc,5) for x in P],[round(float(x),5) for x in RR.from_matrix(R).as_quat()]])
    # --- 目・歯・舌 ---
    bits=[];occ=[(V,tri(FB))]
    def add(v,f,c,w):
        v=np.asarray(v,float);f=np.asarray(f);t=v[f];n=np.zeros_like(v);a=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
        for k in range(3):np.add.at(n,f[:,k],a)
        W=np.zeros((len(v),len(GN)),'f4');W[:,gi[w]]=1;bits.append(pack(v,nrm(n),np.zeros((len(v),2)),W,np.asarray(c,float),f,'bits'))
    ctx=dict(V=V,N=N,J=J,add=add,rng=rng,sp=sp)
    if sp.get('eye'):eyes(ctx,sp['eye'])
    if sp.get('teeth'):teeth(ctx,sp['teeth'])
    if sp.get('tongue',1):
        F=BS['f_helper-tongue'];u=np.unique(F);mp=np.zeros(NV,int);mp[u]=np.arange(len(u));c=np.tile([.25,.05,.045],(len(u),1));add(V[u],mp[tri(F)],c,'jaw')
    if 'extra' in sp:sp['extra'](ctx)
    # --- 皮膚 ---
    hide=sp.get('hide');keep=np.ones(len(FB),bool)
    Tn=BS['T'].copy();cen=Tn[TB].mean(1);hd=(cen[:,0]>.63)&(cen[:,1]>.139)
    A=ao(V,N,V,tri(FB[~INM]),sp.get('aon',64));A=np.clip(A*1.12,0,1)
    # 口の中は暗く
    mesh=[]
    jw=dict(eye=[J['eye.L'][0],J['eye.R'][0]],mouth=(J['oris05'][1]+J['oris01'][1])/2 if 'oris05' in J else J['jaw'][1])
    U=np.unique(FB);mz=V[BS['f_helper-upper-teeth']].reshape(-1,3);lz=V[BS['f_helper-lower-teeth']].reshape(-1,3);mth=np.array([0,(mz[:,1].min()+lz[:,1].max())/2,max(mz[:,2].max(),lz[:,2].max())+.1])
    inm=INM
    aoc=A
    for part,sel,(u0,u1,v0,v1),(Wt,Ht)in(('head',hd,UVH,sp.get('hres',(896,1664))),('body',~hd,(0,1,0,1),(1024,1024))):
        Tt=(Tn-[u0,v0])/[u1-u0,v1-v0]
        v,n,uv,w,f,ix=split(V,N,W1,FB[sel],TB[sel],Tt)
        F3=tri(f);ch=np.c_[v,n,A[ix],W1[ix][:,[gi['head']]],sum(W1[ix][:,gi[g]] for g in GN if g[0]=='f' and g[1]in'01')[:,None] if 1 else 0,sum(W1[ix][:,gi['ha%d'%i]] for i in(0,1))[:,None],(W0[ix][:,IDX('(foot|toe).*')].sum(1))[:,None]].astype('f4')
        inmask=np.zeros(NV);inmask[np.unique(FB[inm])]=1;ch=np.c_[ch,inmask[ix]].astype('f4')
        K=ch.shape[1];img=np.zeros((Ht,Wt,K),'f4');m=np.zeros((Ht,Wt),'u1')
        L.rast(P_(np.ascontiguousarray(uv,'f4')),P_(np.ascontiguousarray(ch)),K,np.ascontiguousarray(F3,'i4').ctypes.data_as(ctypes.c_void_p),len(F3),Wt,Ht,P_(img),m.ctypes.data_as(ctypes.c_void_p))
        P=img[...,:3];Nn=nrm(img[...,3:6]);M=dict(ao=img[...,6],head=img[...,7],fin=img[...,8],hand=img[...,9],foot=img[...,10],inm=img[...,11],P=P,N=Nn,part=part,mouth=mth,eye=jw['eye'],J=J,m=m>0,V=V)
        col,h,ro=sp.get('skin',SK[0])(M,sp)
        # 高さ → 法線
        dPu=np.gradient(P,axis=1);dPv=-np.gradient(P,axis=0);g11=(dPu**2).sum(-1);g22=(dPv**2).sum(-1);lu=1/np.sqrt(np.maximum(g11,1e-8));lv=1/np.sqrt(np.maximum(g22,1e-8))
        hu=np.gradient(h,axis=1);hv=-np.gradient(h,axis=0);
        # 継ぎ目では差分を使わない
        bad=cv2.dilate((1-m),np.ones((5,5),'u1'))>0
        M_=np.maximum(lu*Wt/Wt,lv*Ht/Ht) # 画素あたり
        # three.js は uv 単位の勾配を大きい方で割って正規化する
        gu,gv=lu*1.0/Wt,lv*1.0/Ht;mm=np.maximum(gu,gv)
        nx=-hu*Wt*mm;ny=-hv*Ht*mm
        nx[bad]=0;ny[bad]=0;nx=np.clip(nx,-1.6,1.6);ny=np.clip(ny,-1.6,1.6);nr=nrm(np.dstack([nx,ny,np.ones_like(nx)]))
        def pad(a):
            mk=m.copy();a=a.copy()
            for _ in range(3):
                k=np.ones((3,3),'f4');ws=cv2.filter2D(mk.astype('f4'),-1,k);b=cv2.filter2D(a*mk[...,None],-1,k)/np.maximum(ws,1)[...,None];q=(mk==0)&(ws>0);a[q]=b[q];mk[q]=1
            # 残りは平均色
            a[mk==0]=a[m>0].mean(0);return a
        col=pad(np.clip(col,0,1).astype('f4'));nr=pad(nr.astype('f4'));ro=pad(np.dstack([ro]*3).astype('f4'))[...,0]
        # 法線の z は復元できるので、B に粗さを入れて 1 枚にまとめる
        nim=np.dstack([ro,nr[...,1]*.5+.5,nr[...,0]*.5+.5]);sr=lambda c:np.where(c<=.0031308,12.92*c,1.055*np.power(np.maximum(c,1e-6),1/2.4)-.055)
        cv2.imwrite(f'out/{name}_{part}_c.webp',(sr(col)[...,::-1]*255).round().astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,86]);cv2.imwrite(f'out/{name}_{part}_n.webp',(np.clip(nim,0,1)*255).round().astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,84])
        if hide is not None:
            fc=f;kp=~hide(v[f].mean(1),w[f].mean(1));F3=tri(f[kp])
        pk=pack(v,n,uv,w,np.ones((len(v),3)),F3,part)
        if part=='head' and sp.get('ears'):pk=merge([pk]+earcopy(V,N,A,v,n,uv,w,F3,ix,sp['ears'],J,morph(BS['V'],{k:x for k,x in sp['tg'].items() if not k.startswith('ears')})))
        mesh.append(pk)
    if bits:mesh.append(merge(bits))
    if sp.get('gown'):mesh.append(gown(ctx,sp['gown'],name))
    if sp.get('wear'):mesh+=wear(ctx,sp['wear'])
    if sp.get('hair'):mesh.append(hair(ctx,sp['hair']))
    if sp.get('parts'):mesh=[m for m in mesh if m['mat'] in sp['parts']]
    save('out/'+name+'.hb',mesh,rl,D,sc,sp);print(name,round(time.time()-t0,1),'s',{m['mat']:len(m['F']) for m in mesh},{k:np.round(v,3).tolist() for k,v in D.items()})
def save(fn,ms,rl,D,sc,sp):
    blob=b'';hd=[]
    def put(a):
        nonlocal blob
        o=len(blob);blob+=a.tobytes();blob+=b'\0'*(-len(blob)%4);return o
    for m in ms:
        u=np.unique(m['F']);mp=np.zeros(len(m['V']),int);mp[u]=np.arange(len(u));F=mp[m['F']];q={k:m[k][u] for k in('V','N','UV','J','W','C')}
        assert len(u)<65536;p=np.round(q['V']*sc*10000).astype('<i2');h=dict(m=m['mat'],n=len(u),i=int(F.size),p=put(p),N=put(np.round(np.c_[q['N'],np.zeros(len(u))]*127).astype('i1')),j=put(q['J']),w=put(q['W']),f=put(F.astype('<u2')))
        if m['mat']in('bits','hair','cloth','jack','pants','shoes'):h['c']=put(np.c_[np.round(np.sqrt(np.clip(q['C'],0,1))*255),np.full(len(u),255)].astype('u1'))
        if m['mat']!='bits':h['u']=put(np.round(np.clip(q['UV'],0,1)*65535).astype('<u2'))
        hd.append(h)
    h=json.dumps(dict(p=hd,b=rl,d={k:np.round(v,4).tolist() for k,v in D.items()},j=sp.get('jaw',.5)),separators=(',',':')).encode();h+=b' '*(-(len(h)+4)%4);open(fn,'wb').write(struct.pack('<I',len(h))+h+blob);print(fn,len(h)+len(blob))
# ===== 目 =====
def eyes(c,o):
    V=c['V']
    for s,k in((-1,'r'),(1,'l')):
        if s in o.get('skip',()):continue
        E=V[BS['f_helper-%s-eye'%k]].reshape(-1,3);lo,hi=E.min(0),E.max(0);C=(lo+hi)/2;R=max(hi-lo)/2*o.get('r',1.);C=C-[0,0,R-max(hi-lo)/2]+np.array(o.get('off',[0,0,0]))*[s,1,1]
        nu,nv=40,30;th=np.linspace(0,np.pi,nv);ph=np.linspace(0,2*np.pi,nu,endpoint=False);g=[]
        d=nrm(np.array([o.get('look',[0,0])[0]*1.,o.get('look',[0,0])[1],1.])+(np.array(o['dv'][0 if s<0 else 1]) if 'dv'in o else 0));x=nrm(np.cross([0,1,0],d));y=np.cross(d,x)
        th=np.r_[np.linspace(0,.62,17),np.linspace(.7,np.pi,nv-17)];ct=th[:,None];
        P=np.sin(ct)[...,None]*(np.cos(ph)[None,:,None]*x+np.sin(ph)[None,:,None]*y)+np.cos(ct)[...,None]*d
        bul=1+.06*np.clip(1-ct/.5,0,1)**.7;v=(P*bul[...,None]*R+C).reshape(-1,3);T=np.repeat(th,nu);A=np.tile(ph,nv)
        ir,pu=o.get('iris',.5),o.get('pupil',.2);n1=fbm(np.c_[np.cos(A)*6,np.sin(A)*6,T*3],1.5,3,5);ic=np.array(o.get('ic',[.05,.03,.02]));col=np.tile(np.array(o.get('sc',[.5,.44,.36])),(len(v),1))*(.75+.5*n1)[:,None]
        vein=ss(.62,.8,fbm(np.c_[np.cos(A)*5,np.sin(A)*5,T*1.2],2.2,3,8,1))*ss(ir,1.2,T);col=col*(1-vein[:,None]*.7)+np.array([.3,.02,.015])*vein[:,None]*.7
        red=ss(.6,1.4,T);col=col*(1-red[:,None]*.6)+np.array([.32,.06,.045])*red[:,None]*.6
        iw=1-ss(ir-.05,ir+.05,T);col=col*(1-iw[:,None])+(ic*(.6+1.2*n1)[:,None]*(1-.6*ss(ir-.16,ir,T))[:,None])*iw[:,None];pw=1-ss(pu-.03,pu+.03,T);col=col*(1-pw[:,None])+np.array(o.get('pc',[.003,.003,.003]))*pw[:,None]
        f=[]
        for i in range(nv-1):
            for j in range(nu):a=i*nu+j;b=i*nu+(j+1)%nu;f+=[[a,a+nu,b],[b,a+nu,b+nu]]
        c['add'](v,f,col,'head')
# ===== 歯。1本ずつ =====
def teeth(c,o):
    V,rng=c['V'],c['rng']
    for up,k,b in((1,'helper-upper-teeth','head'),(0,'helper-lower-teeth','jaw')):
        E=V[BS['f_'+k]].reshape(-1,3);lo,hi=E.min(0),E.max(0);hx=(hi[0]-lo[0])/2*o.get('wx',1.);z1=hi[2]+o.get('dz',0);z0=lo[2];fr=E[E[:,2]>z1-.12-o.get('dz',0)];ybite=(fr[:,1].min() if up else fr[:,1].max())+o.get('dy',[0,0])[1-up]
        n=o.get('n',14);L0=o.get('len',.1)*(1 if up else .9);tw=o.get('col',[.42,.33,.17]);dk=o.get('dark',.5);th=np.linspace(-1.32,1.32,n)
        lim=radlim(c,ybite,z0-.35)
        for i,t in enumerate(th):
            if rng.random()<o.get('gap',0):continue
            t=t+rng.normal()*o.get('jt',.02);x,z=lim(np.sin(t)*hx,z0+(z1-z0)*np.cos(t));nx=nrm(np.array([np.sin(t)*(z1-z0),0,np.cos(t)*hx]));tx=np.array([nx[2],0,-nx[0]]);cc=o.get('curve',0)*(x/hx)**2
            wd=(hx*1.32*2/n*.55)*(1.12 if abs(i-(n-1)/2)<1 else 1)*o.get('fat',1)*(1+rng.normal()*o.get('vw',.05));ln=L0*(1+rng.normal()*o.get('vl',.08))*(1.25 if abs(abs(i-(n-1)/2)-2.5)<.6 and up else 1);dp=wd*.8
            nu,nv=10,8;vv=[];co=[];q=rng.normal(size=3)*o.get('tilt',.06);R=rot([1,0,0],q[0])@rot([0,0,1],q[2])
            for a in range(nv):
                s=a/(nv-1);prof=(1-.42*(1-s)**1.6)*(1-(max(0,s-.8)/.2)**3*.55)*(1-o.get('sharp',0)*s**1.5)
                for d in range(nu):
                    g=2*np.pi*d/nu;cx,cz=np.cos(g),np.sin(g);e=.6;sx=np.sign(cx)*abs(cx)**e;sz=np.sign(cz)*abs(cz)**e
                    p=np.array([sx*wd*prof,-s*ln,sz*dp*.5*prof*(1-.35*s)]);p=R@p;p=p[0]*tx+p[2]*nx+np.array([0,p[1] if up else -p[1],0]);vv.append(p+[x,(ybite+ln if up else ybite-ln)+cc,z]);rt=(1-s)
                    base=np.array(tw)*(1+.25*rng.normal()*.5);co.append(base*(1-dk*rt**1.4)*(.75+.25*max(0,np.sin(g)))*np.array([1,1-.25*rt,1-.5*rt]))
            fc=[]
            for a in range(nv-1):
                for d in range(nu):
                    A=a*nu+d;B=a*nu+(d+1)%nu;fc+=[[A,A+nu,B],[B,A+nu,B+nu]]
            vv.append(np.mean(vv[-nu:],0));co.append(co[-1]);fc+=[[ (nv-1)*nu+d,len(vv)-1,(nv-1)*nu+(d+1)%nu] for d in range(nu)]
            fc=np.array(fc);vv=np.array(vv)
            # 外向きにそろえる
            ce=vv.mean(0);tt=vv[fc];sg=np.einsum('ij,ij->i',np.cross(tt[:,1]-tt[:,0],tt[:,2]-tt[:,0]),tt.mean(1)-ce).sum()
            if sg<0:fc=fc[:,::-1]
            c['add'](vv,fc,co,b)
        # 歯ぐき
        m=44;pr=10;vv=[];co=[]
        for i in range(m):
            t=-1.36+2.72*i/(m-1);x,z=lim(np.sin(t)*hx,z0+(z1-z0)*np.cos(t),.05);nx=nrm(np.array([np.sin(t)*(z1-z0),0,np.cos(t)*hx]));cc=o.get('curve',0)*(x/hx)**2;bump=.5+.5*np.cos(t/2.64*2*np.pi*n)
            for j in range(pr):
                g=2*np.pi*j/pr;ry,rz=L0*(.55+.12*bump),L0*.42;p=np.array([0,np.sin(g)*ry,0])+nx*np.cos(g)*rz;vv.append(p+[x,(ybite+L0*1.22 if up else ybite-L0*1.22)+cc,z-.012]);w=rng.random();co.append(np.array([.2,.035,.035])*(.6+.6*w))
        fc=[]
        for i in range(m-1):
            for j in range(pr):A=i*pr+j;B=i*pr+(j+1)%pr;fc+=[[A,B,A+pr],[B,B+pr,A+pr]]
        vv=np.array(vv);fc=np.array(fc);tt=vv[fc];cg=np.repeat(vv.reshape(m,pr,3).mean(1),pr,0);sg=np.einsum('ij,ij->i',np.cross(tt[:,1]-tt[:,0],tt[:,2]-tt[:,0]),tt.mean(1)-cg[fc[:,0]]).sum()
        if sg<0:fc=fc[:,::-1]
        c['add'](vv,fc,co,b)
# ===== 髪。細い帯を頭皮から垂らす =====
def hair(c,o):
    V,N,J,rng=c['V'],c['N'],c['J'],c['rng'];H=J['head'][0];ey=J['eye.L'][0];U=np.unique(FB);top=V[U][W1[U,1]>.8][:,1].max();hh=top-ey[1]
    r=W1[:,1]>.8;X=(V-[0,ey[1],H[2]]);zf=V[U][W1[U,1]>.8][:,2].max()-H[2];line=o.get('line',.55)
    scalp=np.where(r&((X[:,1]>hh*line)|(X[:,2]<-.05*zf)&(X[:,1]>-.35*hh))&(X[:,1]>hh*(line-1.2*np.clip(.35-X[:,2]/zf,0,1)))&(N[:,1]>-.3))[0];scalp=scalp[np.isin(scalp,U)]
    # 面積で均等に
    F=tri(FB);F=F[np.isin(F,scalp).all(1)];ar=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1);n=o.get('n',260);pick=rng.choice(len(F),n,p=ar/ar.sum());bc=rng.dirichlet([1,1,1],n);R0=(V[F[pick]]*bc[...,None]).sum(1);N0=nrm((N[F[pick]]*bc[...,None]).sum(1))
    bad=np.full(n,False);kt=cKDTree(V[U]);Vu,Nu=V[U],N[U];seg=o.get('seg',13);Ln=o.get('len',7.);vs=[];uv=[];cs=[];ws=[];fs=[];nn=[]
    part_=o.get('part',.0)
    for i in range(n):
        p=R0[i].copy();L_=Ln*(1+rng.normal()*o.get('vl',.16));st=L_/seg;d=nrm(N0[i]*.7+[np.sign(p[0]-part_)*.5,.1,.15*rng.normal()]);w=o.get('w',.17)*(.6+.8*rng.random());cl=rng.integers(1000);u0=rng.integers(4)/4;P=[p-N0[i]*.03]
        side=np.sign(p[0]-part_) or 1;face=o.get('face',.35)
        for k in range(seg):
            g=np.array([0,-1. if not o.get('up') else 1.,0.]);sw=(fbm(np.array([[p[0]*.9+cl*0,p[1]*.35,p[2]*.9]]),1.,2,4)[0]-.5);d=nrm(d*(.62 if k<3 else .5)+g*(.55 if k<2 else .9)+np.array([sw*.5,0,(fbm(np.array([[p[0],p[1]*.4,p[2]]]),1.,2,9)[0]-.5)*.5]))
            p=p+d*st
            for _ in range(3):
                dd,ix=kt.query(p,k=4);q=(Vu[ix]).mean(0);m=nrm(Nu[ix].mean(0));e=np.dot(p-q,m);off=o.get('off',.1)+.05*rng.random()
                if dd[0]<1.4 and e<off:p=p+m*(off-e)
            # 顔の前を空ける
            f=p-[0,ey[1],H[2]]
            if f[2]>zf*.35 and p[1]<ey[1]+hh*.6 and abs(p[0])<face*(1+.2*rng.random()) and rng.random()>o.get('over',.1):
                p[0]=side*face*(1+.25*rng.random())
            P.append(p.copy())
        P=np.array(P);tg=nrm(np.gradient(P,axis=0));out=nrm(P-np.c_[np.zeros(len(P)),P[:,1],np.full(len(P),H[2])]);sd=nrm(np.cross(tg,out));b0=len(vs)
        tw=rng.normal()*.5
        for k in range(len(P)):
            t=k/(len(P)-1);ww=w*(.55+.6*t**.5)*(1-.75*max(0,(t-.72)/.28));s=nrm(sd[k]*np.cos(tw*t)+out[k]*np.sin(tw*t));on=nrm(out[k]+N0[i]*.5*(1-t))
            y=P[k][1];wh=np.clip((y-(H[1]-1.2))/1.6,0,1);wh=.15+.85*wh**.8 if o.get('stick',1) else 1
            for q in(-1,1):
                vs.append(P[k]+s*ww*q);uv.append([u0+(.25 if q>0 else 0),1-t]);nn.append(nrm(on+s*q*.45));cs.append(np.array(o.get('col',[.006,.0055,.006]))*(.6+.9*rng.random()*(.5+t)));wt=np.zeros(len(GN));wt[1]=wh;wt[0]=1-wh;ws.append(wt)
            if k:a=len(vs)-4;fs+=[[a,a+1,a+2],[a+1,a+3,a+2]]
    return pack(np.array(vs),np.array(nn),np.array(uv),np.array(ws),np.array(cs),np.array(fs),'hair')

# ===== 着物・病衣。体から垂れる布 =====
def subq(V,F,W,n):
    for _ in range(n):
        e=np.concatenate([np.stack([F[:,i],F[:,(i+1)%4]],1) for i in range(4)]);es=np.sort(e,1);u,iv,ct=np.unique(es,axis=0,return_inverse=True,return_counts=True);iv=iv.reshape(4,-1);nv=len(V);ne=len(u);fc=V[F].mean(1);em=V[u].mean(1)
        # 縁でない辺は面の中心も混ぜて丸める
        sf=np.zeros((ne,3));
        for k in range(4):np.add.at(sf,iv[k],fc)
        ep=np.where((ct==2)[:,None],(em+sf/2)/2,em);Q=np.zeros_like(V);cn=np.zeros(nv);Rr=np.zeros_like(V);bd=np.zeros(nv,bool);bd[u[ct==1].ravel()]=1
        for k in range(4):np.add.at(Q,F[:,k],fc);np.add.at(cn,F[:,k],1)
        for k in range(2):np.add.at(Rr,u[:,k],em)
        en=np.zeros(nv);
        for k in range(2):np.add.at(en,u[:,k],1)
        c_=np.maximum(cn,1)[:,None];nw=(Q/c_+2*Rr/np.maximum(en,1)[:,None]+(c_-3)*V)/c_;nw=np.where((bd|(cn<3))[:,None],V,nw)
        V=np.r_[nw,fc,ep];W=np.r_[W,W[F].mean(1),W[u].mean(1)];E0=nv+len(F);F=np.concatenate([np.stack([F[:,k],E0+iv[k],nv+np.arange(iv.shape[1]),E0+iv[(k-1)%4]],1) for k in range(4)])
    return V,F,W
def gown(c,o,name):
    V,J,rng=c['V'],c['J'],c['rng'];ft,fs=BS['f_helper-tights'],BS['f_helper-skirt']
    arm=sum(W1[:,gi[a+str(i)]] for a in('ua','fa','ha') for i in(0,1))+sum(W1[:,gi[n]] for n in GN if len(n)==4 and n[1].isdigit());fa=sum(W1[:,gi[a+str(i)]] for a in('fa','ha') for i in(0,1))+sum(W1[:,gi[n]] for n in GN if len(n)==4 and n[1].isdigit())
    yn=J['neck01'][0][1]+o.get('neck',.25);ys=V[fs][:,:,1].max();hem=o.get('hem',1.2)
    cy=V[ft].mean(1);tu=np.unique(ft);k1=(cy[:,1]>ys-.35)&(cy[:,1]<yn)&(fa[ft].mean(1)<o.get('slv',.35))
    axz=lambda y:np.interp(y,[J['upperleg01.L'][0][1],J['neck01'][0][1]],[J['upperleg01.L'][0][2]+.15,J['neck01'][0][2]+.15])
    T=np.unique(np.r_[ft.ravel()]);T=T[(arm[T]<.25)];nt=64;ny=90;y0=0;y1=yn;R=np.zeros((ny,nt));p=V[T];th=np.arctan2(p[:,0],p[:,2]-axz(p[:,1]));rr=np.hypot(p[:,0],p[:,2]-axz(p[:,1]));yi=np.clip(((p[:,1]-y0)/(y1-y0)*(ny-1)),0,ny-1);ti=(th/(2*np.pi)*nt)%nt
    for a in range(len(T)):
        for dy in(-1,0,1):
            for dt in(-2,-1,0,1,2):
                yy=int(yi[a])+dy
                if 0<=yy<ny:q=(int(ti[a])+dt)%nt;R[yy,q]=max(R[yy,q],rr[a]*np.cos(dt*np.pi/nt))
    ych=J['spine02'][0][1] if 'spine02' in J else y1*.8;ic=int((ych-y0)/(y1-y0)*(ny-1));fl=o.get('flare',.05)*(y1-y0)/(ny-1)
    for y in range(ic,-1,-1):R[y]=np.maximum(R[y],R[y+1]*o.get('hang',.985)+fl)
    R=cv2.GaussianBlur(np.concatenate([R]*3,1).astype('f4'),(0,0),1.6)[:,nt:2*nt]
    def rad(p):
        t=np.arctan2(p[:,0],p[:,2]-axz(p[:,1]));a=(t/(2*np.pi)*nt)%nt;b=np.clip((p[:,1]-y0)/(y1-y0)*(ny-1),0,ny-1.001);i,j=b.astype(int),a.astype(int);u,v=b-i,a-j;g=lambda i,j:R[np.clip(i,0,ny-1),j%nt];return t,(g(i,j)*(1-v)+g(i,j+1)*v)*(1-u)+(g(i+1,j)*(1-v)+g(i+1,j+1)*v)*u
    out=[]
    for F,sk_ in((ft[k1],0),(fs,1))[0 if o.get('top',1) else 1:]:
        u=np.unique(F);mp=np.zeros(NV,int);mp[u]=np.arange(len(u));v=V[u].copy();w=W1[u].copy();am=arm[u];f=mp[F];
        if sk_:lo=v[:,1].min();v[:,1]=hem+(v[:,1]-lo)*(ys-hem)/(ys-lo);w[:,0]=w[:,0]*.92+.08;w/=w.sum(1,keepdims=True)
        v,f,w=subq(v,f,w,2 if sk_ else 1)
        am=sum(w[:,gi[a+str(i)]] for a in('ua','fa','ha') for i in(0,1));nn=np.zeros_like(v);a=np.cross(v[f[:,2]]-v[f[:,0]],v[f[:,3]]-v[f[:,1]])
        for k in range(4):np.add.at(nn,f[:,k],a)
        nn=nrm(nn);v2=v+nn*(o.get('gap',.09)+.1*fbm(v,.9,3,3)*(1+am*2))[:,None]
        t,r=rad(v);dp=np.clip((ych+.9-v[:,1])/ych,0,1.2);fold=(np.abs(np.sin(t*o.get('k',7)+3*fbm(np.c_[np.cos(t)*2,np.sin(t)*2,v[:,1]*.22],1.,3,7)*3))**1.4-.45)*o.get('fold',.32)*dp+(fbm(v,1.3,3,17)-.5)*.35*dp
        r2=r+.1+fold;v3=v.copy();v3[:,0]=np.sin(t)*r2;v3[:,2]=axz(v[:,1])+np.cos(t)*r2;m=(ss(0,.18,dp)*(1-ss(.1,.4,am)))[:,None];v=v2*(1-m)+v3*m
        if sk_:
            h=1-ss(0,1.6,v[:,1]-hem);v[:,1]+=h*(fbm(np.c_[np.cos(t)*4,np.sin(t)*4,t*0],1.1,4,31)-.42)*o.get('rag',3.2)
        cc=o['col'](v,t,dict(ys=ys,yn=yn,hem=hem,J=J,arm=am));nn=np.zeros_like(v);a=np.cross(v[f[:,2]]-v[f[:,0]],v[f[:,3]]-v[f[:,1]])
        for k in range(4):np.add.at(nn,f[:,k],a)
        if np.einsum('ij,ij->i',nn,v-np.c_[np.zeros(len(v)),v[:,1],axz(v[:,1])]).mean()<0:nn=-nn;f=f[:,::-1]
        out.append(pack(v,nrm(nn),np.c_[(t/(2*np.pi)+.5),np.clip(v[:,1]/20,0,1)],w,cc,tri(f),'cloth'))
    if c['sp'].get('dbg'):np.savez('g.npz',v=out[0]['V'],f=out[0]['F'],R=R,ych=ych,yn=yn,ys=ys,V=V)
    return merge(out)

def earcopy(V,N,A,v,n,uv,w,F3,ix,L_,J,c0V):
    ti,td=target('ears/l-ear-scale-incr');dm=np.linalg.norm(td,axis=1);Tr=uv*[UVH[1]-UVH[0],UVH[3]-UVH[2]]+[UVH[0],UVH[2]];s=(np.minimum(np.hypot(Tr[:,0]-.848,Tr[:,1]-.625),np.hypot(Tr[:,0]-.848,Tr[:,1]-.343))<.0335)&(v[:,0]>0);f=F3[s[F3].all(1)];u=np.unique(f);mp=np.zeros(len(v),int);mp[u]=np.arange(len(u));f=mp[f];p=c0V[ix][u];nn=vnormals(c0V,FB)[ix][u];c=np.array([np.percentile(p[:,0],12),p[:,1].mean(),p[:,2].mean()])
    U=np.unique(FB);U=U[(W1[U,1]>.9)];H=(J['eye.L'][0]+J['eye.R'][0])/2+[0,.25,-.9];out=[]
    for(d,sc,ro,mir)in L_:
        d=nrm(np.array(d,float));q=V[U]-H;k=(nrm(q)@d)-.02*np.linalg.norm(q,axis=1);i=U[np.argmax(k)];o,m=V[i],nrm(N[i]+d*.5)
        # 耳の外向き(+x)を面の法線に合わせる
        y=nrm(np.array([0,1,0.])-m*m[1]+1e-4);z=np.cross(m,y);R=np.stack([m,y,z],1)@rot([1,0,0],ro);a=(p-c)*[1,1,1];b=nn.copy()
        ff=f
        if mir:a[:,2]*=-1;b[:,2]*=-1;ff=f[:,::-1]
        out.append(pack(a*sc@R.T+o-m*.06,b@R.T,uv[u],np.tile(np.eye(len(GN))[1],(len(u),1)),np.ones((len(u),3)),ff,'head'))
    return out

# 歯が頬を突き抜けないよう、口の中の広さで止める
def radlim(c,y,z0):
    V=c['V'];m=trimesh.Trimesh(V,tri(FB),process=False);R=trimesh.ray.ray_pyembree.RayMeshIntersector(m);A=np.linspace(-1.75,1.75,71);D=np.c_[np.sin(A),0*A,np.cos(A)];r=np.full(len(A),9.)
    for dy in(-.16,-.08,0,.08,.16):
        loc,ix,_=R.intersects_location(np.tile([0,y+dy,z0],(len(A),1)),D,multiple_hits=True);far=np.zeros(len(A));np.maximum.at(far,ix,np.hypot(loc[:,0],loc[:,2]-z0));r=np.minimum(r,np.where(far>.35,far,9.))
    from scipy.ndimage import minimum_filter1d,gaussian_filter1d
    fr=r>8;r[fr]=np.interp(A[fr],A[~fr],r[~fr]) if fr.any() and (~fr).any() else r[fr];r=gaussian_filter1d(minimum_filter1d(r,5),1.5)
    def f(x,z,e=0):
        a=np.arctan2(x,z-z0);d=np.hypot(x,z-z0);q=min(d,np.interp(a,A,r)-c['sp'].get('cheek',.17)-e);return np.sin(a)*q,z0+np.cos(a)*q
    return f

# ===== 上着とズボン。体にそわせて、しわを寄せる =====
def wear(c,o):
    V,J=c['V'],c['J'];ft=BS['f_helper-tights'];u=np.unique(ft);mp=np.zeros(NV,int);mp[u]=np.arange(len(u));v=V[u].copy();w=W1[u].copy();v,f,w=subq(v,mp[ft],w,1)
    def nrms(v,f):
        n=np.zeros_like(v);a=np.cross(v[f[:,2]]-v[f[:,0]],v[f[:,3]]-v[f[:,1]])
        for k in range(4):np.add.at(n,f[:,k],a)
        return nrm(n)
    n=nrms(v,f);g=lambda *a:sum(w[:,gi[x+str(i)]] for x in a for i in(0,1));hand=g('ha')+sum(w[:,gi[k]] for k in GN if len(k)==4 and k[1].isdigit());arm=g('ua','fa')+hand;leg=g('th','sh');hem=J['spine04'][0][1]-.55 if 'spine04' in J else 9.;neck=J['neck01'][0][1];ank=J['foot.L'][0][1]
    y=v[:,1];out=[];cy=y[f].mean(1);hw=hand[f].mean(1);aw=arm[f].mean(1)
    for name,sel in(('jack',((cy>hem)|(aw>.4))&(hw<.45)&(cy<neck+.42)),('pants',(cy<hem+.35)&(aw<.3)&(cy>ank*.55)),('shoes',cy<ank*1.12)):
        wr=(fbm(v*np.array([1.,2.6,1.]),1.5,4,5,1)-.55);j=name=='jack';gap={'jack':.17,'pants':.11,'shoes':.1}[name]
        # ひじ・ひざ・すそに、しわとたるみ
        k=1+ (1.2*ss(.45,.15,hand)*0 if 0 else 0)
        off=gap+wr*(.16 if j else .13 if name=='pants' else .03)+(.12*ss(.5,1.1,g('fa')+g('sh')*0)*j)+(.1*ss(ank+2.2,ank+.6,y)*(name=='pants'))
        if j:off=off+.12*ss(hem+1.1,hem+.35,y)*(arm<.3)*(1-ss(hem+.3,hem,y)*.8)+.16*ss(neck-.15,neck+.2,y)*(1-ss(neck+.25,neck+.45,y)*.5)
        p=v+n*off[:,None]
        if name=='shoes':p[:,1]=np.maximum(p[:,1],0)
        F=f[sel];nn=nrms(p,F);C=np.ones((len(p),3))*(.72+.5*fbm(p,2.4,4,9))[:,None]
        if j:
            zip_=(abs(p[:,0])<.035)&(p[:,2]>J['neck01'][0][2])&(arm<.3);C[zip_]*=.25;C*=(1-.45*ss(hem+.45,hem+.3,y)*(arm<.3))[:,None]
        if name=='shoes':C=np.where((p[:,1]<.22)[:,None],[.5,.48,.44],[.05,.05,.055])*(.7+.5*fbm(p,3.,3,8))[:,None]
        m=pack(p,nn,np.c_[p[:,0]*.35+p[:,2]*.35,p[:,1]*.35]%1.,w,C*(.62 if j else 1),tri(F),'cloth');m['mat']=name;out.append(m)
    return out

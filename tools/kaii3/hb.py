# 人体の素体（MakeHuman, CC0）から怪異を作る
import sys,json,struct,ctypes,numpy as np,cv2
from base import *
from scipy.spatial import cKDTree
import trimesh
L=ctypes.CDLL('/tmp/k3/nz.so');fp=ctypes.POINTER(ctypes.c_float)
P_=lambda a:a.ctypes.data_as(fp)
def fbm(p,f,o=4,s=0,r=0):
    q=np.ascontiguousarray(p.reshape(-1,3),'f4');out=np.empty(len(q),'f4');L.fbm(P_(q),len(q),ctypes.c_float(f),o,s,r,P_(out));return out.reshape(p.shape[:-1])
def wor(p,f,s=0):
    q=np.ascontiguousarray(p.reshape(-1,3),'f4');a=np.empty(len(q),'f4');b=a.copy();L.worley(P_(q),len(q),ctypes.c_float(f),s,P_(a),P_(b));return a.reshape(p.shape[:-1]),b.reshape(p.shape[:-1])
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
nrm=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def rot(ax,a):
    ax=nrm(np.array(ax,float));K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
BS=load();NV=len(BS['V']);W0=weights(NV)
FB=BS['f_body'];TB=BS['t_body']
def neigh():
    e=np.concatenate([np.stack([FB[:,i],FB[:,(i+1)%4]],1) for i in range(4)]);e=np.unique(np.sort(e,1),axis=0);from scipy.sparse import coo_matrix
    n=NV;A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr();d=np.asarray(A.sum(1)).ravel();return A,np.maximum(d,1)
AD,DG=neigh()
def relax(V,m,it,lam=.6):
    V=V.copy()
    for _ in range(it):
        a=AD@V/DG[:,None];V+=(a-V)*(m*lam)[:,None]
    return V
def vnormals(V,F):
    a=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);N=np.zeros_like(V)
    for k in range(4):np.add.at(N,F[:,k],a)
    return nrm(N)
# 骨ごとに伸ばす・曲げる。st[bone]=(長さ倍率, 太さ倍率), rt[bone]=3x3
def repose(V,st={},rt={}):
    o=V.copy();A={};out=np.zeros_like(V)
    for b in bones:
        B=sk['bones'][b];hd=joint(V,b,'head');ax=nrm(joint(V,b,'tail')-hd);s,r=1,1
        for k,v in st.items():
            if re.fullmatch(k,b):s,r=v
        S=r*np.eye(3)+(s-r)*np.outer(ax,ax);R=np.eye(3)
        for k,v in rt.items():
            if re.fullmatch(k,b):R=v(b) if callable(v) else v
        if B['parent']:Rp,nh=A[B['parent']][3],None;pm,ph,pn,_=A[B['parent']];nh=pn+pm@(hd-ph)
        else:Rp=np.eye(3);nh=hd
        Rc=Rp@R;M=Rc@S;A[b]=(M,hd,nh,Rc);out+=W0[:,bi[b]][:,None]*((V-hd)@M.T+nh)
    return out
# --- ゲームの骨への対応 ---
def gbones():
    N=['body','head','jaw'];pr=[-1,-1,1]
    for i in(0,1):
        for n in('ua','fa','ha','th','sh'):N.append(n+str(i));pr.append(-1 if n!='ha' else N.index('fa'+str(i)))
        for f in range(1,6):
            for q in'ab':N.append(f'f{i}{f}{q}');pr.append(N.index('ha'+str(i)) if q=='a' else N.index(f'f{i}{f}a'))
    return N,pr
GN,GP=gbones();gi={n:i for i,n in enumerate(GN)}
def gmap(b):
    s={'L':1,'R':0}.get(b[-1]) if b[-2:]in('.L','.R') else None;c=b.split('.')[0]
    if c.startswith('finger'):f,q=c[6],c[8];return f"f{s}{f}{'a' if q=='1' else 'b'}"
    if c in('wrist',) or c.startswith('metacarpal'):return'ha'+str(s)
    if c.startswith('lowerarm'):return'fa'+str(s)
    if c.startswith('upperarm'):return'ua'+str(s)
    if c.startswith('upperleg'):return'th'+str(s)
    if c.startswith('lowerleg')or c=='foot'or c.startswith('toe'):return'sh'+str(s)
    if c in('jaw','special04','oris04','oris03','oris06','oris07','oris05','tongue00','tongue01','tongue02','tongue03','tongue04','tongue05','tongue06','tongue07'):return'jaw'
    if c.startswith(('spine','root','pelvis','breast','clavicle','shoulder')):return'body'
    return'head'
def jawset():
    # あごの子の骨は、あごに従う
    J=set()
    for b in bones:
        q=b
        while q:
            if q=='jaw':J.add(b);break
            q=sk['bones'][q]['parent']
    return J
JAW=jawset()
W1=np.zeros((NV,len(GN)),'f4')
for b in bones:
    w=W0[:,bi[b]]
    if b in('neck01','neck02','neck03'):
        t={'neck01':.18,'neck02':.5,'neck03':.85}[b];W1[:,gi['head']]+=w*t;W1[:,0]+=w*(1-t);continue
    n='jaw' if b in JAW else gmap(b)
    if n=='jaw' and b not in JAW:n='head'
    W1[:,gi[n]]+=w

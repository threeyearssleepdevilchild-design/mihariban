import numpy as np,subprocess,json,sys,struct
from skimage.measure import marching_cubes
import fast_simplification as fs
M=['WALL','FLOOR','CEIL','SKIN','FLESH','BONE','EYE','HAIR','CLOTH','PORC','VOIDM','WOOD','PAPER']
def part(S,P,lo,hi,st,tris,org=(0,0,0),keep=None):
    lo=np.array(lo,float);n=[int((h-l)/st)+1 for l,h in zip(lo,hi)]
    subprocess.check_call(['./x',str(S),str(P),'g.f',*map(str,lo),*map(str,n),str(st)])
    g=np.fromfile('g.f','f4').reshape(n);v,f,_,_=marching_cubes(g,0,spacing=(st,)*3);v=(v+lo).astype('f4');f=f.astype('i4')
    # 小さな離れ小島を捨てる
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    k,l=connected_components(coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),shape=(len(v),)*2),directed=False);c=np.bincount(l);f=f[c[l[f[:,0]]]>60]
    if keep is not None:f=f[keep(v[f].mean(1))]
    t0=len(f);v,f=fs.simplify(v,f,target_count=min(tris,len(f)-1),agg=8)if len(f)>tris else (v,f)
    used=np.unique(f);mp=np.zeros(len(v),int);mp[used]=np.arange(len(used));v=v[used].astype('f4');f=mp[f]
    v.tofile('v.f');subprocess.check_call(['./x',str(S),str(P),'c','v.f','c.f']);c=np.fromfile('c.f','f4').reshape(-1,5)
    m=c[:,0].astype(int)*4+np.where(c[:,0]==8,np.where(np.isin(np.round(c[:,1]),[1,3]),1,0),0).astype(int);fm=np.sort(m[f],1)[:,1];out=[]
    # 面の向きを確かめる（外向き）
    for k in np.unique(fm):
        if k//4 in(6,10):continue
        q=f[fm==k];
        if len(q)<8:continue
        u=np.unique(q);mp=np.zeros(len(v),int);mp[u]=np.arange(len(u));out.append((M[k//4]+('2' if k%4 else ''),v[u]-np.array(org),c[u,2:],mp[q]))
    print(S,P,'grid',n,'tris',t0,'→',len(f),{o[0]:len(o[3]) for o in out});return out
def eyes(S):return json.loads(subprocess.check_output(['./x',str(S),'1','e']))
def save(fn,parts,ex={}):
    blob=b'';hd=[]
    for name,org,gs in parts:
        for m,v,c,f in gs:
            assert len(v)<65536,(name,m,len(v));p=np.round(v*12000).astype('<i2');assert abs(v).max()<2.73
            col=np.clip(np.sqrt(np.clip(c,0,1))*255,0,255).astype('u1');o=len(blob);blob+=p.tobytes()
            blob+=b'\0'*(-len(blob)%4);co=len(blob);blob+=col.tobytes();blob+=b'\0'*(-len(blob)%4);io=len(blob);blob+=f.astype('<u2').tobytes();blob+=b'\0'*(-len(blob)%4);hd.append([name,m,[round(float(x),3) for x in org],len(v),o,co,io,f.size])
    h=json.dumps(dict(p=hd,**ex),separators=(',',':')).encode();h+=b' '*(-(len(h)+4)%4);open(fn,'wb').write(struct.pack('<I',len(h))+h+blob);print(fn,len(h)+len(blob))

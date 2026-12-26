import numpy as np,json,os,re
D='/tmp/mh/mh/makehuman/data/'
def load():
    if os.path.exists('/tmp/k3/base.npz'):
        z=np.load('/tmp/k3/base.npz',allow_pickle=True);return {k:z[k] for k in z.files}
    V=[];T=[];G={};g=None
    for l in open(D+'3dobjs/base.obj'):
        s=l.split()
        if not s:continue
        if s[0]=='v':V.append([float(a) for a in s[1:4]])
        elif s[0]=='vt':T.append([float(a) for a in s[1:3]])
        elif s[0]=='g':g=s[1]
        elif s[0]=='f':G.setdefault(g,[]).append([tuple(int(x)-1 for x in a.split('/')[:2]) for a in s[1:]])
    out=dict(V=np.array(V),T=np.array(T))
    for k,f in G.items():
        k=k if not k.startswith('joint') else None
        if not k:continue
        q=[a if len(a)==4 else a+[a[2]] for a in f];q=np.array(q);out['f_'+k]=q[:,:,0];out['t_'+k]=q[:,:,1]
    np.savez('/tmp/k3/base.npz',**out);return out
_t={}
def target(n):
    if n not in _t:
        a=np.loadtxt(D+'targets/'+n+'.target',comments='#',ndmin=2).reshape(-1,4);_t[n]=(a[:,0].astype(int),a[:,1:4])
    return _t[n]
def morph(V,tg):
    V=V.copy()
    for n,w in tg.items():
        i,d=target(n);np.add.at(V,i,d*w)
    return V
sk=json.load(open(D+'rigs/default.mhskel'));wj=json.load(open(D+'rigs/default_weights.mhw'))['weights']
bones=[]
def order():
    B=sk['bones'];done=[]
    def go(b):
        if b in done:return
        if B[b]['parent']:go(B[b]['parent'])
        done.append(b)
    for b in B:go(b)
    return done
bones=order();bi={b:i for i,b in enumerate(bones)}
def weights(n):
    W=np.zeros((n,len(bones)),'f4')
    for b,l in wj.items():
        for i,x in l:W[i,bi[b]]+=x
    return W/np.maximum(W.sum(1,keepdims=True),1e-6)
def joint(V,b,e):return V[sk['joints'][sk['bones'][b][e]]].mean(0)

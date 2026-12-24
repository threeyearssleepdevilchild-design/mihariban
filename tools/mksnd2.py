src=open('/tmp/snd/mk.py').read();exec(src[:src.index("pig=load(")])
def T(l):return np.arange(int(l*SR))/SR
def st(x):return np.stack([x,x],1)
def out(x,n,k=64,pk=.8):
    x=x if x.ndim==2 else st(x);x=x/np.abs(x).max()*pk;save(x,n,k)
wood=load('3-103401-D-33',.2,2.2);c1=load('3-103401-A-33',1.98,2.5);c2=load('3-103401-A-33',3.6,4.1)
W=lambda n,a,b:load(n,a,b)
# 気配：風と低いうなり。継ぎ目なしのループ
L=14;n=int(L*SR);N=int(16*SR)
def loop(x):f=N-n;y=x[:n].copy();w=np.linspace(0,1,f);y[:f]=y[:f]*np.sqrt(w)[:,None]+x[n:N]*np.sqrt(1-w)[:,None];return y
t=np.arange(N)/SR
b=np.stack([fl(rng.normal(0,1,N),'low',150)*(.7+.3*np.sin(2*np.pi*t/7+p))+fl(rng.normal(0,1,N),'band',[260,520],1)*.05*(.5+.5*np.sin(2*np.pi*t/4.7+p*2)) for p in(0,1.3)],1);b/=np.abs(b).max()
for f,a in((43.65,.25),(46.2,.2),(65.4,.08)):b+=(a*np.sin(2*np.pi*f*t)*(.6+.4*np.sin(2*np.pi*t/5.3+f)))[:,None]
dr=pit(load('1-51805-E-33',.2,1.6),[(0,.12),(6,.1)]);dr=fl(dr,'low',500);b[int(3*SR):int(3*SR)+len(dr)][:]+=(dr*.25)[:len(b)-int(3*SR),None]
out(loop(b),'amb',80,.6)
R=room(1.4,2200)
def far(x,l,m=.8):y=np.zeros((int(l*SR),2));k=min(len(x),len(y));y[:k]+=x[:k,None];return wet(y,R,m)
out(far(fl(pit(load('1-51805-E-33',.1,1.7),[(0,.42),(2,.34)]),'low',2200),4),'creak1');out(far(fl(pit(load('5-191497-A-33',.2,2),[(0,.5)]),'low',2400),4),'creak2')
k=np.zeros(int(1.4*SR));
for i,(a,g) in enumerate(((0,1),(.21,.8),(.62,.5))):
    q=thump(.3,80,40)*g;k[int(a*SR):int(a*SR)+len(q)]+=q
out(far(k,3,1),'creak3')
# 黒電話
t=T(2.6);env=((t%1.3)<.85).astype(float);env=fl(env,'low',40);r1=sum(a*np.sin(2*np.pi*f*t) for f,a in((1340,1),(1610,.9),(2780,.4),(3390,.3),(4700,.15)))*(.55+.45*np.sign(np.sin(2*np.pi*21*t)));r1=fl(r1,'low',5200)*env;out(wet(st(r1*.4),room(.7,3500),.4),'ring',72,.75)
# ピアノ：半音でぶつかる低い和音
def note(f,l=3):
    t=T(l);y=sum(np.sin(2*np.pi*f*k*np.sqrt(1+.0006*k*k)*t+k)*np.exp(-t*(.9+.55*k))/k**1.1 for k in range(1,14));y+=fl(rng.normal(0,1,len(t)),'low',1800)*np.exp(-t*90)*.6;return y
y=np.zeros((int(4*SR),2))
for a,f,g in((0,110,1),(.012,116.5,.9),(.03,164.8,.7),(.05,174.6,.6),(.5,1046,.25)):q=note(f);y[int(a*SR):int(a*SR)+len(q)]+=(q*g)[:len(y)-int(a*SR),None]
out(wet(y,room(1.6,3800),.5),'piano',72,.85)
# 閉館チャイム：少しだけ音程が狂っている
y=np.zeros((int(7*SR),2))
for i,(f,dt) in enumerate(((659.3,-6),(523.3,4),(587.3,-14),(392,9),(392,-3),(587.3,-18),(659.3,8),(523.3,-30))):
    t=T(2.2);f*=2**(dt/1200);q=sum(np.sin(2*np.pi*f*m*t*(1+.0015*np.sin(2*np.pi*5*t)))*np.exp(-t*(1.6+m*.7))/m**1.3 for m in(1,2,3,4.2));a=int(i*.62*SR);y[a:a+len(q)]+=(q)[:len(y)-a,None]
y=fl(fl(y,'low',2600),'high',350);y=sat(y/np.abs(y).max(),2.2);out(wet(y,room(1.9,2300),.6),'chime',72,.75)
t=T(.75);q=np.sign(np.sin(2*np.pi*147*t))+.7*np.sign(np.sin(2*np.pi*151*t));q=fl(q,'low',1900)*(1-np.clip((t-.62)/.1,0,1));out(wet(st(q*.4),room(.5,2500),.35),'ng',64,.75)
def hits(L,l=1.6):
    y=np.zeros(int(l*SR))
    for x,a,g in L:i=int(a*SR);k=min(len(x),len(y)-i);y[i:i+k]+=x[:k]*g
    return y
cl=lambda f,d:fl(rng.normal(0,1,int(.12*SR)),'band',[f*.7,f*1.4])*np.exp(-T(.12)[:int(.12*SR)]*d)
out(wet(st(hits([(cl(2400,70),0,2),(cl(1300,45),.09,3),(thump(.25,120,60),.1,.6),(cl(900,40),.34,2)],1.2)),room(.6,3500),.4),'unlock')
out(wet(st(hits([(cl(1100,35),0,4),(thump(.4,90,38),.02,1),(pit(wood,[(0,.7)])[:int(1.1*SR)],.25,.35),(thump(.4,70,34),1.32,1.1)],2)),room(1.2,2600),.5),'lever')
t=T(3);hum=sum(np.sin(2*np.pi*50*m*t)/m for m in(1,2,3,4,6))*np.clip(t/.8,0,1)*np.exp(-np.clip(t-1.3,0,9)*1.6);y=hum*.3;q=thump(.6,85,30);y[:len(q)]+=q*1.4;y[int(.02*SR):][:int(.12*SR)]+=cl(1500,30)*3;out(wet(st(y),room(1.8,2400),.5),'power',72,.85)
y=np.zeros(int(.7*SR));a=thump(.28,62,36);y[:len(a)]+=a;b2=thump(.22,74,44)*.7;y[int(.24*SR):int(.24*SR)+len(b2)]+=b2;out(fl(y,'low',170,3),'heart',64,.85)

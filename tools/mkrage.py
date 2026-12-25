import numpy as np,subprocess,scipy.signal as sg
SR=44100;D='/home/claude/mihariban/snd/';rng=np.random.default_rng(3)
def ld(n):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+n+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def sp(x,r):n=int(len(x)/r);return np.interp(np.arange(n)*r,np.arange(len(x)),x)
def bp(x,a,b,o=2):return sg.sosfilt(sg.butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sg.sosfilt(sg.butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2):return sg.sosfilt(sg.butter(o,a,'high',fs=SR,output='sos'),x)
def verb(x,sec,mix,cut=3500):
    n=int(SR*sec);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/n*6.5);ir=lp(ir,cut);ir/=np.sqrt((ir**2).sum());w=sg.fftconvolve(x,ir);y=np.zeros(len(w));y[:len(x)]=x;return y+w*mix
def norm(x,p=.95):return x/np.abs(x).max()*p
def lay(L,n):
    y=np.zeros(n)
    for x,t,v in L:
        a=int(t*SR);m=min(len(x),n-a);y[a:a+m]+=x[:m]*v
    return y
def out(n,x,ch=1,q='4'):
    x=np.clip(x,-1,1).astype(np.float32);x.tofile('/tmp/s2/t.raw');subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac',str(ch),'-i','/tmp/s2/t.raw','-codec:a','libmp3lame','-q:a',q,'-ac','1',D+n+'.mp3'],check=True);print(n,len(x)/SR)
c=[norm(ld('cry_'+k)) for k in'abc'];a=[norm(ld('attack_'+k)) for k in'abc']
# 咆哮：低く落とした鳴き声を重ね、だんだん割れていく
n=int(SR*4.2);t=np.arange(n)/SR
y=lay([(sp(c[1],.42),.05,.9),(sp(c[2],.5),.12,.8),(sp(a[0],.55),.2,.55),(sp(c[0],.8),.35,.45)],n)
sub=np.sin(2*np.pi*np.cumsum(46+18*np.exp(-t*1.2)+3*np.sin(t*37))/SR)*np.exp(-((t-1.1)/1.0)**2)
g=np.interp(t,[0,.12,.7,2.2,3.4,4.2],[0,.5,1,.9,.25,0]);trem=1+.35*np.sin(2*np.pi*27*t+3*np.sin(t*5))
y=np.tanh((y*trem*2.6+sub*.9)*g*1.6);y=verb(y,1.8,.35);out('roar',norm(y[:int(SR*5)]*np.interp(np.arange(int(SR*5))/SR,[0,4,5],[1,.7,0])))
# 引きずられる音
n=int(SR*3.4);t=np.arange(n)/SR;w=rng.standard_normal(n);e=np.zeros(n)
for k in range(5):
    p=.05+k*.62;e+=np.interp(t,[p,p+.09,p+.42,p+.6],[0,1,.45,0])
y=lp(bp(w,90,900),700)*e*1.6+bp(w,1500,4200)*e*.16+hp(w,3000)*(rng.random(n)>.9985)*.8
for k in range(5):
    p=int((.05+k*.62)*SR);m=int(.14*SR);y[p:p+m]+=np.sin(2*np.pi*62*np.arange(m)/SR)*np.exp(-np.arange(m)/m*5)*1.1
out('drag',norm(verb(y,.5,.2)[:n]*np.interp(t,[0,3,3.4],[1,1,0]),.85))
# 骨の鳴る音
cr=ld('creak1');n=int(SR*1.1);y=np.zeros(n)
for k in range(9):
    p=int(SR*(.02+.09*k+rng.random()*.04));m=int(SR*(.012+rng.random()*.03));b=rng.standard_normal(m)*np.exp(-np.arange(m)/m*6);b=bp(b,500+rng.random()*900,3800);y[p:p+m]+=b*(.5+rng.random())
y+=lay([(sp(norm(ld('neck')),.7),.0,.35)],n);out('bone',norm(verb(np.tanh(y*2.2),.35,.18)[:n],.9))
# 追われているときの曲：144BPM、8小節でつながる
B=60/144;L=B*4*8;n=int(round(L*SR));t=np.arange(n)/SR
def wrap(y,x,t0,v):
    a=int(t0*SR)%n;idx=(a+np.arange(len(x)))%n;np.add.at(y,idx,x*v)
y=np.zeros(n)
def drum(f0,f1,d,v):
    m=int(SR*d);q=np.arange(m)/SR;return np.tanh(np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-q*28))/SR)*np.exp(-q*(5/d))*1.8)*v
kick=drum(130,43,.42,1);tom=drum(190,78,.3,.8);nm=int(SR*.09);hit=bp(rng.standard_normal(nm)*np.exp(-np.arange(nm)/nm*6),900,5200)
for bar in range(8):
    b0=bar*4*B
    for q in(0,.5,1.5,2,2.5,3.5):wrap(y,kick,b0+q*B,.85 if q in(0,2) else .5)
    for q in(0,.25,.5,.75,1,1.25,1.5,1.75,2,2.25,2.5,2.75,3,3.25,3.5,3.75):wrap(y,hit,b0+q*B,.10+.09*((q*4)%4==2)+.02*bar/8)
    if bar%2:
        for q in(3,3.25,3.5,3.75):wrap(y,tom,b0+q*B,.5)
# 不協和の弦：半音でぶつけ、だんだん上がる
def sawp(f,vib):
    per=np.round(f*L)/L;ph=per*t+vib*np.sin(2*np.pi*np.round(5.3*L)/L*t)/f*.6;return sg.sawtooth(2*np.pi*ph)
st=np.zeros(n)
for f,v in((110,.5),(116.5,.5),(233,.34),(246.9,.34),(466,.2),(493.9,.22),(987.8,.09),(1046.5,.09)):st+=sawp(f,1.0)*v
gate=.35+.65*(sg.square(2*np.pi*t/(B/2),.55)*.5+.5);gate=lp(np.concatenate([gate,gate]),60)[n:]
swl=.45+.55*(t/L)%1;swl=.5+.5*np.sin(np.pi*(t/L))**2
st=lp(np.concatenate([st,st]),2600)[n:]*gate*swl;y+=st*.17
# こすれる金属の悲鳴
for t0,r,v in((B*7,.62,.32),(B*15,.5,.36),(B*23,.7,.32),(B*30,.45,.42)):wrap(y,verb(sp(norm(ld('creak2')),1/r)[:int(SR*1.4)]*np.hanning(int(SR*1.4)),.8,.4),t0,v)
bass=np.sin(2*np.pi*np.round(55*L)/L*t)+.5*np.sin(2*np.pi*np.round(58.27*L)/L*t);y+=np.tanh(bass*1.4)*.22
y=np.tanh(y*.95);y=norm(y,.86)
np.save('bgm.npy',y);out('chase',y,1,'5')

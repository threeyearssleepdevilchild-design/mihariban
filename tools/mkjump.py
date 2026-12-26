# びっくりする仕掛けと、新しい怪異3体の声。素材は ESC-50 経由の CC0 録音（snd/README.md）と合成音
import numpy as np,subprocess,scipy.signal as sg
from scipy.io import wavfile
SR=44100;D='/home/claude/mihariban/snd/';rng=np.random.default_rng(11)
def ld(f,a=0,b=5):
    sr,x=wavfile.read('/tmp/snd/dl/'+f+'.wav');x=x.astype(float);x=x[int(a*sr):int(b*sr)];x=x/np.abs(x).max();k=int(.004*SR);x[:k]*=np.linspace(0,1,k);k=int(.03*SR);x[-k:]*=np.linspace(1,0,k);return x
def sp(x,r):
    r=np.interp(np.linspace(0,1,int(len(x)/np.mean(r))),np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r)) if np.ndim(r) else np.full(int(len(x)/r),r);p=np.cumsum(r);p=p[p<len(x)-1];return np.interp(p,np.arange(len(x)),x)
F=lambda x,k,f,o=2:sg.sosfilt(sg.butter(o,f,k,fs=SR,output='sos'),x)
def verb(x,sec,mix,cut=4000):
    n=int(SR*sec);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/n*6.5);ir=F(ir,'low',cut);ir/=np.sqrt((ir**2).sum());w=sg.fftconvolve(x,ir);y=np.zeros(len(w));y[:len(x)]=x;return y+w*mix
def lay(L,s):
    y=np.zeros(int(s*SR))
    for x,t,v in L:
        a=int(t*SR);m=min(len(x),len(y)-a);y[a:a+m]+=x[:m]*v
    return y
def out(n,x,s,drive=1.3,pk=.95):
    x=np.tanh(x/np.abs(x).max()*drive);x=x[:int(s*SR)];f=int(.12*SR);x[-f:]*=np.linspace(1,0,f);x=x/np.abs(x).max()*pk
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-codec:a','libmp3lame','-q:a','4',D+n+'.mp3'],input=x.astype('f4').tobytes(),check=True);print(n,round(len(x)/SR,2),'rms',round(20*np.log10(x.std()),1))
def thump(l=.5,f0=120,f1=36,v=1):
    t=np.arange(int(l*SR))/SR;return (np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*20))/SR)*np.exp(-t*8)+F(rng.standard_normal(len(t)),'low',1200)*np.exp(-t*45)*.9)*v
girl=ld('4-164243-A-26',.05,2.2);girl2=ld('4-164243-A-26',2.35,4.2);wom=ld('1-72695-A-26',.3,2.4);kn=ld('3-144510-A-30',0,.95);kn1=ld('3-144510-A-30',0,.2);ex=ld('3-203371-A-39',0,1.2);gl=ld('4-204777-A-39',.55,1.7);wet=ld('1-51147-A-25',.5,3.8);tr=ld('4-165791-A-45');pour=ld('1-118559-A-17',1.6,4.5);sh=ld('1-103995-A-30',0,1.1)
pig=ld('3-233151-A-2',0,1.75);cow=ld('5-194899-C-3',.7,2.5);hiss=ld('3-146972-A-5',.1,2.6);br=ld('2-54961-A-23',.6,2.9);cat=ld('4-133047-A-5',1.08,2.15);crk=ld('3-103401-A-33',1.98,2.5)
# どの仕掛けにも重ねる一撃：低い衝撃＋半音でぶつかる悲鳴
def hit(s=1.9):
    t=np.arange(int(s*SR))/SR;z=np.zeros(len(t))
    for f in(311,329.6,349.2,622,659,932,987.8,1480):z+=sg.sawtooth(2*np.pi*np.cumsum(f*(1+.035*np.sin(2*np.pi*(6+f*.002)*t)-.16*np.clip(t-.25,0,2)))/SR)*(330/f)**.45
    z=F(z,'low',5200)*np.minimum(1,t/.006)*np.exp(-t*2.5);return z/np.abs(z).max()
out('jump',verb(lay([(thump(.8,150,32),0,1.2),(hit(),.0,.75),(sp(pig,[1.05,1.25,.8]),.0,.55),(F(ex,'high',300),0,.35)],1.9),1.2,.25),2.1,2.4)
out('laugh',verb(lay([(sp(girl,[.80,.74,.70]),0,1),(sp(girl,[.42,.39]),.03,.45)],3.2),1.6,.5,3000),3.4,1.2)
out('laugh2',verb(lay([(sp(girl2,[.8,1.1,1.3]),0,1),(sp(wom,[1.2,1.5]),.05,.6),(sp(pig,[.8,1.2,.7]),.25,.6),(thump(.6),0,.8)],1.7),.8,.25),1.8,3)
out('giggle',verb(lay([(sp(girl[:int(.95*SR)],[1.5,1.62]),0,1)],.8),1.1,.55,3500),1.5,1)
# キキミミ：舌を鳴らして探る。だんだん速くなる
L=[];t=.05;g=.26
for i in range(13):
    n=int(.045*SR);q=np.arange(n)/SR;f=1500+rng.random()*500;c=(np.sin(2*np.pi*f*q)*np.exp(-q*160)+.6*np.sin(2*np.pi*f*2.3*q)*np.exp(-q*260)+.4*rng.standard_normal(n)*np.exp(-q*500));L.append((c,t,.6+.4*rng.random()));t+=g;g*=.83
out('click',verb(lay(L+[(sp(br,.6),.2,.22)],2.0),.9,.45),2.2,1.6)
# カゲボウシ：耳もとの逆再生のささやき
b=np.concatenate([sp(br,.8)[::-1],sp(hiss,.55)[::-1][:int(.9*SR)]*.5]);t=np.arange(len(b))/SR;b=F(b,'band',[500,5200])*(.35+.65*np.abs(np.sin(2*np.pi*3.1*t+2*np.sin(t*2.7))))
out('whisper',verb(lay([(b,0,1),(sp(cow,.35),.4,.12)],3.2),1.4,.4),3.3,1.2)
# ガラスに叩きつける音／マネキンが崩れる音／転がる／車輪／走ってくる足音／血肉の噴き出す音
out('slam',verb(lay([(thump(.9,95,28),0,1.5),(sp(kn1,.45),0,1.1),(F(gl,'high',900),.03,.35),(thump(.5,80,30),.42,.8),(sp(kn1,.5),.42,.6)],1.7),1.5,.4),2.2,2.2)
out('clack',verb(lay([(sp(sh,1.35),0,.9),(sp(kn,1.1),.12,.8),(sp(crk,1.2),.02,.5),(sp(sh,1.9),.5,.5),(thump(.4),.1,.8)],1.2),.5,.2),1.4,1.8)
n=int(2.3*SR);t=np.arange(n)/SR;r=F(np.tile(tr,2)[:n],'low',420)*3+F(rng.standard_normal(n),'low',90)*1.6;r*=np.interp(t,[0,1.6,2.05,2.3],[.12,.75,1,.4])
out('roll',verb(r*(.55+.45*np.abs(np.sin(np.pi*np.cumsum(np.interp(t,[0,2.3],[2.2,4.2]))/SR)))+lay([(sp(kn1,.4),.3+.42*i-.03*i*i,.25+.12*i) for i in range(5)],2.3),.7,.2),2.4,2)
m=int(2.2*SR);t=np.arange(m)/SR;sq=np.sin(2*np.pi*np.cumsum(1900+500*np.sin(2*np.pi*3.3*t))/SR)*np.clip(np.sin(2*np.pi*3.3*t+.6),0,1)**3;rt=F(rng.standard_normal(m),'band',[900,4200])*(np.sin(2*np.pi*17*t)>.55)
out('wheel',verb((sq*.35+rt*.5+F(np.tile(tr,1)[:m],'low',300)*1.2)*np.interp(t,[0,1.7,2.0,2.2],[.15,.8,1,.4]),.8,.25),2.3,1.7)
L=[];t0=0;g=.2
for i in range(13):L.append((sp(kn1,.62+.1*(i%2)),t0,.25+.06*i));L.append((thump(.18,110,50),t0,.2+.05*i));t0+=g;g*=.955
out('run',verb(lay(L,2.2),.7,.25),2.3,1.8)
out('burst',verb(lay([(sp(pour,.5),0,.9),(sp(wet,.55),0,.8),(sp(pig,[.7,.95,.55]),.08,1),(sp(cow,[.8,.5]),.05,.7),(thump(.6),0,.9)],1.8),.7,.25),2.0,2.6)

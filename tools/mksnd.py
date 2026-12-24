import sys;sys.path.insert(0,'/tmp/snd')
import numpy as np,subprocess,os
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=44100;rng=np.random.default_rng(7);OUT='/home/claude/mihariban/snd';os.makedirs(OUT,exist_ok=True)
def load(n,a,b):
    sr,x=wavfile.read(f'/tmp/snd/dl/{n}.wav');x=x.astype(float);x=x.mean(1) if x.ndim>1 else x
    x=x[int(a*sr):int(b*sr)].copy();k=int(.006*sr);x[:k]*=np.linspace(0,1,k);k=int(.05*sr);x[-k:]*=np.linspace(1,0,k);return x/np.sqrt((x**2).mean())*.2
def fl(x,kind,f,o=2):return sosfilt(butter(o,f,kind,fs=SR,output='sos'),x,axis=0)
def pit(x,pts):  # 速さ（＝高さ）を時間で変えながら再生
    p=[0.];n=0;T=np.array([a for a,_ in pts]);V=np.array([b for _,b in pts])
    N=int(6*SR);t=np.arange(N)/SR;v=np.interp(t,T,V);w=np.cumsum(rng.normal(0,1,N//400+2));w=w-np.linspace(w[0],w[-1],len(w));v*=1+.012*np.interp(np.arange(N)/400,np.arange(len(w)),w/ (abs(w).max()+1e-9))
    pos=np.cumsum(v);pos=pos[pos<len(x)-1];return np.interp(pos,np.arange(len(x)),x)
def sat(x,d):return np.tanh(x*d)/np.tanh(d)
class Mix:
    def __init__(s,l):s.b=np.zeros((int(l*SR),2))
    def add(s,x,t,g=1,pan=0,wide=0):
        i=int(t*SR);L=x;R=np.r_[np.zeros(int(wide*SR)),x][:len(x)];n=min(len(x),len(s.b)-i)
        s.b[i:i+n,0]+=L[:n]*g*np.sqrt((1-pan)/2)*1.41;s.b[i:i+n,1]+=R[:n]*g*np.sqrt((1+pan)/2)*1.41
def room(l,dark):
    n=int(l*SR);t=np.arange(n)/SR;h=rng.normal(0,1,(n,2))*np.exp(-t*6.9/l)[:,None];h=fl(fl(h,'low',dark),'high',180)
    for d,g in((.007,9),(.013,7),(.021,6),(.034,5),(.048,4)):h[int(d*SR)]+=rng.choice([-1,1],2)*g
    return h/np.sqrt((h**2).sum(0))
def wet(b,h,m):return b*(1-m*.4)+np.stack([fftconvolve(b[:,c],h[:,c])[:len(b)] for c in(0,1)],1)*m
def thump(l=.35,f0=95,f1=34):
    t=np.arange(int(l*SR))/SR;ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*22))/SR;x=np.sin(ph)*np.exp(-t*11);k=fl(rng.normal(0,1,len(t)),'low',900)*np.exp(-t*60);return x*.8+k*.9
def lim(b,pk=.89):
    e=np.abs(b).max(1);w=int(.004*SR);e=np.maximum.reduceat(e,np.arange(0,len(e),w));g=np.minimum(1,.5/np.maximum(e,1e-6))**.4
    for i in range(1,len(g)):g[i]=min(g[i],g[i-1]+.02)
    g=np.interp(np.arange(len(b)),np.arange(len(g))*w,g);b=b*g[:,None];return b/np.abs(b).max()*pk
def save(b,n,k=96):
    wavfile.write(f'/tmp/snd/{n}.wav',SR,(b*32767).astype('int16'));subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/tmp/snd/{n}.wav','-b:a',f'{k}k',f'{OUT}/{n}.mp3'],check=True)
pig=load('3-233151-A-2',0,1.75);sqA=load('1-260640-A-2',0,1.88);sqC=load('1-260640-C-2',.75,2.66);sqD=load('1-260640-C-2',3.05,4.95)
cat=load('4-133047-A-5',1.08,2.15);cat2=load('4-133047-B-5',2.4,3.18);hiss=load('3-146972-A-5',.1,2.6);cow=load('5-194899-C-3',.7,2.5);crow=load('1-75162-A-9',.05,.88);crow2=load('1-75162-A-9',1.15,1.75)
inh=load('2-54961-A-23',.6,2.9);inh2=load('3-112557-A-23',2.55,2.95);wolf=load('5-261464-A-23',2.4,4.8);crk=load('3-103401-A-33',1.98,2.5);crk2=load('3-103401-A-33',.33,.6);crk3=load('3-103401-A-33',3.6,4.1);wood=load('3-103401-D-33',.2,2.2)
def ev(x,pts):t=np.arange(len(x))/SR;return x*np.interp(t,[a for a,_ in pts],[b for _,b in pts])
E1=[(0,1),(.35,1),(.75,.7),(.98,.45),(1.06,0),(9,0)];E2=[(0,1),(.4,.95),(.62,.3),(.75,0),(9,0)]
def body(kind,m,t,two=True):
    if kind=='a':
        m.add(ev(sat(pit(pig,[(0,.6),(.12,.84),(.5,.78),(1.05,.56)]),1.4),E1),t,1.05);m.add(ev(pit(sqA,[(0,.7),(.2,.8),(1,.6)]),E1),t+.02,.3,-.6);m.add(ev(pit(cow,[(0,.6),(.2,.72),(1,.5)]),E1),t,.3)
        if two:m.add(ev(sat(pit(sqD[int(.1*SR):],[(0,.5),(.1,.66),(.6,.48)]),1.8),E2),t+1.18,1.0,.15);m.add(ev(pit(pig[int(.7*SR):],[(0,.5),(.6,.4)]),E2),t+1.18,.6,-.3)
    if kind=='b':
        m.add(ev(sat(pit(cow,[(0,.46),(.18,.62),(1,.42)]),2.2),E1),t,1.05);m.add(ev(pit(pig,[(0,.3),(.15,.4),(1,.3)]),E1),t,.6,.2);m.add(ev(pit(hiss,[(0,.75),(1,.6)]),E1),t+.02,.3,-.4)
        if two:m.add(ev(sat(pit(pig[int(.15*SR):],[(0,.26),(.12,.36),(.7,.26)]),2.6),E2),t+1.14,1.15);m.add(ev(pit(cow[int(.5*SR):],[(0,.4),(.6,.33)]),E2),t+1.14,.6)
    if kind=='c':
        m.add(ev(sat(pit(crow,[(0,.4),(.25,.52),(1.05,.34)]),1.6),E1),t,1.0);m.add(ev(pit(cat,[(0,.46),(.3,.62),(1,.42)]),E1),t+.01,.42,.3)
        for k in range(3 if two else 0):m.add(ev(sat(pit(crow2,[(0,.42+.05*k),(.2,.5+.05*k)]),2),[(0,1),(.1,.9),(.17,0),(9,0)]),t+1.12+k*.175,.95,(-1)**k*.35)
        if two:m.add(ev(pit(hiss,[(0,.8),(1,.6)]),E2),t+1.1,.4)
for K in'abc':
    m=Mix(4.2);x=pit(inh[::-1].copy(),[(0,1.9),(.5,2.6)])[-int(.5*SR):];x*=np.linspace(0,1,len(x))**1.6;m.add(x,.08,.33);y=pit(inh2[::-1].copy(),[(0,.8),(.5,1)])[-int(.42*SR):];m.add(y*np.linspace(0,1,len(y))**2,.15,.16)
    body(K,m,.62);m.b[int(.58*SR):int(.62*SR)]*=.05
    for d,g,p in((.62,1.2,0),(.79,1,-.6),(.87,.9,.6),(.98,1,-.4),(1.52,.6,.4),(1.84,.7,-.2)):m.add(thump(),d,g*.45,p)
    for c,d,g,p in((crk,1.0,.4,.5),(crk2,1.5,.45,-.5),(crk3,1.85,.5,.2)):m.add(pit(c,[(0,.8)]),d,g,p)
    b=wet(m.b,room(.8,4200),.22);
    # 暗転：遠のいて、引きずられる
    t=np.arange(len(b))/SR;q=np.clip((t-2.25)/.3,0,1)[:,None];b=b*(1-q)+fl(b,'low',420)*q*.8
    d=Mix(4.2)
    for i in range(4):
        r=pit(wood,[(0,.5+.06*i)])[int(.2*i*SR):][:int(.3*SR)];r=r*np.hanning(len(r));d.add(fl(r,'low',700),2.5+i*.36,.3,(-1)**i*.25);d.add(thump(.25,60,30),2.5+i*.36,.35)
    b=lim(b+wet(d.b,room(.7,900),.5));b[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None];save(b,'attack_'+K)
    m=Mix(2.4);body(K,m,.02,False);b=lim(wet(m.b,room(1.6,2600),.6));b[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None];save(b,'cry_'+K,80)
m=Mix(1.0)
for c,t0,g,p in((crk2,0,.7,-.2),(crk3,.11,.5,.2),(crk,.26,.8,0)):m.add(pit(c,[(0,.62)])[:int(.2*SR)]*np.exp(-np.arange(int(.2*SR))/SR*16),t0,g,p)
save(lim(wet(m.b,room(.6,3500),.4)),'neck',80)

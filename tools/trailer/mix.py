import numpy as np,subprocess,scipy.signal as sg
from scipy.io import wavfile
SR=44100;D='/home/claude/mihariban/snd/'
def ld(n,g=1,lp=0,r=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+n+'.mp3','-ac','1','-ar',str(int(SR/r)),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    if lp:x=sg.sosfilt(sg.butter(2,lp,'low',fs=SR,output='sos'),x)
    return x*g
import json;T=json.load(open('t.json'));E=T['end_'];y=np.zeros((int(E*SR)+1,2))
def put(x,t,pan=0,fo=0):
    i=int(t*SR);x=x[:len(y)-i].copy()
    if fo:k=min(len(x),int(fo*SR));x[-k:]*=np.linspace(1,0,k)
    y[i:i+len(x),0]+=x*min(1,1-pan);y[i:i+len(x),1]+=x*min(1,1+pan)
off=T['end']+4.35
dr=ld('dread',.30);dr=np.tile(dr,4)[int(6*SR):];n=int(off*SR);dr=dr[:n]*np.interp(np.arange(n)/SR,[0,2.5,T['turn'],T['turn']+1.0,T['turn']+1.4,T['run'],T['run']+.3,T['hide'],T['hide']+.5,T['blk0'],T['blk0']+.2,T['w'],T['w']+.3,T['out'],T['x']-.02,T['x']+.02,T['y'],T['end'],off],[0,1,1,.35,1.4,1.4,.7,.7,1.1,1.1,.12,.12,1.2,1.4,1.5,.15,.35,1.2,1.7]);k=int(.05*SR);dr[-k:]*=np.linspace(1,0,k);put(dr,0)
st=wavfile.read('/tmp/snd/dl/1-51147-A-25.wav');sr,x=st;x=x/np.abs(x).max();x=sg.sosfilt(sg.butter(2,1400,'low',fs=SR,output='sos'),x)
rng=np.random.default_rng(4)
def step(t,v,pan=0):
    q=np.arange(int(.16*SR))/SR;s=np.sin(2*np.pi*(70+30*np.exp(-q*40))*q)*np.exp(-q*30)+sg.sosfilt(sg.butter(2,900,'low',fs=SR,output='sos'),rng.standard_normal(len(q)))*np.exp(-q*42)*.9;put(s*v,t,pan)
def steps(a,b,g=.62,v=.16):
    t=a+.2;i=0
    while t<b-.1:step(t,v,.12*(-1)**i);t+=g;i+=1
for k,l in(('corr',4.2),('ope',1.8),('hall',1.8),('kura',1.8),('ball',2.3),('moku',2.3),('carry',3.0),('w1',4.0),('end',2.2)):steps(T[k],T[k]+l)
steps(T['w1']+.13,T['w1']+3.9,.58,.1);steps(T['w1']+.31,T['w1']+3.9,.66,.08)
steps(T['run'],T['hide'],.29,.3);steps(T['out'],T['x'],.3,.3)
step(T['end']+2.75,.24,-.5);step(T['end']+3.5,.3,-.35)
put(ld('creak1',.55),T['cam']+1.55,.4)
for c in('cam','ans','w2'):put(ld('ng',.10),T[c])
for c in('ope','hall','kura','ball','moku'):put(ld('thud',.55),T[c]-.02)
put(ld('giggle',.16,1500,.85),T['carry']+1.6,-.6);put(ld('thud',.4),T['ans']+.4)
put(ld('piano',.16,1200,.8),T['moku']+.3,.4)
put(ld('breath',.35),T['d']+.2,-.6)
put(ld('piano',.35,r=.7),T['turn']+1.25);put(ld('thud',.8),T['turn']+1.2);put(ld('riser',.4),T['turn']-.2,fo=.3)
ch=ld('chase',.5);L_=T['hide']-T['run'];put(ch[int(.03*SR):int((L_+.35)*SR)],T['run'],0,.35);put(ld('breath',.6,r=1.25),T['run']+.2);put(ld('slam',.8),T['hide']-.05)
put(ld('heart',.55),T['hide']+.5);put(ld('heart',.6),T['hide']+2.0)
for q,v,pn in((.75,.12,-.6),(1.15,.18,-.4),(1.5,.26,-.15),(2.85,.22,.2),(3.25,.14,.45)):put(ld('drag',v,1600)[:int(.42*SR)],T['hide']+q,pn,.2)
put(ld('whisper',.35),T['hide']+1.7,.2,.5)
for q in(.15,.5):put(ld('thud',.35),T['jail']+q)
put(ld('knock',.45),T['jail']+1.55,.3);put(ld('unlock',.4),T['jail']+2.65);put(ld('creak2',.5),T['jail']+2.85,.2)
put(ld('thud',.9),T['w']+.1);put(ld('riser',.35),T['w']-.6,fo=.3)
put(ld('click',.9),T['w1']+1.75);put(ld('click',.6),T['w1']+2.05);put(ld('whisper',.2),T['w1']+2.0,-.7,.4)
put(ld('power',.5,1200,.8)[:int(1.0*SR)],T['w2']+1.45,0,.5);put(ld('thud',.7),T['w2']+1.5);put(ld('giggle',.14,1400,.8),T['w2']+2.4,.7)
put(ld('heart',.6),T['w3']+.1);put(ld('heart',.7),T['w3']+1.3)
for q in(1.55,1.7,3.35):put(ld('lever',.16,3000,1.6)[:int(.12*SR)],T['w3']+q)
put(ld('jump2',.55),T['w3']+2.42,0,.4)
def buzz(t,l,v=.17):
    q=np.arange(int(l*SR))/SR;x=sum(sg.square(2*np.pi*f*q)*a for f,a in((466,.5),(470,.5),(932,.25)));x=sg.sosfilt(sg.butter(2,2600,'low',fs=SR,output='sos'),x);e=np.minimum(1,np.minimum(q/.012,(l-q)/.05));put(x*e*v,t)
t=T['out']+.1
while t<T['x']-.1:
    r=(t-T['out'])/4;g=.5 if r<.45 else .26;buzz(t,min(g*.55,T['x']-t-.02));t+=g
put(ld('breath',.5,r=1.3),T['out']+.2);put(ld('slam',1.0),T['x']-.03);put(ld('cry_b',.32,1300,.9),T['x']+.35,.3,.6);put(ld('drag',.3,1500),T['x']+1.0,-.3,.4)
for i in range(5):put(ld('click',.35,2500,.7),T['v0']+.05+i)
put(ld('whisper',.22),T['y']+.6,-.8,.5)
for q in(2.4,3.1,3.9,4.35):put(ld('lever',.16,3000,1.6)[:int(.12*SR)],T['end']+q)
put(ld('heart',.5),off+.15);put(ld('breath',.8),off+.35,.85,.2);put(ld('knock',.0),off)
t=T['t'];put(ld('jump',1.0),t);put(ld('jump3',.6),t);put(ld('laugh',.12,900,.8),t+1.9,-.5,.6)
y=np.tanh(y*1.15);y*=.89/np.abs(y).max();wavfile.write('mix.wav',SR,(y*32767).astype('i2'));print(E,20*np.log10(np.sqrt((y**2).mean())))

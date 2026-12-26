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
dr=ld('dread',.30);dr=np.tile(dr,2)[int(6*SR):];n=int(off*SR);dr=dr[:n]*np.interp(np.arange(n)/SR,[0,2.5,T['turn'],T['turn']+1.0,T['turn']+1.4,off],[0,1,1,.35,1.5,1.7]);k=int(.05*SR);dr[-k:]*=np.linspace(1,0,k);put(dr,0)
st=wavfile.read('/tmp/snd/dl/1-51147-A-25.wav');sr,x=st;x=x/np.abs(x).max();x=sg.sosfilt(sg.butter(2,1400,'low',fs=SR,output='sos'),x)
rng=np.random.default_rng(4)
def step(t,v,pan=0):
    q=np.arange(int(.16*SR))/SR;s=np.sin(2*np.pi*(70+30*np.exp(-q*40))*q)*np.exp(-q*30)+sg.sosfilt(sg.butter(2,900,'low',fs=SR,output='sos'),rng.standard_normal(len(q)))*np.exp(-q*42)*.9;put(s*v,t,pan)
for a,b in((T['corr'],T['cam']),(T['ope'],T['ope']+2.5),(T['hall'],T['hall']+2.5),(T['kura'],T['kura']+2.5),(T['end'],T['end']+2.2)):
    t=a+.2;i=0
    while t<b-.1:step(t,.16,.12*(-1)**i);t+=.62;i+=1
# 立ち止まったあとの、ひとつ余分な足音
step(T['end']+2.75,.24,-.5);step(T['end']+3.5,.3,-.35)
put(ld('creak1',.55),T['cam']+1.55,.4);put(ld('ng',.10),T['cam'])
for c in('ope','hall','kura'):put(ld('thud',.55),T[c]-.02)
put(ld('breath',.35),T['d']+.2,-.6)
put(ld('piano',.35,r=.7),T['turn']+1.25);put(ld('thud',.8),T['turn']+1.2);put(ld('riser',.4),T['turn']-.2,fo=.3)
for q in(2.4,3.1,3.9,4.35):put(ld('lever',.16,3000,1.6)[:int(.12*SR)],T['end']+q)
put(ld('heart',.5),off+.15);put(ld('breath',.8),off+.35,.85,.2);put(ld('knock',.0),off)
t=T['t'];put(ld('jump',1.0),t);put(ld('jump3',.6),t);put(ld('laugh',.12,900,.8),t+1.9,-.5,.6)
y=np.tanh(y*1.15);y*=.89/np.abs(y).max();wavfile.write('mix.wav',SR,(y*32767).astype('i2'));print(E,20*np.log10(np.sqrt((y**2).mean())))

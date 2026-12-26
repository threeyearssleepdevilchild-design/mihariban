# ふだん小さく流れる不気味な曲（48秒でつながる）。合成音と、既存のCC0音源 piano だけで作る
import os,sys
os.makedirs('/tmp/s3',exist_ok=True)
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mkrage.py')).read().split("c=[norm(ld('cry_'")[0].replace("/tmp/s2/","/tmp/s3/")
exec(src)
L=48.0;n=int(L*SR);t=np.arange(n)/SR;TAU=2*np.pi
q=lambda f:np.round(f*L)/L              # ループの端でぴったり閉じる周波数
def lfo(k,p=0):return .5+.5*np.sin(TAU*k*t/L+p)
def cv(x,sec,cut):                      # 端がつながる残響
    m=int(SR*sec);ir=rng.standard_normal(m)*np.exp(-np.arange(m)/m*6);ir=lp(ir,cut);ir/=np.sqrt((ir**2).sum());h=np.zeros(n);h[:m]=ir
    return np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(h),n)
def nz(a,b):                            # 端がつながる帯域ノイズ
    F=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/SR);F*=np.exp(-((np.log(f+1)-np.log((a*b)**.5))/(np.log(b/a)*.42))**2);x=np.fft.irfft(F,n);return x/x.std()
y=np.zeros(n)
# 低いうなり（スマホでも聞こえるよう、倍音を混ぜる）
for f,v,k,p in((55,.55,2,0),(58.3,.4,3,1),(110,.35,2,2),(116.5,.28,5,0),(164.8,.16,3,4)):y+=np.sin(TAU*q(f)*t+.4*np.sin(TAU*3*t/L))*v*(.35+.65*lfo(k,p))
# 半音でぶつかる、遠い合唱のような和音。音程がわずかに揺れる
w=np.zeros(n)
for i,(f,v) in enumerate(((220,.3),(233.1,.26),(329.6,.2),(349.2,.18),(466.2,.13),(622.3,.08))):
    for d in(-1.1,0,1.3):w+=np.sin(TAU*q(f+d)*t+1.6*np.sin(TAU*(5+i)*t/L+i)+.12*np.sin(TAU*q(4.6+.2*i)*t))*v*lfo(1+i%4,i*1.7)**1.6
y+=cv(w,3.2,1800)*.5+w*.12
# 風のような息
y+=nz(300,900)*.09*lfo(4,1)**2+nz(900,2200)*.03*lfo(3,3)**3
# 調子の外れた、遠いピアノを逆再生で。足音と紛れないよう、立ち上がりはなくす
p=norm(ld('piano'));a=np.zeros(n)
for at,r,v in((6,.5,.5),(15.5,.53,.4),(24,.375,.55),(33,.47,.4),(41,.5,.35)):
    x=sp(p,r)[::-1][:int(SR*3.6)];x=x*np.hanning(len(x));idx=(int(at*SR)+np.arange(len(x)))%n;np.add.at(a,idx,x*v)
y+=cv(a,3.5,1500)*.8+a*.1
y=np.tanh(y/y.std()*.16*1.1);out('dread',y,1,'6')
print('rms',20*np.log10(y.std()),'peak',np.abs(y).max(),'継ぎ目',abs(y[0]-y[-1]))

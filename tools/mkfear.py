# 気配の音と、びっくりの音の追加分。素材は mkjump.py と同じ CC0 録音と合成音
import re
src=open('/home/claude/mihariban/tools/mkjump.py').read();exec(src[:src.index("out('jump'")])
kn=ld('3-144510-A-30',0,.95)
ramp=lambda n,a,b:np.linspace(a,b,n)
# 一撃その2：金属をこする悲鳴と、逆再生の吸い込み
t=np.arange(int(1.7*SR))/SR;z=np.zeros(len(t))
for f in(1210,1277,1893,2011,2790,3105):z+=np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*(11+f*.003)*t)+.25*np.exp(-t*9)))/SR+2.2*np.sin(2*np.pi*f*.503*t))
z=z*np.minimum(1,t/.004)*np.exp(-t*2.8)
out('jump2',verb(lay([(z/np.abs(z).max(),.0,.8),(thump(.9,170,30),0,1.3),(sp(cat,[1.3,.7,.5]),0,.8),(F(ex,'high',700),0,.45)],1.8),1.3,.25),2.1,2.4)
# その3：低い咆哮と床の抜けるような衝撃
out('jump3',verb(lay([(thump(1.2,90,24),0,1.6),(sp(cow,[1.6,.9,.6]),0,.9),(sp(pig,[.6,.9,.45]),.02,.9),(F(rng.standard_normal(int(.5*SR)),'low',900)*np.exp(-np.arange(int(.5*SR))/SR*9),0,.7)],2.),1.4,.3),2.3,2.7)
# その4：息を吸って、耳もとで叫ぶ
b=sp(br,1.1)[:int(.32*SR)][::-1]*ramp(int(.32*SR),.1,1) if len(sp(br,1.1))>int(.32*SR) else sp(br,1.1)
out('jump4',verb(lay([(sp(wom,[1.9,1.5,1.1]),0,1),(sp(girl2,[1.7,1.2]),.01,.8),(hit(1.4),0,.55),(thump(.7),0,1)],1.8),.9,.22),2.,2.6)
# 気配
out('knock',verb(lay([(sp(kn1,.8),0,.8),(sp(kn1,.78),.42,.85),(sp(kn1,.76),.84,1)],1.4),1.1,.4,2600),1.9,1.1)
out('breath',F(verb(lay([(sp(br,.72),0,1),(sp(br,.5),.5,.35)],2.8),.4,.12),'band',[180,5200]),2.8,1.2)
out('thud',verb(lay([(thump(.5,80,34),0,1),(sp(kn1,.4),.02,.7),(sp(crk,.8),.3,.5)],1.4),1.8,.7,1500),2.4,1.3)
t=np.arange(int(3.6*SR))/SR;s=sp(wom,[.62,.55,.5]);env=np.interp(t,[0,.4,3,3.6],[0,1,.8,0]);q=np.zeros(len(t));q[:min(len(s),len(t))]=s[:len(t)]
g_=np.concatenate([sp(girl[int(.1*SR):int(.42*SR)],r)*np.hanning(len(sp(girl[int(.1*SR):int(.42*SR)],r))) if 1 else 0 for r in(.55,.6,.5,.66,.52)]);out('sob',verb(F(lay([(g_,.0,1),(sp(br,.9),1.2,.4)],3.4),'low',2600),1.6,.6,2200),3.6,1)
t=np.arange(int(4.2*SR))/SR;z=np.zeros(len(t))
for i,f in enumerate((55,58.3,82.4,87.3,110,116.5,233,247)):z+=np.sin(2*np.pi*np.cumsum(f*(1+.12*(t/4.2)**2))/SR+i)*(1+.6*np.sin(2*np.pi*(1.3+i*.37)*t))/(1+i*.3)
out('riser',F(z,'low',900)*(t/4.2)**2.2+F(rng.standard_normal(len(t)),'band',[300,1600])*(t/4.2)**4*.6,4.2,1.2)

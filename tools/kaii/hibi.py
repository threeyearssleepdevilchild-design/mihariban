from mk import *
from PIL import Image
P=[('body',(0,0,0),part(3,0,(-.75,-.02,-.62),(.75,1.56,.62),.011,9000))]
P.append(('head',(0,1.46,0),part(3,1,(-.36,1.3,-.36),(.36,2.13,.36),.0052,17000,(0,1.46,0))))
a=[[-1,1.15,-.05,-.95,1.75,.15],[1,1.15,-.05,.95,1.82,.12],[-1,1.0,-.05,-1.08,1.2,.4],[1,1.0,-.05,1.1,1.25,.42],[-1,.9,.0,-.88,.55,.72],[1,.9,.0,.92,.6,.7]]
for i,q in enumerate(a):
    s=(q[0]*.22,q[1],q[2]);e=q[3:];m=[(x+y)/2+d for x,y,d in zip(s,e,(q[0]*.1,-.2 if q[4]>1.4 else .12,-.12))]
    lo=[min(s[k],e[k],m[k])-(.34 if k!=2 else .3) for k in range(3)];hi=[max(s[k],e[k],m[k])+(.34 if k!=2 else .36) for k in range(3)]
    P.append((f'arm{i}',s,part(3,i+2,lo,hi,.0068,2200,s)))
save('hibi.bin',P,dict(h=eyes(3)))
subprocess.check_call(['./x','t','t.f']);t=np.fromfile('t.f','f4').reshape(768,768,3);Image.fromarray((np.clip(t,0,1)**(1/2.2)*255).astype('u1')).save('hibi.jpg',quality=88)

from mk import *
P=[('body',(0,0,0),part(5,-1,(-1.15,.42,-.06),(1.15,2.5,.8),.0085,32000,keep=lambda c:c[:,2]>.004))];save('kabe.bin',P,dict(h=eyes(5)))

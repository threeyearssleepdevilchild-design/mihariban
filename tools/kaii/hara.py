from mk import *
P=[('body',(0,0,0),part(1,-1,(-1.25,-.0,-.5),(1.45,1.9,1.5),.0125,26000,keep=lambda c:c[:,1]<1.77)),('body',(0,0,0),part(1,-1,(-.36,1.7,-.42),(.36,2.42,.42),.0055,11000,keep=lambda c:c[:,1]>1.75))];save('hara.bin',P,dict(h=eyes(1)))

import sys,numpy as np,cv2
def go(raw,W,H,out):
    a=np.fromfile(raw,np.float32).reshape(H,W,3)
    b=cv2.GaussianBlur(np.maximum(a-.55,0),(0,0),W/60);a=a+b*.5
    a=a*1.25;a=(a*(2.51*a+.03))/(a*(2.43*a+.59)+.14);a=np.clip(a,0,1)**(1/2.2)
    y,x=np.mgrid[0:H,0:W];d=np.hypot((x-W/2)/(W/2),(y-H/2)/(H/2));a*=np.clip(1.12-.42*d**2,0,1)[...,None]
    n=np.random.default_rng(1).normal(0,.018,(H,W,1)).astype(np.float32);a=np.clip(a+n*(1-a*.5),0,1)
    cv2.imwrite(out,(a[...,::-1]*255).astype(np.uint8))
if __name__=='__main__':go(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])

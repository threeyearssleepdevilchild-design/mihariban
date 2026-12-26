#include <cmath>
#include <cstdint>
#include <cstring>
#include <algorithm>
static inline float h(int x,int y,int z,int s){uint32_t n=x*374761393u+y*668265263u+z*2147483647u+s*1274126177u;n=(n^(n>>13))*1274126177u;n^=n>>16;return (n&0xffffff)/16777215.f;}
static inline float vn(float x,float y,float z,int s){int a=floorf(x),b=floorf(y),c=floorf(z);x-=a;y-=b;z-=c;x=x*x*x*(x*(x*6-15)+10);y=y*y*y*(y*(y*6-15)+10);z=z*z*z*(z*(z*6-15)+10);
 #define L(p,q,t)((p)+((q)-(p))*(t))
 return L(L(L(h(a,b,c,s),h(a+1,b,c,s),x),L(h(a,b+1,c,s),h(a+1,b+1,c,s),x),y),L(L(h(a,b,c+1,s),h(a+1,b,c+1,s),x),L(h(a,b+1,c+1,s),h(a+1,b+1,c+1,s),x),y),z);}
extern "C"{
void fbm(const float*p,int n,float f,int oct,int seed,int ridge,float*o){
#pragma omp parallel for
 for(int i=0;i<n;i++){float a=.5,t=0,q=f,w=0;for(int k=0;k<oct;k++){float v=vn(p[i*3]*q+k*7.3f,p[i*3+1]*q+k*3.1f,p[i*3+2]*q+k*5.7f,seed+k);if(ridge)v=1-fabsf(v*2-1);t+=a*v;w+=a;a*=.5;q*=2.03f;}o[i]=t/w;}}
void worley(const float*p,int n,float f,int seed,float*o,float*o2){
#pragma omp parallel for
 for(int i=0;i<n;i++){float x=p[i*3]*f,y=p[i*3+1]*f,z=p[i*3+2]*f;int a=floorf(x),b=floorf(y),c=floorf(z);float d1=9,d2=9;for(int u=-1;u<2;u++)for(int v=-1;v<2;v++)for(int w=-1;w<2;w++){float X=a+u+h(a+u,b+v,c+w,seed)-x,Y=b+v+h(a+u,b+v,c+w,seed+9)-y,Z=c+w+h(a+u,b+v,c+w,seed+19)-z,d=X*X+Y*Y+Z*Z;if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}o[i]=sqrtf(d1);o2[i]=sqrtf(d2);}}
// 三角形をテクスチャに描く。K チャンネルを補間
void rast(const float*uv,const float*at,int K,const int*tri,int nt,int W,int H,float*out,uint8_t*m){
 for(int t=0;t<nt;t++){const int*q=tri+t*3;float x[3],y[3];for(int k=0;k<3;k++){x[k]=uv[q[k]*2]*W-.5f;y[k]=(1-uv[q[k]*2+1])*H-.5f;}
  float d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);if(fabsf(d)<1e-9)continue;int x0=std::max(0,(int)floorf(std::min({x[0],x[1],x[2]}))),x1=std::min(W-1,(int)ceilf(std::max({x[0],x[1],x[2]}))),y0=std::max(0,(int)floorf(std::min({y[0],y[1],y[2]}))),y1=std::min(H-1,(int)ceilf(std::max({y[0],y[1],y[2]})));
  for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){float b=((i-x[0])*(y[2]-y[0])-(x[2]-x[0])*(j-y[0]))/d,c=((x[1]-x[0])*(j-y[0])-(i-x[0])*(y[1]-y[0]))/d,a=1-b-c;float e=-.002f;if(a<e||b<e||c<e)continue;float*o=out+(size_t)(j*W+i)*K;for(int k=0;k<K;k++)o[k]=a*at[q[0]*K+k]+b*at[q[1]*K+k]+c*at[q[2]*K+k];m[j*W+i]=1;}}}
}

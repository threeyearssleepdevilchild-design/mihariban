// 怪異コンセプトアート用の小さなレンダラー（SDF レイマーチ）
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}};
V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}V operator*(V a,F k){return V(a.x*k,a.y*k,a.z*k);}V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}V operator/(V a,V b){return V(a.x/b.x,a.y/b.y,a.z/b.z);}
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}F len(V a){return sqrtf(dot(a,a));}V nrm(V a){return a*(1/(len(a)+1e-9f));}V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;}F mixf(F a,F b,F t){return a+(b-a)*t;}V mix(V a,V b,F t){return a+(b-a)*t;}F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
F smin(F a,F b,F k){F h=max(k-fabsf(a-b),0.f)/k;return min(a,b)-h*h*k*.25f;}F smax(F a,F b,F k){return -smin(-a,-b,k);}
V rx(V p,F a){F c=cosf(a),s=sinf(a);return V(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}V ry(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}V rz(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
F hs(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777215.f;}
F ns(V p){int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);F u=p.x-X,v=p.y-Y,w=p.z-Z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);F r=0;for(int i=0;i<8;i++)r+=hs(X+(i&1),Y+(i>>1&1),Z+(i>>2))*((i&1)?u:1-u)*((i>>1&1)?v:1-v)*((i>>2)?w:1-w);return r;}
F fbm(V p,int o=4){F a=.5,r=0;for(int i=0;i<o;i++){r+=a*ns(p);p=p*2.03f+V(3.1,1.7,5.3);a*=.5;}return r;}
F ell(V p,V r){F a=len(p/r),b=len(p/(r*r));return a<1e-4?-min(r.x,min(r.y,r.z)):a*(a-1)/b;}
F cap(V p,V a,V b,F r1,F r2){V pa=p-a,ba=b-a;F h=cl(dot(pa,ba)/dot(ba,ba));return len(pa-ba*h)-mixf(r1,r2,h);}
F bx(V p,V b,F r){V q(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);return len(V(max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)))+min(max(q.x,max(q.y,q.z)),0.f)-r;}
int S=1,PART=-1,NR=1;
enum{WALL,FLOOR,CEIL,SKIN,FLESH,BONE,EYE,HAIR,CLOTH,PORC,VOIDM,WOOD,PAPER};
struct R{F d;int m;F a;};void U(R&r,F d,int m,F a=0){if(d<r.d){r.d=d;r.m=m;r.a=a;}}
// ---- 管（腸・首・腕）----
struct Tube{vector<V>p;vector<F>r;int m;V c;F R;};vector<Tube>T;
void addT(vector<V>c,F r0,F r1,int m,int sub=8,F wob=0){Tube t;t.m=m;int n=c.size();for(int i=0;i<n-1;i++)for(int j=0;j<sub;j++){F u=j/(F)sub;V a=c[max(i-1,0)],b=c[i],d=c[i+1],e=c[min(i+2,n-1)];V q=(b*2.f+(d-a)*u+(a*2.f-b*5.f+d*4.f-e)*(u*u)+(b*3.f-a-d*3.f+e)*(u*u*u))*.5f;F k=(i+u)/(n-1);t.p.push_back(q);t.r.push_back(mixf(r0,r1,k)*(1+wob*sinf(k*n*9)));}
 t.p.push_back(c[n-1]);t.r.push_back(r1);V s;for(V q:t.p)s=s+q;t.c=s*(1.f/t.p.size());t.R=0;for(size_t i=0;i<t.p.size();i++)t.R=max(t.R,len(t.p[i]-t.c)+t.r[i]);T.push_back(t);}
F tube(const Tube&t,V p,F cur,F k=.05){F b=len(p-t.c)-t.R;if(b>cur+.1f)return b;F d=1e9;for(size_t i=0;i+1<t.p.size();i++){F q=cap(p,t.p[i],t.p[i+1],t.r[i],t.r[i+1]);d=t.m==FLESH?smin(d,q,.02f):min(d,q);}return d;}
// ---- 顔 ----  戻り: 皮膚の距離。eye/teeth/口の中は別に返す
struct Hd{F skin,eye,teeth,in;V ec;};
F LID=.028;Hd head(V p,F mw,F mh,F gaunt=1,F sock=1,F eyer=.058){Hd h;F d=ell(p-V(0,.12,-.06),V(.35,.42,.42));d=smin(d,ell(p-V(0,-.24-mh*.5f,.07),V(.21,.25+mh*.45f,.24)),.16f);F ax=fabsf(p.x);V s(ax,p.y,p.z);
 d=smin(d,len(s-V(.2,-.06,.22))-.085f,.1f);d=smin(d,cap(s,V(0,.12,.33),V(.17,.1,.28),.045f,.04f),.08f);if(S==3){d=smin(d,cap(p,V(0,.06,.35),V(0,-.075,.4),.014f,.024f),.06f);d=smin(d,ell(s-V(.03,-.215,.325),V(.045,.017,.035)),.025f);d=smin(d,ell(p-V(0,-.25,.325),V(.045,.02,.035)),.025f);}else{d=smin(d,cap(p,V(0,.07,.36),V(0,-.09,.45),.026f,.045f),.05f);d=smin(d,len(s-V(.035,-.095,.415))-.03f,.03f);}
 if(S!=3)d=smax(d,-ell(s-V(.215,-.25,.24),V(.07,.14,.1)),.09f*gaunt);d=smax(d,-ell(s-V(.135,.015,.4),V(.085*sock,.062*sock,.12)),.05f);d=smin(d,ell(s-V(.34,.0,-.03),V(.035,.1,.06)),.03f);
 V mc=p-V(0,-.27-mh*.25f,.34);F mo=ell(mc,V(mw,mh,.24));F lip=fabsf(ell(mc-V(0,0,-.02),V(mw*1.12f,mh*1.12f+.012f,.28)))-.02f;(void)lip;d=smax(d,-mo,.03f);
 h.ec=s-V(.135,.012,.315);h.eye=len(h.ec)-eyer;h.in=max(ell(mc,V(mw*1.25f,mh*1.25f,.2)),p.z-.26f);h.teeth=1e9;
 if(mo<.12f){for(int j=0;j<2;j++){F y=j?-1:1;int n=7;for(int i=0;i<n;i++){F u=(i-(n-1)*.5f)/(n*.5f);F x=u*mw*.86f,yy=y*mh*.88f*sqrtf(max(0.f,1-u*u*.9f));V a(x,yy+y*.02f,.0),b(x*.95f,yy-y*(.035f+.012f*hs(i,j,3)),.012f);h.teeth=min(h.teeth,cap(mc-V(0,0,-.03-.1*u*u),a,b,.019f,.011f));}}}
 F ld=max(len(h.ec)-eyer*1.2f,-ell(h.ec-V(0,-.004,.07),V(.066,LID,.12)));d=smin(d,ld,.022f);d=smin(d,cap(s,V(.09,-.045,.385),V(.185,-.04,.335),.008f,.006f),.03f);h.skin=d;return h;}
F hand(V p,F sp,F curl){F d=bx(p-V(0,.05,0),V(.05,.06,.02),.02f);for(int i=0;i<5;i++){bool th=i==4;F a=th?-1.0f:(i-1.5f)*sp;V b=th?V(-.045,.02,0):V((i-1.5f)*.028f,.1,0),dir(sinf(a),cosf(a),0);F L=th?.07f:(i==0||i==3?.085f:.1f);V m=b+dir*L,e=m+V(dir.x*cosf(curl),dir.y*cosf(curl),sinf(curl))*(L*.9f),e2=e+V(dir.x*cosf(curl*2),dir.y*cosf(curl*2),sinf(curl*2))*(L*.65f);d=smin(d,cap(p,b,m,.014f,.0125f),.015f);d=min(d,cap(p,m,e,.0125f,.011f));d=min(d,cap(p,e,e2,.011f,.006f));}return d;}
// 向きを持った部品
struct Fr{V o,x,y,z;F s;V loc(V p)const{V q=p-o;return V(dot(q,x),dot(q,y),dot(q,z))*(1/s);}};
Fr look(V o,V z,V up,F s,F roll=0){Fr f;f.o=o;f.s=s;f.z=nrm(z);f.x=nrm(cross(up,f.z));f.y=cross(f.z,f.x);V a=f.x*cosf(roll)+f.y*sinf(roll),b=f.y*cosf(roll)-f.x*sinf(roll);f.x=a;f.y=b;return f;}
struct HP{Fr f;F mw,mh,sock;};vector<HP>HS;struct HA{Fr f;F sp,cu;};vector<HA>HD;
void room(R&r,V p){F bump=.004f*fbm(p*9.f,2);U(r,p.y,FLOOR);U(r,2.6f-p.y,CEIL);F x=1.35f-fabsf(p.x);U(r,x-bump,WALL);U(r,p.z+8,WALL);if(p.y<1.02f)U(r,max(x-.025f,p.y-1.f),WOOD);U(r,max(x-.05f,fabsf(p.y-1.f)-.03f),WOOD);U(r,max(x-.04f,p.y-.13f),WOOD);}
F twp(V p){return (fbm(p*14.f,3)-.45f);}
#include "n.inc"
R mapS(V p){if(S>=6)return mapN(p);R r{1e9,0,0};
 if(S!=5&&!NR)room(r,p);
 if(S==1){ // ハラワタ
  V q=p-V(0,1.28,0);if(len(q)<1.6f){V t=rx(q,.12f);F dn=.012f*twp(p);F to=ell(t-V(0,.28,0),V(.39,.38,.22));to=smin(to,ell(t-V(0,-.2,0),V(.25,.3,.16)),.14f);to=smin(to,ell(t-V(0,-.5,.0),V(.235,.17,.16)),.1f);F ax=fabsf(t.x);to=smin(to,cap(V(ax,t.y,t.z),V(.08,.55,0),V(.36,.5,0),.08f,.085f),.08f);
   F cav=ell(t-V(0,.02,.2),V(.15+.045*sinf(t.y*5),.5,.24));F sk=smax(to,-cav,.035f);U(r,sk+dn,SKIN,ss(.09f,.0f,cav));F in=max(to+.045f,cav-.05f);U(r,in+.03f*(fbm(p*7.f,3)-.5f),FLESH,1);
   for(int s=-1;s<2;s+=2)for(int i=0;i<7;i++){F y=.43f-i*.105f;F L=.2f+.05f*sinf(i*1.1f+.4f);V a(s*(.15f+.015f*i*(i<4)),y,.13f),b(s*(.26f+.03f*sinf(i*2.f)),y+.05f,.13f+L),c(s*(.1f+.03f*(i%3)),y+.0f,.2f+L*1.35f);F d=min(cap(t,a,(a+b)*.5f+V(s*.05f,0,0),.022f,.02f),min(cap(t,(a+b)*.5f+V(s*.05f,0,0),b,.02f,.016f),cap(t,b,c,.016f,.004f)));U(r,d+.003f*twp(p),BONE,ss(.35f,.1f,t.z));}
   F org=1e9;V os[6]={V(-.07,.3,.1),V(.08,.24,.1),V(0,.06,.12),V(-.06,-.1,.13),V(.07,-.16,.12),V(0,.36,.09)};F rr[6]={.1,.11,.11,.09,.1,.07};for(int i=0;i<6;i++)org=smin(org,len(t-os[i])-rr[i],.05f);U(r,org+.03f*(fbm(p*16.f,3)-.5f),FLESH,.6f);}
  for(auto&t:T){F d=tube(t,p,r.d);if(t.m==FLESH&&d<.12f)d+=.008f*sinf(p.x*70)*sinf(p.y*64)*sinf(p.z*66)+.012f*twp(p);if(t.m==SKIN&&d<.1f)d+=.006f*twp(p);U(r,d,t.m,t.m==FLESH?.35f:0);}
 }
 if(S==4){F b=len((p-V(0,1.12,0))/V(1.12,1,.9));b=(b-.52f)*.88f;if(b<r.d+.6f)b+=.09f*(fbm(p*3.f,3)-.5f);r=r.d<b?r:R{b,SKIN,.25f};for(auto&t:T){F d=tube(t,p,r.d);if(d<r.d+.12f){F o=r.d;if(r.m==SKIN&&o<.2f){r.d=smin(o,d+.006f*twp(p),.09f);}else U(r,d+.006f*twp(p),SKIN,.1f);}}}
 if(S==2){ // ナガクビ
  for(auto&t:T){F d=tube(t,p,r.d);if(d<.1f)d+=.006f*twp(p)+.004f*sinf(p.z*60+p.x*20);U(r,d,t.m);}
  V q=p-V(-.72,0,-3.6);if(len(q-V(0,.7,0))<1.7f){F a=atan2f(q.x,q.z),rr=len(V(q.x,0,q.z));F hY=q.y;F ra=mixf(.52f,.17f,ss(0.f,1.25f,hY))+.025f*sinf(a*9)*ss(1.1f,.0f,hY);F d=max((rr-ra)*.7f,max(-hY,hY-1.42f));d=smin(d,ell(q-V(0,1.28,0),V(.27,.16,.16)),.1f);U(r,d,CLOTH);for(int s=-1;s<2;s+=2){F d2=bx(rz(q-V(s*.3,.92,.08),s*.12f),V(.1,.4,.1),.07f);U(r,d2+.012f*sinf(q.x*60),CLOTH);}U(r,bx(q-V(0,.93,.0),V(.235,.13,.215),.08f),CLOTH,1);}
 }
 if(S==3&&PART<1){ // ヒビワレ
  V q=p-V(0,0,0);if(len(q-V(0,.8,0))<1.7f){F a=atan2f(q.x,q.z),rr=len(V(q.x,0,q.z*1.15f));F ra=mixf(.62f,.2f,powf(ss(-.1f,1.2f,q.y),.8f))+.03f*sinf(a*8+1)*ss(.9f,.0f,q.y);F d=max((rr-ra)*.65f,q.y-1.36f);d=smin(d,ell(q-V(0,1.2,0),V(.3,.17,.17)),.1f);U(r,d,CLOTH);U(r,bx(q-V(0,.87,.0),V(.285,.13,.25),.1f),CLOTH,1);for(int s=-1;s<2;s+=2){V w=rz(q-V(s*.36,.8,.08),s*.2f);U(r,max(bx(w,V(.15,.36,.07),.04f),-bx(w-V(0,-.35,0),V(.12,.1,.05),.02f)),CLOTH,2);}
   for(int s=-1;s<2;s+=2)U(r,bx(rz(q-V(s*.075,1.27,.155),s*.5f),V(.035,.15,.03),.02f),CLOTH,3);U(r,cap(q,V(0,1.3,0),V(0,1.5,0),.07f,.065f),PORC);}
 }
 for(auto&h:HS){if(S==3&&PART!=1)break;V q=h.f.loc(p);F b=(len(q)-.75f)*h.f.s;if(b>r.d+.05f)continue;F s=h.f.s;Hd g=head(q,h.mw,h.mh,1,h.sock);
  if(S==3){F br=fbm(q*4.f+V(2,0,0),2);F hole=len(q-V(.17,.0,.36))-.25f-.09f*(br-.5f)*2;F sh=max(g.skin,-(g.skin+.035f));sh=max(sh,-hole);U(r,sh*s,PORC,1);U(r,(g.skin+.07f+.04f*(fbm(q*12.f,3)-.5f))*s,FLESH,1);
   for(int k=0;k<3;k++)for(int i=0;i<16-k*4;i++){F a=i*6.283f/(16-k*4)+k*.3f,R0=.185f-k*.045f;V c=V(.135,.0,.25-.055*k);F l=.042f+.028f*hs(i,k,1);U(r,cap(q,c+V(cosf(a)*R0,sinf(a)*R0,0),c+V(cosf(a)*(R0-l),sinf(a)*(R0-l),.03f),.0115f,.002f)*s,BONE,.55f);}
   if(q.x<.02f)U(r,g.eye*s,EYE);U(r,(len(q-V(.17,0,.16))-.05f)*s,EYE,1);
   F hr=ell(q-V(0,.1,-.09),V(.45,.5,.46));hr=smin(hr,bx(q-V(0,-.28,-.14),V(.43,.42,.3),.12f),.1f);F face=bx(q-V(0,-.32,.45),V(.275,.5,.55),.06f);hr=smax(hr,-face,.02f);F gr=0;U(r,(hr+gr)*s*.8f,HAIR);continue;}
  F dn=.012f*(fbm(q*11.f,3)-.45f);if(S==4)dn+=.02f*(fbm(q*5.f,2)-.5f);F sk=(g.skin+dn)*s;if(S==4){F o=r.d;if(r.m==SKIN){F ax=h.f.s*.3f;r.d=smin(o,sk,ax*.55f);F mo=max((ell(q-V(0,-.27-h.mh*.25f,.34),V(h.mw,h.mh,.24)))*s,-1e9f);r.d=smax(r.d,-mo,.02f);V e(fabsf(q.x),q.y,q.z);r.d=smax(r.d,-ell(e-V(.135,.015,.42),V(.08,.055,.12))*s,.025f);}else U(r,sk,SKIN);}else if(S!=5)U(r,sk,SKIN);
  if(S!=5||s>.5f)U(r,g.eye*s,EYE);U(r,g.teeth*s,BONE,.35f);U(r,(g.in+.03f)*s,VOIDM);
  if(S==2){ // 逆さの顔から垂れる髪（q.y+ が頭頂＝下）
   F an=atan2f(q.x,q.z);F hr=ell(q-V(0,.17,-.1),V(.41,.45,.46));F y=q.y;F rr=len(V(q.x*.95f,0,q.z+.12f));F fall=max(rr-(.4f-.09f*ss(.3f,2.6f,y))-.03f*sinf(an*7+y*2),max(.2f-y,y-2.55f-.35f*ns(V(an*5,0,0))));hr=min(hr,fall);F open=ell(q-V(0,-.1,.5),V(.255,.52,.5));F open2=max(fabsf(q.x+.03f*sinf(y*5))-(.22f-.13f*ss(.2f,1.1f,y)),.0f-q.z);hr=max(hr,-min(open,open2+0.f));hr+=.02f*sinf(an*46+3*ns(V(an*4,y*1.2f,0)))+.01f*sinf(an*133+y*3);U(r,hr*s*.55f,HAIR);}
 }
 int ih=-1;for(auto&h:HD){ih++;if(S==3&&PART!=ih+2)continue;V q=h.f.loc(p);F b=(len(q-V(0,.12,0))-.33f)*h.f.s;if(b>r.d+.03f)continue;F d=(hand(q,h.sp,h.cu)+.003f*twp(q*2.f))*h.f.s;if(r.m==SKIN&&S!=2)r.d=smin(r.d,d,.02f);else U(r,d,S==3?PORC:SKIN);}
 int it=-1;if(S==3)for(auto&t:T){it++;if(PART!=it+2)continue;F d=tube(t,p,r.d);U(r,d,PORC,.5f);if(d<.2f)for(size_t i=0;i<t.p.size();i+=(t.p.size()-1)/2)U(r,len(p-t.p[i])-t.r[i]*1.45f,PORC,.5f);}
 if(S==5){ // カベガオ：壁紙の内側から押し出す
  F w=p.z;for(auto&h:HS){V q=h.f.loc(p);F b=(len(q)-.75f)*h.f.s;if(b>w+.5f)continue;Hd g=head(q,h.mw,h.mh,1,.9);F f=(g.skin-.035f)*h.f.s;w=smin(w,f,.26f*h.f.s/.42f);w=smax(w,-(ell(q-V(0,-.27-h.mh*.25f,.45),V(h.mw*.9f,h.mh*.95f,.26)))*h.f.s,.1f);V e(fabsf(q.x),q.y,q.z);w=smax(w,-ell(e-V(.135,.02,.45),V(.075,.055,.13))*h.f.s,.06f);}
  for(auto&t:T){F d=tube(t,p,w+.3f);w=smin(w,d,.16f);}for(auto&h:HD){V q=h.f.loc(p);F b=(len(q-V(0,.12,0))-.33f)*h.f.s;if(b>w+.2f)continue;w=smin(w,(hand(q,h.sp,h.cu)-.012f)*h.f.s,.055f);}
  // 布のように引きつれたしわ
  F wr=0;if(p.z>.004f||w<.2f){F k=ss(.0f,.12f,p.z)*ss(.62f,.2f,p.z);wr=k*.009f*sinf(fbm(V(p.x*2.2f,p.y*2.2f,0),3)*46);}
  U(r,(w+wr)*.75f,PAPER);
 }
 return r;}
V N(V p,F e){F d=mapS(p).d;return nrm(V(mapS(p+V(e,0,0)).d-d,mapS(p+V(0,e,0)).d-d,mapS(p+V(0,0,e)).d-d));}
void mat(R&h,V p,V n,V&c,F&ro,F&sp,F&sss){F f=fbm(p*5.f),g=fbm(p*23.f,3);ro=.7;sp=.04;sss=0;
 switch(h.m){
 case WALL:{c=mix(V(.42,.38,.29),V(.2,.17,.12),ss(.35f,.75f,f));F st=ss(.52f,.72f,fbm(V(p.x*3+p.z*3,p.y*.6f,0)));c=mix(c,V(.09,.06,.04),st*.7f);ro=.85;break;}
 case PAPER:{F u=p.x*5.2f,v=p.y*5.2f;F s=fabsf(fmodf(fabsf(u)+.5f,1)-.5f);c=mix(V(.44,.37,.25),V(.31,.26,.17),ss(.32f,.36f,s));F a=fmodf(fabsf(u)+.5f,1)-.5f,b=fmodf(fabsf(v)+.5f*(((int)floorf(fabsf(u)+.5f))&1),1)-.5f;F fl=fabsf(fabsf(a)+fabsf(b)*.7f-.2f)-.035f;fl=min(fl,fabsf(a)+fabsf(b)*.7f-.07f);c=mix(c,V(.3,.12,.09),ss(.03f,-.02f,fl)*.75f);c=c*mixf(.55f,1.1f,f);F st=ss(.5f,.75f,fbm(V(p.x*4,p.y*.7f,1)));c=mix(c,V(.07,.035,.02),st*.75f);F k=ss(.08f,.45f,p.z);c=mix(c,V(.4,.17,.13),k*.45f);ro=mixf(.8f,.42f,k);sss=.35f*k;break;}
 case WOOD:{F s=fmodf(fabsf(p.z+p.x)*7,1);c=V(.12,.065,.035)*mixf(.5f,1.2f,ns(V(p.x*30,p.y*2,p.z*30)))*(s<.05f?.3f:1);ro=.5;break;}
 case FLOOR:{F s=fmodf(fabsf(p.x)*6,1);c=V(.13,.08,.05)*mixf(.45f,1.2f,ns(V(p.x*24,0,p.z*1.6f)))*(s<.04f?.25f:1);F bl=0;if(S==1)bl=ss(.62f,.42f,len(V(p.x,0,p.z*.8f))*.55f+.35f*(f-.5f));if(S==4)bl=ss(.66f,.45f,len(V(p.x,0,p.z*.8f))*.5f+.4f*(f-.5f));c=mix(c,V(.075,.004,.003),bl);ro=mixf(.42f,.09f,bl);sp=.05;break;}
 case CEIL:c=V(.3,.28,.23)*mixf(.4f,1.f,f);ro=.9;break;
 case SKIN:{c=mix(V(.44,.4,.34),V(.25,.2,.18),ss(.35f,.7f,f));F v=fabsf(fbm(p*7.f+V(9,2,1),3)-.47f);c=mix(c,V(.2,.13,.2),ss(.03f,.0f,v)*.45f);c=mix(c,V(.27,.07,.06),ss(.55f,.75f,g)*.55f);c=mix(c,V(.3,.015,.01),cl(h.a)*.9f);if(S==2)c=mix(c,V(.62,.57,.5),.55f);if(S==4)c=mix(c,V(.36,.12,.1),ss(.45f,.65f,f)*.6f);ro=mixf(.5f,.3f,g);sss=.5;break;}
 case FLESH:{c=mix(V(.11,.006,.009),V(.27,.085,.07),ss(.35f,.7f,g)*(1-h.a*.6f));c=mix(c,V(.55,.4,.26),ss(.66f,.74f,f)*.5f);F v=fabsf(fbm(p*12.f,3)-.47f);c=mix(c,V(.1,.004,.02),ss(.03f,0.f,v)*.7f);ro=.16;sp=.06;sss=.7;break;}
 case BONE:c=mix(V(.62,.54,.38),V(.25,.09,.05),cl(ss(.45f,.7f,g)*.6f+h.a*.8f));ro=.32;sss=.2;break;
 case EYE:c=V(.4,.36,.28);ro=.07;sp=.05;break;
 case HAIR:c=V(.009,.008,.009);ro=.3;sp=.055;break;
 case VOIDM:c=V(.03,.002,.002);ro=.3;break;
 case CLOTH:{if(S==3){c=V(.13,.008,.012);F u=p.x*5+2*sinf(p.y*1.2f)+.5f,v=p.y*5;int I=floorf(u),J=floorf(v);if(hs(I,J,1)>.72f){F a=u-I-.5f,b=v-J-.5f,rr=sqrtf(a*a+b*b),an=atan2f(b,a);F pe=ss(.3f,.27f,rr)*ss(.1f,.4f,fabsf(sinf(an*8)))*ss(.07f,.09f,rr);c=mix(c,V(.25,.17,.09),pe*.8f);}c=mix(c,V(.015,.008,.006),ss(.45f,.75f,fbm(V(p.x*5,p.y*1.1f,2)))*.85f);if(h.a==1){c=V(.085,.06,.025);F z=fmodf(fabsf(p.x*13+sinf(p.y*40)),1);c=mix(c,V(.03,.035,.025),z<.3f?.8f:0);}if(h.a==3)c=V(.55,.5,.42);c=c*mixf(.35f,1.f,ss(.25f,.7f,f));}else{c=mix(V(.05,.05,.06),V(.02,.02,.025),f);F s=fmodf(fabsf(atan2f(p.x+.72f,p.z+3.6f))*9,1);if(s<.1f)c=V(.09,.085,.09);if(h.a==1)c=V(.1,.09,.075);}ro=.75;break;}
 case PORC:{c=V(.6,.565,.5)*mixf(.72f,1.f,f);ro=.17;sp=.05;sss=.12;V q=S==3&&HS.size()?HS[0].f.loc(p):p;F k=fabsf(fbm(q*3.4f+V(1,7,3),4)-.47f);F cr=ss(.011f,.0f,k)*(h.a==1?ss(.95f,.35f,len(q-V(.17,0,.36))):.6f);c=mix(c,V(.02,.012,.01),cr);if(h.a==1){F li=ell(q-V(0,-.232,.36),V(.066,.036,.12));c=mix(c,V(.4,.015,.02),ss(.02f,-.01f,li));if(q.x<0){F bw=ell(q-V(-.15,.19,.33),V(.075,.03,.1));c=mix(c,V(.1,.08,.07),ss(.03f,-.01f,bw)*.7f);F dr=max(fabsf(q.x+.135f+.01f*sinf(q.y*20))-.008f,max(q.y+.03f,-.42f-q.y));c=mix(c,V(.12,.003,.003),ss(.008f,.0f,dr));}}break;}
 }}
F shadow(V p,V l,F mx,F k){F r=1,t=.015f;for(int i=0;i<60&&t<mx;i++){F d=mapS(p+l*t).d;r=min(r,k*d/t);if(r<.004f)return 0;t+=cl(d*.9f,.008f,.25f);}return cl(r);}
V ro_,ta_;F fov_=1.0;V LP,LA;F LI=20;V RP;V RC;F AMB=.02,SPOT=.86;
V shade(R h,V p,V rd,V n){V c;F ro,sp,ss_;mat(h,p,n,c,ro,sp,ss_);
 if(h.m==EYE){F b=1e9;const HP*w=0;for(auto&q:HS){F d=len(q.f.loc(p));if(d<b){b=d;w=&q;}}if(w&&!(S==3&&h.a==1)){V q=w->f.loc(p);V e(fabsf(q.x),q.y,q.z);V k=nrm(e-V(.135,.012,.315));V cam=w->f.loc(ro_)-V(q.x>0?.135f:-.135f,.012,.315);V g=nrm(cam);g.x*=(q.x>0?1:-1);g=nrm(g+V(0,0,.6));F a=acosf(cl(dot(k,g),-1,1));F vv=fabsf(fbm(k*6.f+q*3.f,3)-.47f);c=mix(c,V(.35,.02,.015),ss(.035f,.0f,vv)*ss(.3f,.8f,a));c=mix(c,S==3?V(.06,.03,.02):V(.2,.21,.19),ss(.44f,.38f,a));if(S==2||S==4)c=mix(c,V(.3,.29,.26),ss(.44f,.38f,a)*.4f);c=mix(c,V(0,0,0),ss(S==2?.12f:.2f,S==2?.08f:.15f,a));}else if(S==3){V q=HS[0].f.loc(p)-V(.17,0,.16);q=nrm(q);F a=acosf(cl(q.z,-1,1));c=mix(V(.7,.6,.45),V(.0,0,0),ss(.36f,.28f,a));}}
 F ao=0,w=1;for(int i=1;i<6;i++){F q=.035f*i*i*.6f;ao+=w*(q-mapS(p+n*q).d)/ (q+.0f)*.36f;w*=.72f;}ao=cl(1-ao*.85f);
 V o=c*(V(.55,.75,1)*(AMB*(.55f+.45f*n.y)))*ao;V v=rd*-1.f;
 auto L=[&](V lp,V col,F I,bool spot,bool sh){V l=lp-p;F d=len(l);l=l*(1/d);F at=I/(d*d+.3f);if(spot){F k=dot(l*-1.f,LA);at*=ss(SPOT,SPOT+.085f,k)*(1+.6f*ss(SPOT+.07f,.999f,k));}if(at<1e-4)return;F nl=dot(n,l);F s=sh?shadow(p+n*.006f,l,d,spot?22:9):1;F wrap=ss_>0?cl((nl+.35f*ss_)/(1+.35f*ss_)):cl(nl);V df=c*(cl(nl)*(1-ss_*.5f)*s)+c*V(1.05,.42,.32)*(wrap*ss_*.55f*(s*.75f+.25f*ao));V H=nrm(l+v);F nh=cl(dot(n,H)),a=ro*ro,q=nh*nh*(a*a-1)+1,D=a*a/(3.1416f*q*q),fr=sp+(1-sp)*powf(1-cl(dot(H,v)),5),vis=1/(max(.05f,(cl(nl)*(1-a*.5f)+a*.5f)*(cl(dot(n,v))*(1-a*.5f)+a*.5f))*4);F spc=min(D*fr*vis,30.f)*cl(nl)*s;if(h.m==HAIR){V t=nrm(V(.02,1,.05));F th=dot(t,H);spc=.012f*powf(sqrtf(max(0.f,1-th*th)),90.f)*s*(.4f+ns(p*V(60,3,60)));}o=o+(df+V(1,1,1)*spc)*col*at;};
 L(LP,V(1,.87,.66),LI,true,true);L(RP,RC,1,false,false);
 // 口の奥や体内の、弱い照り返し
 return o;}
void setup(){V up(0,1,0);LP=V(.35,1.5,3.1);
 if(S==1){ro_=V(.1,1.32,3.3);ta_=V(0,1.18,0);fov_=.68;LP=V(.45,1.75,3.2);LA=nrm(V(-.02,1.2,0)-LP);LI=6.2;RP=V(-1.0,2.3,-1.4);RC=V(.5,.13,.08)*1.f;
  // 頭は後ろへ折れて、逆さにこちらを見る
  HS.push_back({look(V(-.03,1.98,.0),V(.12,-.32,1),V(.25,-1,-.1),.5),.12,.2,1.05});addT({V(0,1.78,-.02),V(-.02,1.98,-.13),V(-.03,2.08,-.09)},.085,.09,SKIN);
  addT({V(-.4,1.78,0),V(-.62,1.56,.1),V(-.8,1.26,.2),V(-.74,1.0,.62),V(-.62,.82,1.05)},.066,.03,SKIN);addT({V(.4,1.78,0),V(.72,1.6,-.08),V(.95,1.3,-.1),V(1.0,1.0,.16),V(.98,.72,.5)},.066,.03,SKIN);
  HD.push_back({look(V(-.62,.82,1.05),V(.1,.6,1),V(.35,-1,.5),1.25),.28,.6});HD.push_back({look(V(.98,.72,.5),V(.2,.4,1),V(-.15,-1,.35),1.25),.3,.55});
  addT({V(-.13,.86,.0),V(-.22,.5,.12),V(-.2,.06,-.05)},.095,.05,SKIN);addT({V(.13,.86,.0),V(.2,.48,.18),V(.22,.06,.02)},.095,.05,SKIN);
  F q[7][2]={{-.75,.75},{.55,.95},{-.25,1.25},{.95,.35},{-1.0,.1},{.15,.8},{-.5,.35}};for(int i=0;i<7;i++){F x=q[i][0],z=q[i][1],s=i%2?1:-1;addT({V(.03f*s,1.2f-i*.03f,.1),V(.06f*s,.98f-i*.04f,.3f+.03f*i),V(x*.3f+.08f*s,.6f-.03f*i,.3f+.04f*i),V(x*.45f-.1f*s,.2,z*.45f+.1f),V(x*.7f,.05,z*.7f),V(x*.95f+.12f*s,.045,z*.9f+.12f),V(x*1.1f,.04,z*1.1f-.05f)},.052,.03,FLESH,7,.12);}}
 if(S==2){ro_=V(.0,1.42,2.25);ta_=V(.02,1.44,0);fov_=.72;LP=V(.4,1.05,2.6);LA=nrm(V(-.05,1.55,.2)-LP);LI=3.6;SPOT=.8;RP=V(.0,1.9,-3.1);RC=V(.25,.35,.5)*2.6f;
  addT({V(-.72,1.4,-3.6),V(-.74,1.9,-3.55),V(-.6,2.38,-3.2),V(-.1,2.47,-2.6),V(.55,2.46,-2.0),V(.75,2.44,-1.3),V(.35,2.43,-.6),V(.18,2.4,0),V(.2,2.14,.32),V(.2,1.9,.32)},.08,.09,SKIN,8);
  HS.push_back({look(V(.2,1.68,.4),V(-.06,-.04,1),V(.12,-1,0),.52),.14,.17,1.12});}
 if(S==3){ro_=V(.1,1.5,2.35);ta_=V(0,1.34,0);fov_=.66;LP=V(-.55,1.75,2.7);LA=nrm(V(.02,1.25,0)-LP);LI=4.2;RP=V(1.0,2.2,-1.0);RC=V(.35,.5,.85)*1.3f;
  HS.push_back({look(V(0,1.76,.02),V(.03,-.05,1),V(.22,1,0),.6),.0001,.0001,.9});
  F a[6][6]={{-1,1.15,-.05,-.95,1.75,.15},{1,1.15,-.05,.95,1.82,.12},{-1,1.0,-.05,-1.08,1.2,.4},{1,1.0,-.05,1.1,1.25,.42},{-1,.9,.0,-.88,.55,.72},{1,.9,.0,.92,.6,.7}};
  for(auto&q:a){V s(q[0]*.22f,q[1],q[2]),e(q[3],q[4],q[5]),m=(s+e)*.5f+V(q[0]*.1f,q[4]>1.4f?-.2f:.12f,-.12);addT({s,m,e},.034,.027,PORC,6);T.back().p={s,m,e};T.back().r={.036,.031,.024};HD.push_back({look(e,V(-q[0]*.3f,-.1,1),nrm(e-m),.95),.24,.5});}}
 if(S==4){ro_=V(.0,1.3,3.5);ta_=V(0,1.12,0);fov_=.72;LP=V(-.5,1.9,3.3);LA=nrm(V(0,1.15,0)-LP);LI=6.5;RP=V(1.1,2.3,-.8);RC=V(.55,.15,.1)*1.1f;
  F q[15][5]={{.02,.1,1,.46,.0},{-.55,.38,.8,.34,.5},{.56,.42,.75,.36,-.6},{-.62,-.22,.85,.33,-.3},{.6,-.25,.85,.35,.9},{-.02,.72,.72,.33,2.7},{.05,-.62,.85,.31,1.5},{-1,.1,.35,.33,1.2},{1,.12,.3,.32,-1.3},{-.35,-.75,.6,.27,2.2},{-.7,.75,.35,.28,-.9},{.7,.78,.3,.28,.8},{.42,-.78,.55,.26,-2},{.3,.32,1.0,.22,.7},{-.28,-.2,1.05,.23,-1.1}};
  for(int i=0;i<15;i++){V d=nrm(V(q[i][0],q[i][1],q[i][2]));V o=V(0,1.12,0)+V(d.x*1.12f,d.y,d.z*.9f)*.46f;HS.push_back({look(o,d+V(0,0,.35),V(sinf(q[i][4]),cosf(q[i][4]),.1),q[i][3]*1.42f),.09f+.05f*hs(i,2,2),.08f+.16f*hs(i,5,1),1.05});}
  F w[9][6]={{-.6,.7,.2,-1.05,.55,.65},{.6,.7,.2,1.08,.5,.6},{-.35,.55,.3,-.55,.35,.95},{.35,.55,.3,.5,.33,1.0},{-.75,1.2,.1,-1.15,1.5,.6},{.75,1.25,.1,1.12,1.65,.55},{-.4,1.65,.2,-.75,2.2,.5},{.4,1.65,.2,.6,2.25,.5},{.0,.55,.3,.05,.35,1.15}};
  for(auto&k:w){V s(k[0]*.55f,1.12f+(k[1]-1.12f)*.62f,k[2]*.4f),m(k[3],k[4],k[5]);bool g=k[4]<.6f;V e=g?V(m.x*1.02f,.06,m.z+.12f):m+V(-k[0]*.45f,.02,.55);addT({s,(s+m)*.5f+V(k[0]*.12f,.08,0),m,(m+e)*.5f,e},.066,.03,SKIN,5);HD.push_back({look(e,g?V(0,1,.2):V(0,.15,1),g?V(k[0]*.3f,-.15,1):nrm(e-m+V(0,.3,0)),1.2),.3,g?.12f:.55f});}}
 if(S==5){ro_=V(.55,1.42,2.7);ta_=V(.0,1.36,0);fov_=.74;LP=V(-1.25,1.95,1.75);LA=nrm(V(.1,1.3,.1)-LP);LI=4.4;SPOT=.74;RP=V(1.6,.7,1.3);RC=V(.45,.2,.12)*.7f;AMB=.03;
  HS.push_back({look(V(-.02,1.6,.12),V(.18,-.05,1),V(.06,1,0),.62),.13,.24,1});HS.push_back({look(V(-.72,.98,.03),V(-.1,.1,1),V(-.5,1,0),.4),.11,.17,1});HS.push_back({look(V(.72,.85,.02),V(.15,.1,1),V(.6,1,0),.42),.12,.15,1});HS.push_back({look(V(.7,2.18,.0),V(.1,-.2,1),V(.3,1,0),.36),.1,.13,1});HS.push_back({look(V(-.75,2.05,-.02),V(-.1,-.1,1),V(.2,1,0),.34),.1,.16,1});
  addT({V(-.45,1.1,-.12),V(-.42,1.18,.2),V(-.36,1.3,.42)},.07,.045,PAPER);addT({V(.42,1.05,-.12),V(.44,1.12,.25),V(.42,1.25,.52)},.07,.045,PAPER);HD.push_back({look(V(-.36,1.3,.42),V(0,.0,1),V(-.12,1,.35),1.3),.34,.35});HD.push_back({look(V(.42,1.25,.52),V(0,.0,1),V(.15,1,.4),1.3),.34,.35});
  addT({V(.05,.55,-.12),V(.05,.6,.15),V(.03,.72,.32)},.07,.045,PAPER);HD.push_back({look(V(.03,.72,.32),V(0,0,1),V(.1,1,.3),1.2),.36,.3});}
}

// 使い方: x 場面 部品 出力 x0 y0 z0 nx ny nz 刻み … 距離の格子 ／ x 場面 部品 c 入力 出力 … 点ごとの材質と色 ／ x t 出力 … 着物の柄
int main(int c,char**v){if(v[1][0]=='t'){S=3;setup();FILE*o=fopen(v[2],"wb");for(int y=0;y<768;y++)for(int x=0;x<768;x++){V p((x/767.f-.5f)*1.5f,1.5f-y/767.f*1.6f,.2);R h{0,CLOTH,0};V co;F a,b,d;mat(h,p,V(0,0,1),co,a,b,d);fwrite(&co,4,3,o);}return 0;}
 S=atoi(v[1]);PART=atoi(v[2]);setup();if(v[3][0]=='e'){printf("[");for(size_t i=0;i<HS.size();i++){Fr&f=HS[i].f;printf("%s[%f,%f,%f,%f,%f,%f,%f,%f,%f,%f,%f,%f,%f]",i?",":"",f.o.x,f.o.y,f.o.z,f.x.x,f.x.y,f.x.z,f.y.x,f.y.y,f.y.z,f.z.x,f.z.y,f.z.z,f.s);}printf("]");return 0;}
 if(v[3][0]=='c'&&!v[3][1]){FILE*i=fopen(v[4],"rb"),*o=fopen(v[5],"wb");F a[3];while(fread(a,4,3,i)==3){V p(a[0],a[1],a[2]);R h=mapS(p);V n=N(p,.003f),co;F ro,sp,ss2;mat(h,p,n,co,ro,sp,ss2);if(S>=6)tint(h,p,co);
   if(h.m==EYE&&S<6){F b=1e9;const HP*w=0;for(auto&q:HS){F d=len(q.f.loc(p));if(d<b){b=d;w=&q;}}V q=w->f.loc(p);if(S==3&&h.a==1){q=nrm(q-V(.17,0,.16));F a=acosf(cl(q.z,-1,1));co=mix(V(.7,.6,.45),V(0,0,0),ss(.36f,.28f,a));}else{V e(fabsf(q.x),q.y,q.z);V k=nrm(e-V(.135,.012,.315));F a=acosf(cl(k.z,-1,1));F vv=fabsf(fbm(k*6.f+q*3.f,3)-.47f);co=mix(co,V(.35,.02,.015),ss(.035f,.0f,vv)*ss(.3f,.8f,a));co=mix(co,S==3?V(.06,.03,.02):V(.2,.21,.19),ss(.44f,.38f,a));co=mix(co,V(0,0,0),ss(.2f,.15f,a));}}
   F ao=0,w=1;for(int k=1;k<6;k++){F q=.035f*k*k*.6f;ao+=w*(q-mapS(p+n*q).d)/q*.36f;w*=.72f;}ao=cl(1-ao*.85f);co=co*mixf(.45f,1.f,ao);F O[5]={(F)h.m,h.a,co.x,co.y,co.z};fwrite(O,4,5,o);}return 0;}
 F x0=atof(v[4]),y0=atof(v[5]),z0=atof(v[6]);int nx=atoi(v[7]),ny=atoi(v[8]),nz=atoi(v[9]);F st=atof(v[10]);vector<F>g((size_t)nx*ny*nz);
 #pragma omp parallel for schedule(dynamic)
 for(int x=0;x<nx;x++)for(int y=0;y<ny;y++)for(int z=0;z<nz;z++)g[((size_t)x*ny+y)*nz+z]=mapS(V(x0+st*x,y0+st*y,z0+st*z)).d;
 FILE*o=fopen(v[3],"wb");fwrite(g.data(),4,g.size(),o);}

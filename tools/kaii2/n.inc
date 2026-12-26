// ---- 探しに来る怪異3体：6 キキミミ、7 カゲボウシ、8 ワライジョウゴ ----
// 部品 0 胴（足もとが原点） 1 頭（首の付け根が原点） 2 上腕 3 前腕と手 4 もも 5 すねと足（どれも +Y へ伸びる）
F ear(V q,F s){q=q*(1/s);F y=q.y,w=mixf(.55f,1.f,ss(-.5f,.15f,y)),x=(q.x-.26f)/w;if(len(q-V(.2,0,0))>.95f)return (len(q-V(.2,0,0))-.7f)*s;
 F d=ell(V(x,y-.04f,q.z),V(.3,.5,.075));d=smax(d,-ell(V(x+.02f,y-.04f,q.z-.085f),V(.24,.43,.09)),.04f);
 F r2=fabsf(len(V((x+.03f)/.14f,(y+.0f)/.27f,0))-1)*.14f;F rg=max(len(V(r2,q.z-.015f,0))-.026f,-.26f-y);d=smin(d,rg,.035f);
 d=smax(d,-(len(V(x+.13f,(y+.1f)*.8f,(q.z-.02f)*.7f))-.07f),.03f);d=smin(d,ell(q-V(.13,-.44,.0),V(.095,.1,.05)),.06f);return d*s*.8f;}
V fr(V p,V o,F yaw,F roll,F pit=0){V q=p-o;q=ry(q,-yaw);q=rx(q,pit);return rz(q,-roll);}
void limb(R&r,V p,F L,F r0,F r1,F r2,F knob,int m=SKIN,F a=0){F d=smin(cap(p,V(0,0,0),V(0,L*.45f,.0),r0,r1),cap(p,V(0,L*.4f,0),V(0,L,0),r1*.92f,r2),.05f);d=smin(d,len(p)-knob,.03f);U(r,d+.005f*twp(p),m,a);}
F foot(V p){F d=cap(p,V(0,0,-.02),V(0,.03,.0),.035f,.03f);d=smin(d,cap(p,V(0,.02,.01),V(0,.045,.13),.032f,.03f),.04f);for(int i=0;i<5;i++){F x=(i-2)*.019f;d=smin(d,cap(p,V(x*.8f,.045,.11),V(x*1.3f,.055f,.19f-.008f*fabsf(i-1.f)),.0145f,.011f),.012f);}return d;}
R mapN(V p){R r{1e9,0,0};
 if(S==6){
  if(PART==0){V q=p-V(0,.95,0);F ax=fabsf(q.x);V s(ax,q.y,q.z);
   F d=ell(q-V(0,.4,-.02),V(.185,.26,.125));d=smin(d,ell(q-V(0,.12,.0),V(.105,.2,.075)),.1f);d=smin(d,ell(q-V(0,-.02,-.01),V(.145,.1,.095)),.08f);d=smin(d,cap(s,V(.03,.56,.02),V(.2,.57,-.02),.04f,.05f),.06f);d=smin(d,cap(q,V(0,.5,-.03),V(0,.68,.02),.06f,.045f),.05f);
   d=smin(d,cap(s,V(.06,.0,.06),V(.14,.07,.04),.022f,.018f),.03f);d=smin(d,cap(s,V(.02,.545,.09),V(.17,.585,.03),.013f,.013f),.02f);
   for(int i=0;i<7;i++){F y=.5f-i*.058f,R0=.17f-.006f*i-.035f*max(0,i-4);F a=atan2f(q.z,ax);F rr=len(V(ax/ (R0*1.0f),0,(q.z+.02f)/(R0*.72f)));F k=len(V((rr-1)*R0*.8f,q.y-(y-.05f*sinf(a)*1.0f),0))-.010f;if(ax>.025f)d=smin(d,k,.022f);}
   for(int i=0;i<13;i++)d=smin(d,len(q-V(0,.62f-i*.05f,-.12f+.05f*fabsf(i-5)/8.f-(i>8?.0f:.012f)))-.017f,.025f);
   d=smax(d,-ell(q-V(0,.17,.12),V(.09,.13,.06)),.07f);U(r,d+.006f*twp(p),SKIN,.03f);
   F E[11][7]={{.12,.42,.1,.35,.4,.13,0},{-.13,.33,.09,-.5,2.6,.15,0},{.02,.5,.11,0,1.2,.1,0},{-.07,.52,.09,-.3,-1.9,.09,0},{.17,.25,.03,1.1,.2,.12,0},{-.17,.5,.0,-1.2,2.9,.14,0},{.05,.27,.095,.1,-.7,.1,0},{.1,.45,-.13,2.6,.4,.15,0},{-.08,.36,-.13,-2.8,2.4,.14,0},{.0,.2,-.09,3.1,1.0,.12,0},{-.15,.17,.02,-.9,-.3,.1,0}};
   for(auto&e:E){V t=fr(q,V(e[0],e[1],e[2]),e[3],e[4]);F g=ear(t+V(.05*e[5]/.1,0,0)*.5f,e[5]);if(g<r.d+.02f){F o=r.d;r.a=max(.03f,mixf(.03f,.34f,ss(.02f,-.01f,g-o)));r.d=smin(o,g,.018f);r.m=SKIN;}}}
  if(PART==1){V q=(p-V(0,.17,.05))*(1/.44f);Hd g=head(q,.07,.1,1.1,.95,.04);F d=g.skin;F ax=fabsf(q.x);V s(ax,q.y,q.z);d=smin(d,ell(s-V(.135,.01,.3),V(.09,.07,.05)),.05f);d=smax(d,-(cap(s,V(.07,-.0,.40),V(.2,.0,.33),.012f,.01f)),.03f);
   d=smin(d,cap(q,V(0,-.35,-.08),V(0,-.5,-.12),.13f,.11f),.1f);d+=.01f*(fbm(q*11.f,3)-.45f)+.01f*ss(.03f,0.f,fabsf(fbm(q*6.f+V(3,1,2),3)-.47f));U(r,d*.44f,SKIN,.05f);U(r,g.teeth*.44f,BONE,.5f);U(r,(g.in+.03f)*.44f,VOIDM);
   F E[7][6]={{.34,.08,-.02,.55,.12,.92},{.30,-.32,.02,.7,-.35,.42},{.36,.42,-.1,.5,.7,.5},{.16,.36,.27,.15,.9,.26},{.27,-.17,.17,.35,-.6,.27},{.13,-.5,-.02,.6,-.4,.33},{.3,.2,-.32,2.2,.3,.45}};
   for(int k=0;k<2;k++)for(int i=0;i<7;i++){F*e=E[i];if(k&&(i==3||i==4))continue;V t(k?-q.x:q.x,q.y,q.z);t=fr(t,V(e[0],e[1]+(k?.03f*i-.05f:0),e[2]),e[3]-.0f,e[4]);F g2=ear(t+V(.06*e[5],0,0),e[5]*(k&&i==0?1.06f:1))*.44f;if(g2<r.d+.02f){F o=r.d;F aa=ss(.02f,-.01f,g2-o);if(r.m!=SKIN){U(r,g2,SKIN,.3f);continue;}r.a=mixf(r.a,.3f,aa);r.d=smin(o,g2,.02f);}}}
  if(PART==2)limb(r,p,.42,.043,.034,.03,.05);
  if(PART==3){limb(r,p,.42,.033,.034,.02,.036);r.d=smin(r.d,hand((p-V(0,.41,0))*(1/1.35f),.26,.22)*1.35f,.02f);}
  if(PART==4)limb(r,p,.46,.066,.05,.036,.066);
  if(PART==5){limb(r,p,.47,.04,.042,.024,.046);F f=foot(V(p.x,p.y-.47f,p.z)*(1/1.15f))*1.15f;V q=p-V(0,.47,0);q=rx(q,0);(void)f;r.d=smin(r.d,foot(V(q.x,q.y,q.z)*(1/1.15f))*1.15f,.02f);}
 }
 if(S==7){ // 影法師：細く長い、つるりとした形。輪郭が煙のように崩れる
  F w=.02f*(fbm(p*V(9,2.2f,9),3)-.45f);
  if(PART==0){V q=p-V(0,1.35,0);V s(fabsf(q.x),q.y,q.z);F d=ell(q-V(0,.52,-.01),V(.16,.32,.1));d=smin(d,ell(q-V(0,.16,0),V(.075,.28,.06)),.1f);d=smin(d,ell(q-V(0,-.03,0),V(.12,.1,.08)),.08f);d=smin(d,cap(s,V(.03,.74,0),V(.24,.74,-.02),.04f,.045f),.09f);d=smin(d,cap(q,V(0,.7,0),V(0,.86,.02),.05f,.035f),.06f);
   for(int i=0;i<9;i++){F x=(i-4)*.035f+.02f*sinf(i*5.f),z=.05f*sinf(i*2.3f);F L=.35f+.35f*hs(i,1,1);d=smin(d,cap(q,V(x,.0,z),V(x*1.7f+.03f*sinf(i*3.f),-L,z*1.9f),.03f,.002f),.05f);}U(r,d+w,SKIN);}
  if(PART==1){V q=p;F d=ell(q-V(0,.2,.03),V(.105,.2,.125));d=smin(d,cap(q,V(0,-.03,0),V(0,.1,.01),.034f,.04f),.05f);V s(fabsf(q.x),q.y,q.z);d=smax(d,-ell(s-V(.045,.23,.15),V(.03,.022,.03)),.02f);d=smax(d,-ell(q-V(0,.1,.14),V(.07,.035,.05)),.02f);d=smin(d,ell(q-V(0,.34,-.03),V(.085,.2,.1)),.08f);U(r,d+w*.5f,SKIN);}
  if(PART==2){limb(r,p,.6,.036,.026,.024,.045);r.d+=w*.7f;}
  if(PART==3){limb(r,p,.62,.026,.024,.016,.028);V q=(p-V(0,.6,0));F d=len(q)-.03f;for(int i=0;i<5;i++){F a=(i-2)*.2f+(i==4?.25f:0);V b(sinf(a)*.03f,.02,0),m(sinf(a)*.2f,.2f,.02f),e(sinf(a)*.3f,.4f-.05f*fabsf(i-2),.1f);d=smin(d,min(cap(q,b,m,.014f,.011f),cap(q,m,e,.011f,.002f)),.015f);}r.d=smin(r.d,d,.02f);}
  if(PART==4){limb(r,p,.66,.05,.034,.028,.055);r.d+=w*.7f;}
  if(PART==5){limb(r,p,.68,.03,.026,.016,.034);V q=p-V(0,.68,0);r.d=smin(r.d,cap(q,V(0,0,0),V(0,.04,.2),.02f,.006f),.03f);r.d+=w*.5f;}
 }
 if(S==8){
  if(PART==0){V q=p-V(0,.55,0);V s(fabsf(q.x),q.y,q.z);F a=atan2f(q.x,q.z),rr=len(V(q.x,0,q.z*1.1f)),y=q.y;
   F ra=mixf(.36f,.17f,powf(ss(-.35f,.6f,y),1.3f))+.018f*sinf(a*11+1.5f*sinf(a*3))*ss(.35f,-.25f,y);F d=max((rr-ra)*.7f,max(-.3f-.02f*sinf(a*7)-y,y-.58f));d=smin(d,ell(q-V(0,.2,.07),V(.24,.24,.2)),.12f);d=smin(d,cap(s,V(.04,.5,0),V(.18,.5,0),.075f,.07f),.08f);U(r,d+.006f*sinf(p.x*40+6*fbm(p*4.f,2)),CLOTH);
   U(r,ell(V(q.x,q.y-.54f,q.z-.01f),V(.15,.05,.14)),CLOTH,1);for(int i=0;i<3;i++)U(r,len(V(q.x,q.y-(.4f-i*.13f),q.z-(.215f+.035f*i)))-.018f,BONE,.2f);U(r,cap(q,V(0,.45,-.01),V(0,.68,.0),.055f,.05f),SKIN);}
  if(PART==1){V q=(p-V(0,.3,.03))*(1/.33f);F ax=fabsf(q.x);V s(ax,q.y,q.z);
   F d=ell(q,V(1.0,1.03,.95));d=smin(d,ell(s-V(.5,-.22,.52),V(.4,.36,.36)),.25f);d=smin(d,ell(q-V(0,-.55,.3),V(.55,.4,.5)),.25f);d=smin(d,len(q-V(0,.0,.97))-.13f,.12f);d=smin(d,ell(s-V(1.0,-.02,-.02),V(.12,.26,.18)),.1f);
   // 耳まで裂けた笑い口
   F cy=-.42f+.62f*ax*ax,op=.24f*sqrtf(max(0.f,1-ax*ax/.72f));F mo=max(fabsf(q.y-cy)-op,ax-.84f);F mv=max(mo,.18f-q.z);
   d=smin(d,max(fabsf(mo)-.05f,fabsf(d)-.05f),.08f);d=smax(d,-mv,.05f);
   // 笑って細めた目：深い三日月のすき間
   F ey=.2f-.55f*(ax-.4f)*(ax-.4f)*2.f;F es=max(fabsf(q.y-ey)-.045f*ss(.27f,.08f,fabsf(ax-.4f)),fabsf(ax-.4f)-.25f);d=smax(d,-max(es,.3f-q.z),.03f);d=smin(d,max(cap(s,V(.18,.07,.93),V(.62,.05,.74),.035f,.03f),-1.f),.08f);
   for(int i=0;i<3;i++)d=smax(d,-(cap(s,V(.7f+.05f*i,.22f-.1f*i,.68f-.05f*i),V(.86f+.03f*i,.3f-.16f*i,.5f),.008f,.004f)),.04f);
   F c=ell(s-V(.55,-.18,.72),V(.3,.24,.3));U(r,(d+.012f*(fbm(q*7.f,3)-.45f))*.33f,SKIN,.45f*ss(.3f,-.6f,c));
   U(r,max(ell(q,V(.86,.88,.78)),-1.f)*.33f,VOIDM);
   for(int j=0;j<2;j++)for(int k=0;k<2;k++)for(int i=0;i<13;i++){F t=(i+.5f)/13*.8f,x=(k?-1:1)*t;F cc=-.42f+.62f*t*t,oo=.24f*sqrtf(max(0.f,1-t*t/.72f));F sg=j?-1:1;F z=sqrtf(max(.02f,.9f-t*t*.95f))*.93f-.02f;V a(x,cc+sg*(oo+.05f),z),b(x*.99f,cc+sg*(oo*.12f+.02f*hs(i,j,k)),z+.02f);F tw=.033f+.006f*hs(i,k,j+4);F g=cap(q,a,b,tw,tw*.8f);U(r,g*.33f,BONE,.15f+.3f*hs(i,j,7));}
   for(int j=0;j<2;j++){F sg=j?-1:1;F yy=q.y-(cy+sg*(op+.05f));F zz=q.z-(sqrtf(max(.02f,.9f-ax*ax*.95f))*.93f-.04f);if(ax<.84f)U(r,(len(V(yy,zz,0))-.055f)*.33f,FLESH,.0f);}
   // 目の奥の、小さな光る点
   U(r,(len(s-V(.4,.19,.80))-.055f)*.33f,EYE);
   // 刈りそろえた髪
   F an=atan2f(q.x,q.z);F hr=ell(q-V(0,.08,-.08),V(1.07,1.08,1.03));F fr2=.52f+.05f*sinf(an*17)+.03f*sinf(an*41);hr=max(hr,min(fr2-q.y,0.f+max(q.z+.12f,-.35f-q.y)));hr+=.012f*sinf(an*60+3*sinf(q.y*9));U(r,hr*.33f*.8f,HAIR);}
  if(PART==2){limb(r,p,.5,.05,.036,.03,.055);F d=max(cap(p,V(0,-.02,0),V(0,.24,0),.075f,.095f),p.y-.26f);U(r,d+.004f*sinf(p.y*70),CLOTH);}
  if(PART==3){limb(r,p,.55,.032,.033,.024,.036);r.d=smin(r.d,hand((p-V(0,.54,0))*(1/1.55f),.3,.3)*1.55f,.02f);}
  if(PART==4)limb(r,p,.26,.075,.06,.05,.07);
  if(PART==5){limb(r,p,.28,.052,.05,.035,.055);r.d=smin(r.d,foot((p-V(0,.27,0))*(1/1.25f))*1.25f,.02f);}
 }
 if(S==9||S==10){bool J=S==9;
  if(PART==0){V q=p-V(0,.92,0);V s(fabsf(q.x),q.y,q.z);F d=ell(q-V(0,.36,0),V(.185,.25,.125));d=smin(d,ell(q-V(0,.1,0),V(.13,.18,.095)),.1f);d=smin(d,ell(q-V(0,-.04,0),V(.165,.115,.115)),.08f);d=smin(d,cap(s,V(.04,.5,0),V(.18,.5,-.01),.055f,.055f),.07f);d=smin(d,cap(q,V(0,.48,-.01),V(0,.68,.0),.058f,.052f),.05f);
   if(J){F mus=.006f*sinf(q.y*90+30*fabsf(q.x))*(q.x>0);F cav=ell(q-V(.0,.24,.13),V(.115,.24,.11));F sk=smax(d+mus,-cav,.012f);U(r,sk,SKIN,q.x>0?1.f:0.f);
    V os[7]={V(-.05,.36,.06),V(.055,.36,.06),V(.01,.29,.09),V(-.04,.21,.07),V(.05,.2,.07),V(0,.12,.08),V(.0,.06,.07)};F rr[7]={.062,.062,.04,.058,.045,.05,.045};for(int i=0;i<7;i++)U(r,ell(q-os[i],V(rr[i],rr[i]*1.35f,rr[i]))+.004f*sinf(q.x*140)*sinf(q.y*130),FLESH,i*.15f);}
   else{d=smax(d,-(fabsf(q.y-.03f)-.004f),.006f);U(r,d,SKIN);}}
  if(PART==1){V q=p-V(0,.17,.02);V s(fabsf(q.x),q.y,q.z);F d=ell(q-V(0,.03,-.01),V(.092,.125,.112));d=smin(d,ell(q-V(0,-.07,.025),V(.062,.07,.075)),.05f);d=smin(d,cap(q,V(0,.03,.1),V(0,-.02,.122),.010f,.014f),.02f);d=smin(d,cap(q,V(0,-.1,0),V(0,-.2,-.02),.05f,.05f),.03f);d=smax(d,-ell(s-V(.036,.028,.108),V(.024,.014,.022)),.014f);d=smin(d,ell(s-V(.095,.0,-.01),V(.012,.034,.022)),.01f);
   if(J){F half=q.x>0?1.f:0.f;d=smax(d,-(q.x>0?ell(q-V(.036,.028,.105),V(.028,.024,.04)):1.f),.01f);if(q.x>0)d+=.003f*sinf(q.y*150+q.z*60);U(r,d,SKIN,half);U(r,len(s-V(.036,.028,.092))-.019f,EYE);for(int i=0;i<9;i++){F x=(i-4)*.0115f;if(x>-.004f)U(r,min(cap(q,V(x,-.062,.096-.9f*x*x*8),V(x,-.078,.099-.9f*x*x*8),.0055f,.005f),cap(q,V(x,-.084,.098-.9f*x*x*8),V(x,-.098,.094-.9f*x*x*8),.0052f,.005f)),BONE);}}
   else{d=smin(d,ell(q-V(0,-.063,.092),V(.026,.008,.014)),.01f);U(r,d,SKIN);U(r,max(fabsf(ell(q-V(.02,.05,.06),V(.05,.09,.08)))-.003f,fabsf(q.x-.045f-.02f*sinf(q.y*60))-.0025f)+ (d>.004f?1.f:0.f),VOIDM);}}
  if(PART>=2){F k=J?.005f:0;if(PART==2)limb(r,p,.3,.05,.042,.036,J?.055f:.058f);if(PART==3){limb(r,p,.28,.036,.036,.024,.042);r.d=smin(r.d,hand(p-V(0,.27,0),.16,J?.5f:.12f),.015f);}if(PART==4)limb(r,p,.42,.082,.062,.046,.085);if(PART==5){limb(r,p,.42,.047,.052,.032,.054);r.d=smin(r.d,foot((p-V(0,.41,0))*(1/1.1f))*1.1f,.02f);}r.d+=k*sinf(p.x*70+p.z*55)*sinf(p.y*9);r.m=SKIN;r.a=J?1:0;if(!J&&(PART==3||PART==5||PART==2)&&len(p)<.06f)r.a=.5f;}
 }
 if(S==11){ // 市松人形
  V q=p;F y=q.y;F a=atan2f(q.x,q.z),rr=len(V(q.x,0,q.z*1.2f));F d=max((rr-mixf(.15f,.075f,ss(0.f,.36f,y))-.006f*sinf(a*7))*.8f,max(.01f-y,y-.37f));d=smin(d,ell(q-V(0,.34,0),V(.1,.06,.065)),.04f);U(r,d,CLOTH);U(r,bx(q-V(0,.235,.0),V(.105,.045,.09),.03f),CLOTH,1);for(int s=-1;s<2;s+=2)U(r,bx(rz(q-V(s*.13,.24,.03),s*.35f),V(.045,.12,.03),.02f),CLOTH,2);
  V h=(p-V(0,.5,0))*(1/.13f);V s(fabsf(h.x),h.y,h.z);F f=ell(h,V(.86,1,.86));f=smin(f,ell(s-V(.4,-.35,.5),V(.35,.3,.3)),.2f);f=smin(f,len(h-V(0,-.12,.87))-.05f,.08f);f=smax(f,-ell(s-V(.32,.02,.86),V(.21,.19,.16)),.05f);F mo=ell(h-V(0,-.52,.72),V(.26,.3,.35));f=smax(f,-mo,.04f);U(r,f*.13f,PORC);U(r,(max(ell(h,V(.7,.85,.7)),.0f-1))*.13f,VOIDM);for(int j=0;j<2;j++)for(int i=0;i<7;i++){F x=(i-3)*.068f;F yy=(j?-1:1)*.25f*sqrtf(max(0.f,1-x*x/.08f));U(r,cap(h,V(x,-.52+yy,.68),V(x,-.52+yy*.5f,.7),.032f,.008f)*.13f,BONE);}
  F hr=ell(h-V(0,.06,-.06),V(1.02,1.06,1.0));hr=smin(hr,bx(h-V(0,-.35,-.2),V(.98,.75,.7),.3f),.2f);hr=max(hr,-bx(h-V(0,-.35,.8),V(.62,.72,.85),.05f));hr+=.02f*sinf(atan2f(h.x,h.z)*50);U(r,hr*.13f*.8f,HAIR);}
 return r;}
void tint(R&h,V p,V&c){if(S==6&&h.m==SKIN){c=mix(c,V(.43,.33,.3),.4f);if(h.a>.12f)c=mix(c,V(.42,.16,.13),.35f*cl(h.a*3));}
 if(S==7)c=V(.012,.012,.014);
 if(S==9){F f=fbm(p*9.f);if(h.m==SKIN)c=h.a>.5f?mix(V(.34,.07,.05),V(.52,.3,.22),ss(.45f,.62f,fbm(V(p.x*40,p.y*6,p.z*40),3))):V(.56,.42,.3)*mixf(.75f,1.05f,f);if(h.m==FLESH)c=h.a<.2f?V(.42,.13,.13):h.a<.35f?V(.35,.05,.05):h.a<.5f?V(.3,.1,.06):V(.45,.28,.17);if(h.m==EYE)c=V(.75,.72,.65);}
 if(S==10){c=h.m==VOIDM?V(0,0,0):h.a>.3f?V(.12,.1,.08):V(.56,.49,.42)*mixf(.72f,1.05f,fbm(p*6.f));}
 if(S==11){if(h.m==CLOTH)c=h.a==1?V(.45,.33,.1):mix(V(.4,.03,.035),V(.62,.5,.4),ss(.62f,.66f,fbm(p*22.f,2)));if(h.m==PORC)c=V(.72,.66,.58);}
 if(S==8){F f=fbm(p*5.f);if(h.m==SKIN){c=mix(c,V(.66,.55,.46),.72f);c=mix(c,V(.55,.14,.12),cl(h.a)*.9f);}if(h.m==CLOTH){c=h.a==1?V(.5,.47,.4):V(.3,.36,.4)*mixf(.55f,1.05f,f);if(PART==0){c=mix(c,V(.12,.03,.02),ss(.56f,.72f,fbm(p*3.2f+V(4,1,0),3))*.85f);c=mix(c,V(.1,.07,.04),ss(.45f,.2f,p.y)*.6f);F st=ss(.45f,.1f,len(V(p.x*1.1f,p.y-1.0f,0)));c=mix(c,V(.2,.02,.015),st*ss(.42f,.6f,fbm(V(p.x*8,p.y*2.4f,1),3)));}}if(h.m==FLESH)c=V(.28,.05,.045);if(h.m==BONE)c=mix(V(.68,.6,.42),V(.3,.2,.08),cl(h.a));}}

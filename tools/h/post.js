// ===== 最高画質：陰影・にじむ光・色あわせを、描いた後の絵に足す =====
let lvl=1;const post={};{
 const HF=THREE.HalfFloatType,q=new THREE.OrthographicCamera(-1,1,1,-1,0,1),sc=new THREE.Scene(),me=new THREE.Mesh(new THREE.PlaneGeometry(2,2));me.frustumCulled=false;sc.add(me);let rt,ao,b1,b2,b3,b4;
 const sm=(f,u)=>new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:u,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:f});
 const mk=(w,h)=>new THREE.WebGLRenderTarget(w,h,{type:HF,depthBuffer:false});
 const aM=sm(`varying vec2 v;uniform sampler2D tD;uniform vec2 k;uniform vec2 nf;
 vec3 P(vec2 u){float d=texture2D(tD,u).x;float z=nf.x*nf.y/((nf.y-nf.x)*d-nf.y);return vec3((u*2.-1.)*k*-z,z);}
 void main(){vec3 p=P(v);if(-p.z>30.){gl_FragColor=vec4(1.);return;}vec3 n=normalize(cross(dFdx(p),dFdy(p)));float a=6.283*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584)))),o=0.;
 for(int i=0;i<12;i++){float t=(float(i)+.5)/12.;float an=a+t*17.;float r=.42*t;vec2 u=v+vec2(cos(an),sin(an))*r/(-p.z)/k*.5;vec3 d=P(u)-p;float l=dot(d,d);o+=max(0.,dot(d,n)-.012+.004*p.z)/(l+.012)*smoothstep(.36,.0,l);}
 gl_FragColor=vec4(vec3(clamp(1.-o*.026*12./12.*1.6,0.,1.)),1.);}`,{tD:{value:null},k:{value:new THREE.Vector2()},nf:{value:new THREE.Vector2()}});
 const dM=sm('varying vec2 v;uniform sampler2D t;uniform vec2 px;uniform float th;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.);c+=min(texture2D(t,v+o*px).rgb,vec3(6.));}c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*max(0.,l-th)/max(l,1e-4),1.);}',{t:{value:null},px:{value:new THREE.Vector2()},th:{value:.5}});
 const bM=sm('varying vec2 v;uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture2D(t,v).rgb*.227;c+=(texture2D(t,v+d*1.385).rgb+texture2D(t,v-d*1.385).rgb)*.316;c+=(texture2D(t,v+d*3.231).rgb+texture2D(t,v-d*3.231).rgb)*.0703;gl_FragColor=vec4(c,1.);}',{t:{value:null},d:{value:new THREE.Vector2()}});
 const cM=sm(`varying vec2 v;uniform sampler2D t,a,b,b2;uniform vec2 apx;uniform float tm,cam;
 void main(){vec2 c=v-.5;float r=dot(c,c);vec3 x;x.r=texture2D(t,v+c*r*.006).r;x.g=texture2D(t,v).g;x.b=texture2D(t,v-c*r*.006).b;float o=0.;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)o+=texture2D(a,v+vec2(i,j)*apx*1.3).r;o/=9.;x*=mix(1.,o,.92);x+=texture2D(b,v).rgb*.34+texture2D(b2,v).rgb*.42;
 float l=dot(x,vec3(.3,.59,.11));x=mix(vec3(l),x,.9);x*=mix(vec3(.9,1.02,1.06),vec3(1.05,1.,.93),smoothstep(0.,.5,l));
 float n=fract(sin(dot(gl_FragCoord.xy+tm*61.,vec2(12.9898,78.233)))*43758.5453)-.5;x+=x*n*.11+n*.0045;gl_FragColor=vec4(max(x,0.),1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`,{t:{value:null},a:{value:null},b:{value:null},b2:{value:null},apx:{value:new THREE.Vector2()},tm:{value:0},cam:{value:0}});
 const run=(m,to)=>{me.material=m;renderer.setRenderTarget(to);renderer.render(sc,q);},s=new THREE.Vector2();
 post.size=()=>{renderer.getDrawingBufferSize(s);const w=s.x,h=s.y,H2=x=>Math.max(1,x|0);if(!rt){rt=new THREE.WebGLRenderTarget(w,h,{type:HF,samples:4});rt.depthTexture=new THREE.DepthTexture(w,h);ao=new THREE.WebGLRenderTarget(1,1,{depthBuffer:false});b1=mk(1,1);b2=mk(1,1);b3=mk(1,1);b4=mk(1,1);}rt.setSize(w,h);ao.setSize(H2(w/2),H2(h/2));for(const b of[b1,b2])b.setSize(H2(w/4),H2(h/4));for(const b of[b3,b4])b.setSize(H2(w/12),H2(h/12));};
 post.draw=()=>{const t=Math.tan(camera.fov*Math.PI/360);renderer.setRenderTarget(rt);renderer.clear();renderer.render(scene,camera);const sh=renderer.shadowMap.autoUpdate;renderer.shadowMap.autoUpdate=false;
  aM.uniforms.tD.value=rt.depthTexture;aM.uniforms.k.value.set(t*camera.aspect,t);aM.uniforms.nf.value.set(camera.near,camera.far);run(aM,ao);
  dM.uniforms.t.value=rt.texture;dM.uniforms.px.value.set(1/rt.width,1/rt.height);dM.uniforms.th.value=.42;run(dM,b1);const bl=(x,y)=>{bM.uniforms.t.value=x.texture;bM.uniforms.d.value.set(1/x.width,0);run(bM,y);bM.uniforms.t.value=y.texture;bM.uniforms.d.value.set(0,1/x.height);run(bM,x);};bl(b1,b2);dM.uniforms.t.value=b1.texture;dM.uniforms.px.value.set(1/b1.width,1/b1.height);dM.uniforms.th.value=0;run(dM,b3);bl(b3,b4);bl(b3,b4);
  const u=cM.uniforms;u.t.value=rt.texture;u.a.value=ao.texture;u.b.value=b1.texture;u.b2.value=b3.texture;u.apx.value.set(1/ao.width,1/ao.height);u.tm.value=calm?0:(T*13%7);run(cM,null);renderer.shadowMap.autoUpdate=sh;};
}
const present=()=>{if(lvl===2&&hd&&view!=='god')post.draw();else{renderer.setRenderTarget(null);renderer.render(scene,camera);}};
const LVN=['レトロ（軽い）','しっかり3D','最高（重い）'];
function setL(l){lvl=l;for(const x of lamps)if(x.shadow.mapSize.x!==(l===2?2048:1024)){x.shadow.mapSize.set(l===2?2048:1024,l===2?2048:1024);if(x.shadow.map){x.shadow.map.dispose();x.shadow.map=null;}}setQ(l>0);document.querySelectorAll('[data-q]').forEach(b=>b.textContent='画質：'+LVN[l]);}

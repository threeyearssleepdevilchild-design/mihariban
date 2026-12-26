import re,subprocess
p='/home/claude/mihariban/'
s=open('/tmp/x/s15.html').read();R=lambda f:open('/tmp/k3/'+f).read()
def rp(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
def cut(a,b,new,inc=False):
    global s
    i=s.index(a);j=s.index(b,i)+(len(b) if inc else 0);s=s[:i]+new+s[j:]
rp("const std=(o)=>psx(new THREE.MeshStandardMaterial(o));","const std=(o)=>psx(new THREE.MeshStandardMaterial(o));\n"+R('st.js').rstrip())
cut(" const kimono=(x,z)=>{const kg","\n"," const kimono=(x,z,ry=0)=>{stPut('kim',x,0,z,ry,.84,0x34364a);put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0,0,0),new THREE.Vector3(.03,.5,.02),new THREE.Vector3(-.12,1.05,.16),new THREE.Vector3(-.1,1.5,.2)]),30,.052,14),S({color:0x6f675c,roughness:.5,bumpMap:TX.skin.bump,bumpScale:2.2}),x,1.12,z);put(new THREE.CircleGeometry(.26,18).rotateX(Math.PI/2),new THREE.MeshBasicMaterial({color:0}),x-.1,2.592,z+.2);};")
cut(" const doll=(x,y,z,s,c)=>","\n"," const doll=(x,y,z,s,c,ry=Math.PI)=>stDoll(x,y,z,ry+.12*Math.sin(x*17+y*9),.22*s,c&&c.color?c.color.getHex():c);")
rp("buildDecals();\n","buildDecals();if(stQ.length)stLoad();\n") if s.count("buildDecals();\n")==1 else print('bd',s.count("buildDecals()"))
rp("doll,hina,portrait,candle,panel","doll,hina,stPut,stDoll,jelly,portrait,candle,panel")
rp(" mat:(c,o={})=>std("," stIn,mat:(c,o={})=>std(")
# --- ウツシミ ---
i=s.index("function drawUt(){");j=s.index("\n",s.index("utHead.userData.m.scale.y=1.7;}",i));
s=s[:i]+"""function drawUt(){utL.intensity=0;const sp=spook&&view==='walk',on=sp?spook.t<.75:playing&&!!ut.on&&!(ut.t>0)&&view!=='walk',G=ut.on||sp?rigLoad('onna#ut'):null,D=RIG.onna;utG.visible=false;if(!G)return;G.g.visible=false;if(!on||!G.ok)return;
 if(sp){const t=spook.t;lunge(G,D,ease(t/.4),.2,{from:.9,tilt:.35,li:.2});return;}
 G.g.scale.setScalar(1);G.g.position.set(ut.x,.04+Math.sin(T*1.1)*.02,ut.z);G.g.rotation.set(0,ut.yaw,0);fig(G,D,{lean:.1,H:[.02*Math.sin(T*.7),hOf(D)-.03,.08],hr:[.42,0,.22+Math.sin(T*.7)*.06],hands:[-1,1].map(q=>[q*(D.px+.13),D.by-.12,.12]),feet:[-1,1].map(q=>[q*.07,.06,-.02]),lv:{jaw:.1,curl:.35}});}"""+s[j:]
# --- アルキの姿 ---
rp("walkBody(b,o.p,dT);}});","walkBody(b,o.p,dT);aruki(b,i);}else if(rigs['aruki#'+i])rigs['aruki#'+i].g.visible=false;});")
rp("// 右手の懐中電灯","// 右手の懐中電灯（人体のモデルを読み終えるまでの、仮の体）")
rp("const encAng=","""// 人体のモデル。歩幅と手の振りは walkBody の値から作る
const JCOL=[0xb8702a,0x2f6ea8,0xa23c62,0x44803f];
function aruki(b,i){const G=rigLoad('aruki#'+i),D=RIG.aruki;if(!G.ok)return;if(!G.lit){G.lit=1;G.m.jack.material.color.set(JCOL[i]);G.m.pants.material.color.set([0x23293a,0x2b2824,0x20242c,0x34302a][i]);G.m.shoes.material.color.set(0xffffff);const h=G.b.ha0,A=(g,m,y,z)=>{const q=new THREE.Mesh(g,m);q.position.set(0,y,z);q.userData.keep=1;q.castShadow=!m.isMeshBasicMaterial;h.add(q);return q;};const mt=std({color:0x17181a,roughness:.35,metalness:.5});A(new THREE.CylinderGeometry(.017,.017,.15,18),mt,.1,.035);A(new THREE.CylinderGeometry(.027,.018,.05,18),mt,.195,.035);A(new THREE.CircleGeometry(.024,18).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xfff0c0}),.2205,.035);}
 b.visible=false;const u=b.userData,a=u.am,ph=u.ph,w=Math.sin(ph),h=hOf(D);G.g.position.set(b.position.x,0,b.position.z);G.g.rotation.set(0,b.rotation.y,0);G.g.scale.setScalar(1);
 fig(G,D,{lean:.05+.1*a,roll:.025*w*a,H:[.012*w*a,h-.012-.022*a+.02*Math.abs(Math.cos(ph))*a,.05+.06*a],hr:[.04,-.05*w*a,0],hands:[[-.2,1.12+.01*w*a,.34],[.25+.02*a,D.by-.06+.1*a,.05-w*.24*a]],hz:DZ,pole:PC,ph:-ph,mv:a,str:.3,lift:.13,free:false,lv:{jaw:0,curl:.75}});}
const encAng=""")
# --- ナガクビ ---
rp("const s=.44;let hx","""const nR=rigLoad('naga2'),nD=RIG.naga2;if(nR.ok&&!nR.in){nR.in=1;for(const c of[...ngH.children])c.visible=false;ngH.add(nR.g);const k=1.42/.44;nR.g.scale.setScalar(k);nR.g.position.set(0,-(hOf(nD)+nD.hc)*k,-.04*k);ngNeck.material.color.set(0x9a9080);}if(nR.ok){nR.g.visible=true;rigPose(nR,nD,{lean:0,H:[0,hOf(nD),0],hr:[0,0,0],hands:[[-.3,.8,0],[.3,.8,0]],hz:FZ,ph:0,mv:0,free:true});hmLive(nR,Math.min(dT||.016,.05),{jaw:S1?ease(nsc.t/.2):.12+.1*Math.sin(T*1.3),k:20,tr:S1?1:0});}
 const s=.44;let hx""")
# --- ヒビワレ・カベガオ・ハラワタ ---
s=s.replace("fetch('../mdl/'+k+'.bin')","fetch('../mdl/'+(k==='kabe'?'kabe2':k)+'.bin')",1)
rp("// 動いている間だけ、カクカクと手足が切り替わる","""{const R=['','#1','#2'].map((n,i)=>{const r=rigLoad('hibi2'+n);if(r.ok&&i&&!r.arm){r.arm=1;hmArms(r);}return r;});for(const r of R)r.g.visible=false;if(R[0].ok){for(const n in G.parts)G.parts[n].visible=false;const D=RIG.hibi2,lv=S||h.go,q=Math.floor(T*(S?16:7));if(lv||G.jq===undefined)G.jq=q;const r=n=>Math.sin(G.jq*12.9+n*78.2)*.5+Math.sin(G.jq*3.7+n*4.1)*.5,H0y=hOf(D);
     if(S)lunge(R[0],D,1-Math.pow(1-clamp(S.t/.16,0,1),3),.22,{from:1.2,tilt:.45,li:.3});else{R[0].g.position.set(h.x,0,h.z);R[0].g.rotation.set(0,h.yaw,0);R[0].g.scale.setScalar(1);fig(R[0],D,{lean:.1,roll:r(3)*.05,H:[r(5)*.03,H0y-.03,.1],hr:[r(31)*.12,r(33)*.3,.16+r(35)*.4],hands:[-1,1].map((s,i)=>[s*(.42+r(i)*.12),1.2+r(i+9)*.3,.34+r(i+17)*.12]),ph:G.jq*1.7,mv:lv?.8:0,str:.12,lift:.05,lv:{jaw:.25,curl:.1,spr:1.2,k:60}});}
     for(const i of[1,2]){const A=R[i];if(!A.ok)continue;A.g.visible=true;A.g.position.copy(R[0].g.position);A.g.rotation.copy(R[0].g.rotation);A.g.scale.setScalar(1);rigPose(A,D,{lean:S?.42:.1,H:[0,(S?1.5-D.hc:H0y-.03)-.15*i,(S?.34:.1)-.03*i],hr:[0,0,0],hands:[-1,1].map((s,j)=>[s*((S?.4:.62)-.05*i+r(j+i*5)*.14),(S?1.5:1.35)-.42*i+(i===1?.5:0)+r(j+i*7)*.25,(S?.42:.18)+r(j+i*9)*.12]),hz:HZ,ph:0,mv:0,free:true});hmLive(A,.03,{curl:.1,spr:1.3,k:60,tr:S?1:0});}
     continue;}}
   // 動いている間だけ、カクカクと手足が切り替わる""")
rp("if(k==='hara'){const h=ex.hara,S=me.scare&&me.scare.k==='hara'&&view==='walk'?me.scare:null;","""if(k==='hara'){const h=ex.hara,S=me.scare&&me.scare.k==='hara'&&view==='walk'?me.scare:null;{const A=rigLoad('hara2'),D=RIG.hara2;if(A.ok){if(!A.in){A.in=1;G.g.add(A.g);for(const n in G.parts)for(const q of G.parts[n].children)if(!q.material.userData.gut)q.visible=false;for(const n in G.parts)G.parts[n].scale.set(.8,.74,.8);for(const n in G.parts)for(const q of G.parts[n].children)if(q.material.userData.gut===2)q.scale.set(.6,1,.72);}A.g.visible=true;A.g.position.set(0,0,0);A.g.rotation.set(0,0,0);A.g.scale.setScalar(1);const t=T*(S?9:3.2),hy=HARAY;rigPose(A,D,{lean:.12+.05*Math.sin(T*1.7),H:[.03*Math.sin(T*1.3),hy+.02*Math.sin(T*2.1),.1],hr:[S?-.05:.12,.18*Math.sin(T*(S?23:.9)),.3+.12*Math.sin(T*(S?19:1.1))],hands:[-1,1].map((q,i)=>S?[q*(.34+.04*Math.sin(T*31+i)),1.62+.05*Math.sin(T*27+i),.62]:[q*(.62+.05*Math.sin(t+i)),.1+Math.max(0,Math.sin(t+i*Math.PI))*.16,.5+.16*Math.cos(t+i*Math.PI)]),hz:S?HZ:DZ,ph:0,mv:0,free:true});hmLive(A,Math.min(dT||.016,.05),{jaw:S?1:.35+.25*Math.sin(T*1.9),curl:.25,spr:1,tr:S?1:.1,k:14});}}""")
rp("const H0=H;","const H0=H,HARAY=1.62;")
rp("if(k==='hara')sway2(mt,m==='FLESH');","if(k==='hara'){sway2(mt,m==='FLESH');if(m==='FLESH'||m==='BONE')mt.userData.gut=m==='BONE'?2:1;}")
rp("S=me.scare&&view==='walk'?me.scare:null;if(!S&&cf>=0","S=me.scare&&me.scare.k!=='hara'&&view==='walk'?me.scare:null;if(!S&&cf>=0")
rp('nv[4].set(hx,top-.06,hz);','nv[4].set(hx+dx*.075,top-.12,hz+dz*.075);')
rp('utL.intensity=.3*(1-ease((nsc.t-1.7)/.4))','utL.intensity=.62*(1-ease((nsc.t-1.7)/.4))')
rp("d=mix(1.5,.82,u);G.g.visible=true;exU.p.value=1;","d=mix(1.5,.5,u);G.g.visible=true;exU.p.value=1;dimMe();")
rp('mix(-1.6,-.47,u)','mix(-1.6,-.17,u)')
# 水槽の底の影
rp("drawUt();drawNg();","if(M.tankFx)drawTank();drawUt();drawNg();")
rp("function drawUt(){","function drawTank(){const F=M.tankFx.fig[0],G=rigLoad('onna#tank'),D=RIG.onna;if(!G.ok)return;for(const m of M.tankFx.fig)m.scale.setScalar(1e-4);const on=playing&&F.visible&&Math.hypot(camera.position.x-11.6,camera.position.z+4.1)<16&&camera.position.z>-14;G.g.visible=on;if(!on)return;G.g.position.set(11.6,.12+.05*Math.sin(T*.6),-4.1);G.g.rotation.set(0,Math.atan2(camera.position.x-11.6,camera.position.z+4.1),.05*Math.sin(T*.5));G.g.scale.setScalar(1.06);fig(G,D,{lean:.06,hr:[.2+.05*Math.sin(T*.4),0,.2*Math.sin(T*.33)],hands:[-1,1].map((q,i)=>[q*(.42+.06*Math.sin(T*.7+i)),.95+.08*Math.sin(T*.6+i*2),.15+.06*Math.sin(T*.5+i)]),feet:[-1,1].map(q=>[q*.08,.02,-.06]),lv:{jaw:.2,curl:.3}});}\nfunction drawUt(){")
rp("function drawEx(){exU.t.value=T;","function drawEx(){exU.t.value=jT.value=T;for(const n of['hibi2','hibi2#1','hibi2#2'])if(rigs[n])rigs[n].g.visible=false;")
rp("exLoad('hibi');","exLoad('hibi');rigLoad('naga2');for(let i=0;i<W.crew.length;i++)if(!(W.crew[i]===ME()&&role==='aruki'&&net))rigLoad('aruki#'+i);")
rp('window.proto={KD,','window.proto={setNsc(v){nsc=v},showB(l,dt){draw();drawUt();for(const o of l){const b=bodies[o.i];walkBody(b,o.p,dt);b.visible=true;b.position.set(o.p.x,0,o.p.z);b.rotation.y=o.p.yaw+Math.PI;aruki(b,o.i);}},KD,')
open(p+'dev/index.html','w').write(s)
# --- マップ ---
def mp(f,subs):
    t=subprocess.run(['git','show','HEAD:maps/'+f],cwd=p,capture_output=True,text=True).stdout
    for a,b in subs:
        if callable(a):t=a(t);continue
        c=t.count(a);assert c==1,(f,c,a[:80]);t=t.replace(a,b)
    open(p+'maps/'+f,'w').write(t)
def man(t):
    i=t.index("  const pl=S({color:0xb9aa98");j=t.index("  // 催事場の人形：");return t[:i]+"""  const MC=[0x6b4a50,0x4a5a4a,0x5a5248,0x3f4658];MAN.forEach(([x,z,r,c,nh],i)=>{const base=(z>12.6&&z<13.6)?.18:0,up=(i*7)%5,n=up===1?1:up===3?3:i%2?0:2;stPut('mq'+n,x,base,z,r);if(!nh)stPut('mh'+n,x,base,z,r);stPut('md'+n,x,base,z,r,1,c||MC[i%4]);put(cy(.2,.21,.02,26),S({color:0x3a332c,roughness:.6}),x,base+.006,z);});
"""+t[j:]
mp('depart.js',[("doll,hina,portrait","doll,hina,stPut,portrait"),(man,0)])
def aq(t):
    i=t.index("  const jm=basic({color:0x8fdcff");j=t.index("  for(const[x,z]of[[1,-7.4]",i);t=t[:i]+t[j:]
    i=t.index("  put(new THREE.SphereGeometry(.12,22,16),S({color:0xa9b4ae");j=t.index("\n",i);return t[:i]+"  stPut('hd',3,1.6,-7.8,.2,1,0xc8d8d4);"+t[j:]
mp('aqua.js',[(aq,0),(lambda t:re.sub(r"(deco\(K\)\{const\{)",r"\1jelly,stPut,",t),0)])
def ry(t):
    i=t.index("const kM=[0x7a1418");j=t.index("\n",i);return t[:i]+"const kC=[0x9a2024,0x3a4e78,0x7a3a62,0x4e6238,0xa87028];for(let k=0;k<3;k++)for(let j=0;j<9;j++)stDoll(-1.04-k*.38,.3+k*.35,ZO-1.35+j*.46,Math.PI/2+.1*Math.sin(j*5+k*3),.335+.075*Math.sin(j*3+k*5),kC[(j*2+k)%5]);"+t[j:]
mp('ryokan.js',[(ry,0),("doll,hina,portrait","doll,hina,stDoll,portrait")])
def q(t):
    i=t.index("  m(new THREE.CylinderGeometry(.05,.13,.26,16),kM");j=t.index("  if(k===0){",i);return t[:i]+"  E.stIn(G,'dhb',0xffffff,.33);E.stIn(G,'dhk',[0x9a2024,0x3a4e78,0xa87028,0x4e6238][k],.33);\n"+t[j:]
mp('q_ryokan.js',[(q,0)])

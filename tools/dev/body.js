// アルキの体：歩くと手足が動く。色は上着で見分ける
const COL=[0xd08a35,0x3f86c9,0xc0507a,0x5aa05a],CSS=['#f0b45a','#7fb8f0','#f08ab4','#8fd98f'];
const bodies=COL.map((c,ci)=>{const b=new THREE.Group();scene.add(b);b.visible=false;const jk=lam(c),jk2=lam(new THREE.Color(c).multiplyScalar(.7).getHex()),pt=lam(0x252b3a),sk=lam(0xd9ab8c),hr=lam([0x17120f,0x2a1a10,0x0e0d0f,0x3a2718][ci]),sh=lam(0x15130f),bk=lam(0x3a3a34);
 const M=(g,m,x,y,z,p=b)=>{const q=new THREE.Mesh(g,m);q.position.set(x,y,z);q.userData.keep=1;q.castShadow=true;p.add(q);return q;},cap=(r,l)=>new THREE.CapsuleGeometry(r,l,4,12);
 M(cap(.15,.3),jk,0,1.12,0).scale.set(1.12,1,.72);M(cap(.135,.06),pt,0,.88,0).scale.set(1.08,1,.8);M(new THREE.TorusGeometry(.085,.034,8,16),jk2,0,1.4,-.01).rotation.x=Math.PI/2;M(new THREE.BoxGeometry(.23,.32,.12),bk,0,1.16,-.16);
 const hd=new THREE.Group();hd.position.set(0,1.44,0);b.add(hd);M(new THREE.SphereGeometry(.098,18,14),sk,0,.11,.01,hd).scale.set(.92,1.12,1);M(new THREE.SphereGeometry(.108,18,12,0,Math.PI*2,0,1.75),hr,0,.125,-.018,hd).rotation.x=-.3;for(const s of[-1,1])M(new THREE.SphereGeometry(.011,8,6),sh,s*.035,.115,.1,hd);
 const J=(x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);b.add(g);return g;};const lg=[-1,1].map(s=>{const g=J(s*.082,.86,0);M(cap(.066,.28),pt,0,-.19,0,g);const k=new THREE.Group();k.position.y=-.4;g.add(k);M(cap(.052,.28),pt,0,-.17,0,k);M(new THREE.BoxGeometry(.09,.07,.23),sh,0,-.42,.045,k);g.userData.k=k;return g;});
 const ar=[-1,1].map(s=>{const g=J(s*.205,1.3,0);M(cap(.048,.2),jk,0,-.13,0,g);const k=new THREE.Group();k.position.y=-.27;g.add(k);M(cap(.04,.18),jk,0,-.11,0,k);M(new THREE.SphereGeometry(.042,10,8),sk,0,-.25,0,k);g.userData.k=k;return g;});
 // 右手の懐中電灯
 M(new THREE.CylinderGeometry(.022,.03,.17,12),sh,0,-.27,.07,ar[0].userData.k).rotation.x=Math.PI/2;M(new THREE.CircleGeometry(.028,14),new THREE.MeshBasicMaterial({color:0xfff0c0}),0,-.27,.157,ar[0].userData.k);
 b.userData={lg,ar,hd,ph:0,x:0,z:0,am:0};return b;});
function walkBody(b,p,dt){const u=b.userData,d=Math.hypot(p.x-u.x,p.z-u.z);u.x=p.x;u.z=p.z;if(d<1)u.ph+=d*3.9;const v=dt>0&&d<1?Math.min(1,d/dt/2):0;u.am+=(v-u.am)*Math.min(1,dt*10);const a=u.am,s=Math.sin(u.ph);
 u.lg.forEach((g,i)=>{const q=i?-s:s;g.rotation.x=-q*.55*a;g.userData.k.rotation.x=Math.max(0,-Math.cos(u.ph)*(i?-1:1))*.85*a+.05;});
 u.ar[1].rotation.x=s*.45*a;u.ar[1].rotation.z=.09;u.ar[1].userData.k.rotation.x=-.3-.3*a;u.ar[0].rotation.x=-.5+s*.06*a;u.ar[0].rotation.z=-.06;u.ar[0].userData.k.rotation.x=-1.0;
 b.position.y=Math.abs(Math.cos(u.ph))*.025*a;u.hd.rotation.x=.05;}

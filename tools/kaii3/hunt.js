// ===== 人体の素体から作った怪異（mdl/hm）。素体は MakeHuman の CC0 データ =====
MATJS
HMJS
const HMS={hito:1,kiki:1,kage:1,warai:1,shitai:1,mane2:1,jintai2:1,ichi2:1,onna:1};
function hmReady(G,k){const D=KD.find(d=>d.k===k)||RIG[k];if(D)Object.assign(D,G.D);if(k==='kage')G.m.bits.material.emissive.setHex(0x1c1a14);if(k==='kage')G.m.bits.material.roughness=.1;try{for(const m of G.mats)for(const t of[m.map,m.normalMap])if(t)renderer.initTexture(t);G.g.visible=true;renderer.compile(G.g,camera,scene);}catch(e){}G.g.visible=false;}
const hq=new THREE.Quaternion(),hX=new THREE.Vector3(1,0,0),hZ=new THREE.Vector3(0,0,1);
// あご・指・手首・首のふるえ。o:{jaw,curl,spr,wr}
function hmLive(G,dt,o){const s=G.lv||(G.lv={jaw:0,curl:.5,wr:0}),f=1-Math.exp(-dt*(o.k||9));s.jaw+=((o.jaw||0)-s.jaw)*f;s.curl+=((o.curl===undefined?.5:o.curl)-s.curl)*f;s.wr+=((o.wr||0)-s.wr)*f;const tr=calm?0:(o.tr||0),B=G.b;
 B.jaw.quaternion.copy(B.jaw.userData.q).multiply(hq.setFromAxisAngle(hX,s.jaw*G.jw*(1+tr*.25*Math.sin(T*31))));
 for(let i=0;i<2;i++){B['ha'+i].quaternion.copy(B['ha'+i].userData.q).multiply(hq.setFromAxisAngle(hX,-s.wr+tr*.12*Math.sin(T*17+i*2)));for(let j=1;j<6;j++){const w=.12*Math.sin(T*(2.1+j*.37)+j*1.7+i*2.6)+tr*.3*Math.sin(T*(13+j*1.9)+j*2.3+i),c=(j===1?.35:1)*s.curl+w,a=B['f'+i+j+'a'],b=B['f'+i+j+'b'];a.quaternion.copy(a.userData.q).multiply(hq.setFromAxisAngle(hX,c*.8)).multiply(hq.setFromAxisAngle(hZ,(j-3)*(o.spr||0)*.13*(i?1:-1)));b.quaternion.copy(b.userData.q).multiply(hq.setFromAxisAngle(hX,c*1.1));}}}

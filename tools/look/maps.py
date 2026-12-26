# 部屋ごとの壁 w:[下地(1=打ちっぱなし), 上の色, 下の色, 柄]。0xaaaaaa がそのままの色
W=dict(
kominkan=dict(hall=(0,'b89a78','7c4a3a',2),office=(0,'9fb0a0','8f8a72',0),store=(1,'a8a294','8a8272',0),st1=(0,'b8b094','8a7a60',5),wa=(0,'c2a86e','6a5238',0),entry=(0,'b6a888','9a7a58',1),kitchen=(0,'c8ccc0','c8d0cc',3),wc=(0,'9ec0bc','a6c4c0',3),
 gal=(0,'8c5a56','4a3230',2),lib=(0,'8a9a78','6a5a44',1),mb=(0,'a49c88','8c7c68',0),st2=(0,'b8b094','8a7a60',5),mu=(0,'a08858','8a6a48',6),ma=(0,'a89a9c','74666a',4),sto=(1,'9c9080','7a7060',0)),
ryokan=dict(naka=(1,'8c9278','6a705a',0),entry=(0,'b89a6a','5a3a24',0),office=(0,'a8a878','4a3420',0),hall=(0,'c88a4a','5a2a20',2),kitchen=(1,'b4b8b0','a4aca8',3),bath=(1,'7f9c98','6a8a88',3),store=(1,'94908a','8a867e',0),wc=(1,'a4b4ae','90a29c',3),st1=(0,'a89878','4a3420',0),
 matsu=(0,'8aa070','4a3420',2),take=(0,'a0b058','4a3420',1),ume=(0,'c08088','4a2a24',4),okami=(0,'9a6a90','3a2430',2),futon=(1,'a89a84','8a7c68',0),doll=(0,'b04a3c','3a1410',4),st2=(0,'a89878','4a3420',0),hai=(0,'98a49a','4a4a3c',0)),
hospital=dict(entry=(0,'b2b09a','a0b0a4',0),office=(0,'c0a888','a89a88',1),sin1=(0,'94b0b4','a4b8bc',0),sin2=(0,'b0b48c','a8ae90',0),yaku=(0,'b4a4b4','a49cac',0),ray=(0,'6a8088','5a7078',0),wc=(0,'b4c4c0','c0d0d0',3),ope=(0,'7ab09c','8cc4b0',3),store=(1,'a09a8c','8c8678',5),ward=(0,'c4a49c','b49c94',4),ev1=(1,'a8a89c','7a8a84',5),st1=(0,'a0a898','8a988c',0),
 rei=(1,'98a8b0','7c9098',3),kai=(1,'a8b4a4','90a898',3),boi=(1,'a08c78','7c5c48',5),karte=(1,'a49c84','8c7c5c',5),sen=(1,'a4b0b8','7c98a8',5),kaku=(1,'b8b098','a89c80',3),ev2=(1,'9c9c94','70807c',5),st2=(1,'a0a098','7c8478',5)),
school=dict(gym=(0,'b0a07c','a88858',6),tai=(1,'a0a098','8a8a80',0),entry=(0,'a8b4a8','a08c6c',0),hoken=(0,'c0b0ac','b0a8a0',4),office=(0,'a4aca0','98886c',0),store=(1,'989890','848478',5),c11=(0,'b8b08c','a88c60',0),c12=(0,'98b0b4','9c8a6c',0),kou=(0,'a07a58','6c4830',2),st1=(0,'a8b0a0','8c9080',0),wc=(0,'a4c0c4','a8c4c4',3),
 lib=(0,'a49468','8c6c44',1),rika=(0,'9cb494','7c8468',0),jun=(0,'a4a49c','84786c',0),st2=(0,'a8b0a0','8c9080',0),c61=(0,'a48c8c','7c5c50',0),mu=(0,'8c7458','6c5038',6),zu=(0,'b8a488','988468',0),kasei=(0,'c4bca0','b4a890',1),kyo=(1,'a09c90','8c8474',0)),
aqua=dict(entry=(0,'a0c0c8','8098a0',0),shop=(0,'d0a070','a07850',0),kura=(0,'7878d0','5050a0',0),touch=(0,'70c0b0','509488',3),deep=(0,'485878','303848',0),st1=(1,'8898a4','607480',5),wc=(1,'98b8c0','88a8b0',3),store=(1,'8c9090','6c7474',5),shiiku=(1,'a4b0a0','74908c',5),pool=(1,'88a4b0','60808c',5),
 hyo=(0,'a0a070','707048',0),ike=(1,'8cb8b0','74a098',3),jimu=(1,'b4ac94','8c8c80',5),cafe=(0,'c08878','905848',0),st2=(1,'8898a4','607480',5),esa=(1,'a8b4b8','94a4a8',3)),
depart=dict(entry=(0,'b8a07c','b89070',2),kesho=(0,'c8a8a8','c0a4a4',1),kutsu=(0,'8c7c6c','987058',1),office=(1,'a4a898','788478',5),wc=(0,'c0a8b0','c0a0a8',3),kaban=(0,'9c8860','b08860',0),hoshoku=(0,'7c5c80','845878',2),shokki=(0,'9cb0a8','a0a8a0',4),annai=(0,'b49468','b8906c',0),st1=(1,'a49c94','7c5c54',5),shoku=(0,'b8bca4','b4b8a8',3),souko=(1,'a09c94','8c8880',0),store=(1,'98948c','84807c',5),hannyu=(1,'8c9090','70787c',5),ev1=(1,'a49c94','7c5c54',5),
 saiji=(0,'b05848','985048',1),omocha=(0,'d0c070','78a0b8',4),shichaku=(0,'a07c90','985c74',2),tencho=(0,'84705c','785040',6),wc2=(1,'a4b0a8','8ca098',3),fujin=(0,'c09cac','b88c98',4),shinshi=(0,'70808c','685c64',1),gofuku=(0,'b0a478','806c50',0),shingu=(0,'9ca4c0','8c90a8',1),st2=(1,'a49c94','7c5c54',5),shokudo=(0,'c4a070','b07c58',1),chubo=(1,'b0b8b4','9caca8',3),mane=(1,'908c88','787470',0),hoso=(0,'7c7468','6c5c50',6),ev2=(1,'a49c94','7c5c54',5)))
# 床：種類と色の変更
FLR=dict(kominkan=dict(hall="fl:'gym',tint:0xc8b090",office="fl:'lino'",store="fl:'conc'",entry="fl:'check'",kitchen="fl:'lino'",wc="fl:'tile'",lib="fl:'carpet',tint:0x9ab08c",mb="fl:'lino',tint:0xc8b898",mu="fl:'gym',tint:0xb89878",sto="fl:'conc'",ma="fl:'carpet',tint:0xa8a0b8"),
 ryokan=dict(okami="tint:0xd8c8c8",doll="tint:0xd0b8a8"),hospital=dict(office="tint:0xd8c8b0",sin1="tint:0xc0d0d8",yaku="tint:0xc8c0d0",ray="tint:0x98a4ac",ward="tint:0xd8c4b8",kaku="fl:'tile',tint:0xc8c0a8"),
 school=dict(c61="tint:0xb89c90",lib="tint:0xc8b090",hoken="tint:0xe0d8d0",rika="tint:0xb8c8b0",kasei="tint:0xe0d0b0"),aqua=dict(shop="fl:'lino',tint:0xb0a090",cafe="fl:'check',tint:0xa8b0b8",hyo="fl:'lino',tint:0x9a9a80",kura="tint:0x9890d8"),
 depart=dict(kaban="tint:0xc0a880",hoshoku="tint:0x9080b0",shichaku="tint:0xb088a0",shinshi="tint:0x8890a8",shingu="fl:'carpet',tint:0x98a0c8",shokudo="tint:0xd8b890",tencho="tint:0xa08870",omocha="fl:'lino',tint:0xd8d0a0"))
import subprocess
def soft(h,k):
    v=[int(h[i:i+2],16) for i in(0,2,4)];m=sum(v)/3;return ''.join('%02x'%int(m+(x-m)*k) for x in v)
for m in W:
    t=subprocess.run(['git','show','HEAD:maps/'+m+'.js'],cwd=P,capture_output=True,text=True).stdout
    for k,(a,u,l,q) in W[m].items():
        u=soft(u,.5 if m=='ryokan' and not a else .8)
        mm=re.search(r"([{,\s])"+k+r":\{n:'[^']*'",t);assert mm,(m,k);e=t.index('}',mm.end());seg=t[mm.start():e]
        for x in re.findall(r"(\w+):('[^']*'|0x\w+)",FLR.get(m,{}).get(k,'')):
            seg=re.sub(r","+x[0]+r":('[^']*'|0x\w+)",'',seg)+','+x[0]+':'+x[1]
        t=t[:mm.start()]+seg+f",w:[{a},0x{u},0x{l},{q}]"+t[e:]
    if 'wall2:' not in t:t=t.replace("look:{","look:{wall3:'w_conc',",1)
    open(P+'maps/'+m+'.js','w').write(t)

# bustN 石膏像と魚
t=open(P+'maps/school.js').read();i=t.index('const bust=(');j=t.index('bust(9.6,',i)
t=t[:i]+"const bust=(x,z,r,c=0xb5b0a4)=>{const m=S({color:c,roughness:.7});put(bx1,m,x,.975,z,0,r,0,.2,.05,.2);put(cy(.05,.075,.07,20),m,x,1.03,z);stPut('hd',x,1.17,z,r+PI*0,1.45,0xd8d4c8);};"+t[j:];open(P+'maps/school.js','w').write(t)
t=open(P+'maps/aqua.js').read();i=t.index('const fishG=(');j=t.index('fm=[S({color:0x6f8792',i);k=t.index('];',j)
t=t[:i]+"""const fishG=(()=>{const p=[],n=[],c=[],ix=[],V=(x,y,z,nx,ny,nz,q)=>{p.push(x,y,z);n.push(nx,ny,nz);c.push(...q);return p.length/3-1;},sm=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x);},N=22,R=14;
   // 胴：頭は丸く、尾の付け根で細くなる。背は暗く、腹は白い
   for(let i=0;i<=N;i++){const t=i/N,x=-1+t*1.62,h=Math.pow(Math.sin(Math.PI*Math.pow(t,.62)*.93+.03),.8)*(1-.12*t)+.05,w=h*(1-.35*t);for(let j=0;j<=R;j++){const a=j/R*6.2832,y=Math.cos(a),z=Math.sin(a),band=.86+.14*Math.sin(t*46+Math.abs(z)*5)*Math.sin(j*2.4),d=sm(-.55,.6,y),gill=Math.abs(t-.25+.03*y*y)<.012?.45:1,col=[1.25-.95*d,1.22-.86*d,1.12-.74*d].map(v=>v*band*gill);V(x,y*h*.9,z*w,(t<.2?-.8:.25)*.6,y,z*1.4,col);if(i&&j){const k=p.length/3-1,q=k-R-1;ix.push(q-1,q,k-1,q,k,k-1);}}}
   const fin=(L,dk)=>{for(const s of[-1,1]){const b=L.map(([x,y,z],i)=>V(x,y,z+s*.004,0,.2,s,i?[.42*dk,.46*dk,.5*dk]:[.8*dk,.8*dk,.8*dk]));for(let i=1;i<L.length-1;i++)s>0?ix.push(b[0],b[i],b[i+1]):ix.push(b[0],b[i+1],b[i]);}};
   fin([[.5,0,0],[.62,.2,0],[1.06,1.02,0],[.98,.5,0],[.84,0,0],[.98,-.5,0],[1.06,-1.02,0],[.62,-.2,0]],1);fin([[-.05,.75,0],[-.4,.92,0],[-.18,1.45,0],[.1,1.3,0],[.36,.82,0],[.42,.5,0]],.8);fin([[.12,-.6,0],[.02,-.78,0],[.2,-1.2,0],[.42,-.5,0]],.9);
   for(const s of[-1,1]){fin([[-.42,-.18,s*.8],[-.3,.06,s*.95],[.08,-.2,s*1.5],[-.08,-.55,s*1.35]],1);for(const[r,q,o]of[[.105,[1.5,1.4,1.1],0],[.062,[.02,.02,.02],.03]]){const m=V(-.7,.2,s*(.62+o+.03),0,0,s,q),b=[];for(let i=0;i<14;i++){const a=i/14*6.2832;b.push(V(-.7+Math.cos(a)*r*.6,.2+Math.sin(a)*r*1.4,s*(.62+o),0,0,s,q));}for(let i=0;i<14;i++)s>0?ix.push(m,b[i],b[(i+1)%14]):ix.push(m,b[(i+1)%14],b[i]);}}
   const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(p.length/3*2),2));g.setIndex(ix);return g;})(),fm=[[0x9fb8c4,.45],[0xc08a5e,.1],[0x6f8a9a,.5]].map(([color,metalness])=>S({color,metalness,roughness:.28,vertexColors:true,side:THREE.DoubleSide})"""+").slice();"+t[k+2:].lstrip(';')
t=t.replace("s,s*.42,s*.18);Object","s,s*.34,s*.15);Object").replace("fl=S({color:0xc9b79a,roughness:.4})","fl=S({color:0xc9b79a,roughness:.4,vertexColors:true,side:THREE.DoubleSide})")
open(P+'maps/aqua.js','w').write(t)
t=open(P+'maps/school.js').read();t=t.replace("doll,portrait,candle,litter,win,","doll,stPut,portrait,candle,litter,win,",1);open(P+'maps/school.js','w').write(t)

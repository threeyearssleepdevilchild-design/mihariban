import re,sys,json,os,base64,io,struct
import numpy as np
from PIL import Image,ImageFilter
from playwright.sync_api import sync_playwright
N='/tmp/t/node_modules/three/';OUT='/home/claude/mihariban/prop/';os.makedirs(OUT,exist_ok=True)
# id: (元, 目標の面数, 色の残し方, 明るさ, 汚れ)
P={'chair':('chair.shell-stacking',1300,.55,.8,.5),'bench':('bench.painted',630,.7,.8,.5),'armc':('chair.arm-classic',2000,.8,.72,.6),'dine':('chair.dining',1200,.8,1,.4),'lounge':('chair.lounge-midcentury',1800,.75,.85,.5),
'vaseb':('decor.vase-brass',800,.9,1,.3),'vasec':('decor.vase-ceramic',800,.7,.75,.6),'lampi':('light.pendant-industrial',1700,.7,.8,.5),'crate':('planter.box-low',900,.8,.85,.4),'cratel':('planter.box-long',900,.8,.85,.4),
'ott':('ottoman.round',900,.8,1,.4),'sofa2':('sofa.two-seat',2400,.8,1.1,.4),'sofa3':('sofa.three-seat',3200,.8,.95,.4),'stool':('stool.bar-metal',1500,.8,1,.3),'tround':('table.cafe-round',1300,.8,1,.4),'tind':('table.coffee-industrial',1800,.8,.9,.4),
'tside':('table.side-low',900,.6,.7,.5),'ttall':('table.side-tall',1400,.85,.95,.4),'plant':('plant.floor-tall',3600,.45,.6,.3),'plant2':('plant.floor-02',3000,.45,.6,.3),'frame':('art.frame-portrait',500,.8,.9,.4),'frameo':('art.frame-small',700,.7,.7,.4)}
HTML='''<script type=importmap>{"imports":{"three":"/three/build/three.module.js"}}</script><script type=module>
import * as THREE from 'three';import{GLTFLoader}from'/three/examples/jsm/loaders/GLTFLoader.js';import{mergeGeometries,mergeVertices}from'/three/examples/jsm/utils/BufferGeometryUtils.js';import{MeshoptDecoder}from'/three/examples/jsm/libs/meshopt_decoder.module.js';import{MeshoptSimplifier as S}from'/mo/meshopt_simplifier.js';
await S.ready;const L=new GLTFLoader();L.setMeshoptDecoder(MeshoptDecoder);
const img=(t,w)=>{if(!t)return null;const i=t.image,c=document.createElement('canvas');const k=Math.min(1,w/i.width);c.width=i.width*k;c.height=i.height*k;const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(i,0,0,c.width,c.height);return c.toDataURL('image/png').split(',')[1];};
window.bake=async(id,src,tri)=>{const A=(await L.loadAsync('/glb/'+src+'-lite.glb')).scene,F=(await L.loadAsync('/glb/'+src+'-full.glb')).scene,fm={};F.traverse(m=>{if(m.isMesh)fm[m.material.name]=m.material;});A.updateMatrixWorld(true);const by={};
 A.traverse(m=>{if(!m.isMesh||/glass|artwork/i.test(m.material.name))return;const g=new THREE.BufferGeometry(),G=m.geometry;const f=(a,n)=>{const o=new Float32Array(a.count*n);for(let i=0;i<a.count;i++)for(let k=0;k<n;k++)o[i*n+k]=a[['getX','getY','getZ'][k]](i);return new THREE.BufferAttribute(o,n);};g.setAttribute('position',f(G.attributes.position,3));g.setAttribute('normal',f(G.attributes.normal,3));const uv=f(G.attributes.uv,2),mt=m.material.map&&m.material.map.matrix;if(m.material.map){m.material.map.updateMatrix();const v=new THREE.Vector2();for(let i=0;i<uv.count;i++){v.fromBufferAttribute(uv,i).applyMatrix3(m.material.map.matrix);uv.setXY(i,v.x,v.y);}}g.setAttribute('uv',uv);g.setIndex([...G.index.array]);g.applyMatrix4(m.matrixWorld);const k=m.material.name;(by[k]=by[k]||{m:m.material,g:[]}).g.push(g);});
 const pr=[];let tot=0;for(const k in by)tot+=by[k].g.reduce((v,g)=>v+g.index.count/3,0);
 for(const k in by){let g=mergeVertices(mergeGeometries(by[k].g),1e-5);const T=g.index.count/3,want=Math.max(60,Math.floor(T*Math.min(1,tri/tot)))*3;let ix=new Uint32Array(g.index.array);if(want<ix.length){const at=new Float32Array(g.attributes.position.count*5);for(let i=0;i<g.attributes.position.count;i++){at[i*5]=g.attributes.normal.getX(i);at[i*5+1]=g.attributes.normal.getY(i);at[i*5+2]=g.attributes.normal.getZ(i);at[i*5+3]=g.attributes.uv.getX(i);at[i*5+4]=g.attributes.uv.getY(i);}ix=S.simplifyWithAttributes(ix,g.attributes.position.array,3,at,5,[.3,.3,.3,.6,.6],null,want,.06,[])[0];}
  const mp=new Map(),p=[],n=[],u=[],o=[];for(const i of ix){if(!mp.has(i)){mp.set(i,p.length/3);p.push(g.attributes.position.getX(i),g.attributes.position.getY(i),g.attributes.position.getZ(i));n.push(g.attributes.normal.getX(i),g.attributes.normal.getY(i),g.attributes.normal.getZ(i));u.push(g.attributes.uv.getX(i),g.attributes.uv.getY(i));}o.push(mp.get(i));}
  const f=fm[k]||by[k].m;pr.push({p,n,u,i:o,c:img(f.map,512),nm:img(f.normalMap,512),r:img(f.roughnessMap,256),a:f.alphaTest>0||f.transparent?1:0,ds:f.side===2?1:0,col:f.color.getHex(),ro:f.roughness,me:f.metalness});}
 return pr;};window.done=1;</script>'''
rng=np.random.default_rng(4)
def noise(n,s):
    a=np.zeros((n,n));k=s
    for w in(1,.6,.35,.2):
        im=Image.fromarray((rng.random((k,k))*255).astype('uint8')).resize((n,n),Image.BICUBIC);a+=np.asarray(im)/255*w;k*=2
    a-=a.min();return a/a.max()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e))
    def h(r):
        u=r.request.url.split('localhost')[1]
        if u=='/':return r.fulfill(body=HTML,content_type='text/html')
        for a,d,t in(('/three/',N,'text/javascript'),('/mo/','/tmp/t/node_modules/meshoptimizer/','text/javascript'),('/glb/','/tmp/fo/glb/','model/gltf-binary')):
            if u.startswith(a):return r.fulfill(body=open(d+u[len(a):],'rb').read(),content_type=t)
        r.abort()
    g.route(re.compile('localhost'),h);g.goto('http://localhost/');g.wait_for_function('window.done')
    tot=0
    for id,(src,tri,sat,br,dirt) in P.items():
        if len(sys.argv)>1 and id not in sys.argv[1:]:continue
        pr=g.evaluate('a=>bake(...a)',[id,src,tri]);H=[];data=b'';mn=np.array([9e9]*3);mx=-mn;sz=0
        for q in pr:P3=np.array(q['p']).reshape(-1,3);mn=np.minimum(mn,P3.min(0));mx=np.maximum(mx,P3.max(0))
        for j,q in enumerate(pr):
            v=np.array(q['p'],'<f4').reshape(-1,3);U=np.array(q['u'],'<f4');I=np.array(q['i'],'<u2');nn=(np.array(q['n'])*127).round().astype('i1');nn=np.pad(nn.reshape(-1,3),((0,0),(0,1)))
            Q=((v-mn)/(mx-mn).max()*65535).round().astype('<u2');Q=np.pad(Q,((0,0),(0,1)));e={'v':len(v),'t':len(I)//3,'o':len(data),'a':q['a'],'ds':q['ds'],'col':q['col'],'ro':q['ro'],'me':q['me']}
            data+=Q.tobytes()+nn.tobytes()+U.tobytes()+I.tobytes();data+=b'\0'*(-len(data)%4)
            for k,s in(('c','c'),('nm','n'),('r','r')):
                if not q[k]:continue
                im=Image.open(io.BytesIO(base64.b64decode(q[k])));e[s]=1;f=f'{OUT}{id}{j}_{s}.jpg'
                if s=='c':
                    if q['a']:
                        A=np.asarray(im.convert('RGBA'))[:,:,3];Image.fromarray(A).save(f'{OUT}{id}{j}_a.jpg',quality=80);sz+=os.path.getsize(f'{OUT}{id}{j}_a.jpg')
                    a=np.asarray(im.convert('RGB')).astype('f4')/255;l=a.mean(2,keepdims=True);a=l+(a-l)*sat;n=a.shape[0];w=max(a.shape[:2]);g1=noise(w,5)[:n,:a.shape[1],None];g2=noise(w,40)[:n,:a.shape[1],None]
                    m=np.clip((g1*.7+g2*.5-.52)*3,0,1)*dirt;a=a*br*(1-m)+np.array([.13,.105,.075])*m;im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
                im.convert('RGB').save(f,quality=82 if s=='c' else 85);sz+=os.path.getsize(f)
            H.append(e)
        hd=json.dumps({'m':[round(float(x),4) for x in mn],'x':[round(float(x),4) for x in mx],'P':H},separators=(',',':')).encode();hd+=b' '*(-len(hd)%4);open(f'{OUT}{id}.bin','wb').write(struct.pack('<I',len(hd))+hd+data);sz+=len(data);tot+=sz
        print(id,[e['t'] for e in H],(mx-mn).round(2),'中心',((mx+mn)/2).round(2),sz//1024,'KB',[ (e['a'],e['me']) for e in H])
    print(tot//1024)

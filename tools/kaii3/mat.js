// 肌・布・髪の質感
let hmHair=null;
function hmMat(o,THREE,mk){const kd=o.skin?1:o.hair?2:o.cloth?3:0;delete o.skin;delete o.hair;delete o.cloth;delete o.bits;
 if(kd===1){o.roughness=1;}
 if(kd===2){if(!hmHair){const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');for(let q=0;q<4;q++)for(let i=0;i<34;i++){const x=q*128+12+Math.random()*104,b=(Math.random()-.5)*26,l=.62+Math.random()*.38,v=120+Math.random()*135|0;g.strokeStyle=`rgb(${v},${v},${v})`;g.lineWidth=1.6+Math.random()*2.6;g.beginPath();g.moveTo(x,0);g.bezierCurveTo(x+b*.3,170,Math.min(q*128+122,Math.max(q*128+6,x+b)),340,Math.min(q*128+122,Math.max(q*128+6,x+b*1.2)),512*l);g.stroke();}hmHair=new THREE.CanvasTexture(c);hmHair.colorSpace=THREE.SRGBColorSpace;hmHair.anisotropy=4;}
  o.map=hmHair;o.alphaTest=.35;o.side=THREE.DoubleSide;o.roughness=.62;}
 if(kd===3){o.side=THREE.DoubleSide;o.roughness=.93;}
 const m=mk(o),pv=m.onBeforeCompile;
 if(kd===1){m.normalScale.set(1,1);m.onBeforeCompile=(s,r)=>{pv&&pv.call(m,s,r);
  // 光が肌の中ににじむ感じ：影の境目を赤くする。粗さは法線の画像の青に入っている
  s.fragmentShader=s.fragmentShader.replace('#include <roughnessmap_fragment>','float roughnessFactor=roughness*texture2D(normalMap,vNormalMapUv).b;').replace('#include <normal_fragment_maps>',`vec3 mapN;mapN.xy=texture2D(normalMap,vNormalMapUv).xy*2.-1.;mapN.z=sqrt(max(.05,1.-dot(mapN.xy,mapN.xy)));mapN.xy*=normalScale;normal=normalize(tbn*mapN);`)
   .replace('#include <lights_physical_pars_fragment>',THREE.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;','float dw=dot(geometryNormal,directLight.direction);vec3 irradiance = dotNL * directLight.color;vec3 sssI=(clamp((vec3(dw)+vec3(.3,.1,.07))/(1.+vec3(.3,.1,.07)),0.,1.)-dotNL)*directLight.color*vec3(.55,.26,.2);').replace('reflectedLight.directDiffuse += irradiance *','reflectedLight.directDiffuse += (irradiance+max(sssI,0.)) *'));};m.customProgramCacheKey=()=>'hmskin';}
 return m;}

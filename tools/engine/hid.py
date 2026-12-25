import sys;sys.path.insert(0,'/tmp/d')
from shot import *
from PIL import Image,ImageDraw,ImageFont
import glob
F=ImageFont.truetype([x for x in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in x and x.endswith(('.ttc','.otf'))][0],20)
im=[]
with sync_playwright() as p:
    b=launch(p)
    for m in ['kominkan','ryokan','hospital','school','aqua']:
        g=page(b,480,300,q='?m='+m);start(g);J=g.evaluate;J("proto.setL(1);proto.TUNE.firstMove=1e9;0")
        J("document.querySelectorAll('#top,#guide,#msg,#act,#hint,#anB').forEach(e=>e.style.visibility='hidden')")
        for i,h in enumerate(J("proto.HIDES.map(h=>[h.n,h.x,h.z,h.ix,h.iz,proto.ROOMS[proto.roomAt(h.x,h.z)].n])")):
            J("""i=>{const S=proto,h=S.HIDES[i],r=S.ZONES[S.zoneAt(h.x,h.z)].r;let best=null,bs=-1;for(let x=r[0]+.5;x<r[2]-.4;x+=.3)for(let z=r[1]+.5;z<r[3]-.4;z+=.3){if(S.solids[S.flo(z)].some(b=>x>b[0]-.3&&x<b[2]+.3&&z>b[1]-.3&&z<b[3]+.3)||!S.clear(x,z,h.x,h.z))continue;const d=Math.hypot(x-h.ix,z-h.iz),dt=((h.x-h.ix)*(x-h.ix)+(h.z-h.iz)*(z-h.iz))/(d*Math.hypot(h.x-h.ix,h.z-h.iz)+.01),s=-Math.abs(d-3.4)+dt;if(best===null||s>bs){bs=s;best=[x,z];}}Object.assign(S.pl,{x:best[0],z:best[1],yaw:Math.atan2(-(h.ix-best[0]),-(h.iz-best[1])),pitch:-.12});for(let k=0;k<30;k++)S.stepU(.03);}""",i)
            g.wait_for_timeout(120);J("proto.step(2);proto.hdFrame(.4,.4);proto.render()");g.screenshot(path='hh.png');a=Image.open('hh.png').convert('RGB');ImageDraw.Draw(a).text((8,6),f'{m} {i} {h[0]}／{h[5]}',font=F,fill=(255,200,80),stroke_width=3,stroke_fill=(0,0,0));im.append(a)
        g.close()
W=5;S=Image.new('RGB',(480*W,300*-(-len(im)//W)))
for i,a in enumerate(im):S.paste(a,(i%W*480,i//W*300))
S.save('hid.jpg');print(len(im),S.size)

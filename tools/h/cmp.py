import sys;sys.path.insert(0,'/tmp/d')
import shot
from shot import *
V=[(20.5,1.3,1.57),(3,3.6,-2.6),(1.3,-1.4,-.62)]
def cap(path,l,tag):
    real=shot.R
    shot.R=lambda f:real(path) if f.endswith('dev/index.html') else real(f)
    with sync_playwright() as p:
        b=launch(p);g=page(b);start(g);J=g.evaluate
        if l:J(f"proto.setL({l})")
        J("proto.TUNE.firstMove=9999;Object.assign(proto.mo,{x:22,z:-22});document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c):not(#grain){visibility:hidden!important}</style>')")
        for i,(x,z,y) in enumerate(V):J(f"Object.assign(proto.pl,{{x:{x},z:{z},yaw:{y},pitch:-.08}});proto.step(25);proto.render()");g.screenshot(path=f'/tmp/h/c_{tag}{i}.png')
        b.close()
cap('/tmp/h/base.html',0,'a');cap('/home/claude/mihariban/index.html',2,'b')
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',30);S=Image.new('RGB',(1212,1524))
for i in range(3):
    for j,t in enumerate('ab'):
        im=Image.open(f'/tmp/h/c_{t}{i}.png').convert('RGB').resize((800,500)).crop((100,0,700,500));d=ImageDraw.Draw(im);d.text((20,14),['これまで','新しい館内＋最高画質'][j],font=F,fill=(240,235,220),stroke_width=4,stroke_fill=(0,0,0));S.paste(im,(j*612,i*512))
S.save('/tmp/h/hikaku.jpg',quality=90)

import subprocess,json,sys
F=24;seq=[('a',2.6),('corr',101),('cam',110),('c',1.8),('carry',72),('ans',72),('m',1.7),('ope',44),('hall',44),('kura',44),('ball',56),('moku',56),('d',2.2),('turn',96),('run',72),('hide',90),('jail',100),('blk0',.8),('n',2.2),('w',2.3),('w1',96),('w2',96),('w3',84),('out',94),('x',2.3),('v0',1.0),('v1',1.7),('v2',1.9),('y',2.5),('end',125),('blk',1.9),('t',5.2)]
T={};n=0
for k,d in seq:T[k]=n/F;n+=d if isinstance(d,int) else round(d*F)
T['end_']=n/F;json.dump(T,open('t.json','w'));print(T)
if sys.argv[1:]==['t']:sys.exit()
enc='-c:v libx264 -crf 23 -preset slow -profile:v high -pix_fmt yuv420p -r 24 -video_track_timescale 12288'.split()
G=dict(cam='eq=gamma=1.0:contrast=1.05',ans='eq=gamma=1.25:contrast=1.05',w2='eq=gamma=1.0:contrast=1.05',kura='eq=gamma=1.15:saturation=.85',ope='eq=gamma=1.3:contrast=1.05',turn='eq=gamma=1.55:contrast=1.06',hall='eq=gamma=1.75:contrast=1.05',ball='eq=gamma=1.6:contrast=1.05',moku='eq=gamma=1.6:contrast=1.05',hide='eq=gamma=1.25:contrast=1.05',w1='eq=gamma=1.4:contrast=1.04:saturation=.8',w3='eq=gamma=1.35:contrast=1.05:saturation=.8',jail='eq=gamma=1.45:contrast=1.05:saturation=.85',out='eq=gamma=1.3:contrast=1.05',carry='eq=gamma=1.3:contrast=1.05')
CAP=dict(corr=[('k_corr',2.0,9)],cam=[('k_cam',2.3,9)],carry=[('k_carry',.7,9)],ans=[('k_ans',.6,9)],run=[('k_run',.7,2.4)],hide=[('k_hide',.7,2.3)],jail=[('k_jail',.5,1.9),('k_jail2',2.05,9)],w1=[('k_w1',2.3,9)],w2=[('k_w2',2.65,9)])
def ff(a,o):subprocess.run(['ffmpeg','-y','-v','error']+a+enc+[o],check=True)
L=[]
for k,d in seq:
    fr=d if isinstance(d,int) else round(d*F);D=fr/F;o=f'v_{k}.mp4';L.append(o)
    if k[:3]=='blk':ff(['-f','lavfi','-i',f'color=black:s=1280x720:r=24:d={D}'],o);continue
    if not isinstance(d,int):
        fx=f'fade=in:0:14:alpha=1,fade=out:{fr-12}:12:alpha=1' if k not in('t','v0','v1','v2') else f'null' if k[0]=='v' else f'fade=in:0:2:alpha=1,fade=out:{fr-16}:16:alpha=1'
        ff(['-f','lavfi','-i',f'color=black:s=1280x720:r=24:d={D}','-framerate','24','-i',f'c_{k}.png','-filter_complex',f'[1]format=rgba,loop=-1:1,trim=duration={D},{fx}[c];[0][c]overlay=shortest=1','-frames:v',str(fr)],o);continue
    g=G.get(k,'eq=gamma=1.5:contrast=1.05')+',vignette=PI/5'
    if k=='corr':g+=',fade=in:0:16'
    if k=='end':g+=",eq=brightness='if(gt(t,4.35),-1,if(between(t,2.4,2.55)+between(t,3.1,3.27)+between(t,3.9,4.12),-0.3,0))':saturation='if(gt(t,4.35),0,1)':eval=frame"
    if k=='hide':g+=',fade=in:0:4'
    c=CAP.get(k)
    if c:
        I=['-i',f's_{k}.mp4'];fc=f"[0]{g}[b0]"
        for q,(n_,a_,b_) in enumerate(c):
            b2=min(b_,D);I+=['-framerate','24','-i',f'c_{n_}.png'];fc+=f";[{q+1}]format=rgba,loop=-1:1,trim=duration={D},fade=in:st={a_}:d=0.15:alpha=1"+(f",fade=out:st={b2-.12}:d=0.12:alpha=1" if b_<D else '')+f"[c{q}];[b{q}][c{q}]overlay=shortest=1:enable='between(t,{a_},{b2})'"+f"[b{q+1}]"
        ff(I+['-filter_complex',fc,'-map',f'[b{len(c)}]','-frames:v',str(fr)],o)
    else:ff(['-i',f's_{k}.mp4','-vf',g,'-frames:v',str(fr)],o)
open('l.txt','w').write(''.join(f"file '{o}'\n" for o in L));subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy v.mp4 && ffmpeg -y -v error -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -movflags +faststart -shortest trailer.mp4 && ls -la trailer.mp4',shell=True,check=True)

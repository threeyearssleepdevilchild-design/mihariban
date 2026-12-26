import subprocess,json,sys
F=24;seq=[('a',2.6),('corr',101),('cam',110),('c',1.8),('ope',62),('hall',62),('kura',62),('d',2.2),('turn',96),('end',125),('blk',1.9),('t',4.4)]
T={};n=0
for k,d in seq:T[k]=n/F;n+=d if isinstance(d,int) else round(d*F)
T['end_']=n/F;json.dump(T,open('t.json','w'));print(T)
if sys.argv[1:]==['t']:sys.exit()
enc='-c:v libx264 -crf 23 -preset slow -profile:v high -pix_fmt yuv420p -r 24 -video_track_timescale 12288'.split()
G=dict(cam='eq=gamma=1.0:contrast=1.05',kura='eq=gamma=1.15:saturation=.85',ope='eq=gamma=1.3:contrast=1.05',turn='eq=gamma=1.55:contrast=1.06',hall='eq=gamma=1.75:contrast=1.05')
def ff(a,o):subprocess.run(['ffmpeg','-y','-v','error']+a+enc+[o],check=True)
L=[]
for k,d in seq:
    fr=d if isinstance(d,int) else round(d*F);D=fr/F;o=f'v_{k}.mp4';L.append(o)
    if k=='blk':ff(['-f','lavfi','-i',f'color=black:s=1280x720:r=24:d={D}'],o);continue
    if not isinstance(d,int):
        fx=f'fade=in:0:14:alpha=1,fade=out:{fr-12}:12:alpha=1' if k!='t' else f'fade=in:0:2:alpha=1,fade=out:{fr-16}:16:alpha=1'
        ff(['-f','lavfi','-i',f'color=black:s=1280x720:r=24:d={D}','-framerate','24','-i',f'c_{k}.png','-filter_complex',f'[1]format=rgba,loop=-1:1,trim=duration={D},{fx}[c];[0][c]overlay=shortest=1','-frames:v',str(fr)],o);continue
    g=G.get(k,'eq=gamma=1.5:contrast=1.05')+',vignette=PI/5'
    if k=='corr':g+=',fade=in:0:16'
    if k=='end':g+=",eq=brightness='if(gt(t,4.35),-1,if(between(t,2.4,2.55)+between(t,3.1,3.27)+between(t,3.9,4.12),-0.3,0))':saturation='if(gt(t,4.35),0,1)':eval=frame"
    c={'corr':('k1',2.0,D),'cam':('k2',2.3,D)}.get(k)
    if c:ff(['-i',f's_{k}.mp4','-framerate','24','-i',f'c_{c[0]}.png','-filter_complex',f"[0]{g}[b];[1]format=rgba,loop=-1:1,trim=duration={D},fade=in:st={c[1]}:d=0.15:alpha=1[c];[b][c]overlay=shortest=1:enable='gte(t,{c[1]})'",'-frames:v',str(fr)],o)
    else:ff(['-i',f's_{k}.mp4','-vf',g,'-frames:v',str(fr)],o)
open('l.txt','w').write(''.join(f"file '{o}'\n" for o in L));subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy v.mp4 && ffmpeg -y -v error -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -movflags +faststart -shortest trailer.mp4 && ls -la trailer.mp4',shell=True,check=True)

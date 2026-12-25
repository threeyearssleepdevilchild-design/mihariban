p='/home/claude/mihariban/dev/index.html';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
K=open('/tmp/x/kaii.js').read()
if '// ===== その夜だけ現れる怪異' in s:
    i=s.index('// ===== その夜だけ現れる怪異');j=s.index('const present=()=>',i);s=s[:i]+K+s[j:]
else:
    r("const present=()=>",K+"const present=()=>")
    r("num(w.d,0,0,1e15)","num(w.d,0,0,9e15)")
    r("function steer(gx,gz){const f=flo(mo.z);if(gline(f,mo.x,mo.z,gx,gz)){mo.path=null;return[gx,gz];}","const steer=(a,b)=>steerO(mo,a,b);\nfunction steerO(o,gx,gz){const f=flo(o.z);if(gline(f,o.x,o.z,gx,gz)){o.path=null;return[gx,gz];}")
    i=s.index("function steerO(");j=s.index("function face(",i);t=s[i:j].replace("mo.","o.");s=s[:i]+t+s[j:]
    r("ngReset();resetMo();DOORS.forEach","ngReset();resetMo();lights={};DOORS.forEach");r("yaw:0,t:TUNE.utFirst});\n","yaw:0,t:TUNE.utFirst});W.crew=crew;exReset();\n")
    r("G:null,U:null,V:null,N:null,bt:{},df}","G:null,U:null,V:null,N:null,T:null,bt:{},df}")
    r("think(dt);decoy(dt);ghost(dt);naga(dt);","think(dt);decoy(dt);ghost(dt);naga(dt);exThink(dt);")
    r("ngFeel(dt);\n if(fade>0)","ngFeel(dt);if(!auth())exFollow(k,dt);exMe(dt);\n if(fade>0)")
    r("drawUt();drawNg();","drawUt();drawNg();drawEx();")
    r("bt:W.bt,df:W.df||0,c:W.c,","ex:exPack(),T:W.T||null,bt:W.bt,df:W.df||0,c:W.c,")
    r("if(Array.isArray(w.ng)){ng.w=","exUnpack(w.ex);if(Array.isArray(w.ng)){ng.w=")
    r("bt:o(w.bt),N:w.N&&","bt:o(w.bt),T:w.T&&typeof w.T==='object'&&EXK.includes(w.T.k)?{n:num(w.T.n,0),k:w.T.k,w:String(w.T.w),x:num(w.T.x,0),z:num(w.T.z,0)}:null,N:w.N&&")
    r("N:W.N?W.N.n:0,esc:","N:W.N?W.N.n:0,T:W.T?W.T.n:0,esc:");r(" if(W.N&&W.N.n!==seen.N)"," if(W.T&&W.T.n!==seen.T){seen.T=W.T.n;exHit(W.T);}\n if(W.N&&W.N.n!==seen.N)")
    r("enc=fx=spook=nsc=null;fade=dark=wake=0;","enc=fx=spook=nsc=me.scare=null;me.crack=me.held=me.tang=0;fade=dark=wake=0;")
    r("const canPlay=()=>playing&&!enc&&","const canPlay=()=>playing&&!enc&&!(me.held>0)&&!me.scare&&")
    r("function doUse(){","function doUse(){if(me.held>0){me.held-=.42;if(!calm)pl.pitch+=.05;return;}")
    r("running=moving&&!!(","running=moving&&!(me.tang>0)&&!inGuts()&&!!(");r("const sp=(running?TUNE.run:TUNE.walk)*dt;","const sp=(running?TUNE.run:TUNE.walk)*exMul()*dt;")
    r('<div id="tags"></div>','<canvas id="crk"></canvas>\n<div id="tags"></div>');r("\n#nz{","\n#crk{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;opacity:0}\n#nz{")
    r("ngFirst:75,","hibi:1.55,hara:.5,ngFirst:75,");r("window.proto={SND,","window.proto={ex,me,exG,KSPOT,SND,")
open(p,'w').write(s)
import re;open('/tmp/x/m.mjs','w').write(re.search(r'<script type="module">(.*?)</script>',s,re.S).group(1))

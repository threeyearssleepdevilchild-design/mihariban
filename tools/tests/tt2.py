# 最初の画面・待機画面・設定変更・結果の見た目  tt2.py 出力名 [n人]
import sys,re,time
from playwright.sync_api import sync_playwright
from PIL import Image
O=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 6;U='http://127.0.0.1:9002/app?m=kominkan'
F=''
try:F=open('/tmp/ip/f.css').read().replace('file:///tmp/ft/','http://127.0.0.1:9002/ft/')
except:pass
NM=['ナカムラ','さかな','ゆうひ','たぬき','みかん9999999','コタロウ','しろくま','ポチ'];RO=['mihari','aruki','aruki','aruki','watch','aruki','aruki','aruki']
S=[]
def sh(g,n,full=0):
    q=f'/tmp/h/tt_{O}_{n}.png';g.screenshot(path=q);S.append(q);print(n,g.evaluate("[document.getElementById('ov').scrollHeight,innerHeight,document.getElementById('ov').scrollWidth-document.getElementById('ov').clientWidth]"),flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
    def ctx(w,h,t=0,slow=0):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=bool(t),is_mobile=bool(t));c.set_default_timeout(120000);c.add_init_script("localStorage.setItem('mihari_q','lo');const _r=requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>_r(f),%d)"%(700 if slow else 200));c.route(re.compile('fonts.googleapis'),lambda r:r.fulfill(body=F,content_type='text/css'));return c
    def opn(c,u,join=1,n='',r=''):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300],flush=True));g.goto(u);g.wait_for_function("window.proto&&!document.getElementById('multi').hidden");g.wait_for_timeout(2500)
        if join:
            g.evaluate("document.getElementById('multi').click()");g.wait_for_selector('#nm',state='visible');g.fill('#nm',n);g.evaluate(f"document.querySelector('[data-r={r}]').click()")
        return g
    pc=ctx(1280,760);sp=ctx(390,760,1);ls=ctx(780,360,1);sm=ctx(120,160,0,1)
    a=opn(pc,U,0);sh(a,'t_pc');h=opn(sp,U,0);sh(h,'t_sp');l=opn(ls,U,0);sh(l,'t_ls');[(x.evaluate("document.getElementById('soB').click()"),x.wait_for_timeout(700)) for x in(a,h,l)];sh(a,'solo_pc');sh(h,'solo_sp');sh(l,'solo_ls');a.evaluate("document.getElementById('soB').click();document.getElementById('bg').classList.add('b')");a.wait_for_timeout(700);sh(a,'t2_pc');h.close();l.close()
    a.evaluate("document.getElementById('multi').click()");a.wait_for_selector('#nm',state='visible');a.wait_for_timeout(4500);sh(a,'l1_pc');a.fill('#nm',NM[0]);a.evaluate("document.querySelector('[data-r=mihari]').click()");R=a.url
    i=opn(sp,R,0);sh(i,'inv_sp');i.close()
    h=opn(sp,R,1,NM[1],'aruki');l=opn(ls,R,1,NM[2],'aruki')
    for k in range(3,N):
        g=opn(sm,R,1,NM[k],RO[k])
        if k%2:g.evaluate("document.getElementById('rdB').click()")
    a.wait_for_timeout(7000);sh(a,'lob_pc');sh(h,'lob_sp');sh(l,'lob_ls')
    h.evaluate("document.getElementById('ov').scrollTo(0,9999)");h.wait_for_timeout(300);sh(h,'lob_sp2')
    a.evaluate("document.getElementById('wfB').click();document.getElementById('cfgB').click()");a.wait_for_timeout(3000);sh(a,'cfg_pc');a.set_viewport_size({'width':390,'height':760});a.wait_for_timeout(1500);sh(a,'cfg_sp');a.evaluate("document.getElementById('ov').scrollTo(0,9999)");a.wait_for_timeout(300);sh(a,'cfg_sp2');a.set_viewport_size({'width':1280,'height':760})
    h.evaluate("document.getElementById('rdB').click()");a.evaluate("document.getElementById('cfgB').click();document.getElementById('begin').click()");a.wait_for_timeout(9000);sh(a,'play_pc');print('試合',a.evaluate("[proto.playing,proto.W.crew.length,proto.W.wm]"),h.evaluate("proto.playing"))
    a.evaluate("()=>{for(const i of proto.W.crew)proto.W.esc[i]=1}");a.wait_for_timeout(9000);sh(a,'vote_pc');sh(h,'vote_sp')
    [x.evaluate("document.querySelector('#vtL button').click()") for x in(a,h)];a.wait_for_timeout(1500);sh(h,'vote2_sp');a.evaluate('proto.W.vl=0');a.wait_for_timeout(6000);sh(a,'end_pc');sh(h,'end_sp');h.evaluate("document.getElementById('ov').scrollTo(0,9999)");h.wait_for_timeout(300);sh(h,'end_sp2');sh(l,'end_ls')
    a.wait_for_timeout(1000);print('err',a.evaluate("__e.filter(x=>!/bumpMap|WebGL|404/.test(x))"));b.close()
P=[q for q in S if q.split('_')[-1].split('.')[0] in('pc',)];Q=[q for q in S if q not in P]
def sheet(L,h,n,o):
    I=[Image.open(q).convert('RGB') for q in L];I=[m.resize((int(m.width*h/m.height),h),Image.LANCZOS) for m in I];rows=[I[i:i+n] for i in range(0,len(I),n)];W=max(sum(m.width+8 for m in r) for r in rows);C=Image.new('RGB',(W,len(rows)*(h+8)),(200,0,200))
    for j,r in enumerate(rows):
        x=0
        for m in r:C.paste(m,(x,j*(h+8)));x+=m.width+8
    C.save(o,quality=88)
sheet(P,560,2,f'/tmp/h/tt_{O}_PC.jpg');sheet(Q,700,5,f'/tmp/h/tt_{O}_SP.jpg')

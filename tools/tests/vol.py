import sys;sys.path.insert(0,'/tmp/d')
from shot import *
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    for ig in(0,1):
        g=page(b,300,400)
        g.evaluate("""()=>{const c=AudioNode.prototype.connect;window.__an=[];AudioNode.prototype.connect=function(d,...a){if(d===this.context.destination&&!this.__x){this.__x=1;const n=this.context.createAnalyser();n.fftSize=32768;c.call(this,n);__an.push(n)}return c.call(this,d,...a)};window.__pk=()=>Math.max(0,...__an.map(n=>{const f=new Float32Array(n.fftSize);n.getFloatTimeDomainData(f);let m=0;for(const v of f)m=Math.max(m,Math.abs(v));return m}))}""")
        if ig:start(g);g.wait_for_timeout(2500)
        g.evaluate("window.__sp=0;try{const o=speechSynthesis.speak.bind(speechSynthesis);speechSynthesis.speak=u=>{__sp++;}}catch(e){}")
        for k in 'gkabv':
            for v in(100,20):
                g.evaluate("a=>{const e=document.querySelector(`[data-vol=${a[0]}]`);e.value=a[1];e.dispatchEvent(new Event('input'));e.dispatchEvent(new Event('change'))}",[k,v]);pk=0
                for _ in range(8):g.wait_for_timeout(250);pk=max(pk,g.evaluate("__pk()"))
                print('試合中' if ig else '開始前',k,v,g.evaluate("[window.__vt,window.__sp]"),round(pk,3));g.wait_for_timeout(1200)
        g.close()
    b.close()

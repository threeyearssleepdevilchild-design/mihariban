import time
from selenium import webdriver
from selenium.webdriver.webkitgtk.options import Options
from selenium.webdriver.webkitgtk.service import Service
def mk(w,h):
    o=Options();o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser';o.add_argument('--automation')
    d=webdriver.WebKitGTK(options=o,service=Service('/usr/bin/WebKitWebDriver'));d.set_window_size(w,h);return d
D=[];U='http://127.0.0.1:9002/app?m=yuen'
FT=open('/tmp/ip/f.css').read().replace('file:///tmp/ft/','http://127.0.0.1:9002/ft/')
try:
    for i,r in enumerate(['mihari','aruki']):
        d=mk(430,800);D.append(d);d.get(U)
        for _ in range(80):
            time.sleep(1)
            if d.execute_script("return !!window.proto&&!document.getElementById('multi').hidden"):break
        d.execute_script("const s=document.createElement('style');s.textContent=arguments[0];document.head.append(s)",FT);time.sleep(3)
        if not i:d.save_screenshot('/tmp/h/wl_t.png')
        d.execute_script("document.getElementById('multi').click()");time.sleep(4);U=d.current_url
        d.execute_script("const n=document.getElementById('nm');n.value=arguments[0];n.dispatchEvent(new Event('input'));document.querySelector('[data-r='+arguments[1]+']').click()",'W%d'%i,r);time.sleep(4)
    D[1].execute_script("document.getElementById('rdB').click()");time.sleep(4)
    for i,d in enumerate(D):d.save_screenshot(f'/tmp/h/wl{i}.png')
    D[0].execute_script("document.getElementById('begin').click()");time.sleep(9)
    print([d.execute_script("return[proto.playing,__e.filter(x=>!/bumpMap/.test(x))]") for d in D])
finally:
    for d in D:d.quit()

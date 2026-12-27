import time,subprocess,sys
from selenium import webdriver
from selenium.webdriver.webkitgtk.options import Options
from selenium.webdriver.webkitgtk.service import Service
MK=open('/tmp/h/monkey2.js').read()
def mk():
    o=Options();o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser';o.add_argument('--automation')
    d=webdriver.WebKitGTK(options=o,service=Service('/usr/bin/WebKitWebDriver'));d.set_script_timeout(120);d.set_window_size(430,560);return d
D=[];U='http://127.0.0.1:9002/app?m=yuen'
try:
    for i,r in enumerate(['mihari','aruki']):
        d=mk();D.append(d);d.get(U)
        for _ in range(60):
            time.sleep(1)
            if d.execute_script("return !!window.proto&&!document.getElementById('multi').hidden"):break
        d.execute_script("document.getElementById('multi').click()");time.sleep(4);U=d.current_url
        d.execute_script("const n=document.getElementById('nm');n.value=arguments[0];n.dispatchEvent(new Event('input'));n.dispatchEvent(new Event('change'));document.querySelector('[data-r='+arguments[1]+']').click()",'W%d'%i,r);time.sleep(5)
    for d in D:print('名簿',d.execute_script("return[Object.keys(proto.roster).length,proto.net.host,proto.net.lost,__e]"))
    D[0].execute_script("document.getElementById('begin').click()");time.sleep(12)
    for d in D:d.execute_script(MK)
    for t in range(9):
        time.sleep(12);print(t,[d.execute_script("return[proto.playing,Math.round(proto.time),proto.s.view,proto.W.g,Object.keys(proto.F).length,__e.filter(x=>!/bumpMap/.test(x)).slice(-3)]") for d in D],flush=True)
    for i,d in enumerate(D):d.save_screenshot(f'/tmp/h/wn{i}.png')
finally:
    for d in D:d.quit()

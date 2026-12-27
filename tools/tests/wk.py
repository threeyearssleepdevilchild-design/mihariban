import time,sys
from selenium import webdriver
from selenium.webdriver.webkitgtk.options import Options
from selenium.webdriver.webkitgtk.service import Service
o=Options();o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser';o.add_argument('--automation')
d=webdriver.WebKitGTK(options=o,service=Service('/usr/bin/WebKitWebDriver'))
d.set_script_timeout(120)
try:
    print(d.capabilities.get('browserName'),d.capabilities.get('browserVersion'),d.execute_script('return navigator.userAgent'))
    d.set_window_size(500,900);d.get('http://127.0.0.1:9002/app?m='+(sys.argv[1] if len(sys.argv)>1 else 'kominkan'))
    for i in range(40):
        time.sleep(2)
        if d.execute_script("return !!(window.proto)&&!document.getElementById('go').hidden"):break
    print('読み込み',i*2,'秒',d.execute_script("return[!!window.proto,window.__e]"))
    d.save_screenshot('/tmp/h/wk0.png')
    d.execute_script("document.getElementById('go').click()");time.sleep(12);print('開始',d.execute_script("return[proto.playing,proto.time,window.__e,proto.info()]"));d.save_screenshot('/tmp/h/wk1.png')
    for v in('cam','god','eye','walk'):
        d.execute_script("proto.setView(arguments[0])",v);time.sleep(3);print(v,d.execute_script("return[proto.time,window.__e.length]"));d.save_screenshot(f'/tmp/h/wk_{v}.png')
    d.execute_script("proto.volTry('g')");time.sleep(3);print('音',d.execute_script("return[window.__vt,window.__e]"))
finally:d.quit()

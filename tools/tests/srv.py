import http.server,socketserver,re,mimetypes
D='/home/claude/mihariban/'
class S(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        p=s.path.split('?')[0].lstrip('/');t=None
        try:
            if p in('','app'):b=open(D+'dev/index.html').read().replace('https://deathnote-game-default-rtdb.asia-southeast1.firebasedatabase.app','http://127.0.0.1:9000?ns=t').replace("try{unpack(boss.w);}catch(e){}","try{unpack(boss.w);}catch(e){console.error('unpack '+e);}");b=re.sub(r'https://cdn\.jsdelivr\.net/npm/three@[\d.]+/','/three/',b);b=re.sub(r'https://www\.gstatic\.com/firebasejs/[\d.]+/','/fb/',b);b=b.replace('<head>',"<head><script>window.__e=[];addEventListener('error',e=>__e.push('E '+e.message+' '+(e.filename||'')+':'+e.lineno));addEventListener('unhandledrejection',e=>__e.push('R '+e.reason));const _ce=console.error;console.error=(...a)=>{__e.push('C '+a.map(x=>x&&x.stack?x+' '+x.stack:x).join(' ').slice(0,400));_ce(...a)}</script>",1).encode();t='text/html; charset=utf-8'
            elif p.startswith('three/'):b=open('/tmp/t/node_modules/three/'+p[6:],'rb').read()
            elif p.startswith('fb/'):b=re.sub(rb'https://www\.gstatic\.com/firebasejs/[\d.]+/',b'/fb/',open('/tmp/t/fb/node_modules/firebase/'+p[3:],'rb').read())
            else:b=open(D+p,'rb').read()
        except Exception:s.send_response(404);s.end_headers();return
        t=t or ('text/javascript' if p.endswith('.js') else mimetypes.guess_type(p)[0] or 'application/octet-stream')
        s.send_response(200);s.send_header('Content-Type',t);s.send_header('Content-Length',str(len(b)));s.end_headers()
        try:s.wfile.write(b)
        except:pass
socketserver.ThreadingTCPServer.allow_reuse_address=True;socketserver.ThreadingTCPServer(('127.0.0.1',9002),S).serve_forever()

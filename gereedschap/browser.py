# Opent bron/index.html in Chrome, zodat de andere scripts de echte pagina kunnen gebruiken.
import os
HIER=os.path.dirname(os.path.abspath(__file__))
CHROME=os.environ.get('CHROME','/usr/bin/google-chrome')
from playwright.sync_api import sync_playwright
import http.server,threading,functools,contextlib
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.webp':'image/webp'}
@contextlib.contextmanager
def page(stop=True,w=960,h=600,**k):
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.path.join(HIER,'..','bron')));threading.Thread(target=sv.serve_forever,daemon=True).start()
    with sync_playwright() as q:
        c=q.chromium.launch(executable_path=CHROME,args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        g=c.new_page(viewport={'width':w,'height':h},**k);g.set_default_timeout(60000);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.type,m.text[:900]) if 'GPU stall' not in m.text else 0)
        g.route('**/three.module.min.js',lambda r:r.fulfill(path=HIER+'/../node_modules/three/build/three.module.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'}))
        if stop: g.add_init_script('window.STOP=1')
        g.goto(f'http://127.0.0.1:{sv.server_address[1]}/');g.wait_for_function('window.KLAAR')
        yield g
        c.close()
    sv.shutdown()

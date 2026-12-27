# snimky ukazky (nova verze z vetve ukazka-nachod) nad zivymi daty
import subprocess, threading, http.server, functools, time, os, json
os.makedirs('vystup/snimky', exist_ok=True)
subprocess.run('git fetch -q --depth 1 origin ukazka-nachod && git worktree add -f /tmp/nova FETCH_HEAD && cd /tmp/nova && python build.py | tail -2', shell=True, check=True)
subprocess.run('playwright install --with-deps chromium > /tmp/pw.txt 2>&1 || tail -5 /tmp/pw.txt', shell=True, check=True)
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 8123), functools.partial(H, directory='/tmp/nova/dist')); threading.Thread(target=s.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch()
    for n, k in {'notebook': dict(viewport={'width': 1280, 'height': 690}), 'telefon': dict(viewport={'width': 390, 'height': 780}, is_mobile=True, has_touch=True, device_scale_factor=2)}.items():
        c = b.new_context(**k); pg = c.new_page(); chyby = []; pg.on('pageerror', lambda e: chyby.append(str(e)[:200]))
        t0 = time.time(); pg.goto('http://127.0.0.1:8123/'); pg.wait_for_timeout(9000); pg.screenshot(path=f'vystup/snimky/{n}_0.jpg', type='jpeg', quality=70)
        pg.evaluate("document.querySelector('#demoBtn').click()")
        for i in range(1, 12):
            pg.wait_for_timeout(9000 if i in (2, 5, 6) else 6000)
            t = pg.evaluate("[document.querySelector('#tourN').textContent, document.querySelector('#tourTitle').textContent, document.querySelector('#tourText').textContent, document.querySelector('#card').innerText.slice(0, 700).replace(/\\n+/g, ' / '), document.querySelector('#toast').hidden ? '' : 'HLASENI ' + document.querySelector('#toast').textContent].join(' | ')")
            pg.screenshot(path=f'vystup/snimky/{n}_{i}.jpg', type='jpeg', quality=70); print(n, t, flush=True)
            if t.startswith('8 /'): break
            pg.evaluate("document.querySelector('#tourNext').click()")
        print(n, 'chyby', chyby); c.close()
    b.close()

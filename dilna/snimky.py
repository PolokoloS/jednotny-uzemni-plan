# kontrola produkce: stejny kod jako build z main, snimky prohlidky, Nachod bez CUZK
import subprocess, time, os, urllib.request, re
W = 'https://venerable-custard-504746.netlify.app/'
os.makedirs('vystup/produkce', exist_ok=True)
subprocess.run('rm -rf /tmp/nova; git fetch -q --depth 1 origin main && git worktree add -f /tmp/nova FETCH_HEAD && cd /tmp/nova && git log --oneline -1 && python build.py | tail -2', shell=True, check=True)
nova = open('/tmp/nova/dist/index.html', encoding='utf-8').read()
def web(p=''):
    with urllib.request.urlopen(urllib.request.Request(W + p, headers={'User-Agent': 'Mozilla/5.0', 'Cache-Control': 'no-cache'}), timeout=60) as r: return r.read()
t0 = time.time()
while time.time() - t0 < 420:
    h = web().decode('utf-8')
    if 'u nemocnice v Náchodě' in h: break
    time.sleep(10)
a, b = nova.splitlines(), h.splitlines(); import difflib
print('PRODUKCE po %.0f s, radku %d proti %d, rozdily:' % (time.time() - t0, len(b), len(a)), [l[:120] for l in difflib.unified_diff(a, b, n=0, lineterm='') if l[:1] in '+-'][:12])
print('PRODUKCE hranice.json', web('js/hranice.json') == open('/tmp/nova/dist/js/hranice.json', 'rb').read())
subprocess.run('playwright install --with-deps chromium > /tmp/pw.txt 2>&1 || tail -5 /tmp/pw.txt', shell=True, check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={'width': 1280, 'height': 690}); pg = c.new_page(); chyby = []; pg.on('pageerror', lambda e: chyby.append(str(e)[:200]))
    pg.goto(W); pg.wait_for_timeout(8000); pg.screenshot(path='vystup/produkce/0.jpg', type='jpeg', quality=72)
    pg.evaluate("document.querySelector('#demoGo').click()"); pg.wait_for_timeout(7000); print('KARTA', pg.evaluate("document.querySelector('#card').innerText.slice(0, 520).replace(/\\n+/g, ' / ') + ' || ' + document.querySelector('#hint').textContent"))
    pg.screenshot(path='vystup/produkce/karta.jpg', type='jpeg', quality=72); pg.evaluate("document.querySelector('#demoBtn').click()")
    for i in range(1, 12):
        pg.wait_for_timeout(8000 if i in (2, 5, 6) else 5000); t = pg.evaluate("document.querySelector('#tourN').textContent + ' ' + document.querySelector('#tourTitle').textContent"); pg.screenshot(path=f'vystup/produkce/{i}.jpg', type='jpeg', quality=72); print('KROK', t, flush=True)
        if t.startswith('8 /'): break
        pg.evaluate("document.querySelector('#tourNext').click()")
    print('CHYBY', chyby); c.close()
    c = b.new_context(viewport={'width': 1280, 'height': 690}); pg = c.new_page(); pg.route(re.compile(r'^https://[a-z.]*cuzk\.(gov\.)?cz/'), lambda r: r.abort()); pg.goto(W); pg.wait_for_timeout(5000); pg.evaluate("document.querySelector('#demoGo').click()"); pg.wait_for_timeout(6000)
    print('BEZ CUZK', pg.evaluate("document.querySelector('#card').innerText.slice(0, 420).replace(/\\n+/g, ' / ')")); pg.screenshot(path='vystup/produkce/bez_cuzk.jpg', type='jpeg', quality=72); b.close()

import re, subprocess, time, urllib.request, html
UA = {'User-Agent': 'Mozilla/5.0 (Jednotny uzemni plan)'}
def get(u, t=60):
    err = None
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t) as r: return r.read().decode('utf-8', 'replace')
        except Exception as e: err = e; time.sleep(2 * (i + 1))
    print('CHYBA', u, err); return ''
subprocess.run(['python', 'scripts/js_hranice.py'], check=True)
videl = set()
def odkazy(u):
    t = get(u); out = []
    for h, x in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', t, re.S):
        x = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip(); h = urllib.request.urljoin(u, html.unescape(h)) if hasattr(urllib.request, 'urljoin') else __import__('urllib.parse').parse.urljoin(u, html.unescape(h))
        out.append((h, x))
    return out
for u in ('https://mestonachod.cz/', 'https://mestonachod.cz/mesto/uzemni-plan/'):
    for h, x in odkazy(u):
        if re.search(r'zemn|planov', (h + x).lower()) and h not in videl: videl.add(h); print(h, '|', x[:80])

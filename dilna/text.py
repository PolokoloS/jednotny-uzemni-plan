# co plan Vysoke Srbske mysli typy OM a OR
import sys, re, urllib.request, urllib.parse, tempfile
import pymupdf as fitz
B = 'https://www.mestonachod.cz'
def get(u): return urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u, safe=':/?&=%#'), headers={'User-Agent': 'Mozilla/5.0'}), timeout=180).read()
h = get(f'{B}/mesto-urad/urad/vystavba/uzemni-planovani/uzemni-plany-obce/detail/?id=34').decode('utf-8', 'replace') if len(sys.argv) < 3 else ''
if len(h) < 2000:
    for p in ('/urad/vystavba/up-obci/detail/?id=34', '/urad/vystavba/uzemni-plany-obce/detail/?id=34'):
        try: h = get(B + p).decode('utf-8', 'replace'); print(p, len(h))
        except Exception as e: print(p, e)
L = re.findall(r'href="([^"]*prilohy[^"]*)"[^>]*>(.*?)</a>', h, re.S); print('##### odkazu', len(L))
for u, t in L:
    t = re.sub(r'<[^>]+>|\s+', ' ', t).strip(); print('  ', u, '|', t[:120])
for u, t in L:
    t = re.sub(r'<[^>]+>|\s+', ' ', t).strip().lower()
    if 'text' in t or 'výrok' in t or 'znění' in t:
        try:
            d = fitz.open(stream=get(u if u.startswith('http') else B + u), filetype='pdf')
        except Exception as e:
            print('   chyba', e); continue
        x = '\n'.join(p.get_text() for p in d); print('####', u, len(d), 'stran', len(x), 'znaku')
        for m in re.finditer(r'kulturně\s+reprezenta|rekreační\s+vybavenost', x):
            print('   ..', re.sub(r'\s+', ' ', x[max(0, m.start() - 200):m.start() + 900])); print()

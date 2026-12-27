# prehled dokumentu 18 obci na webu mesta Nachod
import re, time, urllib.request, urllib.parse, html, os, json
from concurrent.futures import ThreadPoolExecutor
os.makedirs('vystup', exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Jednotny uzemni plan)'}
def get(u, t=60, raw=False):
    err = None
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t) as r: b = r.read(); return b if raw else b.decode('utf-8' if b'charset=utf-8' in b[:3000].lower() else 'cp1250', 'replace')
        except Exception as e: err = e; time.sleep(2 * (i + 1))
    print('CHYBA', u, err); return b'' if raw else ''
Z = 'https://mestonachod.cz/mesto-urad/urad/vystavba/uzemni-planovani/uzemni-plany-obce/detail/?id='
OBCE = {5: 'Bezděkov nad Metují', 6: 'Borová', 7: 'Brzice', 9: 'Červená Hora', 11: 'Česká Čermná', 12: 'Česká Metuje', 15: 'Horní Radechová', 19: 'Litoboř', 21: 'Machov', 22: 'Mezilečí', 26: 'Slatina nad Úpou',
        27: 'Stárkov', 28: 'Studnice', 30: 'Velká Jesenice', 31: 'Velké Petrovice', 41: 'Velký Třebešov', 34: 'Vysoká Srbská', 36: 'Zábrodí', 29: 'Suchý Důl'}
def velikost(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA, method='HEAD'), timeout=30) as r: return int(r.headers.get('Content-Length') or 0)
    except Exception: return -1
def stranka(k):
    t = get(Z + str(k)); m = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S); a = t.find(m.group(0)) if m else 0
    out = [f'=== {k} {OBCE[k]}']
    # text mezi odkazy pomaha poznat verzi: vypis stranku od nadpisu jako text s odkazy
    telo = t[a:]; telo = telo[:telo.find('<footer') if '<footer' in telo else len(telo)]
    telo = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', telo, flags=re.S)
    telo = re.sub(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', lambda q: ' [[' + urllib.parse.urljoin(Z, html.unescape(q.group(1))) + '|' + re.sub('<[^>]+>', ' ', q.group(2)) + ']] ', telo, flags=re.S)
    telo = re.sub(r'<(br|/p|/li|/tr|/h\d|/div)[^>]*>', '\n', telo); telo = html.unescape(re.sub('<[^>]+>', ' ', telo))
    for r in telo.split('\n'):
        r = re.sub(r'\s+', ' ', r).strip()
        if not r or 'mestonachod.cz/mesto-urad/povinne' in r: continue
        if re.search(r'\.(pdf|zip|rar|doc|docx)\b', r, re.I) or re.search(r'zem|změn|nabyl|účinn', r, re.I): out.append('  ' + r[:420])
    return out
with ThreadPoolExecutor(4) as p:
    for o in p.map(stranka, OBCE): print('\n'.join(o), flush=True)
for q in ('Náchod 1064', 'Hronov 1061', 'Liberec 1933/1', 'Liberec 1234/9'):
    print('PARCELA', q, get('https://ags.cuzk.cz/arcgis/rest/services/RUIAN/Vyhledavaci_sluzba_nad_daty_RUIAN/MapServer/exts/GeocodeSOE/tables/0/suggest?f=json&maxSuggestions=6&text=' + urllib.parse.quote(q))[:500])

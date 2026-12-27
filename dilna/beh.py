# hranice 23 obci, jejichz plochy jsou v data/js, tak presne, jak je mapa bere z CUZK (3 m v EPSG:3857), a k tomu na 1 m; overeni dostupnosti webu mesta
import json, os, urllib.request, urllib.parse, time
UA = {'User-Agent': 'Mozilla/5.0 (Jednotny uzemni plan)'}
R = 'https://ags.cuzk.cz/arcgis/rest/services/RUIAN/Prohlizeci_sluzba_nad_daty_RUIAN/MapServer/'
def get(u, t=60):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t) as r: return r.status, r.read()
        except Exception as e: err = e; time.sleep(3 * (i + 1))
    return 0, str(err).encode()
kody = sorted(int(f[:-5]) for f in os.listdir('data/js'))
print(len(kody), kody)
for tol in (3, 1):
    q = urllib.parse.urlencode({'where': 'kod IN (%s)' % ','.join(map(str, kody)), 'outFields': 'kod,nazev,okres', 'returnGeometry': 'true', 'outSR': 3857, 'maxAllowableOffset': tol, 'geometryPrecision': 1 if tol < 3 else 0, 'f': 'json'})
    s, b = get(R + '12/query?' + q); print('hranice', tol, s, len(b)); open(f'vystup/hranice_{tol}.json', 'wb').write(b)
for u in ('https://mestonachod.cz/', 'https://mestonachod.cz/mesto/uzemni-plan/'):
    s, b = get(u); print(u, s, len(b)); open('vystup/' + u.replace('https://', '').replace('/', '_') + '.html', 'wb').write(b)

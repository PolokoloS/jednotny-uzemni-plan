# puvodnich 22 obci novou verzi skriptu: plochy podle typu a stavu proti souborum v repu
import sys, os, json, collections, subprocess, time
sys.path.insert(0, 'scripts')
import vykresy
from shapely.geometry import Polygon
import shapely
Z = json.load(open('data/vykresy_zdroje.json')); Z = Z if isinstance(Z, list) else list(Z.values()); KODY = [int(k) for k in sys.argv[1:]]
def ha(p):
    d = json.load(open(p)); A = collections.Counter()
    for x in d['f']:
        R = []
        for r in x['g']:
            X = Y = 0; q = []
            for i in range(0, len(r), 2): X += r[i]; Y += r[i + 1]; q.append((X * d['krok'], Y * d['krok']))
            R.append(q)
        A[(x['t'], x.get('r'), x['c'])] += Polygon(R[0], R[1:]).area * .4058 / 1e4
    return A, d['pocet']
os.makedirs('/tmp/reg', exist_ok=True)
for z in Z:
    if z.get('obec') in KODY and not z.get('casti'): vykresy.stahni(z, z['obec'])
    if z.get('obec') in KODY and z.get('casti'): vykresy.stahni(z if z.get('pdf') else z['casti'][0], z['obec'])
for k in KODY:
    t = time.time(); r = subprocess.run(['python', 'scripts/plochy_vykres.py', '--pdf', '/tmp/jup-vykresy', '--obec', str(k), '--out', '/tmp/reg'], capture_output=True, text=True)
    if r.returncode: print('#####', k, 'CHYBA', r.stderr[-600:]); continue
    a, na = ha(f'data/js/{k}.json'); b, nb = ha(f'/tmp/reg/{k}.json'); roz = {q: round(b[q] - a[q], 2) for q in set(a) | set(b) if abs(a[q] - b[q]) > .02}
    print('#####', k, 'ploch', na, nb, 'stejny soubor', open(f'data/js/{k}.json', 'rb').read() == open(f'/tmp/reg/{k}.json', 'rb').read(), 'rozdil ha', round(sum(abs(v) for v in roz.values()), 2), dict(list(roz.items())[:8]), f'{time.time() - t:.0f} s', flush=True)

# zvetsena okna: vykres | vysledek pro zadane body (EPSG:3857), polomer v bodech PDF; --zkratky prida vsechna mista, kde zkratka nesedi s typem
import sys, os, json, collections
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely
from shapely import STRtree
from shapely.geometry import Polygon, Point, box
from PIL import Image, ImageDraw
import plochy_vykres as pv, vykresy
kod, adr, r0 = int(sys.argv[1]), sys.argv[2], float(sys.argv[3]); c = pv.OBCE[kod]; v = pv.VYKRESY[kod]; body = [tuple(map(float, a.split(','))) for a in sys.argv[4:] if a.count(',') == 1]
z0 = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == kod); vykresy.stahni(z0 if z0.get('pdf') else z0['casti'][0], kod)
V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); d = json.load(open(f'{adr}/{kod}.json')); L = pv.Vlicovani((v['casti'][0] if c.get('casti') else v)['transformace'], c.get('dpi', 100))
def kr(r):
    x = y = 0; o = []
    for i in range(0, len(r), 2): x += r[i]; y += r[i + 1]; o.append((x * d['krok'], y * d['krok']))
    return o
F = [(x.get('r', x['t']), x['t'], x['c'], L.do_pdf(pv.sjednot([Polygon(kr(x['g'][0]), [kr(r) for r in x['g'][1:]]).buffer(0)])), x.get('i')) for x in d['f']]; T = STRtree([f[3] for f in F])
B = [(f'{x:.0f}, {y:.0f}', L.do_pdf(Point(x, y))) for x, y in body]
if '--zkratky' in sys.argv:
    KODY = {f[0] for f in F} | set(c.get('barvy', {}).values()) | set(pv.STD); bez = set(next((a[6:] for a in sys.argv if a.startswith('--bez=')), '').split('+'))
    for t, bb in V.texty:
        if t not in KODY or t in bez: continue
        p = bb.centroid; j = list(T.query(p, predicate='intersects'))
        if j and not any(t in (F[u][0], F[u][1]) and F[u][3].distance(p) < 8 for u in T.query(p.buffer(8))): q = L.do_mapy(p); B.append((f'zkratka {t} v {F[j[0]][0]} {q.x:.0f}, {q.y:.0f}', p))
VY = []; n = 420
for t, p in B:
    b = (p.x - r0, p.y - r0, p.x + r0, p.y + r0); k = (max(b[0], 0), max(b[1], 0), min(b[2], V.w), min(b[3], V.h)); im, _ = V.obraz(k, 2 * n / (2 * r0)); f = n / (2 * r0); vyr = np.full((n, n, 3), 255, np.uint8); x0, y0, x1, y1 = [int(round(u * f)) for u in (k[0] - b[0], k[1] - b[1], k[2] - b[0], k[3] - b[1])]; x1, y1 = min(x1, n), min(y1, n); vyr[y0:y1, x0:x1] = cv2.resize(im, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    o = np.full((n, n, 3), 255, np.uint8); yy, xx = np.mgrid[0:n, 0:n]; sr = (xx + yy) % 9 < 3; popis = []
    for i in sorted(T.query(box(*b)), key=lambda i: F[i][2]):
        m = np.zeros((n, n), np.uint8)
        for g in pv.plochy(F[i][3]): cv2.fillPoly(m, [np.round((np.asarray(e.coords) - (b[0], b[1])) * f).astype(np.int32) for e in [g.exterior, *g.interiors]], 1)
        x = pv.rgb(pv.STD[F[i][1]]); o[m > 0] = x
        if F[i][2] == 2: o[(m > 0) & sr] = [int(255 - (255 - u) * .2) for u in x]
        q = F[i][3].intersection(box(*b)); popis.append((q.area, F[i][0] + ('*' if F[i][2] == 2 else ''), q.representative_point() if not q.is_empty else None))
    for a, k2, q in popis:
        if q is not None and a > 60: cv2.putText(o, k2, (int((q.x - b[0]) * f) - 12, int((q.y - b[1]) * f) + 5), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 0, 0), 1, cv2.LINE_AA)
    for u in (vyr, o): cv2.circle(u, (n // 2, n // 2), 7, (0, 0, 255), 2, cv2.LINE_AA)
    l = Image.new('RGB', (2 * n + 10, n + 20), 'white'); l.paste(Image.fromarray(np.hstack([vyr, np.zeros((n, 3, 3), np.uint8), o])), (2, 17)); ImageDraw.Draw(l).text((3, 3), t.encode('ascii', 'replace').decode(), fill='black'); VY.append(np.array(l)); print('  ', t, f'pdf [{p.x:.1f}, {p.y:.1f}]')
os.makedirs('vystup/o', exist_ok=True); s = 3; VY += [np.full_like(VY[0], 255)] * (-len(VY) % s)
for q in range(0, len(VY), 18): Image.fromarray(np.vstack([np.hstack(VY[i:i + s]) for i in range(q, min(q + 18, len(VY)), s)])).save(f'vystup/o/{kod}_{q // 18}.jpg', quality=76)

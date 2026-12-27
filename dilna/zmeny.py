# nova verze skriptu proti souborum v repu: kde se zmenil stav (navrh/stav) nebo typ; arch vykres | drive | ted
import sys, os, json, collections, time
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely
from shapely import STRtree
from shapely.geometry import Polygon, box
from PIL import Image, ImageDraw
import plochy_vykres as pv, vykresy
kod = int(sys.argv[1]); c = pv.OBCE[kod]; v = pv.VYKRESY[kod]; os.makedirs('vystup/js', exist_ok=True); os.makedirs('vystup/z', exist_ok=True); t0 = time.time()
z0 = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == kod); vykresy.stahni(z0 if z0.get('pdf') else z0['casti'][0], kod)
pv.obec(kod, '/tmp/jup-vykresy', 'vystup/js'); print(f'  cas {time.time() - t0:.0f} s')
def nacti(p):
    d = json.load(open(p)); o = []
    for x in d['f']:
        R = []
        for r in x['g']:
            X = Y = 0; q = []
            for i in range(0, len(r), 2): X += r[i]; Y += r[i + 1]; q.append((X * d['krok'], Y * d['krok']))
            R.append(q)
        o.append((x.get('r', x['t']), x['t'], x['c'], shapely.make_valid(Polygon(R[0], R[1:]))))
    return o
S, N = nacti(f'data/js/{kod}.json'), nacti(f'vystup/js/{kod}.json'); u = lambda F, s: pv.sjednot([f[3] for f in F if f[2] == s])
sn, nn = u(S, 2), u(N, 2); ha = lambda g: g.area * .4058 / 1e4
print(f'{kod} {c["nazev"]}: ploch {len(S)} > {len(N)}, navrh ha {ha(sn):.2f} > {ha(nn):.2f}, pribylo {ha(nn.difference(sn)):.2f}, ubylo {ha(sn.difference(nn)):.2f}, celkem ha {ha(u(S, 1)) + ha(sn):.2f} > {ha(u(N, 1)) + ha(nn):.2f}')
K = []
for jm, g in (('+ nove NAVRH', nn.difference(sn)), ('- uz jen STAV', sn.difference(nn))):
    for q in pv.plochy(g.buffer(-.8).buffer(.8)):
        if q.area >= 60: K.append((q.area * .4058, jm, q))
K.sort(key=lambda x: -x[0]); print(f'  zmen nad 25 m2: {len(K)}, pribylo {sum(k[1][0] == "+" for k in K)}, ubylo {sum(k[1][0] == "-" for k in K)}')
V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); kusy = sorted(pv.plochy(pv.hranice(kod)), key=lambda g: -g.area); CL = []
for i, cast in enumerate(c.get('casti') or [{}]):
    o = cast.get('oblast'); CL.append((kusy[cast['kus']].buffer(60) if 'kus' in cast else None, pv.Vlicovani(v['casti'][i]['transformace'], c.get('dpi', 100), (int(o[0] * V.w * 100 / 72), int(o[1] * V.p.get_pixmap(dpi=100).height)) if o else (0, 0)) if c.get('casti') else pv.Vlicovani(v['transformace'], c.get('dpi', 100))))
def panel(F, T, b, n, L):
    o = np.full((n, n, 3), 255, np.uint8); yy, xx = np.mgrid[0:n, 0:n]; sr = (xx + yy) % 8 < 3; z = n / (b[2] - b[0])
    for i in sorted(T.query(box(*b)), key=lambda i: F[i][2]):
        m = np.zeros((n, n), np.uint8)
        for g in pv.plochy(F[i][3]): cv2.fillPoly(m, [np.round((np.asarray(e.coords) - (b[0], b[3])) * (z, -z)).astype(np.int32) for e in [g.exterior, *g.interiors]], 1)
        x = pv.rgb(pv.STD[F[i][1]]); o[m > 0] = x
        if F[i][2] == 2: o[(m > 0) & sr] = [int(255 - (255 - t) * .2) for t in x]
    return o
TS, TN = STRtree([f[3] for f in S]), STRtree([f[3] for f in N]); VY = []; n = 230
for j, (a, jm, q) in enumerate(K[:int(sys.argv[2]) if len(sys.argv) > 2 else 60]):
    e = q.bounds; r = max(75, .75 * max(e[2] - e[0], e[3] - e[1])); cx, cy = (e[0] + e[2]) / 2, (e[1] + e[3]) / 2; b = (cx - r, cy - r, cx + r, cy + r); L = next((l for h, l in CL if h is None or h.contains(q.representative_point())), CL[0][1])
    k = L.do_pdf(box(*b)).bounds; k2 = (max(k[0], 0), max(k[1], 0), min(k[2], V.w), min(k[3], V.h)); vyr = np.full((n, n, 3), 255, np.uint8)
    if k2[2] - k2[0] > 1 and k2[3] - k2[1] > 1:
        im, _ = V.obraz(k2, 2 * n / (k[2] - k[0])); f = n / (k[2] - k[0]); x0, y0, x1, y1 = [int(round(t * f)) for t in (k2[0] - k[0], k2[1] - k[1], k2[2] - k[0], k2[3] - k[1])]; x1, y1 = min(x1, n), min(y1, n); vyr[y0:y1, x0:x1] = cv2.resize(im, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    P3 = [vyr, panel(S, TS, b, n, L), panel(N, TN, b, n, L)]
    for o in P3: cv2.polylines(o, [np.round((np.asarray(q.exterior.coords) - (b[0], b[3])) * (n / (2 * r), -n / (2 * r))).astype(np.int32)], True, (0, 0, 255), 2, cv2.LINE_AA)
    l = Image.new('RGB', (3 * n + 12, n + 20), 'white'); l.paste(Image.fromarray(np.hstack([P3[0], np.zeros((n, 3, 3), np.uint8), P3[1], np.zeros((n, 3, 3), np.uint8), P3[2]])), (2, 17)); p0 = q.representative_point()
    ty = next((f[0] for f in N if f[3].contains(p0)), '?'); t = f'{j} {jm} {ty} {a:.0f} m2'; ImageDraw.Draw(l).text((3, 3), t, fill=(0, 110, 0) if jm[0] == '+' else (200, 0, 0)); VY.append(np.array(l)); print('   ', t, f'[{p0.x:.0f}, {p0.y:.0f}]')
if VY:
    s = 3; VY += [np.full_like(VY[0], 255)] * (-len(VY) % s); Image.fromarray(np.vstack([np.hstack(VY[i:i + s]) for i in range(0, len(VY), s)])).save(f'vystup/z/{kod}.jpg', quality=74)

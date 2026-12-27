# plochy jedne obce: diagnostika mrizky navrhu, vypocet, kontroly a nahled (vlevo vykres, vpravo vysledek)
import sys, os, json, collections, re
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely, pymupdf as fitz
from shapely.geometry import Polygon, Point, box
from shapely import STRtree
from PIL import Image
import plochy_vykres as pv
kod = int(sys.argv[1]); PDF = '/tmp/jup-vykresy'; os.makedirs('vystup/n', exist_ok=True)
c = pv.OBCE[kod]; v = pv.VYKRESY[kod]
if '--mrizka' in sys.argv and not c.get('postup'):
    V = pv.Vykres(f'{PDF}/{kod}.pdf'); L = pv.Vlicovani(v['transformace'], c.get('dpi', 100)); hm = pv.hranice(kod); H = L.do_pdf(hm.buffer(150))
    vz = [(np.array(pv.rgb(h)), k) for h, k in c['barvy'].items()]; tol = c.get('tol', 2); memo = {}
    def typ(b, kr, s):
        if b not in memo:
            r = np.array(pv.rgb(b)); d, k = min(((int(np.abs(r - q).max()), k) for q, k in vz), key=lambda x: x[0]); memo[b] = k if d <= tol else None
        return memo[b]
    P, z = pv.vyber(V, typ, H); sk = np.arange(len(P)) if len(P) < 2500 else pv.puvodni(P); A = np.bincount(sk, shapely.area(np.array([p[2] for p in P], dtype=object)))
    kodp = {}; [kodp.setdefault(g, p[1]) for g, p in zip(sk, P)]
    W = collections.Counter(w for w, a, b in V.bile if abs(a[0] - b[0]) < .05 or abs(a[1] - b[1]) < .05); print('  osove bile cary:', W.most_common(6), 'vsechny:', collections.Counter(w for w, *_ in V.bile).most_common(6))
    for w, _ in W.most_common(4):
        l = pv.delka_mrizky(V, P, sk, [w]); hi = l >= .15; print(f'  sirka {w}: ploch s mrizkou {int(hi.sum())} z {len(l)}, typy', collections.Counter(kodp[i] for i in np.nonzero(hi)[0]).most_common(12), 'rozdeleni', np.histogram(l[A > 20], [0, .02, .05, .1, .15, .2, .3, .5, 1, 9])[0].tolist())
d = pv.obec(kod, PDF, 'data/js')
# --- kontroly ---
def kr(r):
    x = y = 0; o = []
    for i in range(0, len(r), 2): x += r[i]; y += r[i + 1]; o.append((x * d['krok'], y * d['krok']))
    return o
F = [(x['t'], x.get('r', x['t']), x['c'], x.get('i'), Polygon(kr(x['g'][0]), [kr(r) for r in x['g'][1:]])) for x in d['f']]
G = [f[4] if f[4].is_valid else shapely.make_valid(f[4]) for f in F]; T = STRtree(G)
V = pv.Vykres(f'{PDF}/{kod}.pdf'); L = pv.Vlicovani(v['transformace'], c.get('dpi', 100)); H = pv.hranice(kod)
PODEZ = []
KODY = set(f[1] for f in F) | set(c.get('barvy', {}).values()); ok = spatne = mimo = 0; chyby = collections.Counter(); zn = zo = 0; vedle = []
for t, b in V.texty:
    p = L.do_mapy(Point((b.bounds[0] + b.bounds[2]) / 2, (b.bounds[1] + b.bounds[3]) / 2))
    if not H.buffer(-10).contains(p): continue
    if t in KODY:
        j = [i for i in T.query(p, predicate='intersects')]
        if not j: mimo += 1; chyby[(t, 'nic')] += 1; PODEZ.append((1, p.x, p.y, 90, f'{t} v nicem')); continue
        if any(F[i][1] == t for i in j): ok += 1
        elif any(F[i][1] == t and G[i].distance(p) < 12 for i in T.query(p.buffer(12))): ok += 1
        else: spatne += 1; chyby[(t, F[j[0]][1])] += 1; PODEZ.append((1, p.x, p.y, 90, f'{t} je {F[j[0]][1]}'))
    elif c.get('oznaceni') and re.match(c['oznaceni'], t):
        j = [i for i in T.query(p.buffer(25), predicate='intersects') if F[i][2] == 2]
        if j: zn += 1
        else:
            dd = min((G[i].distance(p) for i in T.query(p.buffer(400)) if F[i][2] == 2), default=999); zo += 1; vedle.append(f'{t}:{dd * .637:.0f}m'); PODEZ.append((2, p.x, p.y, 140, f'{t} navrh {dd * .637:.0f} m'))
U = shapely.union_all(G); diry = [g for g in pv.plochy(H.buffer(-25).difference(U.buffer(.5))) if g.area > 60]
print(f'  KONTROLA zkratky: sedi {ok}, nesedi {spatne}, mimo {mimo}; {chyby.most_common(14)}')
print(f'  KONTROLA oznaceni zmen v navrhu {zn}, mimo {zo} {vedle[:30]}')
print(f'  KONTROLA dir {len(diry)}, celkem {sum(g.area for g in diry) * .4058 / 1e4:.2f} ha, nejvetsi {[round(g.area * .4058) for g in sorted(diry, key=lambda g: -g.area)[:6]]} m2')
for g in sorted(diry, key=lambda g: -g.area)[:10]:
    q = g.representative_point(); PODEZ.append((0, q.x, q.y, max(90, .7 * max(g.bounds[2] - g.bounds[0], g.bounds[3] - g.bounds[1])), f'dira {g.area * .4058:.0f} m2'))
A = collections.Counter(); [A.update({(f[1], f[2]): g.area * .4058 / 1e4}) for f, g in zip(F, G)]
print('  HEKTARY', ', '.join(f'{k}{"*" if s == 2 else ""}:{a:.1f}' for (k, s), a in A.most_common(60)))
# --- nahled ---
b = H.buffer(120).bounds; z = 2300 / max(b[2] - b[0], b[3] - b[1]); w, h = int((b[2] - b[0]) * z), int((b[3] - b[1]) * z)
q = L.do_pdf(box(*b)).bounds; zz = max(w / (q[2] - q[0]), h / (q[3] - q[1])); pm = V.p.get_pixmap(matrix=fitz.Matrix(zz, zz), clip=fitz.Rect(*q), alpha=False)
lev = cv2.resize(np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[..., :3], (w, h), interpolation=cv2.INTER_AREA)
prav = np.full((h, w, 3), 255, np.uint8); srafa = np.zeros((h, w), bool); yy, xx = np.mgrid[0:h, 0:w]; srafa = (xx + yy) % 8 < 3
for f, g in sorted(zip(F, G), key=lambda x: x[0][2]):
    m = np.zeros((h, w), np.uint8)
    for q2 in pv.plochy(g): cv2.fillPoly(m, [np.round((np.asarray(r.coords) - (b[0], b[3])) * (z, -z)).astype(np.int32) for r in [q2.exterior, *q2.interiors]], 1)
    x = pv.rgb(pv.STD[f[0]]); prav[m > 0] = x
    if f[2] == 2: prav[(m > 0) & srafa] = [int(255 - (255 - t) * .35) for t in x]
Image.fromarray(np.hstack([lev, np.zeros((h, 6, 3), np.uint8), prav])).save(f'vystup/n/{kod}.jpg', quality=66)

# --- list podezrelych mist: dvojice vykres | vysledek ---
from PIL import ImageDraw
def dvojice(x, y, r, px=250):
    b = (x - r, y - r, x + r, y + r); q = L.do_pdf(box(*b)).bounds; zz = px / max(q[2] - q[0], q[3] - q[1]); pm = V.p.get_pixmap(matrix=fitz.Matrix(zz * 2, zz * 2), clip=fitz.Rect(*q), alpha=False)
    l = cv2.resize(np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[..., :3], (px, px), interpolation=cv2.INTER_AREA); m = np.full((px, px, 3), 255, np.uint8); yy, xx = np.mgrid[0:px, 0:px]; sr = (xx + yy) % 8 < 3; z = px / (2 * r)
    for i in sorted(T.query(box(*b)), key=lambda i: F[i][2]):
        k = np.zeros((px, px), np.uint8)
        for q2 in pv.plochy(G[i]): cv2.fillPoly(k, [np.round((np.asarray(rr.coords) - (b[0], b[3])) * (z, -z)).astype(np.int32) for rr in [q2.exterior, *q2.interiors]], 1)
        c3 = pv.rgb(pv.STD[F[i][0]]); m[k > 0] = c3
        if F[i][2] == 2: m[(k > 0) & sr] = [int(255 - (255 - t) * .35) for t in c3]
    o = np.hstack([l, np.zeros((px, 3, 3), np.uint8), m]); cv2.circle(o, (px // 2, px // 2), 6, (255, 0, 0), 2); cv2.circle(o, (px + 3 + px // 2, px // 2), 6, (255, 0, 0), 2); return o
PODEZ.sort(key=lambda x: x[0]); PODEZ = PODEZ[:32]
if PODEZ:
    n = len(PODEZ); sl = 4; ra = -(-n // sl); W, Hh = 503 + 10, 250 + 22; o = Image.new('RGB', (sl * W, ra * Hh), 'white'); dr = ImageDraw.Draw(o)
    for i, (_, x, y, r, t) in enumerate(PODEZ):
        o.paste(Image.fromarray(dvojice(x, y, r)), ((i % sl) * W, (i // sl) * Hh + 16)); dr.text(((i % sl) * W + 2, (i // sl) * Hh + 2), t.encode('ascii', 'replace').decode(), fill='black')
    o.save(f'vystup/n/{kod}_chyby.jpg', quality=70)

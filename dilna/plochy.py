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
def list_vyrez(p, q, w, h, krat=1):
    # q = obdelnik v bodech, vysledek presne w x h px, mimo list bila
    r = p.rect; k = (max(q[0], 0), max(q[1], 0), min(q[2], r.width), min(q[3], r.height)); o = np.full((h, w, 3), 255, np.uint8)
    if k[2] - k[0] < .5 or k[3] - k[1] < .5: return o
    zx, zy = w / (q[2] - q[0]), h / (q[3] - q[1]); pm = p.get_pixmap(matrix=fitz.Matrix(zx * krat, zy * krat), clip=fitz.Rect(*k), alpha=False); a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[..., :3]
    x0, y0, x1, y1 = [int(round(t)) for t in ((k[0] - q[0]) * zx, (k[1] - q[1]) * zy, (k[2] - q[0]) * zx, (k[3] - q[1]) * zy)]; o[y0:y1, x0:x1] = cv2.resize(a, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); return o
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
if not c.get('postup'):
    V = pv.Vykres(f'{PDF}/{kod}.pdf'); L = pv.Vlicovani(v['transformace'], c.get('dpi', 100)); HH = L.do_pdf(pv.hranice(kod)).bounds; nez = collections.Counter(); pocet = collections.Counter(); pal = [np.array(pv.rgb(h)) for h in c['barvy']] if c.get('barvy') else []
    for s_, h, kr, a, it in V.vyplne:
        if a[2] < HH[0] or a[0] > HH[2] or a[3] < HH[1] or a[1] > HH[3]: continue
        dd = min((int(np.abs(np.array(pv.rgb(h)) - q).max()) for q in pal), default=999)
        if dd > c.get('tol', 2):
            g = pv.vypln(it); nez[(h, dd)] += g.area if g is not None else 0; pocet[(h, dd)] += 1
    print('  VYPLNE mimo legendu (barva, vzdalenost od nejblizsi): ', [(k[0], k[1], round(a), pocet[k]) for k, a in nez.most_common(16)])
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
q = L.do_pdf(box(*b)).bounds; lev = list_vyrez(V.p, q, w, h)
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
    b = (x - r, y - r, x + r, y + r); q = L.do_pdf(box(*b)).bounds; l = list_vyrez(V.p, q, px, px, 2); m = np.full((px, px, 3), 255, np.uint8); yy, xx = np.mgrid[0:px, 0:px]; sr = (xx + yy) % 8 < 3; z = px / (2 * r)
    for i in sorted(T.query(box(*b)), key=lambda i: F[i][2]):
        k = np.zeros((px, px), np.uint8)
        for q2 in pv.plochy(G[i]): cv2.fillPoly(k, [np.round((np.asarray(rr.coords) - (b[0], b[3])) * (z, -z)).astype(np.int32) for rr in [q2.exterior, *q2.interiors]], 1)
        c3 = pv.rgb(pv.STD[F[i][0]]); m[k > 0] = c3
        if F[i][2] == 2: m[(k > 0) & sr] = [int(255 - (255 - t) * .35) for t in c3]
    o = np.hstack([l, np.zeros((px, 3, 3), np.uint8), m]); cv2.circle(o, (px // 2, px // 2), 6, (255, 0, 0), 2); cv2.circle(o, (px + 3 + px // 2, px // 2), 6, (255, 0, 0), 2); return o
if '--detaily' in sys.argv:
    r = 210; B = H.bounds; ok = []; bun = collections.Counter()
    for f, g in zip(F, G):
        q = g.representative_point(); bun[(int((q.x - B[0]) // (1.4 * r)), int((q.y - B[1]) // (1.4 * r)))] += 1 + 2 * (f[2] == 2)
    LIST = [(9, B[0] + (i + .5) * 1.4 * r, B[1] + (j + .5) * 1.4 * r, r, f'okno {i},{j}: {n}') for (i, j), n in bun.most_common(12)]; W, Hh = 1003 + 10, 500 + 22; o = Image.new('RGB', (2 * W, 6 * Hh), 'white'); dr = ImageDraw.Draw(o)
    for i, (_, x, y, rr, t) in enumerate(LIST):
        o.paste(Image.fromarray(dvojice(x, y, rr, 500)), ((i % 2) * W, (i // 2) * Hh + 16)); dr.text(((i % 2) * W + 2, (i // 2) * Hh + 2), t, fill='black')
    o.save(f'vystup/n/{kod}_det.jpg', quality=72)
PODEZ.sort(key=lambda x: x[0]); PODEZ = PODEZ[:32]
if PODEZ:
    n = len(PODEZ); sl = 4; ra = -(-n // sl); W, Hh = 503 + 10, 250 + 22; o = Image.new('RGB', (sl * W, ra * Hh), 'white'); dr = ImageDraw.Draw(o)
    for i, (_, x, y, r, t) in enumerate(PODEZ):
        o.paste(Image.fromarray(dvojice(x, y, r)), ((i % sl) * W, (i // sl) * Hh + 16)); dr.text(((i % sl) * W + 2, (i // sl) * Hh + 2), t.encode('ascii', 'replace').decode(), fill='black')
    o.save(f'vystup/n/{kod}_chyby.jpg', quality=70)

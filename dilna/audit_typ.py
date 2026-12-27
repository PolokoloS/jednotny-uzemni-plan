# kontrola typu ploch nezavisle na vypoctu: kde ma vykres uvnitr plochy vysledku jinou barvu, nez jakou maji ostatni plochy tehoz typu; a zkratky vytistene v plochach
import sys, os, json, collections
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely
from shapely import STRtree
from shapely.geometry import Polygon, Point, box
from PIL import Image, ImageDraw
import plochy_vykres as pv, vykresy
kod = int(sys.argv[1]); adr = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 'data/js'; c = pv.OBCE[kod]; v = pv.VYKRESY[kod]
z0 = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == kod); vykresy.stahni(z0 if z0.get('pdf') else z0['casti'][0], kod)
V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); d = json.load(open(f'{adr}/{kod}.json')); Z = 2.0
def kr(r):
    x = y = 0; o = []
    for i in range(0, len(r), 2): x += r[i]; y += r[i + 1]; o.append((x * d['krok'], y * d['krok']))
    return o
F0 = [(x.get('r', x['t']), x['t'], x['c'], pv.sjednot([Polygon(kr(x['g'][0]), [kr(r) for r in x['g'][1:]]).buffer(0)])) for x in d['f']]
kusy = sorted(pv.plochy(pv.hranice(kod)), key=lambda g: -g.area); CR = []; seznam = []
for i, cast in enumerate(c.get('casti') or [{}]):
    o = cast.get('oblast')
    if c.get('casti'): L = pv.Vlicovani(v['casti'][i]['transformace'], c.get('dpi', 100), (int(o[0] * V.w * 100 / 72), int(o[1] * V.p.get_pixmap(dpi=100).height)) if o else (0, 0))
    else: L = pv.Vlicovani(v['transformace'], c.get('dpi', 100))
    kde = kusy[cast['kus']].buffer(60) if 'kus' in cast else None; LIST = box(0, 0, V.w, V.h)
    F = [(r, t, s, L.do_pdf(g)) for r, t, s, g in F0 if kde is None or kde.contains(g.representative_point())]; F = [f for f in F if LIST.buffer(-2).contains(f[3])]
    if not F: continue
    b = shapely.total_bounds([f[3] for f in F]); b = (max(0, b[0] - 20), max(0, b[1] - 20), min(V.w, b[2] + 20), min(V.h, b[3] + 20))
    W, H = int((b[2] - b[0]) * Z) + 2, int((b[3] - b[1]) * Z) + 2; img = np.full((H, W, 3), 255, np.uint8)
    for im, off, _ in V.dlazdice(b, Z):
        x, y = off[0] - int(b[0] * Z), off[1] - int(b[1] * Z); x0, y0 = max(x, 0), max(y, 0); k = im[y0 - y:, x0 - x:]; k = k[:H - y0, :W - x0]; img[y0:y0 + k.shape[0], x0:x0 + k.shape[1]] = k
    ox, oy = int(b[0] * Z), int(b[1] * Z)
    def maska(g):
        e = g.bounds; x0, y0, x1, y1 = max(int(e[0] * Z) - ox - 3, 0), max(int(e[1] * Z) - oy - 3, 0), min(int(e[2] * Z) - ox + 4, W), min(int(e[3] * Z) - oy + 4, H)
        if x1 - x0 < 5 or y1 - y0 < 5: return None
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        for q in pv.plochy(g): cv2.fillPoly(m, [np.round(np.asarray(r.coords) * Z - (ox + x0, oy + y0)).astype(np.int32) for r in [q.exterior, *q.interiors]], 1)
        return x0, y0, x1, y1, cv2.erode(m, np.ones((3, 3), np.uint8))
    BA = collections.defaultdict(collections.Counter); MOD = []
    for r, t, s, g in F:
        q = maska(g)
        if q is None or q[4].sum() < 60: MOD.append(None); continue
        px = img[q[1]:q[3], q[0]:q[2]][q[4] > 0]; k = (px >> 3).astype(np.int32); k = k[:, 0] << 10 | k[:, 1] << 5 | k[:, 2]; n = np.bincount(k); j = np.argsort(-n)[:6]
        for a in j: BA[r][int(a)] += int(n[a])
        MOD.append(q)
    REF = {}
    for r, C in BA.items():                       # barva typu: nejcastejsi barva pres vsechny jeho plochy, ne bila a cerna (kdyz neni nic jineho)
        bar = [(n, a) for a, n in C.most_common(8)]; dob = [(n, a) for n, a in bar if 30 < min((a >> 10) << 3, (a >> 5 & 31) << 3, (a & 31) << 3) + 0 * n or True]; n0, a0 = dob[0]
        if (a0 >> 10) >= 31 and (a0 >> 5 & 31) >= 31 and (a0 & 31) >= 31 and len(dob) > 1 and dob[1][0] > .25 * n0: a0 = dob[1][1]
        REF[r] = np.array([(a0 >> 10) * 8 + 4, (a0 >> 5 & 31) * 8 + 4, (a0 & 31) * 8 + 4], np.int16)
    jad = np.ones((int(3.4 * Z), int(3.4 * Z)), np.uint8); podle = collections.Counter()
    for j, ((r, t, s, g), q) in enumerate(zip(F, MOD)):
        if q is None: continue
        x0, y0, x1, y1, m = q; px = img[y0:y1, x0:x1].astype(np.int16); od = px - REF[r]; ji = (np.abs(od).max(2) > 26) & (px.max(2) > 115) & (px.min(2) < 236) & (m > 0)
        bi = 255 - REF[r]; sm = np.where(bi[None, None] > 12, od / np.maximum(bi, 1), np.nan)
        with np.errstate(all='ignore'): lo, hi = np.fmin.reduce(sm, axis=2), np.fmax.reduce(sm, axis=2)
        ji &= ~((hi - lo < .3) & (lo > 0))         # smes s bilou je mrizka, ne jina barva
        ji = cv2.morphologyEx(ji.astype(np.uint8), cv2.MORPH_OPEN, jad); n, cc, sts, _ = cv2.connectedComponentsWithStats(ji, connectivity=8)
        for k in range(1, n):
            a = sts[k, 4] / Z / Z
            if a >= 30: seznam.append((a, i, j, r, s, g.area, tuple(int(u) for u in np.median(px[cc == k], axis=0)), (x0 + sts[k, 0], y0 + sts[k, 1], sts[k, 2], sts[k, 3]), x0, y0, (cc == k).astype(np.uint8), L)); podle[r] += a
    CR.append((F, img, ox, oy, W, H))
    # zkratky
    KODY = {f[0] for f in F} | set(c.get('barvy', {}).values()) | set(pv.STD); T = STRtree([f[3] for f in F]); ok = ne = 0; ch = []
    for tx, bb in V.texty:
        tx = {**{b: b for b in ()}, }.get(tx, tx); p = bb.centroid
        if tx not in KODY: continue
        j = list(T.query(p, predicate='intersects'))
        if not j: continue
        if any(F[u][0] == tx or F[u][1] == tx for u in j): ok += 1
        elif any((F[u][0] == tx or F[u][1] == tx) and F[u][3].distance(p) < 8 for u in T.query(p.buffer(8))): ok += 1
        else: ne += 1; q = L.do_mapy(p); ch.append((tx, F[j[0]][0], round(q.x), round(q.y)))
    print(f'{kod} {c["nazev"]} cast {i}: ploch {len(F)}, zkratky sedi {ok}, nesedi {ne}', collections.Counter((a, b) for a, b, *_ in ch).most_common(12)); print('   ', ch[:24])
seznam.sort(key=lambda x: -x[0]); print(f'  mist s jinou barvou {len(seznam)}, celkem {sum(x[0] for x in seznam):.0f} bodu2')
VY = []; N0 = int(next((a[3:] for a in sys.argv if a.startswith('--n')), 40))
for n, (a, i, j, k, s, A0, bar, (bx, by, bw, bh), x0, y0, cc, L) in enumerate(seznam[:N0]):
    F, img, ox, oy, W, H = CR[i]; r = int(max(45 * Z, .8 * max(bw, bh))); cx, cy = bx + bw // 2, by + bh // 2; Xa, Ya, Xb, Yb = max(cx - r, 0), max(cy - r, 0), min(cx + r, W), min(cy + r, H); q = np.full((2 * r, 2 * r, 3), 255, np.uint8); q[Ya - cy + r:Yb - cy + r, Xa - cx + r:Xb - cx + r] = img[Ya:Yb, Xa:Xb]
    M = np.zeros((2 * r, 2 * r), np.uint8); ya, xa = y0 - cy + r, x0 - cx + r; sy, sx = max(0, -ya), max(0, -xa); k2 = cc[sy:, sx:]; k2 = k2[:2 * r - max(ya, 0), :2 * r - max(xa, 0)]; M[max(ya, 0):max(ya, 0) + k2.shape[0], max(xa, 0):max(xa, 0) + k2.shape[1]] = k2
    vy = np.full((2 * r, 2 * r, 3), 255, np.uint8); yy, xx = np.mgrid[0:2 * r, 0:2 * r]; sr = (xx + yy) % max(6, r // 14) < max(2, r // 40); vyr = box((Xa + ox) / Z, (Ya + oy) / Z, (Xb + ox) / Z, (Yb + oy) / Z)
    for f in sorted(F, key=lambda f: f[2]):
        if not f[3].intersects(vyr): continue
        m = np.zeros((2 * r, 2 * r), np.uint8)
        for g in pv.plochy(f[3]): cv2.fillPoly(m, [np.round(np.asarray(e.coords) * Z - (ox + cx - r, oy + cy - r)).astype(np.int32) for e in [g.exterior, *g.interiors]], 1)
        b3 = pv.rgb(pv.STD[f[1]]); vy[m > 0] = b3
        if f[2] == 2: vy[(m > 0) & sr] = [int(255 - (255 - t) * .2) for t in b3]
    ko, _ = cv2.findContours(M, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    for o in (q, vy): cv2.drawContours(o, ko, -1, (0, 0, 255), max(2, r // 70))
    l = Image.new('RGB', (510, 270), 'white'); l.paste(Image.fromarray(np.hstack([cv2.resize(q, (250, 250), interpolation=cv2.INTER_AREA), np.zeros((250, 3, 3), np.uint8), cv2.resize(vy, (250, 250), interpolation=cv2.INTER_AREA)])), (2, 17)); pt = L.do_mapy(Point((cx + ox) / Z, (cy + oy) / Z))
    t = f'{n} {k}{"*" if s == 2 else ""} {a:.0f} z {A0:.0f} b2, barva #%02x%02x%02x' % bar; ImageDraw.Draw(l).text((3, 3), t, fill='black'); VY.append(np.array(l)); print('   ', t, f'[{pt.x:.0f}, {pt.y:.0f}]')
if VY:
    os.makedirs('vystup/t', exist_ok=True); s = 5; VY += [np.full_like(VY[0], 255)] * (-len(VY) % s); Image.fromarray(np.vstack([np.hstack(VY[i:i + s]) for i in range(0, len(VY), s)])).save(f'vystup/t/{kod}.jpg', quality=74)

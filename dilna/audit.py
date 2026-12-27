# kontrola stavu ploch nezavisle na vypoctu: kde vysledek (data/js) rika navrh a vykres tam nema bilou mrizku, a naopak
import sys, os, json, collections
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely
from shapely.geometry import Polygon, box
from PIL import Image, ImageDraw
import plochy_vykres as pv, vykresy
kod = int(sys.argv[1]); adr = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 'data/js'; c = pv.OBCE[kod]; v = pv.VYKRESY[kod]
z0 = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == kod); vykresy.stahni(z0 if z0.get('pdf') else z0['casti'][0], kod)
V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); d = json.load(open(f'{adr}/{kod}.json')); Z = 2.5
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
    ox, oy = int(b[0] * Z), int(b[1] * Z); tm = cv2.dilate((img.max(2) < 110).astype(np.uint8), np.ones((5, 5), np.uint8)); s = int(12 * Z)
    def rez(g, p=4):
        e = g.bounds; return max(int(e[0] * Z) - ox - p, 0), max(int(e[1] * Z) - oy - p, 0), min(int(e[2] * Z) - ox + p + 1, W), min(int(e[3] * Z) - oy + p + 1, H)
    def bila(g, st_):
        x0, y0, x1, y1 = rez(g)
        if x1 - x0 < 4 or y1 - y0 < 4: return None
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        for q in pv.plochy(g): cv2.fillPoly(m, [np.round(np.asarray(r.coords) * Z - (ox + x0, oy + y0)).astype(np.int32) for r in [q.exterior, *q.interiors]], 1)
        m = cv2.erode(m, np.ones((3, 3), np.uint8)); platne = (m > 0) & (tm[y0:y1, x0:x1] == 0); px = img[y0:y1, x0:x1][platne]
        if len(px) < 80: return None
        q = (px >> 3).astype(np.int32); q = q[:, 0] << 10 | q[:, 1] << 5 | q[:, 2]; n = np.bincount(q); zakl = np.median(px[q == n.argmax()], axis=0).astype(np.int16)
        if zakl.min() >= 232: return None
        w = np.zeros(m.shape, np.uint8); w[platne] = pv.k_bile(px.astype(np.int16), zakl)
        if st_: k = np.ones((int(3.2 * Z), int(3.2 * Z)), np.uint8); w &= 1 - np.minimum(cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(w, cv2.MORPH_CLOSE, np.ones((2, 2), np.uint8)), cv2.MORPH_OPEN, k), np.ones((5, 5), np.uint8)), 1)
        return (x0, y0), m, platne, w
    B = [bila(f[3], f[2] == 1) for f in F]; pr = np.array([x[3].sum() / x[2].sum() if x else np.nan for x in B]); st = np.array([f[2] for f in F]); A = np.array([f[3].area for f in F])
    mp = np.nanmedian(pr[(st == 2) & (A > 60)]) if ((st == 2) & (A > 60)).any() else np.nan; me = np.nanmedian(pr[(st == 1) & (A > 60)])
    print(f'{kod} {c["nazev"]} cast {i}: ploch {len(F)}, navrzenych {int((st == 2).sum())}, podil bile v navrzenych {mp:.3f}, ve stavajicich {me:.4f}, nemeritelnych {int(np.isnan(pr).sum())} (navrzenych {int((np.isnan(pr) & (st == 2)).sum())})')
    lo, hi = .3 * mp, .5 * mp; jad = np.ones((int(4 * Z), int(4 * Z)), np.uint8)
    for j, x in enumerate(B):
        if not x or not np.isfinite(mp): continue
        (x0, y0), m, pl, w = x; de = cv2.boxFilter(pl.astype(np.float32), -1, (s, s), borderType=cv2.BORDER_CONSTANT); nu = cv2.boxFilter(w.astype(np.float32), -1, (s, s), borderType=cv2.BORDER_CONSTANT); sh = nu / np.maximum(de, 1e-3)
        z = ((sh < lo) if st[j] == 2 else (sh > hi)) & (de > .15) & (m > 0); z = cv2.morphologyEx(z.astype(np.uint8), cv2.MORPH_OPEN, jad) if A[j] > 60 else z.astype(np.uint8)
        n, cc, sts, _ = cv2.connectedComponentsWithStats(z, connectivity=8)
        for k in range(1, n):
            a = sts[k, 4] / Z / Z
            if a >= 25: seznam.append((a, i, j, st[j], F[j][0], A[j], pr[j], (x0 + sts[k, 0], y0 + sts[k, 1], sts[k, 2], sts[k, 3]), x0, y0, (cc == k).astype(np.uint8), L))
    CR.append((F, img, ox, oy, W, H))
seznam.sort(key=lambda x: (x[3] != 2, -x[0])); print(f'  podezrelych mist {len(seznam)}: navrh bez mrizky {sum(x[3] == 2 for x in seznam)} ({sum(x[0] for x in seznam if x[3] == 2):.0f} bodu2), stav s mrizkou {sum(x[3] == 1 for x in seznam)} ({sum(x[0] for x in seznam if x[3] == 1):.0f} bodu2)')
VY = []
for n, (a, i, j, s, k, A0, p, (bx, by, bw, bh), x0, y0, cc, L) in enumerate(seznam[:int(next((a[3:] for a in sys.argv if a.startswith('--n')), 44))]):
    F, img, ox, oy, W, H = CR[i]; r = int(max(45 * Z, .8 * max(bw, bh))); cx, cy = bx + bw // 2, by + bh // 2; Xa, Ya, Xb, Yb = max(cx - r, 0), max(cy - r, 0), min(cx + r, W), min(cy + r, H); q = np.full((2 * r, 2 * r, 3), 255, np.uint8); q[Ya - cy + r:Yb - cy + r, Xa - cx + r:Xb - cx + r] = img[Ya:Yb, Xa:Xb]
    M = np.zeros((2 * r, 2 * r), np.uint8); hh, ww = cc.shape; ya, xa = y0 - cy + r, x0 - cx + r; sy, sx = max(0, -ya), max(0, -xa); k2 = cc[sy:, sx:]; k2 = k2[:2 * r - max(ya, 0), :2 * r - max(xa, 0)]; M[max(ya, 0):max(ya, 0) + k2.shape[0], max(xa, 0):max(xa, 0) + k2.shape[1]] = k2
    vy = np.full((2 * r, 2 * r, 3), 255, np.uint8); yy, xx = np.mgrid[0:2 * r, 0:2 * r]; sr = (xx + yy) % max(6, r // 14) < max(2, r // 40); vyr = box((Xa + ox) / Z, (Ya + oy) / Z, (Xb + ox) / Z, (Yb + oy) / Z)
    for f in sorted(F, key=lambda f: f[2]):
        if not f[3].intersects(vyr): continue
        m = np.zeros((2 * r, 2 * r), np.uint8)
        for g in pv.plochy(f[3]): cv2.fillPoly(m, [np.round(np.asarray(e.coords) * Z - (ox + cx - r, oy + cy - r)).astype(np.int32) for e in [g.exterior, *g.interiors]], 1)
        b3 = pv.rgb(pv.STD[f[1]]); vy[m > 0] = b3
        if f[2] == 2: vy[(m > 0) & sr] = [int(255 - (255 - t) * .2) for t in b3]
    ko, _ = cv2.findContours(M, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    for o in (q, vy): cv2.drawContours(o, ko, -1, (0, 0, 255), max(2, r // 70))
    p1 = Image.fromarray(np.hstack([cv2.resize(q, (330, 330), interpolation=cv2.INTER_AREA), np.zeros((330, 3, 3), np.uint8), cv2.resize(vy, (330, 330), interpolation=cv2.INTER_AREA)])); l = Image.new('RGB', (670, 350), 'white'); l.paste(p1, (2, 17)); pt = L.do_mapy(box((cx + ox) / Z - .1, (cy + oy) / Z - .1, (cx + ox) / Z + .1, (cy + oy) / Z + .1)).centroid
    t = f'{n} {"NAVRH bez mrizky" if s == 2 else "STAV s mrizkou"} {k} {a:.0f} z {A0:.0f} b2, bila {p:.3f}'; ImageDraw.Draw(l).text((3, 3), t, fill=(200, 0, 0) if s == 2 else (0, 0, 200)); VY.append(np.array(l)); print('   ', t, f'[{pt.x:.0f}, {pt.y:.0f}]')
if VY:
    os.makedirs('vystup/a', exist_ok=True); s = 4; VY += [np.full_like(VY[0], 255)] * (-len(VY) % s); Image.fromarray(np.vstack([np.hstack(VY[i:i + s]) for i in range(0, len(VY), s)])).save(f'vystup/a/{kod}.jpg', quality=74)

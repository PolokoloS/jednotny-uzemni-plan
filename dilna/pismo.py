# ktere plochy jsou navrzene jen kvuli bilym obrysum pismen: hustota mrizky se vsemi carami, bez pisma a jen z car od kraje ke kraji
import sys, os, json, collections
sys.path.insert(0, 'scripts')
import numpy as np, shapely, cv2
from shapely import STRtree
import plochy_vykres as pv, vykresy
kod = int(sys.argv[1]); c = pv.OBCE[kod]
z = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == kod)
vykresy.stahni(z if z.get('pdf') else z['casti'][0], kod)
V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); v = pv.VYKRESY[kod]
b = [0, .02, .05, .08, .1, .12, .15, .2, .3, .5, 1, 9]; print(f'{kod} {c["nazev"]} hranice {b[1:]}')
if '--cary' in sys.argv:
    C = collections.Counter(); D = {}
    for d in V.p.get_cdrawings():
        k = d.get('color')
        if d['type'] in ('s', 'fs') and k and len(k) == 3 and min(k) > .97:
            w = round(d.get('width') or 0, 2); t = ''.join(i[0][0] for i in d['items']); q = (w, d['type'], min(len(t), 12), ''.join(sorted(set(t))), pv.pismeno(d['items'])); C[q] += 1; D.setdefault(q, []).append(d['items'][:6])
    for q, n in C.most_common(24): print('   ', q, n, str([[tuple(round(u, 1) for u in p) for p in i[1:]] for i in D[q][0][:4]])[:230])
typy = {}
pal = {h: k for k, h in pv.STD.items() if k not in pv.STEJNA_BARVA and (c.get('std') == '*' or k in (c.get('std') or '').split())} if c.get('std') else {}
pal.update(c.get('barvy', {})); vz = [(np.array(pv.rgb(h)), k) for h, k in pal.items()]
def typ(bb, kr, s):
    if bb not in typy:
        r = np.array(pv.rgb(bb)); d, k = min(((int(np.abs(r - q).max()), k) for q, k in vz), key=lambda x: x[0]); typy[bb] = k if d <= c.get('tol', 2) else None
    return typy[bb]
def od_kraje(P, sk, n, A):
    L = [(a, b) for w, a, b in V.bile if w in c.get('mrizka', []) and (abs(a[0] - b[0]) < .05 or abs(a[1] - b[1]) < .05)] + (V.cary(c['mrizka_cary']) if c.get('mrizka_cary') else [])
    if not L: return np.zeros(n)
    U = [pv.sjednot([p[2] for g, p in zip(sk, P) if g == i]) for i in range(n)] if len(P) != n else [p[2] for p in P]; S = shapely.linestrings(L); a, b = STRtree(U).query(S, predicate='intersects'); X = shapely.intersection(S[a], np.array(U, dtype=object)[b]); H = shapely.boundary(np.array(U, dtype=object)[b])
    out = np.zeros(n)
    for x, h, i in zip(X, H, b):
        for q in shapely.get_parts(x):
            if q.geom_type == 'LineString' and q.length > .01:
                k = shapely.points(np.array(q.coords)[[0, -1]])
                if (shapely.distance(k, h) < .7).all(): out[i] += q.length
    return out / np.maximum(A, 1e-6)
VY = []
for i, cast in enumerate(c.get('casti') or [{}]):
    if c.get('casti'): o = cast.get('oblast'); L = pv.Vlicovani(v['casti'][i]['transformace'], c.get('dpi', 100), (int(o[0] * V.w * 100 / 72), int(o[1] * V.p.rect.height * 100 / 72)))
    else: L = pv.Vlicovani(v['transformace'], c.get('dpi', 100))
    H = L.do_pdf(pv.hranice(kod).buffer(150)); P, z = pv.vyber(V, typ, H); P = pv.prekryvy(P); sk = np.arange(len(P)) if len(P) < 2500 else pv.puvodni(P); n = sk.max() + 1
    A = np.bincount(sk, shapely.area(np.array([p[2] for p in P], dtype=object)), minlength=n); K, G = {}, {}
    for g, p in zip(sk, P): K.setdefault(g, p[1]); G.setdefault(g, []).append(p[2])
    a1, a2 = (pv.delka_mrizky(V, P, sk, c.get('mrizka', []), c.get('mrizka_cary', ()), x) for x in (False, True)); a3 = od_kraje(P, sk, n, A); m = A > 1.5
    for jm, l in (('vsechny  ', a1), ('bez pisma', a2), ('od kraje ', a3)): print('  ', jm, np.histogram(l[m], b)[0].tolist(), 'navrzeno', int((m & (l >= .15)).sum()), 'plocha', round(A[m & (l >= .15)].sum()))
    F = np.nonzero(m & (a1 >= .15) & (np.minimum(a2, a3) < .12))[0]; F = F[np.argsort(-A[F])]; print('   sporne', len(F), 'plocha', round(A[F].sum()))
    print('    ', ', '.join(f'{K[f]} {A[f]:.0f} {a1[f]:.2f}>{a2[f]:.2f}>{a3[f]:.2f}' for f in F[:50]))
    N = np.nonzero(m & (A > 25) & (a1 >= .05) & (a1 < .15))[0]; N = N[np.argsort(-a1[N])]; print('     pod prahem:', len(N), ', '.join(f'{K[f]} {A[f]:.0f} {a1[f]:.2f}>{a3[f]:.2f}' for f in N[:30]))
    for druh, idx in (('p', F[:64]), ('n', N[:24])):
        for f in idx:
            g = pv.sjednot(G[f]); q = g.representative_point(); r = max(22, min(90, .75 * max(g.bounds[2] - g.bounds[0], g.bounds[3] - g.bounds[1]))); zz = 150 / r; clip = (max(0, q.x - r), max(0, q.y - r), min(V.w, q.x + r), min(V.h, q.y + r)); im, off = V.obraz(clip, zz); im = np.array(im, copy=True, order='C')
            for h in pv.plochy(g): cv2.polylines(im, [np.round((np.asarray(h.exterior.coords) * zz - np.array(off)) * 16).astype(np.int32)], True, (0, 0, 255), 2, cv2.LINE_AA, 4)
            pl = np.full((330, 304, 3), 255, np.uint8); im = im[:300, :300]; pl[28:28 + im.shape[0], 2:2 + im.shape[1]] = im; cv2.putText(pl, f'{druh} {K[f]} {A[f]:.0f} {a1[f]:.2f}>{a2[f]:.2f}>{a3[f]:.2f}', (4, 20), cv2.FONT_HERSHEY_SIMPLEX, .48, (0, 0, 0) if druh == 'p' else (180, 0, 0), 1, cv2.LINE_AA); VY.append(pl)
if VY:
    os.makedirs('vystup/p', exist_ok=True); s = 8; VY += [np.full_like(VY[0], 255)] * (-len(VY) % s); cv2.imwrite(f'vystup/p/{kod}.jpg', np.vstack([np.hstack(VY[i:i + s]) for i in range(0, len(VY), s)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 82])

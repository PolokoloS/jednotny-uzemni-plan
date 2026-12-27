# ktere plochy jsou navrzene jen kvuli bilym obrysum pismen: hustota mrizky se vsemi carami a bez pisma, arch s vyrezy prekloupenych
import sys, os
sys.path.insert(0, 'scripts')
import numpy as np, shapely, cv2
import plochy_vykres as pv
kod = int(sys.argv[1]); c = pv.OBCE[kod]; V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); v = pv.VYKRESY[kod]
b = [0, .02, .05, .08, .1, .12, .15, .2, .3, .5, 1, 9]; print(f'{kod} {c["nazev"]} hranice {b[1:]}')
typy = {}
pal = {h: k for k, h in pv.STD.items() if k not in pv.STEJNA_BARVA and (c.get('std') == '*' or k in (c.get('std') or '').split())} if c.get('std') else {}
pal.update(c.get('barvy', {})); vz = [(np.array(pv.rgb(h)), k) for h, k in pal.items()]
def typ(bb, kr, s):
    if bb not in typy:
        r = np.array(pv.rgb(bb)); d, k = min(((int(np.abs(r - q).max()), k) for q, k in vz), key=lambda x: x[0]); typy[bb] = k if d <= c.get('tol', 2) else None
    return typy[bb]
VY = []
for i, cast in enumerate(c.get('casti') or [{}]):
    if c.get('casti'): o = cast.get('oblast'); L = pv.Vlicovani(v['casti'][i]['transformace'], c.get('dpi', 100), (int(o[0] * V.w * 100 / 72), int(o[1] * V.p.rect.height * 100 / 72)))
    else: L = pv.Vlicovani(v['transformace'], c.get('dpi', 100))
    H = L.do_pdf(pv.hranice(kod).buffer(150)); P, z = pv.vyber(V, typ, H); P = pv.prekryvy(P); sk = np.arange(len(P)) if len(P) < 2500 else pv.puvodni(P); n = sk.max() + 1
    A = np.bincount(sk, shapely.area(np.array([p[2] for p in P], dtype=object)), minlength=n); K, G = {}, {}
    for g, p in zip(sk, P): K.setdefault(g, p[1]); G.setdefault(g, []).append(p[2])
    a1, a2 = (pv.delka_mrizky(V, P, sk, c.get('mrizka', []), c.get('mrizka_cary', ()), x) for x in (False, True)); m = A > 1.5
    for jm, l in (('vsechny  ', a1), ('bez pisma', a2)): print('  ', jm, np.histogram(l[m], b)[0].tolist(), 'navrzeno', int((m & (l >= .15)).sum()), 'plocha', round(A[m & (l >= .15)].sum()))
    F = np.nonzero(m & (a1 >= .15) & (a2 < .15))[0]; F = F[np.argsort(-A[F])]; print('   prekloupi', len(F), 'plocha', round(A[F].sum()), '; nejiste (.05 az .3 bez pisma)', int((m & (a2 >= .05) & (a2 < .3)).sum()))
    print('    ', ', '.join(f'{K[f]} {A[f]:.0f} {a1[f]:.2f}>{a2[f]:.2f}' for f in F[:60]))
    N = np.nonzero(m & (a2 >= .05) & (a2 < .3))[0]; print('     nejiste:', ', '.join(f'{K[f]} {A[f]:.0f} {a2[f]:.2f}' for f in N[:40]))
    for druh, idx in (('p', F[:48]), ('n', N[:24])):
        for f in idx:
            g = pv.sjednot(G[f]); q = g.representative_point(); r = max(22, min(90, .75 * max(g.bounds[2] - g.bounds[0], g.bounds[3] - g.bounds[1]))); zz = 150 / r; clip = (max(0, q.x - r), max(0, q.y - r), min(V.w, q.x + r), min(V.h, q.y + r)); im, off = V.obraz(clip, zz); im = np.ascontiguousarray(im)
            for h in pv.plochy(g): cv2.polylines(im, [np.round((np.asarray(h.exterior.coords) * zz - np.array(off)) * 16).astype(np.int32)], True, (0, 0, 255), 3, cv2.LINE_AA, 4)
            pl = np.full((330, 304, 3), 255, np.uint8); im = im[:300, :300]; pl[28:28 + im.shape[0], 2:2 + im.shape[1]] = im; cv2.putText(pl, f'{druh} {K[f]} {A[f]:.0f} {a1[f]:.2f}>{a2[f]:.2f}', (4, 20), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0) if druh == 'p' else (180, 0, 0), 1, cv2.LINE_AA); VY.append(pl)
if VY:
    os.makedirs('vystup/p', exist_ok=True); s = 8; VY += [np.full_like(VY[0], 255)] * (-len(VY) % s); cv2.imwrite(f'vystup/p/{kod}.jpg', np.vstack([np.hstack(VY[i:i + s]) for i in range(0, len(VY), s)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 82])

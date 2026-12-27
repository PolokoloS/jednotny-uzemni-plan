# okno vykresu s nalezenymi carami mrizky (modre videne, cervene nejiste), dosahem R (zlute) a rozhodnutim po vyplnich
import sys, os
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely
from shapely.geometry import Point, box
from PIL import Image
import plochy_vykres as pv, vykresy, json
kod = int(sys.argv[1]); c = pv.OBCE[kod]; v = pv.VYKRESY[kod]; z0 = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == kod); vykresy.stahni(z0 if z0.get('pdf') else z0['casti'][0], kod)
V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); L = pv.Vlicovani((v['casti'][0] if c.get('casti') else v)['transformace'], c.get('dpi', 100)); H = L.do_pdf(pv.hranice(kod).buffer(150)); os.makedirs('vystup/l', exist_ok=True)
pal = {h: k for k, h in pv.STD.items() if k not in pv.STEJNA_BARVA and (c.get('std') == '*' or k in (c.get('std') or '').split())} if c.get('std') else {}
pal.update(c.get('barvy', {})); vz = [(np.array(pv.rgb(h)), k) for h, k in pal.items()]; memo = {}
def typ(b, kr, s):
    if b not in memo: r = np.array(pv.rgb(b)); d, k = min(((int(np.abs(r - q).max()), k) for q, k in vz), key=lambda x: x[0]); memo[b] = k if d <= c.get('tol', 2) else None
    return memo[b]
P, zakl = pv.vyber(V, typ, H); P = pv.prekryvy(P)
if c.get('zkratky'): P = pv.podle_zkratek(V, P, c['zkratky'])
CH = []; M0 = pv.Mrizka
class M(M0):
    def __init__(s, *a): super().__init__(*a); s.U = a[1]; s.zak = a[2]; CH.append(s)
pv.Mrizka = M; X = pv.podle_mrizky(V, P, zakl, c['mrizka']); m = CH[0]
for n, a in enumerate([a for a in sys.argv[2:] if a.count(',') == 2]):
    x, y, r = map(float, a.split(',')); p = L.do_pdf(Point(x, y)); W = box(p.x - r, p.y - r, p.x + r, p.y + r); zz = 700 / (2 * r); im, off = V.obraz(W.bounds, zz); a1 = np.array(im, copy=True, order='C'); a2 = a1.copy(); f = lambda q: np.round((np.asarray(q) * zz - np.array(off)) * 16).astype(np.int32)
    for i, u in enumerate(m.U):
        if not u.intersects(W): continue
        if i in m.R:
            ov = a2.copy()
            for g in pv.plochy(m.R[i]): cv2.fillPoly(ov, [f(k.coords) for k in [g.exterior, *g.interiors]], (255, 255, 0), cv2.LINE_AA, 4)
            a2 = cv2.addWeighted(ov, .35, a2, .65, 0)
        for t in (0, 1):
            for d in (1, 0):
                for q, l in m.C.get((i, t, d), []):
                    for e, g in l: cv2.polylines(a2, [f([(e, q), (g, q)] if t == 0 else [(q, e), (q, g)])], False, (0, 0, 255) if d else (255, 0, 0), 2, cv2.LINE_AA, 4)
    print(f'okno {n} [{x:.0f}, {y:.0f}] D {m.D:.2f}')
    if '--cary' in sys.argv:
        for (i, t, d), C in m.C.items():
            for q, l in C:
                for e, g in l:
                    u = shapely.LineString([(e, q), (g, q)] if t == 0 else [(q, e), (q, g)])
                    if u.intersects(W): print(f'      CARA u {i} {next((k for s, k, h in P if m.U[i].contains(h.representative_point())), "?")} {"HV"[t]} druh {d} poloha {q:.1f} od {e:.1f} do {g:.1f}')
    TU = shapely.STRtree(m.U)
    for s, k, g in P:
        if g.intersects(W) and g.intersection(W).area > 25:
            i = next((i for i in TU.query(g.representative_point(), predicate='intersects')), -1); ch, vi, ne, za = m.dukaz(i, g); q = g.intersection(m.R[i]).area if i in m.R else 0
            no = pv.sjednot([h for s2, k2, h, st in X if st and h.intersects(g)]).intersection(g).area; e = shapely.get_coordinates(g)
            casti = [(round(x.area), *[round(t, 1) for t in m.dukaz(i, x)]) for x in pv.plochy(g.difference(m.R[i])) if x.area > 5 and x.intersects(W)] if i in m.R else []
            print(f'   {k} poradi {s} plocha {g.area:.0f} zakl {zakl[s]} chybi {ch:.1f} videt {vi:.1f} nejiste {ne:.1f} zakryte {za:.1f} R {q:.0f} -> navrh {100 * no / g.area:.0f} %, u {i}, box {[round(t) for t in g.bounds]} zbytky {casti[:6]}')
    for s, k, g, st in X:
        if '--kusy' in sys.argv and g.intersects(W) and (len(P) >= 2500 or g.area < 5000) and g.area > 6 and (sys.argv[-1] == '--kusy' or any(k == t for t in sys.argv[-1].split('+'))):
            i = next((i for i in TU.query(g.representative_point(), predicate='intersects')), -1); print(f'      KUS {k} {"NAVRH" if st else "stav "} plocha {g.area:.0f} dukaz {[round(float(t), 1) for t in m.dukaz(i, g)]} R {g.intersection(m.R[i]).area if i in m.R else 0:.0f} box {[round(t) for t in g.bounds]}')
    for s, k, g, st in X:
        if g.intersects(W):
            for h in pv.plochy(g): cv2.polylines(a1, [f(h.exterior.coords)], True, (0, 160, 0) if st else (160, 0, 160), 2, cv2.LINE_AA, 4)
    Image.fromarray(np.hstack([a1, np.zeros((a1.shape[0], 4, 3), np.uint8), a2])).save(f'vystup/l/{kod}_{n}.png')

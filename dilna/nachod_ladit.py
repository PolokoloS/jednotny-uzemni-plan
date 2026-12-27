import sys, json
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely
from shapely.geometry import Point
import plochy_vykres as pv, vykresy
z0 = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == 573868); vykresy.stahni(z0, 573868)
V = pv.Vykres('/tmp/jup-vykresy/573868.pdf'); L = pv.Vlicovani(pv.VYKRESY[573868]['transformace']); H = L.do_pdf(pv.hranice(573868).buffer(150))
body = [L.do_pdf(Point(*map(float, a.split(',')))) for a in sys.argv[1:]]
orig = pv.bez_srafy
def sled(V, s, g, zakl, bod=(), z=3.0, okno=11):
    r = orig(V, s, g, zakl, bod, z, okno); j = [i for i, p in enumerate(body) if g.contains(p)]
    if j:
        b = g.buffer(2).bounds; img, off = V.obraz(b, z); m = (pv.id_mapa([g.buffer(-.4)], img.shape[:2], z, off) >= 0).astype(np.float32); px = img.astype(np.int16); bila = ((np.abs(px - (255, 250, 250)) <= 5).all(2) & (m > 0)).astype(np.float32); n = int(okno * z)
        de, nu = (cv2.boxFilter(x, -1, (n, n), normalize=False, borderType=cv2.BORDER_CONSTANT) for x in (m, bila)); c, T = V.tmave(); q = c[T.query(g, predicate='intersects')]; F = [x for x in shapely.get_parts(shapely.polygonize([shapely.unary_union([g.boundary, *shapely.intersection(q, g)])])) if g.contains(x.representative_point())]
        for i in j:
            p = body[i]; y, x = int(p.y * z - off[1]), int(p.x * z - off[0]); f = next((k for k in F if k.contains(p)), None); hist = {}
            print(f'BOD {i} pdf [{p.x:.1f}, {p.y:.1f}] plocha {g.area:.0f} poradi {s} zakl {zakl[s]} podil bile {bila.sum() / m.sum():.3f} okno: de {de[y, x]:.0f} z {n * n} nu {nu[y, x]:.0f}; tvari {len(F)}, tvar bodu {f.area if f else 0:.0f} -> {[(k, round(h.area)) for k, h in r]}')
            u = img[max(0, y - 14):y + 15, max(0, x - 14):x + 15].reshape(-1, 3); w, cn = np.unique(u, axis=0, return_counts=True); o = np.argsort(-cn)[:7]; print('    barvy okoli', [('#%02x%02x%02x' % tuple(w[t]), int(cn[t])) for t in o])
    return r
pv.bez_srafy = sled; X = pv.nachod(V, H, pv.OBCE[573868]['bez_srafy'])
for i, p in enumerate(body): print('VYSL', i, [(k, s, round(g.area)) for k, s, g in X if g.contains(p)])

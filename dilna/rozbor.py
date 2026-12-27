# rozbor vykresu: barvy vyplni, zkratky v plochach, legenda (vzorek -> text), nahled listu
import sys, os, json, collections, re
sys.path.insert(0, 'scripts')
import numpy as np, shapely, pymupdf as fitz
from shapely.geometry import box
from shapely import STRtree
from PIL import Image
import plochy_vykres as pv
kod = int(sys.argv[1]); os.makedirs('vystup', exist_ok=True)
f = f'/tmp/jup-vykresy/{kod}.pdf'
V = pv.Vykres(f); L = [f'### {kod} list {V.w:.0f} x {V.h:.0f}, stran {len(V.doc)}, vyplni {len(V.vyplne)}, textu {len(V.texty)}, bilych car {len(V.bile)}, obrazku {len(V.p.get_image_info())}']
for im in sorted(V.p.get_image_info(), key=lambda i: -(i['bbox'][2] - i['bbox'][0]) * (i['bbox'][3] - i['bbox'][1]))[:3]: L.append(f"  obrazek {im['width']}x{im['height']} v {[round(x) for x in im['bbox']]}")
plocha = collections.Counter(); pocet = collections.Counter(); male = []
for s, b, kr, r, it in V.vyplne:
    a = max(0, r[2] - r[0]) * max(0, r[3] - r[1]); plocha[(b, round(kr, 2))] += a; pocet[(b, round(kr, 2))] += 1
    if 8 <= r[2] - r[0] <= 130 and 4 <= r[3] - r[1] <= 60: male.append((s, b, round(kr, 2), r))
# legenda: maly obdelnik a text vpravo od nej ve stejne vysce
T = V.texty; TB = [t[1].bounds for t in T]; leg = collections.OrderedDict()
for s, b, kr, r in male:
    cy = (r[1] + r[3]) / 2; kand = [(tb[0] - r[2], i) for i, tb in enumerate(TB) if -2 <= tb[0] - r[2] <= 160 and tb[1] - 3 <= cy <= tb[3] + 3 and len(T[i][0]) > 5]
    if kand:
        d, i = min(kand); t = T[i][0]
        if re.search(r'[a-zěščřžýáíéúů]{4}', t.lower()): leg.setdefault((b, kr, t[:90]), [0, r])[0] += 1
L.append('LEGENDA (barva, kryti, text)')
for (b, kr, t), (n, r) in sorted(leg.items(), key=lambda x: (round(x[1][1][0] / 40), x[1][1][1])): L.append(f'  {b} {kr} {n}x [{r[0]:.0f},{r[1]:.0f}] {t}')
# zkratky uvnitr ploch podle barvy (jen vetsi vyplne)
G, B = [], []
for s, b, kr, r, it in V.vyplne:
    if (r[2] - r[0]) * (r[3] - r[1]) < 60: continue
    g = pv.vypln(it)
    if g is not None and g.area > 30: G.append(g); B.append((b, round(kr, 2), s))
zk = collections.defaultdict(collections.Counter); skut = collections.Counter()
for g, (b, kr, s) in zip(G, B): skut[(b, kr)] += g.area
if G:
    tr = STRtree(G)
    for t, bb in T:
        if not re.match(r'^[A-ZČŘŠŽ][A-Za-z0-9.\-/]{0,9}$', t): continue
        j = [i for i in tr.query(bb, predicate='intersects') if G[i].intersection(bb).area > .6 * bb.area]
        if j: i = max(j, key=lambda i: B[i][2]); zk[B[i][:2]][t] += 1
L.append('BARVY (skutecna plocha v bodech, pocet, zkratky uvnitr)')
for (b, kr), a in skut.most_common(70): L.append(f'  {b} {kr} {a:10.0f} {pocet[(b, kr)]:6d}x  ' + ', '.join(f'{t}:{n}' for t, n in zk[(b, kr)].most_common(9)))
c = collections.Counter(t for t, _ in T if re.match(r'^[A-ZČŘŠŽ]{1,3}[a-z0-9.]{0,4}$', t)); L.append('ZKRATKY ' + ', '.join(f'{t}:{n}' for t, n in c.most_common(70)))
c = collections.Counter(w for w, *_ in V.bile); L.append('BILE CARY sirka: ' + ', '.join(f'{w}:{n}' for w, n in c.most_common(12)))
L.append('TEXTY S MERITKEM A NADPISY ' + ' | '.join(t for t, _ in T if re.search(r'LEGENDA|1\s?:\s?\d|HLAVN|VÝKRES', t))[:400])
open(f'vystup/{kod}.txt', 'w', encoding='utf-8').write('\n'.join(L)); print('\n'.join(L[:3]), flush=True)
z = min(2400 / max(V.w, V.h), 3); q = V.p.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False); Image.frombytes('RGB', (q.width, q.height), q.samples).save(f'vystup/{kod}.jpg', quality=62)

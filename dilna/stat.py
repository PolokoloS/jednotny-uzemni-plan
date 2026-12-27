# rozsah obsahu listu a styly car a vyplni v oknech (podily nahledu)
import sys, collections, math
sys.path.insert(0, 'scripts')
import numpy as np, shapely, pymupdf as fitz
from shapely.geometry import box
import plochy_vykres as pv
kod = int(sys.argv[1]); v = pv.VYKRESY[kod]; doc = fitz.open(f'/tmp/jup-vykresy/{kod}.pdf'); p = doc[0]
print(f'##### {kod} rotace', p.rotation, 'rect', p.rect, 'media', p.mediabox, 'crop', p.cropbox)
if p.rotation: p.remove_rotation()
L = pv.Vlicovani(v['transformace'], 100 * min(4, v['meritko'] / 5000) if v['meritko'] > 9000 else 100); H = pv.hranice(kod); b = H.buffer(120).bounds; q = L.do_pdf(box(*b)).bounds; hb = L.do_pdf(H).bounds
print('  obec v bodech listu', [round(t, 1) for t in hb], 'nahled', [round(t, 1) for t in q], 'po uprave rect', p.rect)
D = p.get_cdrawings(); X = np.array([d['rect'] for d in D if d['type'] in ('f', 'fs')]); print('  vyplni', len(X), 'rozsah', X.min(0).round(1).tolist(), X.max(0).round(1).tolist(), 'mimo list vlevo', int((X[:, 0] < -1).sum()), 'vpravo', int((X[:, 2] > p.rect.width + 1).sum()), 'nahore', int((X[:, 1] < -1).sum()), 'dole', int((X[:, 3] > p.rect.height + 1).sum()))
hx = lambda c: '#%02x%02x%02x' % tuple(round(t * 255) for t in c) if c and len(c) == 3 else str(c)
for f in sys.argv[2:]:
    f = [float(t) for t in f.split(',')]; r = tuple(f[:4]) if len(f) == 5 else (q[0] + f[0] * (q[2] - q[0]), q[1] + f[1] * (q[3] - q[1]), q[0] + f[2] * (q[2] - q[0]), q[1] + f[3] * (q[3] - q[1])); C = collections.Counter(); O = collections.defaultdict(collections.Counter); Fl = collections.Counter()
    for d in D:
        a = d['rect']
        if a[2] < r[0] or a[0] > r[2] or a[3] < r[1] or a[1] > r[3]: continue
        if d['type'] in ('f', 'fs') and d.get('fill'): Fl[hx(d['fill'])] += 1
        if d['type'] in ('s', 'fs') and d.get('color'):
            for i in d['items']:
                if i[0] == 'l' and r[0] <= (i[1][0] + i[2][0]) / 2 <= r[2] and r[1] <= (i[1][1] + i[2][1]) / 2 <= r[3]:
                    k = (hx(d['color']), round(d.get('width') or 0, 2), d.get('dashes') or '', 'uzavrena' if d.get('closePath') else '', len(d['items']) if len(d['items']) < 4 else '4+'); C[k] += 1; O[k][round(math.degrees(math.atan2(i[2][1] - i[1][1], i[2][0] - i[1][0])) / 15) * 15 % 180] += 1
    print('  okno', [round(t, 3) for t in f], [round(t, 1) for t in r], 'vyplne', Fl.most_common(12))
    for k, n in C.most_common(14): print('     ', k, n, 'smery', O[k].most_common(4))

# co je ve vykresu kolem bodu (souradnice PDF): vyplne a cary; a kde vsude je vytistena zkratka a jakou barvu ma vypln pod ni
import sys, json, collections
sys.path.insert(0, 'scripts')
import numpy as np, shapely
from shapely.geometry import Point, box
import plochy_vykres as pv, vykresy
kod = int(sys.argv[1]); z0 = next(x for x in json.load(open('data/vykresy_zdroje.json')) if x['obec'] == kod); vykresy.stahni(z0 if z0.get('pdf') else z0['casti'][0], kod)
V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); D = V.p.get_cdrawings(); print(kod, 'list', V.w, V.h, 'objektu', len(D)); hx = lambda c: '#%02x%02x%02x' % tuple(round(v * 255) for v in c) if c and len(c) == 3 else c
for a in sys.argv[2:]:
    if a.count(',') == 2:
        x, y, r = map(float, a.split(',')); W = box(x - r, y - r, x + r, y + r); print('BOD', x, y, r); n = 0; C = collections.Counter(); PR = {}
        for d in D:
            e = d['rect']
            if e[2] < x - r or e[0] > x + r or e[3] < y - r or e[1] > y + r: continue
            k = (d['type'], hx(d.get('fill')), hx(d.get('color')), round(d.get('width') or 0, 2), d.get('fill_opacity'), d.get('stroke_opacity'), d.get('layer') if isinstance(d.get('layer'), str) else None); C[k] += 1; PR.setdefault(k, []).append((d['seqno'], [round(t, 1) for t in e], len(d['items']), str(d['items'][:3])[:150]))
        for k, m in C.most_common(28): print('  ', m, k, PR[k][0][:3], PR[k][-1][:3] if m > 1 else '', PR[k][0][3] if m <= 3 else '')
        print('   texty', [(t, [round(v) for v in b.bounds]) for t, b in V.texty if b.intersects(W)][:20])
    else:
        G = [(s, h, g) for s, h, kr, q, it in V.vyplne for g in [pv.vypln(it)] if g is not None and g.area > 1] if 'G' not in globals() else G; T = shapely.STRtree([g[2] for g in G]) if 'T' not in globals() else T
        for t, b in V.texty:
            if t == a or t.startswith(a + ' '):
                j = sorted(T.query(b.centroid, predicate='intersects')); vl = sorted(T.query(box(b.bounds[0] - 60, b.bounds[1] - 2, b.bounds[0] - 2, b.bounds[3] + 2), predicate='intersects')); print('  ZKR', t, [round(v) for v in b.bounds], 'pod', G[j[-1]][1] if j else None, 'vlevo', [(G[i][1], [round(v) for v in G[i][2].bounds]) for i in vl[-3:]] if not j else '')

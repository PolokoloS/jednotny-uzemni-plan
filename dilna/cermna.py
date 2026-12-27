import sys
sys.path.insert(0, 'scripts')
import plochy_vykres as pv
from shapely.geometry import Point
kod = 573973; V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); pal = pv.OBCE[kod]['barvy']
print('##### K.6 a K.7')
for t, b in V.texty:
    if t in ('K.6', 'K.7'):
        c = b.centroid; print(' ', t, round(c.x, 1), round(c.y, 1))
        for s, h, kr, a, it in V.vyplne:
            if h in pal and pal[h] == 'LU':
                g = pv.vypln(it)
                if g is not None and g.distance(c) < 70 and g.area < 900: q = g.representative_point(); print('     LU', s, 'plocha', round(g.area, 1), 'bod', round(q.x, 2), round(q.y, 2), 'vzdal', round(g.distance(c), 1), 'rozmer', [round(x, 1) for x in g.bounds])

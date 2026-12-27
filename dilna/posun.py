# posun vyrezu A, B, C na listu Velke Jesenice: shodne vrcholy ve vyrezu a v hlavni mape, kontrola presnou hranici obce z RUIAN
import sys, json, urllib.request, urllib.parse
sys.path.insert(0, 'scripts')
import numpy as np, shapely, collections
from shapely.geometry import Polygon, box
from scipy.spatial import cKDTree
import plochy_vykres as pv
kod = 574562; V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); L = pv.Vlicovani(pv.VYKRESY[kod]['transformace'])
q = 'https://ags.cuzk.cz/arcgis/rest/services/RUIAN/Prohlizeci_sluzba_nad_daty_RUIAN/MapServer/12/query?' + urllib.parse.urlencode({'where': f'kod={kod}', 'outFields': 'kod', 'returnGeometry': 'true', 'outSR': 3857, 'f': 'json'})
R = json.loads(urllib.request.urlopen(urllib.request.Request(q, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()); H = L.do_pdf(shapely.make_valid(Polygon(max(R['features'][0]['geometry']['rings'], key=len)))); print('##### hranice', [round(t, 1) for t in H.bounds], 'list', V.w, V.h)
pal = pv.OBCE[kod]['barvy']; T = {}
def body(ram, vne=False):
    o = []
    for s, h, kr, a, it in V.vyplne:
        uv = ram[0] <= a[0] and a[2] <= ram[2] and ram[1] <= a[1] and a[3] <= ram[3]
        if h in pal and uv != vne:
            g = pv.vypln(it)
            if g is not None: o += [shapely.get_coordinates(x) for x in pv.plochy(g)]
    for d in V.p.get_cdrawings():
        a = d['rect']; uv = ram[0] <= a[0] and a[2] <= ram[2] and ram[1] <= a[1] and a[3] <= ram[3]
        if d['type'] == 's' and uv != vne: o.append(np.array([p for i in d['items'] if i[0] == 'l' for p in i[1:3]]).reshape(-1, 2))
    return np.unique(np.concatenate(o).round(2), axis=0)
for jm, ram, odhad in (('A', (10, 5, 950, 312), (2198, -242)), ('B', (10, 318, 460, 790), (1604, -547)), ('C', (3110, 850, 3556, 1340), (343, -649))):
    A, B = body(ram), body(ram, True); K = cKDTree(B); par = K.query_ball_point(A + odhad, 70); D = np.array([B[j] - A[i] for i, js in enumerate(par) for j in js]); print(jm, 'bodu ve vyrezu', len(A), 'dvojic', len(D))
    if len(D):
        c = collections.Counter(map(tuple, (D / .2).round().astype(int))); print('   nejcastejsi', [((k[0] * .2, k[1] * .2), n) for k, n in c.most_common(5)])
        (kx, ky), n = c.most_common(1)[0]; m = (np.abs(D - np.array([kx, ky]) * .2) < .25).all(1); d = D[m].mean(0); print('   posun', d.round(3).tolist(), 'shod', int(m.sum()))
        G = pv.sjednot([pv.vypln(it).buffer(0) for s, h, kr, a, it in V.vyplne if h in pal and ram[0] <= a[0] and a[2] <= ram[2] and ram[1] <= a[1] and a[3] <= ram[3] and pv.vypln(it) is not None]); g = shapely.transform(G, lambda x: x + d)
        print('   plocha vyrezu', round(g.area), 'mimo obec', round(g.difference(H.buffer(1)).area, 1), 'nad listem', round(g.difference(box(0, 0, V.w, V.h)).area), 'ramec vyplni', [round(t, 1) for t in G.bounds])
        U = pv.sjednot([box(0, 0, V.w, V.h), g]); T[jm] = g
print('chybi za listem', round(H.difference(box(0, 0, V.w, V.h)).area), 'po vyrezech zbyva', round(H.difference(pv.sjednot([box(0, 0, V.w, V.h), *T.values()]).buffer(.5)).area))

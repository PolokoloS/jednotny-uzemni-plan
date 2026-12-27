# rozdeleni hustoty mrizky: vsechny bile cary proti caram bez obrysu pismen
import sys, collections
sys.path.insert(0, 'scripts')
import numpy as np, shapely
import plochy_vykres as pv
for kod in map(int, sys.argv[1:]):
    c = pv.OBCE[kod]; V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); L = pv.Vlicovani(pv.VYKRESY[kod]['transformace'], c.get('dpi', 100)); H = L.do_pdf(pv.hranice(kod).buffer(150)); vz = [(np.array(pv.rgb(h)), k) for h, k in c['barvy'].items()]
    def typ(b, kr, s):
        r = np.array(pv.rgb(b)); d, k = min(((int(np.abs(r - q).max()), k) for q, k in vz), key=lambda x: x[0]); return k if d <= c.get('tol', 2) else None
    P, z = pv.vyber(V, typ, H); P = pv.prekryvy(P); sk = np.arange(len(P)) if len(P) < 2500 else pv.puvodni(P); A = np.bincount(sk, shapely.area(np.array([p[2] for p in P], dtype=object))); K = {}; [K.setdefault(g, p[1]) for g, p in zip(sk, P)]; G = {}; [G.setdefault(g, []).append(p[2]) for g, p in zip(sk, P)]
    b = [0, .005, .02, .05, .08, .1, .12, .15, .2, .3, .5, 1, 9]; print(f'##### {kod} {c["nazev"]} hranice {b[1:]}')
    for jm, bp in (('vsechny', False), ('bez pisma', True)):
        l = pv.delka_mrizky(V, P, sk, c.get('mrizka', []), c.get('mrizka_cary', ()), bp); m = A > 4; print('   ', jm, np.histogram(l[m], b)[0].tolist())
        if bp:
            for i in np.nonzero(m & (l > .004) & (l < .16))[0][:40]: q = pv.sjednot(G[i]).representative_point(); print('       ', K[i], 'plocha', round(A[i], 1), 'hustota', round(l[i], 3), 'bod', round(q.x), round(q.y))

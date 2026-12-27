# ladeni mrizky: vyrez v pixelech obrazku, vlevo original, uprostred doklady (cervena bila cara, modra barva bez cary), vpravo tridy
import sys, os
sys.path.insert(0, 'scripts')
import numpy as np, cv2
from PIL import Image
import plochy_vykres as pv
kod = int(sys.argv[1]); c = pv.OBCE[kod]; V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); L = pv.Vlicovani(pv.VYKRESY[kod]['transformace']); H = L.do_pdf(pv.hranice_presna(kod).buffer(3)); os.makedirs('vystup/l', exist_ok=True); ZAZ = {}
od, op = pv.doklady_site, pv.polygony
def doklady(a, K, lab, pal, sit): r = od(a, K, lab, pal, sit); ZAZ.update(a=a, plus=r[0], minus=r[1], lab=lab.copy(), pal=pal, sit=sit); return r
def polygony(f, *x, **y): ZAZ['f'] = f.copy(); return []
pv.doklady_site, pv.polygony = doklady, polygony
pv.z_rastru(V, c, L, H, H); a, pal = ZAZ['a'], ZAZ['pal'].astype(np.uint8); print('  sit', ZAZ['sit'])
for i, w in enumerate(sys.argv[2:]):
    x0, y0, x1, y1 = [int(t) for t in w.split(',')]; s = (slice(y0, y1), slice(x0, x1)); A = a[s]; m = (A * .35 + 160).astype(np.uint8); m[ZAZ['plus'][s] > 0] = (230, 0, 0); m[ZAZ['minus'][s] > 0] = (0, 0, 255)
    f = ZAZ['f'][s]; k = (f + 1) // 2; t = pal[k].copy(); yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]]; n = (f > 0) & (f % 2 == 0) & ((xx + yy) % 8 < 3); t[n] = 255; l = pal[ZAZ['lab'][s]]
    o = np.hstack([A, m, l, t]); Image.fromarray(cv2.resize(o, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_NEAREST)).save(f'vystup/l/{kod}_{i}.png')

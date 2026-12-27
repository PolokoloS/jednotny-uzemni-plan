# lezi mrizka navrhu na jedne siti pres cely list? perioda, faze a shoda po shlucich
import sys, collections
sys.path.insert(0, 'scripts')
import numpy as np, cv2
import plochy_vykres as pv
kod = int(sys.argv[1]); c = pv.OBCE[kod]; V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); L = pv.Vlicovani(pv.VYKRESY[kod]['transformace']); H = L.do_pdf(pv.hranice_presna(kod)); a, z = pv.mozaika(V)
b = H.bounds; o = (max(0, int(b[0] * z)), max(0, int(b[1] * z))); a = np.ascontiguousarray(a[o[1]:int(b[3] * z) + 1, o[0]:int(b[2] * z) + 1]); uv = pv.id_mapa([H], a.shape[:2], z, o) >= 0; p0 = c['perioda'] * z
mn = cv2.min(cv2.min(a[..., 0], a[..., 1]), a[..., 2]); mn[~uv] = 0
for jm, t in (('vodorovne', mn), ('svisle', np.ascontiguousarray(mn.T))):
    th = cv2.morphologyEx(t, cv2.MORPH_TOPHAT, np.ones((9, 1), np.uint8)); w = ((th >= 24) & (t >= 170)).astype(np.uint8); h = cv2.morphologyEx(cv2.morphologyEx(w, cv2.MORPH_CLOSE, np.ones((1, 5), np.uint8)), cv2.MORPH_OPEN, np.ones((1, int(1.6 * p0)), np.uint8))
    s = h.sum(1).astype(float); y = np.nonzero(s)[0]; q = s[y]; P = np.arange(p0 * .97, p0 * 1.03, .0005); r = np.array([abs((q * np.exp(2j * np.pi * y / u)).sum()) for u in P]) / q.sum(); j = r.argmax(); p = P[j]; f = np.angle((q * np.exp(2j * np.pi * y / p)).sum()) / (2 * np.pi) * p % p
    print(f'##### {kod} {jm}: px car {int(q.sum())}, perioda {p:.4f} (cekam {p0:.3f}), shoda {r[j]:.3f}, faze {f:.2f}')
    k = int(p0) | 1; n, cc, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(h, np.ones((k, k), np.uint8)), connectivity=8); yy, xx = np.nonzero(h); l = cc[yy, xx]; vel = np.bincount(l, minlength=n); vel[0] = 0
    for i in np.argsort(-vel)[:14]:
        if vel[i] < 200: break
        d = yy[l == i]; e = np.exp(2j * np.pi * d / p); m = e.mean(); print(f'   shluk {int(vel[i])} px, x {st[i,0]}-{st[i,0]+st[i,2]}, y {st[i,1]}-{st[i,1]+st[i,3]}: shoda {abs(m):.2f}, faze vuci siti {(np.angle(m)/(2*np.pi)*p - f + p/2) % p - p/2:+.2f} px')

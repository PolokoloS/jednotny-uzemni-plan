# nahled vykresu bez legendy v OBCE, vyrezy a rozbor obrazkovych vykresu
import sys, os, json, collections
sys.path.insert(0, 'scripts')
import numpy as np, cv2, shapely, pymupdf as fitz
from shapely.geometry import box
from PIL import Image
import plochy_vykres as pv
kod = int(sys.argv[1]); os.makedirs('vystup/v', exist_ok=True); v = pv.VYKRESY[kod]
doc = fitz.open(f'/tmp/jup-vykresy/{kod}.pdf'); p = doc[0]
if p.rotation: print('  rotace', p.rotation); p.remove_rotation()
DPI = 100 * min(4, v['meritko'] / 5000) if v['meritko'] > 9000 else 100
L = pv.Vlicovani(v['transformace'], DPI); H = pv.hranice(kod); b = H.buffer(120).bounds; z = 2300 / max(b[2] - b[0], b[3] - b[1]); w, h = (b[2] - b[0]) * z, (b[3] - b[1]) * z; q = L.do_pdf(box(*b)).bounds
def kus(f, sirka):
    if len(f) == 5: r = f[:4]
    else: r = (q[0] + f[0] * (q[2] - q[0]), q[1] + f[1] * (q[3] - q[1]), q[0] + f[2] * (q[2] - q[0]), q[1] + f[3] * (q[3] - q[1])); r = (max(r[0], 0), max(r[1], 0), min(r[2], p.rect.width), min(r[3], p.rect.height)); zz = sirka / (r[2] - r[0])
    pm = p.get_pixmap(matrix=fitz.Matrix(zz, zz), clip=fitz.Rect(*r), alpha=False); return np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[..., :3]
if '--nahled' in sys.argv: Image.fromarray(kus((0, 0, 1, 1), 2300 if w > h else int(w)).copy()).save(f'vystup/v/{kod}.jpg', quality=70)
V = json.load(open('dilna/vyrezy.json'))
for i, (k, *f, sirka) in enumerate(V):
    if k == kod: Image.fromarray(kus(f, sirka).copy()).save(f'vystup/v/{kod}_{i}.png')
inf = p.get_image_info(xrefs=True)
if '--obrazky' in sys.argv:
    print(f'##### {kod} list {p.rect}, obrazku {len(inf)}')
    for x in inf[:60]: print('  ', x['xref'], x['width'], x['height'], [round(t, 2) for t in x['bbox']], 'zoom %.4f' % (x['width'] / max(1e-6, x['bbox'][2] - x['bbox'][0])), x.get('cs-name'), x['bpc'], 'maska', x.get('has-mask'), [round(t, 3) for t in x['transform']])
if '--sit' in sys.argv:
    x = max(inf, key=lambda x: x['width'] * x['height']); pix = fitz.Pixmap(doc, x['xref']); pix = fitz.Pixmap(fitz.csRGB, pix) if pix.n != 3 else pix; a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3]
    zz = pix.width / p.rect.width; m = pv.id_mapa([L.do_pdf(H)], a.shape[:2], zz) >= 0; w = ((a >= 238).all(2) & m).astype(np.uint8); tl = cv2.dilate(cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), np.ones((5, 5), np.uint8)); w &= 1 - np.minimum(tl, 1)
    for jm, jadro, osa in (('svisle', np.ones((40, 1), np.uint8), 0), ('vodorovne', np.ones((1, 40), np.uint8), 1)):
        s = cv2.morphologyEx(w, cv2.MORPH_OPEN, jadro).sum(osa).astype(float); n = np.nonzero(s)[0]; q1 = s[n]; P = np.arange(8, 60, .01); r = np.array([abs((q1 * np.exp(2j * np.pi * n / t)).sum()) for t in P]) / q1.sum(); j = np.argsort(-r)[:400]; videt = []
        for t in j:
            if all(abs(P[t] - u) > .3 for u, _ in videt): videt.append((round(P[t], 2), round(r[t], 3)))
        print(f'  sit {kod} {jm}: bilych {int(q1.sum())}, periody', videt[:8], 'zoom %.4f' % zz)

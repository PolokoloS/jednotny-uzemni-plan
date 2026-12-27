# vyrezy legend a presnost barev u vykresu, ktere jsou v PDF jen jako obrazek
import sys, os, collections
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'dilna')
import numpy as np, pymupdf as fitz
from PIL import Image
from obce import ZDROJE
import vykresy
os.makedirs('vystup/leg', exist_ok=True)
L = {573981: [(.815, .02, 1, .45)], 573388: [(.655, .055, .985, .475)], 574422: [(.72, .03, 1, .34)], 573884: [(.56, .04, 1, .35)], 574066: [(.6, .13, 1, .43)], 574651: [(.07, .045, .34, .27)],
     574635: [(0, .67, .17, 1)], 574210: [(.82, .67, 1, .89)], 574236: [(.68, .51, .92, .78)], 574562: [(.655, .68, .97, .98)], 574465: [(.765, .33, .865, .65)], 574481: [(.015, .7, .245, .985)]}
for x in ZDROJE: vykresy.stahni(x, x['obec'])
for k, rs in L.items():
    d = fitz.open(f'/tmp/jup-vykresy/{k}.pdf'); p = d[0]; w, h = p.rect.width, p.rect.height
    for i, (a, b, c, e) in enumerate(rs):
        r = fitz.Rect(a * w, b * h, c * w, e * h); z = min(1500 / r.height, 1500 / r.width); q = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=r, alpha=False); Image.frombytes('RGB', (q.width, q.height), q.samples).save(f'vystup/leg/{k}_{i}.png', optimize=True)
    for im in p.get_images(full=True)[:3]:
        o = d.extract_image(im[0]); print('OBR', k, im[:9], o['ext'], len(o['image']))
for k in (573884, 574066, 574651, 574635):
    d = fitz.open(f'/tmp/jup-vykresy/{k}.pdf'); p = d[0]; ims = p.get_image_info(xrefs=True); im = max(ims, key=lambda i: i['width'] * i['height']); pix = fitz.Pixmap(d, im['xref']); a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3]
    v = a[::2, ::2].reshape(-1, 3).astype(np.uint32); c = collections.Counter((v[:, 0] << 16 | v[:, 1] << 8 | v[:, 2]).tolist()); n = len(v)
    print('BARVY', k, 'obrazku', len(ims), pix.width, pix.height, 'ruznych', len(c), ' '.join(f'#{b:06x}:{100 * m / n:.2f}' for b, m in c.most_common(45)))
    # detail pro oko: kus vesnice 1:1
    q = p.get_pixmap(matrix=fitz.Matrix(300 / 72, 300 / 72), clip=fitz.Rect(p.rect.width * .42, p.rect.height * .5, p.rect.width * .42 + 260, p.rect.height * .5 + 200), alpha=False); Image.frombytes('RGB', (q.width, q.height), q.samples).save(f'vystup/leg/{k}_detail.png')

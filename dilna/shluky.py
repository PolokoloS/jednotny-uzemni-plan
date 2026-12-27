# male shluky navrhu: vyrez obrazku s podilem bile na carach site
import sys, os
sys.path.insert(0, 'scripts')
import numpy as np, cv2
from PIL import Image, ImageDraw
import plochy_vykres as pv
kod = int(sys.argv[1]); c = pv.OBCE[kod]; V = pv.Vykres(f'/tmp/jup-vykresy/{kod}.pdf'); L = pv.Vlicovani(pv.VYKRESY[kod]['transformace']); H = L.do_pdf(pv.hranice_presna(kod).buffer(3)); os.makedirs('vystup/l', exist_ok=True)
pv.z_rastru(V, c, L, H, H); a, z = pv.mozaika(V); S = sorted([s for s in pv.SHLUKY if s[1] < 14 and s[1] > .8], key=lambda s: s[2]); print(f'##### {kod} shluku {len(pv.SHLUKY)}, malych {len(S)}')
print('  velke s malym podilem', [(s[0], round(s[1], 1), round(s[2], 2)) for s in pv.SHLUKY if s[1] >= 14 and s[2] < .75])
S = S[:: max(1, len(S) // 119)][:120]; o = Image.new('RGB', (12 * 152, 10 * 168), 'white'); dr = ImageDraw.Draw(o)
for i, (k, vel, pod, x, y, w, h, off) in enumerate(S):
    cx, cy = off[0] + x + w // 2, off[1] + y + h // 2; q = np.full((150, 150, 3), 255, np.uint8); t = a[max(0, cy - 75):cy + 75, max(0, cx - 75):cx + 75]; q[:t.shape[0], :t.shape[1]] = t; cv2.rectangle(q, (75 - w // 2, 75 - h // 2), (75 + w // 2, 75 + h // 2), (0, 0, 255), 1)
    o.paste(Image.fromarray(q), ((i % 12) * 152, (i // 12) * 168 + 14)); dr.text(((i % 12) * 152 + 2, (i // 12) * 168 + 1), f'{k} {vel:.1f} {pod:.2f}', fill='black')
o.save(f'vystup/l/{kod}_shluky.jpg', quality=70)

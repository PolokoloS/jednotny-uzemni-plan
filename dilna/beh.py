import json, os, subprocess, sys, time, shutil
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'dilna'); sys.path.insert(0, 'scripts')
from obce import ZDROJE
import vykresy
shutil.rmtree('vystup', ignore_errors=True); os.makedirs('vystup')
f = 'data/vykresy_zdroje.json'; z = json.load(open(f, encoding='utf-8')); mam = {x['obec'] for x in z}
radky = open(f, encoding='utf-8').read()
z += [x for x in ZDROJE if x['obec'] not in mam]; json.dump(z, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for x in ZDROJE: vykresy.stahni(x, x['obec'])
def jedna(x):
    t = time.time(); o = [f"##### {x['obec']} {x['nazev']}"]
    for p in (['python', 'dilna/rozbor.py', str(x['obec'])], ['python', '-u', 'scripts/vykresy.py', '--obec', str(x['obec'])]):
        r = subprocess.run(p, capture_output=True, text=True); o += [r.stdout[-3500:], r.stderr[-1500:]]
    return '\n'.join(o) + f'\n   celkem {time.time() - t:.0f} s'
with ThreadPoolExecutor(4) as p:
    for r in p.map(jedna, ZDROJE): print(r, flush=True)
m = {v['obec']: v for v in json.load(open('data/vykresy.json', encoding='utf-8'))}
for x in ZDROJE:
    v = m.get(x['obec']); print('VYSLEDEK', x['obec'], x['nazev'], {k: v.get(k) for k in ('prijato', 'iou', 'meritko', 'otoceni', 'oken', 'vyrazeno_oken', 'chyba_max_m', 'chyba_rms_m', 'pokryti', 'dlazdic', 'kb', 'chyba')} if v else 'CHYBI')

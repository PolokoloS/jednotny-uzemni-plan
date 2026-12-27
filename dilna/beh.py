import subprocess, sys, time, shutil, json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'dilna'); sys.path.insert(0, 'scripts')
from obce import ZDROJE
import vykresy
KODY = [int(k) for k in open('dilna/kody.txt').read().split()]; NAHLED = [x.split() for x in open('dilna/nahledy.txt').read().strip().splitlines()]
shutil.rmtree("vystup", ignore_errors=True); __import__("os").makedirs("vystup/js", exist_ok=True); [shutil.copy(p, "vystup/js") for p in __import__("glob").glob("dilna/js_hotove/*.json")]
for x in ZDROJE:
    if x['obec'] in KODY or str(x['obec']) in [n[0] for n in NAHLED] or str(x['obec']) in open('dilna/prikazy.txt').read(): vykresy.stahni(x, x['obec'])
r = subprocess.run(['python', 'scripts/js_hranice.py'], capture_output=True, text=True); print('hranice:', r.stdout[-300:], r.stderr[-500:], flush=True)
def spust(a):
    t = time.time(); r = subprocess.run(['python', '-u', *a], capture_output=True, text=True); return f'##### {r.stdout[-7000:]}\n{r.stderr[-1800:]}\n   celkem {time.time() - t:.0f} s'
with ThreadPoolExecutor(int(open("dilna/soubezne.txt").read()) if __import__("os").path.exists("dilna/soubezne.txt") else 2) as p:
    for r in p.map(spust, [['dilna/plochy.py', str(k), '--detaily'] for k in KODY] + [['dilna/nahled.py', *n] for n in NAHLED] + [x.split() for x in open('dilna/prikazy.txt').read().strip().splitlines()]): print(r, flush=True)

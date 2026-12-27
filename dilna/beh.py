import subprocess, sys, time, shutil
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'dilna'); sys.path.insert(0, 'scripts')
from obce import ZDROJE
import vykresy
KODY = [int(k) for k in open('dilna/kody.txt').read().split()]
shutil.rmtree('vystup', ignore_errors=True)
for x in ZDROJE:
    if x['obec'] in KODY: vykresy.stahni(x, x['obec'])
def jedna(k):
    t = time.time(); r = subprocess.run(['python', '-u', 'dilna/plochy.py', str(k), '--mrizka'], capture_output=True, text=True); return f'##### {r.stdout[-6000:]}\n{r.stderr[-1800:]}\n   celkem {time.time() - t:.0f} s'
with ThreadPoolExecutor(3) as p:
    for r in p.map(jedna, KODY): print(r, flush=True)

# hledani v textu PDF: adresa a vzory
import sys, re, os
sys.path.insert(0, 'scripts')
import pymupdf as fitz, vykresy
d = fitz.open(stream=vykresy.get(sys.argv[1], raw=True, timeout=300), filetype='pdf'); print('stran', len(d))
for i, p in enumerate(d):
    t = p.get_text()
    for v in sys.argv[2:]:
        for m in list(re.finditer(v, t))[:6]: print(f'  s. {i + 1} {v}:', re.sub(r'\s+', ' ', t[max(0, m.start() - 90):m.end() + 190]))

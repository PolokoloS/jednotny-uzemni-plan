#!/usr/bin/env python3
"""Přesné hranice obcí s plochami ze souboru (data/js): data/js_hranice.json.

Mapa jimi ořezává plochy a karta podle nich pozná obec, i když katastr ČÚZK neodpovídá (dist/js/hranice.json).
Polygony obcí z RÚIAN ve Web Mercatoru se stejným zjednodušením, s jakým si je appka jinak bere z ČÚZK (fetchObecRings, `presne`).
Formát: {"krok": 1, "o": {"kod": {"n": název, "ok": kód okresu, "g": [[x0, y0, dx1, dy1, ...], ...prstence]}}}
Prstence jsou kódované jako v data/js: první bod celý, další jako přírůstky, uzavírací bod se nepíše.
Spuštění po přidání obce do data/js: python scripts/js_hranice.py
"""
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUIAN = 'https://ags.cuzk.cz/arcgis/rest/services/RUIAN/Prohlizeci_sluzba_nad_daty_RUIAN/MapServer/12/query'


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (hranice obci; Jednotny uzemni plan)'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode('utf-8'))


def main():
    kody = sorted(int(f[:-5]) for f in os.listdir(os.path.join(ROOT, 'data', 'js')) if f.endswith('.json'))
    q = (f"{RUIAN}?where={urllib.parse.quote('kod IN (' + ','.join(map(str, kody)) + ')')}&outFields=kod,nazev,okres&returnGeometry=true"
         f"&outSR=3857&maxAllowableOffset=3&geometryPrecision=0&f=json")
    out = {}
    for f in get(q)['features']:
        a = f['attributes']
        o = out.setdefault(str(a['kod']), {'n': a['nazev'], 'ok': int(a['okres']), 'g': []})
        for ring in (f.get('geometry') or {}).get('rings', []):
            pts = [(round(x), round(y)) for x, y in ring]
            if pts[0] == pts[-1]:
                pts.pop()
            enc = [*pts[0]]
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                enc += [x1 - x0, y1 - y0]
            o['g'].append(enc)
    chybi = [k for k in kody if not out.get(str(k), {}).get('g')]
    if chybi:
        sys.exit(f'RÚIAN nevrátil hranici obcí {chybi}, soubor zůstává beze změny.')
    path = os.path.join(ROOT, 'data', 'js_hranice.json')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump({'krok': 1, 'zdroj': 'RÚIAN, ČÚZK; zjednodušeno na 3 m', 'o': dict(sorted(out.items()))}, fh, ensure_ascii=False, separators=(',', ':'))
    print(f'{path}: {os.path.getsize(path) / 1024:.0f} KB, obcí {len(out)}')


if __name__ == '__main__':
    main()

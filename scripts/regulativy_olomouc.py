#!/usr/bin/env python3
"""Regulativy ÚP Olomouc pro kartu pozemku: strany textové části a výklad označení z tabulky ploch.

Data služby města (Plochy_UP_OL) nesou u každé plochy max. výšku zástavby, max. zastavěnost, strukturu zástavby
a min. podíl zeleně ve formě označení (7/10, 40%, Bn, PV, SV01…). Jejich význam určuje část šestá, oddíl III.
textové části a hodnoty pro konkrétní plochy Příloha č. 1 (Tabulka ploch). Skript z PDF úplného znění vypíše:
 - strany oddílu III. pro výšku, zastavěnost, strukturu a zeleň (tištěná čísla stran),
 - výklad zvláštních označení výšky (SV01…, PV, Prp) a dalších označení,
 - stranu Přílohy č. 1 pro každý kód plochy,
a zapíše data/regulativy/500496.json. Ručně vytěžené využití ploch podle typu (klíč typy: předpona kódu plochy,
nazev, vyuziti, smi) z existujícího souboru převezme.

Spuštění: python scripts/regulativy_olomouc.py <PDF textové části úplného znění>
"""
import json, os, re, sys

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_URL = 'https://uzemniplanovani.gov.cz/o/rest/ais/documents/0fabe083-7f94-4412-b8a8-4cbee50104ab/download/500496_UZ10_text.pdf'


def main():
    doc = pymupdf.open(sys.argv[1])
    pages = [' '.join(p.get_text().split()) for p in doc]
    # tištěné číslo strany: v záhlaví „▌ 63 2026“ (liché) nebo „2026 64 ▌“ (sudé)
    def printed(i):
        m = re.search(r'(?:▌\s*(\d{1,3})\s*2026)|(?:2026\s*(\d{1,3})\s*▌)', pages[i][:200])
        return int(m.group(1) or m.group(2)) if m else None
    start_pril = next(i for i, t in enumerate(pages) if 'PŘÍLOHA Č. 1 (TABULKA PLOCH)' in t[:200])
    def first(pat, lo=0, hi=None):
        for i in range(lo, hi or start_pril):
            if re.search(pat, pages[i]):
                return i
        raise SystemExit('nenalezeno: ' + pat)
    i_vys = first(r'PODMÍNKY PROSTOROVÉHO USPOŘÁDÁNÍ A ZPŘESNĚNÍ PODMÍNEK VYUŽITÍ Maximální výška zástavby')
    i_zast = first(r'Maximální zastavěnost Maximální zastavěnost je', i_vys)
    i_str = first(r'Struktura zástavby Struktura zástavby je', i_vys)
    i_zel = first(r'Minimální podíl zeleně Minimální podíl zeleně je', i_vys)
    strany = {'vyska': f'{printed(i_vys)}–{printed(i_zast)}', 'zastavitelnost': str(printed(i_zast)),
              'struktura': str(printed(i_str)), 'zelen': str(printed(i_zel))}
    # výklad označení výšky: „SV01 Stanovuje hodnotu maximální výšku zástavby: 20/24 m. Dále platí: … SV04 …“
    vys_txt = ' '.join(pages[i_vys:i_zast + 1])
    vys_txt = vys_txt[:vys_txt.find('Maximální zastavěnost Maximální zastavěnost je')]
    kody_v = {}
    for m in re.finditer(r'\b(SV\d{2})\s+(Stanovuje hodnotu maximální výšk[uy] zástavby:\s*.+?)(?=\s+(?:SV\d{2}\s+Stanovuje|ÚP OLOMOUC|f\)\s+na rozhraní|$))', vys_txt):
        kody_v[m.group(1)] = re.sub(r'\s*(2026\s*)?▌.*$', '', m.group(2)).strip()
    kody_v['PV'] = 'výška stavby nepřekročí převažující výšku stávající zástavby v ploše'
    kody_v['Prp'] = 'výšku určují prvky regulačního plánu (výkres I/04)'
    # Příloha č. 1: kód plochy -> tištěná strana přílohy
    priloha = {}
    for i in range(start_pril, len(pages)):
        p = printed(i)
        for kod in re.findall(r'\b([A-Z]{1,3}\.\d{2}-\d{3})\b', pages[i]):
            priloha.setdefault(kod, p)
    out = {
        'obec': 500496,
        'verze': 'Územní plán Olomouc, úplné znění po souboru změn č. X/2A (účinné od 16. 7. 2026)',
        'pdf': PDF_URL, 'strany': strany,
        'pdfPosun': (i_vys + 1) - printed(i_vys),               # PDF strana = tištěná + posun (výroková část)
        'prilohaPosun': (start_pril + 1) - (printed(start_pril) or 1),
        'vyskaKody': kody_v,
        'zastKody': {'E%': 'stávající zastavěnost v ploše se nemění', 'Z%': 'rekreace: na pozemku od 400 m² budovy do 40 m² zastavěné plochy, na menším do 10 % pozemku',
                     'U%': 'rekreace: na pozemku od 400 m² budovy do 25 m² zastavěné plochy, na menším do 6 % pozemku', 'Prp': 'zastavěnost určují prvky regulačního plánu (výkres I/04)'},
        'strukturaKody': {'Be': 'stávající blokový typ zástavby', 'Se': 'stávající sídlištní typ zástavby', 'Bn': 'navrhovaný blokový typ zástavby',
                          'Vn': 'navrhovaný vilový typ zástavby (domy solitérně, se stavebními mezerami)', 'b': 'blokový typ', 'Prp': 'strukturu určují prvky regulačního plánu (výkres I/04)'},
        'zelenKody': {'e%': 'stávající podíl zeleně v ploše se nemění', 'Prp': 'podíl zeleně určují prvky regulačního plánu (výkres I/04)'},
        'priloha': priloha,
    }
    os.makedirs(os.path.join(ROOT, 'data', 'regulativy'), exist_ok=True)
    fn = os.path.join(ROOT, 'data', 'regulativy', '500496.json')
    # využití ploch podle typu (typy[předpona kódu plochy]: nazev, vyuziti, smi) je vytěžené ručně, generátor ho převezme
    if os.path.exists(fn):
        old = json.load(open(fn, encoding='utf-8'))
        if old.get('typy'):
            out['typy'] = old['typy']
    json.dump(out, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(strany, len(kody_v), 'kódů výšky,', len(priloha), 'ploch v příloze', out['pdfPosun'], out['prilohaPosun'], os.path.getsize(fn) // 1024, 'kB')


if __name__ == '__main__':
    main()

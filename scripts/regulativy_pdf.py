#!/usr/bin/env python3
"""Podklad pro ruční vytěžení regulativů z textové části územního plánu (PDF).

Stáhne PDF (nebo vezme místní soubor) do výstupní složky, vypíše text po stranách s tištěným číslem strany a seznam
řádků s číselnými podmínkami (zastavitelnost, výška a podlaží, výměra pozemku, zeleň) i s nadpisem plochy, pod kterým
stojí. Slouží jako podklad pro ruční zápis data/regulativy/<kód obce>.json. Každou hodnotu je třeba ověřit v PDF.

Spuštění: python -P -E -X utf8 scripts/regulativy_pdf.py <URL nebo soubor PDF> <výstupní složka>
Výstup ve složce: textova_cast.pdf, text.txt (stránky oddělené „===== PDF n | s. m“), kandidati.txt.
Strana PDF = tištěná strana + posun (vypíše se na konci, do JSON jako pdfPosun).
"""
import collections
import os
import re
import sys
import urllib.request

import pymupdf

UA = {'User-Agent': 'Mozilla/5.0'}
PAT = {
    'zastavitelnost': r'zastavitelnost|zastavěnost|koeficient\w* zastav|\bKZP\b|intenzit\w* (využití|zastav)|zastavěn\w* ploch',
    'výška': r'výšk|podlaž|\bN\.?P\.?\b|podkrov|hladin',
    'výměra': r'(výměr|velikost)\w*[^.;\n]{0,40}pozem|pozem\w*[^.;\n]{0,30}(výměr|velikost)',
    'zeleň': r'zeleň|zelen[ěiýá]|vsak|\bKZ\b|biologick|nezpevněn',
}
NUM = re.compile(r'\d')
# nadpis plochy: „Plochy bydlení – v rodinných domech (BI)“, „BV – plochy bydlení venkovského“, „BR2 - Niva II, Brtnice (…):“
HEAD = re.compile(r'\(([A-ZÁ-Ž][A-Za-zÁ-ž.\-]{0,6}\d?)\)\s*:?\s*$|^\s*([A-ZÁ-Ž]{1,4}\d{0,2}(?:\.\d+)?)\s*[-–]\s*\S.{2,80}$|^\s*PLOCHY\s+[A-ZÁ-Ž ,–-]{4,}')


def printed_numbers(lines):
    """Kandidáti na tištěné číslo strany z prvních a posledních řádků stránky."""
    out = []
    for ln in lines[:3] + lines[-3:]:
        s = ln.strip()
        m = (re.fullmatch(r'[-–]?\s*(\d{1,3})\s*[-–]?', s)
             or re.fullmatch(r'(?:strana|str\.|s\.)\s*(\d{1,3})(?:\s*(?:/|z)\s*\d{1,3})?', s, re.I)
             or re.fullmatch(r'(\d{1,3})\s*(?:/|z)\s*\d{1,3}', s))
        if m:
            out.append(int(m.group(1)))
    return out


def main():
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    pdf = src
    if re.match(r'https?://', src):
        pdf = os.path.join(out, 'textova_cast.pdf')
        req = urllib.request.Request(src, headers=UA)
        with urllib.request.urlopen(req, timeout=300) as r, open(pdf, 'wb') as f:
            f.write(r.read())
    doc = pymupdf.open(pdf)
    pages = [p.get_text() for p in doc]
    offs = collections.Counter()
    for i, t in enumerate(pages):
        for n in printed_numbers([l for l in t.splitlines() if l.strip()]):
            offs[(i + 1) - n] += 1
    posun = offs.most_common(1)[0][0] if offs else 0
    with open(os.path.join(out, 'text.txt'), 'w', encoding='utf-8') as f:
        for i, t in enumerate(pages):
            f.write(f'\n===== PDF {i + 1} | s. {i + 1 - posun}\n{t}')
    kand, head = [], ''
    for i, t in enumerate(pages):
        # zalomené řádky jedné věty spojit (nový řádek bez interpunkce před ním a s malým písmenem nebo číslem za ním)
        flow = re.sub(r'(?<![.:;!?])\n(?=\s*[a-zá-ž0-9(–-])', ' ', t)
        for ln in flow.splitlines():
            s = ' '.join(ln.split())
            if not s:
                continue
            if HEAD.search(s) and len(s) < 140:
                head = s
            cats = [k for k, rx in PAT.items() if re.search(rx, s, re.I)]
            if cats and NUM.search(s):
                kand.append(f's. {i + 1 - posun} (PDF {i + 1}) [{",".join(cats)}] {head[:70]} :: {s}')
    with open(os.path.join(out, 'kandidati.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(kand) + '\n')
    chars = sum(len(t) for t in pages)
    print(f'{len(pages)} stran, posun {posun} (PDF = tištěná + {posun}, jistota {offs[posun]}/{len(pages)}), '
          f'{chars // max(1, len(pages))} znaků na stranu, {len(kand)} kandidátů'
          + ('  POZOR: málo textu, nejspíš sken' if chars < 300 * len(pages) else ''))


if __name__ == '__main__':
    main()

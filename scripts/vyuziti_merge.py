#!/usr/bin/env python3
"""Vloží využití ploch (vyuziti, smi) z ručního vytěžení do data/regulativy/<kód>.json.

Vstup ve složce vytěžení: <složka>/<kód>/vyuziti.json (formát a pravidla verdiktů v docs/regulativy/regulativy.md,
Krok 6) a <složka>/<kód>/text.txt ze scripts/regulativy_pdf.py (stránky „===== PDF n | s. m“, m = tištěné číslo).

Existující řádky souboru obce nepřeformátovává: u typu, který soubor zná, vloží klíče vyuziti a smi před
uzavírací závorku typu; typy ze seznamu bezPodminek, které v typy chybí, připíše na konec typy
(s prázdnými regulativy). Před zápisem zkontroluje tvar, strany (tištěná čísla z text.txt) a pokrytí kódů.
Bez --write jen zkontroluje a vypíše, co by vložil.

Spuštění: python -I scripts/vyuziti_merge.py <repo> <složka vytěžení> <kód> [--bez K1,K2] [--write]
  --bez: kódy, pro které plán podmínky využití nestanoví (zůstanou jen v bezPodminek)
"""
import json, re, sys

KAT = ['hlavni', 'pripustne', 'podminene', 'nepripustne']
# důvod verdiktu Ano nesmí mít limit ani podmínku (Krok 6 v regulativy.md), pak je to Za podmínek
LIMIT = re.compile(r'\d\s?m²|\bNP\b|\bpodlaž|podmíněn|pokud|\bjen (do|v|ve|při|když|stávající|místní|lokální|slučiteln|podmíněně)', re.I)
LIT = re.compile(r'-?\d+(\.\d+)?([eE][+-]?\d+)?|true|false|null')


def ws(s, i):
    while s[i] in ' \t\r\n':
        i += 1
    return i


def str_end(s, i):
    i += 1
    while True:
        c = s[i]
        if c == '\\':
            i += 2
            continue
        if c == '"':
            return i + 1
        i += 1


def val_end(s, i):
    c = s[i]
    if c == '"':
        return str_end(s, i)
    if c in '{[':
        d = 0
        while True:
            c = s[i]
            if c == '"':
                i = str_end(s, i)
                continue
            if c in '{[':
                d += 1
            elif c in '}]':
                d -= 1
                if d == 0:
                    return i + 1
            i += 1
    return LIT.match(s, i).end()


def members(s, i):
    """Členy objektu začínajícího na s[i] == '{': [(klíč, začátek hodnoty, konec hodnoty)], index '}'."""
    out = []
    i += 1
    while True:
        i = ws(s, i)
        if s[i] == '}':
            return out, i
        ke = str_end(s, i)
        k = json.loads(s[i:ke])
        i = ws(s, ke)
        assert s[i] == ':'
        i = ws(s, i + 1)
        ve = val_end(s, i)
        out.append((k, i, ve))
        i = ws(s, ve)
        if s[i] == ',':
            i += 1


c = lambda v: json.dumps(v, ensure_ascii=False)


def vy_txt(T):
    sub = ',\n'.join(f'    {c(k)}: {c(T["vyuziti"][k])}' for k in KAT)
    smi = ',\n'.join('    ' + c(x) for x in T['smi'])
    return f'   "vyuziti": {{\n{sub}}},\n   "smi": [\n{smi}]'


def pages_of(path):
    t = open(path, encoding='utf-8').read()
    return {m.group(1) for m in re.finditer(r'^===== PDF \d+ \| s\. ?(\S*)', t, re.M)}


def check(V, want, pages):
    errs, warns = [], []
    typy = V.get('typy') or {}
    for k in want:
        if k not in typy:
            errs.append(f'chybí kód {k}')
    for k, T in typy.items():
        vy, smi = T.get('vyuziti'), T.get('smi')
        if not isinstance(vy, dict) or sorted(vy) != sorted(KAT):
            errs.append(f'{k}: klíče vyuziti {list(vy or {})}')
        else:
            for cat in KAT:
                for it in vy[cat]:
                    if not (isinstance(it, list) and len(it) == 2 and all(isinstance(x, str) for x in it) and it[0].strip()):
                        errs.append(f'{k}.{cat}: položka {it!r:.80}')
                        continue
                    if it[1] not in pages:
                        errs.append(f'{k}.{cat}: strana {it[1]} v textu není')
                    if len(it[0]) > 320:
                        warns.append(f'{k}.{cat}: {len(it[0])} znaků')
                    if re.search(r'\s[–—]\s|\s-\s', it[0]):
                        warns.append(f'{k}.{cat}: pomlčka: {it[0][:90]}')
            if not vy['hlavni'] and not vy['pripustne']:
                warns.append(f'{k}: bez hlavního i přípustného využití')
        if not (isinstance(smi, list) and len(smi) == 5):
            errs.append(f'{k}: smi má {len(smi) if isinstance(smi, list) else smi!r} položek')
            continue
        for n, s in enumerate(smi):
            if not (isinstance(s, list) and len(s) == 3 and s[0] in (0, 1, 2) and isinstance(s[1], str) and isinstance(s[2], str)):
                errs.append(f'{k}.smi[{n}]: {s!r:.80}')
                continue
            if not all(p in pages for p in re.split(r'\s*[–,]\s*', s[2])):
                errs.append(f'{k}.smi[{n}]: strana {s[2]} v textu není')
            if s[0] == 2 and LIMIT.search(s[1]):
                errs.append(f'{k}.smi[{n}]: Ano s limitem nebo podmínkou, má být Za podmínek: {s[1][:90]}')
            if not re.match(r'(hlavní využití|přípustné|podmíněně přípustné|nepřípustné|plán )', s[1]):
                warns.append(f'{k}.smi[{n}]: důvod „{s[1][:70]}“')
            if len(s[1]) > 160:
                warns.append(f'{k}.smi[{n}]: důvod {len(s[1])} znaků')
            if re.search(r'\s[–—]\s|\s-\s', s[1]):
                warns.append(f'{k}.smi[{n}]: pomlčka: {s[1][:90]}')
    return errs, warns


def main():
    repo, scr, kod = sys.argv[1:4]
    write = '--write' in sys.argv
    # --bez K1,K2: kódy, pro které plán podmínky využití nestanoví (zůstanou jen v bezPodminek, bez vyuziti)
    bez = set(sys.argv[sys.argv.index('--bez') + 1].split(',')) if '--bez' in sys.argv else set()
    path = f'{repo}/data/regulativy/{kod}.json'
    txt = open(path, encoding='utf-8').read()
    D = json.loads(txt)
    V = json.load(open(f'{scr}/{kod}/vyuziti.json', encoding='utf-8'))
    pages = pages_of(f'{scr}/{kod}/text.txt')
    typy = D.get('typy', {})
    assert not (bez & set(typy)), 'kód s regulativy nejde vynechat'
    hotove = [k for k, T in typy.items() if 'vyuziti' in T]
    if hotove:
        sys.exit(f'{kod}: soubor už využití má ({", ".join(hotove[:5])}…), vkládá se jen jednou')
    novy = [k for k in D.get('bezPodminek', []) if k not in typy and k not in bez]
    want = list(typy) + novy
    if bez:
        print('  vynechané kódy (plán podmínky nestanoví):', sorted(bez))
    errs, warns = check(V, want, pages)
    extra = [k for k in V.get('typy', {}) if k not in want]
    print(f'{kod} {D.get("nazev")}: typů {len(want)} ({len(typy)} s regulativy, {len(novy)} nových), ve vytěžení {len(V.get("typy", {}))}')
    for p in V.get('poznamky', []):
        print('  pozn.:', p)
    if extra:
        print('  navíc (nevkládám):', extra)
    for w in warns:
        print('  varování:', w)
    for e in errs:
        print('  CHYBA:', e)
    if errs:
        sys.exit(1)
    # vložení: odzadu, aby indexy platily
    top, _ = members(txt, txt.index('{'))
    ts = next(x for x in top if x[0] == 'typy')
    tm, tclose = members(txt, ts[1])
    ins = []
    for k, vs, ve in tm:
        T = V['typy'][k]
        assert 'vyuziti' not in typy[k] and txt[ve - 1] == '}'
        ins.append((ve - 1, ',\n' + vy_txt(T)))
    last_end = tm[-1][2]
    add = ''
    for k in novy:
        T = V['typy'][k]
        add += f',\n  {c(k)}: {{"nazev": {c(T["nazev"])},\n   "zastavitelnost": null, "vyska": null, "zelen": null, "vymera": null,\n   "dalsi": [],\n' + vy_txt(T) + '}'
    if add:
        ins.append((last_end, add))
    new = txt
    for pos, s in sorted(ins, reverse=True):
        new = new[:pos] + s + new[pos:]
    # kontrola: výsledek je původní soubor plus vyuziti a smi
    E = json.loads(txt)
    for k in typy:
        E['typy'][k]['vyuziti'] = {x: V['typy'][k]['vyuziti'][x] for x in KAT}
        E['typy'][k]['smi'] = V['typy'][k]['smi']
    for k in novy:
        T = V['typy'][k]
        E['typy'][k] = {'nazev': T['nazev'], 'zastavitelnost': None, 'vyska': None, 'zelen': None, 'vymera': None, 'dalsi': [],
                        'vyuziti': {x: T['vyuziti'][x] for x in KAT}, 'smi': T['smi']}
    assert json.loads(new) == E, 'výsledek nesedí'
    print(f'  ok, {len(txt)} -> {len(new)} znaků' + (', zapsáno' if write else ' (zkouška, bez --write)'))
    if write:
        open(path, 'w', encoding='utf-8', newline='\n').write(new)


if __name__ == '__main__':
    main()

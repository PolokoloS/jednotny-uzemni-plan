"""Záložní výkresy obcí Jihočeského kraje (služby DMVS_upd) -> data/upd_jck.json a data/regionalni_mozaiky.json.

Služby obcí DMVS_upd mají jen rastrové výkresy (průzkum všech 612 služeb v 12/2026: 14 391 rastrových vrstev, žádná vektorová),
typ plochy ani podíly z nich určit nejde. Karta na výkres obce přejde, když data kraje (ÚAP) v bodě plochu nevrátí.
Skript ke každé obci najde službu (podle registru kraje, scripts/upd_jck.py, jinak podle názvu obce ve vrstvách) a v ní
hlavní výkres v nejnovější verzi: úplné znění po poslední změně, jinak výkres původního plánu (všechny jeho části).
Do záznamu obce v data/upd_jck.json připíše [vrstvy, popis výkresu]. Obce bez ploch v datech kraje (--bez-dat, seznam kódů)
dostanou výkres rovnou v mapě: konfigurace „výkresy územních plánů obcí Jihočeského kraje“ (zalozni) v regionalni_mozaiky.json.

Použití:  python scripts/dmvs_jck.py --vrstvy DIR [--bez-dat FILE]
  --vrstvy DIR   vrstvy služeb (<služba>.json z MapServer?f=json), co chybí, se stáhne
  --bez-dat FILE JSON se seznamem kódů obcí, které v ÚAP kraje (vrstvy 18, 19 a 7) nemají žádnou plochu
"""
import json, os, re, sys, time, unicodedata, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://gis.kraj-jihocesky.cz/arcgis/rest/services/DMVS_upd/'
NAME = 'výkresy územních plánů obcí Jihočeského kraje'
NE = re.compile(r'\bDI\b|\bTI\b|doprav|technick|infrastrukt|prostranstv|zeleň|prostorov|detail|lokalit|zónac|širší|členění|veřejně|zábor|krajin', re.I)
# list výkresu: hlavní výkres 4, výkres funkčního využití 3, urbanistický návrh (starší ÚPO a ÚPN SÚ) 2, koordinační výkres 1
# (jen když služba hlavní výkres nemá, třeba Šumavské Hoštice)
LIST = lambda sh: 4 if re.search(r'hlavní výkres', sh, re.I) else 3 if re.search(r'funkční|využití', sh, re.I) else 2 if re.search(r'urbanistick', sh, re.I) \
    else 1 if re.search(r'koordinační', sh, re.I) else 0


def fold(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', s.replace(' nad ', ' n ').replace(' pod ', ' p '))


def vrstvy(svc, d):
    f = os.path.join(d, svc + '.json')
    if not os.path.exists(f):
        u = f'{BASE}{svc}/MapServer?f=json'
        j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8'))
        json.dump({'layers': [{'id': l['id'], 'name': l['name'], 'parent': l.get('parentLayerId'), 'sub': l.get('subLayerIds')} for l in j.get('layers', [])]},
                  open(f, 'w', encoding='utf-8'), ensure_ascii=False)
        time.sleep(0.3)
    return [l for l in json.load(open(f, encoding='utf-8'))['layers'] if not l.get('sub')]


def obec_vrstvy(L):
    """{složený název obce: [(id, dokument, list)]} z hlavních výkresů služby"""
    out = {}
    for l in L:
        doc, _, sh = l['name'].rpartition('_')
        if not doc or not LIST(sh) or NE.search(sh):
            continue
        m = re.search(r'\b(?:ÚPO|ÚPN\s?SÚ|ÚPnSÚ|ÚPnM|ÚPN|ÚP)\s+(.+?)\s*$', doc)
        if not m or re.match(r'\s*(RP|RPZ|ÚS|ÚPZ)\b', doc):
            continue
        out.setdefault(fold(m[1]), []).append((l['id'], doc.strip(), sh.strip()))
    return out


def vyber(c, cil=None):
    """nejnovější hlavní výkres: úplné znění po poslední změně, jinak původní plán; víc částí stejné verze se kreslí všechny
    cil: číslo poslední účinné změny podle registru; její úplné znění má přednost před vyšším číslem (Srubec: změna č. 5
    nabyla účinnosti 1. 8. 2025, změna č. 4 až 3. 1. 2026, platí tedy úplné znění po změně č. 4)"""
    def skore(x):
        _, doc, sh = x
        t = doc + ' ' + sh
        n = max([int(v) for v in re.findall(r'č\.\s*(\d+)', t)] or [0])
        if re.search(r'úplné znění|právní stav', t, re.I):
            if cil and re.match(rf'\s*Změn[ay]?\s+č\.\s*{re.escape(cil)}\s', doc, re.I):
                return 3000
            return 2000 + n
        return 0 if re.match(r'\s*Změn', doc) else 1000
    best = max(skore(x) for x in c)
    if best == 0:
        return None
    inV = [x for x in c if skore(x) == best]
    bl = max(LIST(x[2]) for x in inV)
    pick = [x for x in inV if LIST(x[2]) == bl]
    sh = pick[0][2]
    popis = f'{pick[0][1]}, {sh[0].lower() + sh[1:]}'.replace(' - ', ' – ')
    if len(pick) > 1:
        popis = re.sub(r'\s*[–(].*$', '', popis) + f' ({len(pick)} části)'
    return sorted(x[0] for x in pick), popis


def main():
    vd = sys.argv[sys.argv.index('--vrstvy') + 1]
    bez = set(json.load(open(sys.argv[sys.argv.index('--bez-dat') + 1], encoding='utf-8'))) if '--bez-dat' in sys.argv else set()
    os.makedirs(vd, exist_ok=True)
    upd_f = os.path.join(ROOT, 'data/upd_jck.json')
    upd = json.load(open(upd_f, encoding='utf-8'))
    svcs = sorted(f[:-5] for f in os.listdir(vd) if f.endswith('.json'))
    index = {}                                   # složený název obce -> [(služba, [(id, doc, list)])]
    for s in svcs:
        for ob, c in obec_vrstvy(vrstvy(s, vd)).items():
            index.setdefault(ob, []).append((s, c))
    obce = [o for o in json.load(open(os.path.join(ROOT, 'data/pokryti.json'), encoding='utf-8'))['obce'] if o[2] == 35]
    jmena = {}
    for o in obce:
        jmena[fold(o[1])] = jmena.get(fold(o[1]), 0) + 1
    obsazene = {u[6] for u in upd['o'].values() if u[6] and os.path.exists(os.path.join(vd, u[6] + '.json'))}
    mapa, nic, ok = {}, [], 0
    for kod, nazev, *_ in obce:
        u = upd['o'].get(str(kod))
        reg = u[6] if u else 0
        kratke = re.sub(r'\s+(u|nad|pod|v)\s+.*$', '', nazev)          # Dobrá Voda u Českých Budějovic -> Dobrá Voda
        kand = index.get(fold(nazev)) or (index.get(fold(kratke), []) if kratke != nazev and jmena.get(fold(kratke), 0) == 0 else [])
        # služba z registru kraje má přednost; jinak, jen když se jméno v kraji neopakuje, služba obce (UP_…) před službou celého ORP
        c = next((cc for s, cc in kand if s == reg), None)
        if c is None and jmena.get(fold(nazev), 0) > 1:
            # obce stejného jména (Žďár, Vlkov): služba, kterou si podle registru nevzala jiná z nich
            volne = [(s, cc) for s, cc in kand if not s.startswith('ORP_') and s not in obsazene]
            c = volne[0][1] if len(volne) == 1 else None
        if c is None and jmena.get(fold(nazev), 0) <= 1:
            vlastni = [(s, cc) for s, cc in kand if not s.startswith('ORP_')]
            vyb = vlastni if vlastni else kand
            c = vyb[0][1] if len(vyb) == 1 else None
        svc = next((s for s, cc in kand if cc is c), None)
        cil = (re.search(r'změně č\. (\S+)$', u[1]) or [None, None])[1] if u and u[1] else None
        v = vyber(c, cil) if c else None
        if not v:
            nic.append(nazev)
            if u:
                u[8:] = []
            continue
        ok += 1
        ids, popis = v
        if u:
            u[6] = svc
            u[8:] = [ids, popis]
        else:
            upd['o'][str(kod)] = [f'Územní plán {nazev}', 0, 0, 0, 0, 0, svc, 0, ids, popis]
        if kod in bez:
            mapa[str(kod)] = [svc, ids, popis, 1]
    json.dump(upd, open(upd_f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    reg_f = os.path.join(ROOT, 'data/regionalni_mozaiky.json')
    R = json.loads(open(reg_f, encoding='utf-8').read())
    uap = next(c for c in R if c.get('kraj') == 35 and c.get('name') == 'územně analytické podklady Jihočeského kraje')
    cfg = {'kraj': 35, 'name': NAME, 'from': 'z výkresů územních plánů obcí v mapových službách Jihočeského kraje', 'attribution': 'Výkresy ÚP © Jihočeský kraj',
           # zalozni: adresa dat kraje (ÚAP), která výkres jistí; karta na výkres přejde u zdrojů, které plochy berou jen odtud
           'drawing': True, 'zalozni': 'https://gis.kraj-jihocesky.cz/gis/',
           'layers': [{'kind': 'arcgisPerObec', 'base': BASE, 'minZoom': 12.6, 'extent': uap['layers'][0]['extent'], 'obce': mapa}]}
    i = next((i for i, c in enumerate(R) if c.get('name') == NAME), None)
    if i is None:
        R.insert(R.index(uap) + 1, cfg)
    else:
        R[i] = cfg
    open(reg_f, 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
    print(f'obcí v kraji {len(obce)}, s výkresem ve službách DMVS_upd {ok}, bez výkresu {len(nic)}; v mapě rovnou (bez ploch v ÚAP) {len(mapa)} z {len(bez)}')
    print('bez výkresu:', ', '.join(nic))
    print('bez ploch v ÚAP a bez výkresu:', ', '.join(n for k, n, *_ in obce if k in bez and str(k) not in mapa))


if __name__ == '__main__':
    main()

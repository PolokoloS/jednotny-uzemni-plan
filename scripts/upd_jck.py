"""Registr územních plánů Jihočeského kraje (twist-gp) -> data/upd_jck.json.

Pro každou obec kraje (data/pokryti.json, kraj 35) vezme záznamy dokumentace z registru kraje a vybere platný územní plán:
název, verzi (úplné znění po změně č. N, po změně č. N, původní znění), účinnost poslední změny a původního plánu,
textovou část (ID souboru v úložišti kraje), odkaz na mapu, službu výkresů DMVS_upd a změnu, která se pořizuje.
Karta to ukáže u každé obce kraje (část Odkud to víme), záložní výkresy obcí (scripts/dmvs_jck.py) berou službu odsud.

Použití:  python scripts/upd_jck.py [--cache DIR]
  --cache DIR  odpovědi registru po obcích (<kód>.json); co v adresáři je, se znovu nestahuje
"""
import json, os, re, sys, time, urllib.request
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = 'https://twist-gp.kraj-jihocesky.gov.cz/ost/gp-up/upd/dokumenty/ag_service.php?command=content&UZEMNI_PUSOBNOST_KOD='
PLAN = ('ÚP ', 'ÚPO', 'ÚPN SÚ', 'ÚPN O')          # územní plán, územní plán obce, ÚPN sídelního útvaru (starší typy)
FILE = re.compile(r'[?&]FILE_ID=(\d+)')


def stahni(kod, cache):
    f = os.path.join(cache, f'{kod}.json') if cache else None
    if f and os.path.exists(f) and os.path.getsize(f) > 100:
        return json.load(open(f, encoding='utf-8'))
    for pokus in range(3):
        try:
            b = urllib.request.urlopen(urllib.request.Request(U + str(kod), headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read()
            d = json.loads(b.decode('utf-8'))
            if f:
                open(f, 'wb').write(b)
            time.sleep(0.35)
            return d
        except Exception:
            time.sleep(2)
    return None


def datum(s):
    m = re.match(r'(\d{1,2})\.(\d{1,2})\.(\d{4})', s or '')
    return (int(m[3]), int(m[2]), int(m[1])) if m else None


def cz(s):
    d = datum(s)
    return f'{d[2]}. {d[1]}. {d[0]}' if d else 0


def cislo_zmeny(nazev):
    # „Změna č. 3 ÚP Dasný“, ale i jen „změna č. 3“ nebo „Změna č. X ÚP Hůry“ (pořizuje se, číslo ještě nemá)
    m = re.search(r'[Zz]měn[ayě]?\s+č\.\s*([0-9]+[A-Za-z]?|[A-Z]\b)', nazev or '')
    return m[1] if m else None


def text_cast(docs):
    t = [x for x in (docs or []) if 'text' in str(x.get('typPrilohyNazev') or '').lower()]
    t.sort(key=lambda x: (not x.get('uplneZneni'), 'odůvodn' in str(x.get('nazev') or '').lower()))
    if not t:
        return 0
    m = FILE.search(t[0].get('url') or '')
    return m[1] if m else (t[0].get('url') or 0)


def sluzba(*urls):
    for u in urls:
        m = re.search(r'/services/DMVS_upd/([^/]+)/MapServer', u or '')
        if m:
            return m[1]
    return 0


def plan_obce(d):
    recs = [r for r in (d.get('records') or []) if str(r.get('typ') or '').startswith(PLAN) and 'Jihočeského kraje' not in r.get('nazev', '')]
    # platný plán: záznam plánu (ne změny) s účinností, územní plán před starším typem, novější před starším
    zakl = [r for r in recs if datum(r.get('datumUcinnosti')) and not cislo_zmeny(r['nazev'])] or [r for r in recs if datum(r.get('datumUcinnosti'))]
    if not zakl:
        return None
    zakl.sort(key=lambda r: (str(r['typ']).startswith('ÚP '), datum(r['datumUcinnosti'])), reverse=True)
    r = zakl[0]
    zm = [z for z in (r.get('zmeny') or []) if datum(z.get('datumUcinnosti'))]
    puvodni = next((z for z in zm if z['nazev'].strip() == r['nazev'].strip()), None)
    zacatek = datum(puvodni['datumUcinnosti']) if puvodni else datum(r['datumUcinnosti'])
    # poslední změna: nejpozdější účinnost, při stejném dni vyšší číslo (České Budějovice: změny č. 106 až 120 účinné 20. 11. 2025)
    num = lambda z: int((re.match(r'\d+', cislo_zmeny(z['nazev'])) or [0])[0])
    # změny u záznamu plánu a změny vedené jako samostatné záznamy („informativní evidence krajského úřadu“), účinné po vydání plánu
    samost = [x for x in recs if x is not r and cislo_zmeny(x['nazev']) and datum(x.get('datumUcinnosti')) and datum(x['datumUcinnosti']) >= zacatek]
    zmeny = sorted([z for z in zm if z is not puvodni and cislo_zmeny(z['nazev'])] + samost, key=lambda z: (datum(z['datumUcinnosti']), num(z)))
    posl = zmeny[-1] if zmeny else None
    if posl:
        verze = ('úplné znění po změně č. ' if posl.get('uplneZneni') else 'po změně č. ') + cislo_zmeny(posl['nazev'])
    else:
        verze = 'původní znění'
    ucinnost = max([datum(r['datumUcinnosti'])] + [datum(z['datumUcinnosti']) for z in zmeny])
    # textová část: úplné znění u samostatné poslední změny, u záznamu plánu (kraj ho po změně aktualizuje), u poslední změny,
    # jinak text plánu
    uz = lambda x: text_cast([y for y in ((x or {}).get('dokumenty') or []) if y.get('uplneZneni')])
    tx = (posl in samost and uz(posl)) or uz(r) or uz(posl) or text_cast(r.get('dokumenty'))
    # pořizuje se: nový plán, záznam změny bez účinnosti (registr u nich píše „informativní evidence“), nebo změna bez účinnosti
    # zahájená v posledních pěti letech (starší nedokončené změny, třeba č. 50 v Českých Budějovicích z roku 2008, se nepočítají)
    rok = int(time.strftime('%Y'))
    poriz = [z['nazev'] for z in (r.get('zmeny') or []) if not datum(z.get('datumUcinnosti')) and cislo_zmeny(z['nazev'])
             and (datum(z.get('datumZahajeni')) or (0,))[0] >= rok - 5]
    poriz += [x['nazev'] for x in recs if not datum(x.get('datumUcinnosti')) and cislo_zmeny(x['nazev'])]
    novy = [x for x in recs if not datum(x.get('datumUcinnosti')) and not cislo_zmeny(x['nazev']) and str(x.get('typ')).startswith('ÚP ')]
    poriz = 'nový územní plán' if novy else re.sub(r'\s*\(informativní evidence[^)]*\)', '', poriz[-1]).strip() if poriz else 0
    puv = puvodni['datumUcinnosti'] if puvodni else (r['datumUcinnosti'] if zmeny else None)
    return [r['nazev'].strip(), verze, f'{ucinnost[2]}. {ucinnost[1]}. {ucinnost[0]}', cz(puv) if puv else 0, tx,
            quote(r['urlMap'], safe=':/?&=%#') if r.get('urlMap') else 0, sluzba(*(z.get('urlWMS') for z in reversed(zmeny)), r.get('urlWMS')), poriz]


def main():
    cache = sys.argv[sys.argv.index('--cache') + 1] if '--cache' in sys.argv else None
    if cache:
        os.makedirs(cache, exist_ok=True)
    obce = [o for o in json.load(open(os.path.join(ROOT, 'data/pokryti.json'), encoding='utf-8'))['obce'] if o[2] == 35]
    out, bez, chyby = {}, [], []
    for kod, nazev, *_ in obce:
        d = stahni(kod, cache)
        if d is None:
            chyby.append(nazev)
            continue
        p = plan_obce(d)
        if p:
            out[str(kod)] = p
        else:
            bez.append(nazev)
    res = {'stav': time.strftime('%Y-%m-%d'), 'zdroj': 'registr územně plánovací dokumentace Jihočeského kraje (twist-gp.kraj-jihocesky.gov.cz)', 'o': out}
    with open(os.path.join(ROOT, 'data/upd_jck.json'), 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, separators=(',', ':'))
    print(f'obcí v kraji {len(obce)}, s platným plánem v registru {len(out)}, bez plánu {len(bez)}, chyby {len(chyby)}')
    print('bez platného plánu v registru:', ', '.join(bez))
    if chyby:
        print('registr neodpověděl:', ', '.join(chyby))


if __name__ == '__main__':
    main()

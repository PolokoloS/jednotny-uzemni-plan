#!/usr/bin/env python3
"""Plochy s typem přímo z hlavního výkresu v PDF (Náchod, města kolem něj a okolní obce, celkem 36).

Hlavní výkresy v data/vykresy.json jsou vlícované do S-JTSK, v mapě ale byly jen jako obrázek. Většina z nich má plochy
s rozdílným způsobem využití uložené vektorově: každá plocha je vyplněný mnohoúhelník v barvě typu. Skript je vytáhne,
podle legendy výkresu jim dá typ (kód plánu a typ jednotného standardu) a stav (stávající, navržená) a zapíše
data/js/<kód obce>.json ve stejném tvaru jako Liberec (scripts/js_obec.py), jen souřadnice jsou posuny po kroku 0,1 (`krok`,
soubor je poloviční). Appka z nich pak určí typ plochy po kliknutí, spočítá podíly ploch na parcele a přebarvuje mapu podle režimů.

Jak se co pozná:
  typ      barva výplně podle legendy (OBCE níž, jinak barvy jednotného standardu); kde jedna barva patří víc typům, rozhoduje
           zkratka vytištěná uvnitř plochy, případně pořadí kreslení
  překryv  platí později nakreslená výplň
  návrh    bílá mřížka přes plochu: navržené je místo, kam čáry mřížky ve výkresu opravdu sahají a kde jsou vidět (podle_mrizky);
           čáry zakryté později nakreslenou plochou a bílé okraje písma se nepočítají, výplň navrženou jen zčásti rozdělí hranice
           parcel. Kde mřížka není uložená jako čáry, měří se podíl bílé ve vykresleném obrázku
  obrázek  výkres, který je v PDF jen jako obrázek, se rozdělí na plochy podle přesných barev legendy (postup 'obrazek' Vysokov a Žernov,
           'rastr' Bezděkov, Horní Radechová, Vysoká Srbská a Zábrodí: JPEG, návrh podle pravidelné sítě mřížky)

Spuštění: python scripts/plochy_vykres.py --pdf <adresář s <kód>.pdf> [--obec <kód> ...] [--out <adresář>]
PDF jsou stejná jako pro scripts/vykresy.py (adresy v data/vykresy_zdroje.json).
Potřebuje: pip install pymupdf numpy opencv-python-headless shapely pyproj rasterio
"""
import argparse, collections, gzip, json, math, os, re, sys, time

import cv2
import numpy as np
import pymupdf as fitz
import rasterio.features
import shapely
from pyproj import Transformer
from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon, box, shape
from shapely.geometry.polygon import orient
from shapely.prepared import prep

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KROVAK = ('+proj=krovak +lat_0=49.5 +lon_0=24.83333333333333 +alpha=30.28813972222222 +k=0.9999 +x_0=0 +y_0=0 '
          '+ellps=bessel +towgs84=570.8,85.7,462.8,4.998,1.587,5.261,3.56 +units=m +no_defs')
J2M = Transformer.from_crs(KROVAK, 'EPSG:3857', always_xy=True)
M2J = Transformer.from_crs('EPSG:3857', KROVAK, always_xy=True)


def data(p):
    with open(os.path.join(ROOT, 'data', p), encoding='utf-8') as f:
        return json.load(f)


STD = {x['c']: '#%02x%02x%02x' % tuple(x['rgb']) for x in data('standard_ploch.json')}
VYKRESY = {v['obec']: v for v in data('vykresy.json')}
HRANICE = data('hranice_obci.json')
PRESNE = data('js_hranice.json')
# barvy, které v jednotném standardu patří víc typům: ber jen základní typ, ostatní určí legenda obce (OBCE)
STEJNA_BARVA = {'PX', 'DV', 'DL', 'DK', 'DX', 'TW', 'TE', 'TS', 'TO', 'TX', 'HX', 'LX', 'NX', 'MX', 'XZ', 'MR', 'NR', 'MO', 'MP', 'NN', 'NP'}

# ---------------------------------------------------------------------------------------------------------------------
# Legendy výkresů a zvláštnosti jednotlivých obcí
#   barvy     barva výplně -> kód typu v plánu ('XX!' = jen když přes plochu jde mřížka návrhu, jinak to není plocha)
#   std       doplní barvy jednotného standardu ('*' = všechny typy, jinak seznam typů z legendy)
#   typ       kód plánu -> typ jednotného standardu (kde se liší)
#   zkratky   [(z, na)] plocha v barvě typu z, ve které je vytištěná jen zkratka na, dostane typ na
#   mrizka    šířky bílých čar mřížky návrhu; mrizka_cary = mřížka jinou než bílou barvou, [(barva, šířka)]
#   bily_navrh typy, které má návrh jako bílou plochu s mřížkou v barvě typu (Stárkov)
#   navrh     jinak nejmenší podíl bílé v ploše návrhu; navrh_typy = typy, které v legendě návrh mají; vzor = návrh je vyplněný
#             vzorkem a typ se čte z obrázku; obrys_zmen = šířka černého obrysu ploch změn, vzorek nakreslený přes starší výplň
#   nazvy     přejmenování kódu (společná barva, v legendě upřesněný kód), jen_navrh = kód, který má jen návrh v téže barvě
#   oznaceni  tvar označení konkrétních ploch změn vytištěných ve výkresu (skupina typ = kód typu), oznaceni_jen = {začátek označení: první
#             písmena kódů, kterým smí patřit}
#   rucne     [(x, y, kód nebo None, stav nebo None)] oprava jedné plochy, bod v souřadnicích PDF
#   navrh_body, navrh_pasy  [(x, y)] a [(kód, bod, bod, ...)] navržený proužek tak úzký, že v něm čáry mřížky nejsou; bez_srafy =
#             body v Náchodě, kde šrafu ve výkresu nahrazuje popisek vedlejší plochy a je tam dnešní stav
#   vyrezy    [(oblast listu, (posun x, y))] kus obce, který je na listu nakreslený zvlášť (Velká Jesenice)
#   bez_vyplne [(x, y, kód)] silnice, kterou výkres nechal bez výplně (jinak by v mapě zůstala díra)
#   zrusene   (co soud zrušil, [(x, y), ...]) místa, kde výkres po rozsudku žádnou plochu nemá, karta to řekne
# ---------------------------------------------------------------------------------------------------------------------
MINIS = dict(PV='PU', ZV='ZP', DZ='DD', TI='TU', ZP='ZK', ZS='ZZ', W='WU', NZ='AU', NL='LU', NP='NU', NSp='MU')
ZPK = r'^[ZTPK]\.?\d+[a-z]?(?:-I+)?$'
OBCE = {
    573868: dict(
        nazev='Náchod', postup='nachod', bez_srafy=[(1742.4, 2843.3), (719.7, 4433.4)],
        # Z15a/l, Z15b/l, Z16b/l a P1/b mají ve výkresu barvu jiného typu, platí zkratka v ploše a text plánu
        rucne=[(1526.7, 4307.2, 'BV', None), (1528.9, 4282.6, 'ZS', None), (1469.4, 4350.8, 'ZS', None), (2768.6, 3054.1, 'ZP', None)],
        typ=dict(MINIS, OM='OK', SR='SX', DS3='DS', NSk='MU', NSv='MU', X='XX'),
        oznaceni=r'^(?:[ZP]\d+[a-z]?/[a-z]+|ZDk\d+[a-z]?)$', oznaceni_jen={'ZD': 'D'}),
    574082: dict(
        nazev='Hronov', tol=2, mrizka=[0.6], jen_navrh={'MU': 'MU.r'}, typ={'MU.r': 'MU'},
        casti=[dict(kus=0, krome=[0, .7, .15, .99]), dict(kus=1, oblast=[0, .7, .15, .99])],
        barvy={'#df1515': 'BH', '#e01616': 'BH', '#ff6400': 'BI', '#ffaa0e': 'BV', '#ffe600': 'RI', '#ebe80e': 'RZ', '#ffc70e': 'RH', '#d1286e': 'OK',
               '#db4f8c': 'OV', '#ffff7c': 'OS', '#ccc295': 'OH', '#d14578': 'OX', '#c78c95': 'SM', '#d1bbd4': 'TU', '#afb0b0': 'VL', '#ccd0d0': 'VD',
               '#beb990': 'VZ', '#ffdbaf': 'DS', '#b969af': 'DD', '#faf5eb': 'PU', '#648600': 'ZP', '#a0dc6e': 'ZZ', '#93ff93': 'ZO', '#86ba54': 'ZS',
               '#50b43c': 'ZX', '#50f0ff': 'WU', '#9fd19f': 'NU', '#fff9c6': 'AU', '#6ab085': 'LU', '#e4ffb1': 'MU', '#7c90c2': 'XX'}),
    573965: dict(
        nazev='Červený Kostelec', tol=4, navrh=.14, zkratky=[('TI', 'DS'), ('SC', 'SCx')], typ=dict(MINIS, OV='OU', SCx='SC'), rucne=[(2318, 2083, 'DS', None)],
        oznaceni=r'^[A-ZŠČŘŽ]{1,2}-(?P<typ>[A-Z]{1,2}[a-z]?)-\d+',
        barvy={'#cc0000': 'BH', '#ff0000': 'BI', '#ff6666': 'BV', '#e47e00': 'RH', '#ff9900': 'RI', '#999900': 'RZ', '#ff00ff': 'OV', '#ffff00': 'OS',
               '#66cc99': 'OH', '#e4e5e4': 'PV', '#00b166': 'ZV', '#ff0099': 'SC', '#cc0079': 'SCx', '#ff66cc': 'SM', '#e49999': 'SV', '#cbcccb': 'DS',
               '#b1b1cc': 'DZ', '#7e7f7e': 'TI', '#b1b2b1': 'VL', '#7e7eff': 'VD', '#996600': 'VZ', '#99cc00': 'ZP', '#00cc00': 'ZO', '#339900': 'ZS',
               '#66ffff': 'W', '#ffe4cc': 'NZ', '#99ff99': 'NL'}),
    574279: dict(
        # návrh má poloviční krytí, u silnic jen šrafu; PV je mřížka bez výplně; od 44000. objektu se kreslí jen čáry (hranice k. ú., rezervy)
        nazev='Nové Město nad Metují', tol=4, do=44000, do_krome=['DSg'], pruhlednost=True, navrh=.2, navrh_typy=['DS', 'ZO', 'DSd'], diry_zkratka='PV',
        zkratky=[('SM', 'VZ'), ('VZ', 'SM'), ('DSp', 'DSg'), ('DSg', 'DSp')], oznaceni=r'^[ZPKD]\.[A-Zr]?\d+$', oznaceni_jen={'D': 'D'},
        rucne=[(2029, 1493, None, 2), (1960, 1466, None, 2), (1909, 1115, None, 2), (1847, 3156, None, 2)],
        # bílá místa s čárkovaným obrysem: legenda „vyznačení rozsahu ploch zrušených rozsudkem soudu“, plochy podle textové části s. 6 a 76
        zrusene=('zastavitelné plochy Z.K6 a Z.K8', [(1126, 2022), (1171, 2119)]),
        typ=dict(MINIS, RZx='RZ', OM='OK', DSd='DS', DSg='DS', DSp='DS', DXl='DL', NSr='MU', NSz='MU', NSs='MU'),
        barvy={'#ff0000': 'BH', '#f36d64': 'BI', '#ff8205': 'BV', '#ffbd09': 'RI', '#a09b03': 'RZ', '#03ff68': 'RZx', '#4ba4ff': 'OV', '#3d83ac': 'OV',
               '#ef498b': 'OM', '#ffff00': 'OS', '#00acac': 'OH', '#780000': 'SC', '#ab5806': 'SM', '#be804d': 'SV', '#1b8b68': 'ZV', '#acff09': 'ZS',
               '#829550': 'ZO', '#f5dbbb': 'DS', '#ff00ff': 'DZ', '#5c426e': 'DSd', '#c9b4c4': 'DSg', '#dedede': 'DSp', '#acccec': 'DXl', '#690069': 'TI',
               '#959595': 'VL', '#73719b': 'VD', '#00bfff': 'W', '#05c5ff': 'W', '#c8ff97': 'NZ', '#005a00': 'NL', '#008600': 'NSp', '#5bbe89': 'NSr', '#50cf02': 'NSz'}),
    573990: dict(
        # DS a DS.m, PU a PX mají stejnou barvu, výkres je ale kreslí po typech za sebou
        nazev='Česká Skalice', tol=3, mrizka=[0.48], typ={'DS.m': 'DS'}, poradi=[('DS', 0, 86512, 'DS.m'), ('PU', 4221, 4351, 'PX')],
        rucne=[(680, 2360, None, 2)], oznaceni=ZPK,
        barvy={'#e00e0e': 'BH', '#fe6300': 'BI', '#fec906': 'RH', '#ebe806': 'RZ', '#feff7d': 'OS', '#cec497': 'OH', '#dd2378': 'OU', '#b5646e': 'SC',
               '#c98d97': 'SM', '#e59a9a': 'SV', '#feddb0': 'DS', '#ba68b0': 'DD', '#d2bdd4': 'TU', '#b0b1b1': 'VL', '#cdd1d1': 'VD', '#bfba92': 'VZ',
               '#faf5eb': 'PU', '#638800': 'ZP', '#88bb54': 'ZS', '#6ab185': 'LU', '#a1d2a1': 'NU', '#e5ffb3': 'MU', '#fef5dc': 'AU', '#c2f3fe': 'WU'}),
    574341: dict(
        nazev='Police nad Metují', tol=3, mrizka=[0.72], typ=dict(MINIS, OV='OU', NZs='AU'), bez_vyplne=[(2022, 2581, 'DS')], oznaceni=r'^[BVODK]\d\d(?:/\d)?$',
        oznaceni_jen={'B': 'BS', 'V': 'V', 'O': 'O', 'D': 'D', 'K': 'NZW'},
        barvy={'#cc0000': 'BH', '#ff5a32': 'BI', '#ff8080': 'BV', '#ff9900': 'RI', '#ffcc33': 'RH', '#999900': 'RZ', '#c8c800': 'RX', '#ff00ff': 'OV',
               '#9966cc': 'OK', '#ffff00': 'OS', '#66cc99': 'OH', '#d796c8': 'OX', '#ff0099': 'SC', '#ff66cc': 'SM', '#e59999': 'SV', '#e5e5e5': 'PV',
               '#00b266': 'ZV', '#cccccc': 'DS', '#b2b2cc': 'DZ', '#7f7f7f': 'TI', '#b2b2b2': 'VL', '#7f7fff': 'VD', '#996600': 'VZ', '#339900': 'ZS',
               '#0aff0a': 'ZO', '#b3e619': 'ZP', '#c8f0ff': 'W', '#ffe5cc': 'NZ', '#fff0e1': 'NZ', '#94ff94': 'NZs', '#96be82': 'NL', '#bee6b4': 'NP', '#f0ffd2': 'NSp'}),
    574546: dict(nazev='Kramolna', std='*', mrizka=[0.84], zkratky=[('LU', 'LX')], nazvy={'MU': 'MU.pz'}, typ={'MU.pz': 'MU'}, oznaceni=ZPK),
    547646: dict(nazev='Velké Poříčí', std='*', mrizka=[0.84, 1.08], navrh_pasy=[('ZZ', (1275.5, 1039.5), (1282.8, 1034.4), (1298.9, 1018.1), (1302.5, 1013))], barvy={'#d2276d': 'OX', '#f6ebff': 'DL'}, nazvy={'MU': 'MU.zw'}, typ={'MU.zw': 'MU'}, jen_navrh={'TU': 'TO'}),
    574694: dict(nazev='Žďárky', std='BV RI OV OK OS OH SV PU ZU ZP ZO DS TU VU VZ WU AP LU NU', vzor=True, barvy={'#f7ebff': 'DL', '#edf4c2': 'AP.t'}, nazvy={'AP': 'AP.p'},
                 typ={'AP.t': 'AL', 'AP.p': 'AP'}, jen_navrh={'TU': 'TO'}),
    574023: dict(nazev='Dolní Radechová', std='*', mrizka=[0.6, 0.84], barvy={'#d97083': 'SU', '#ffab07': 'BV', '#dd2379': 'OU', '#a1a1ba': 'HX'}, oznaceni=ZPK),
    574287: dict(nazev='Nový Hrádek', std='*', navrh=.11, navrh_typy='RI RH OK OS SV VU LU MX'.split(), zkratky=[('MU', 'MX'), ('RH', 'PU')], rucne=[(1093.4, 2090.9, 'PU', 1)], barvy={'#ffdc9d': 'DS'}),
    574074: dict(nazev='Hořičky', std='*', mrizka=[0.6]),
    547751: dict(nazev='Bukovice', std='*', mrizka=[0.84, 0.72], barvy={'#ffe5cc': 'AU', '#e2ffb2': 'MU', '#b2b2b2': 'VL!'}, nazvy={'MU': 'MU.z'},
                 zkratky=[('TU', 'TO'), ('MU', 'MU.o'), ('MU', 'MU.s')], typ={'MU.z': 'MU', 'MU.o': 'MU', 'MU.s': 'MU'}, oznaceni=ZPK),
    547565: dict(nazev='Vestec', std='*', mrizka=[0.6]),
    530786: dict(nazev='Říkov', std='*', navrh=.13, navrh_typy='OK PU ZO SV VL VD NU MU'.split()),
    574350: dict(nazev='Provodov-Šonov', std='*', navrh=.15, zkratky=[('TU', 'TO'), ('MU', 'MU.pw'), ('MU', 'MU.pwz')], typ={'MU.pw': 'MU', 'MU.pwz': 'MU'}),
    579777: dict(nazev='Úpice', obrys_zmen=2.88, std='BH BI BV RI RZ RX OV OK OS OH SC SM SV DS TU VL VZ ZP ZU ZO ZX WU AP LU NU MU', vzor=True, barvy={'#e18787': 'SX', '#ffff00': 'OS'},
                 zkratky=[('MU', x) for x in ('MU.pzl', 'MU.pl', 'MX.pzl', 'MU.pz', 'MX.pl', 'MU.p')] + [('AP', 'AP.x'), ('BV', 'BV.x'), ('BI', 'BI.x')],
                 typ={'MU.pzl': 'MU', 'MU.pl': 'MU', 'MX.pzl': 'MX', 'MU.pz': 'MU', 'MX.pl': 'MX', 'MU.p': 'MU', 'AP.x': 'AP', 'BV.x': 'BV', 'BI.x': 'BI'}, oznaceni=ZPK),
    579637: dict(nazev='Rtyně v Podkrkonoší', obrys_zmen=2.88, std='BV BI BH RI OV OK OS OH PU SM ZU ZP DS DD TU VU VZ WU LU MU', vzor=True, barvy={'#fff5dc': 'AU'}, zkratky=[('TU', 'TO')], rucne=[(1209, 2477, None, 2)], oznaceni=ZPK),
    574180: dict(
        # výkres 1:6819, transformace v data/vykresy.json počítá s jemnějším rastrem (scripts/vykresy.py: 100 dpi × 6819 / 5000)
        nazev='Lhota pod Hořičkami', dpi=136.38, tol=0, mrizka=[0.12],
        barvy={'#f3f4c7': 'AU', '#67b48b': 'LU', '#68b392': 'LU', '#e0ebb1': 'MU', '#d8e8b0': 'MU', '#faad2d': 'BV', '#faad2b': 'BV', '#efad2e': 'BV', '#b3b794': 'VZ',
               '#bbb793': 'VZ', '#f7d7a7': 'DS', '#f8d6ae': 'DS', '#f8deae': 'DS', '#f8ddc4': 'DS', '#89c544': 'ZZ', '#9bce81': 'ZZ', '#9cce7f': 'ZZ', '#9ace7a': 'ZZ',
               '#e09998': 'SV', '#ea9998': 'SV', '#7ad0e5': 'WT', '#7ed0e1': 'WT', '#f8ece2': 'PU', '#f7f6e4': 'PU', '#f7f5eb': 'PU', '#efed8c': 'OS', '#eeed85': 'OS',
               '#e92b28': 'BH', '#e92624': 'BH', '#e55d9a': 'OV', '#e55d91': 'OV', '#db5d91': 'OV', '#8cc63f': 'ZU'}),
    574686: dict(
        # oranžová a růžová mřížka: legenda má u návrhu BV a SV prohozené barvy, platí zkratky vytištěné v plochách; bílé šikmé pruhy = změna využití na NS
        nazev='Žďár nad Metují', tol=1, mrizka=[0.6], pruhy='NS',
        typ=dict(BP='BI', RP='RO', PVk='PU', DSk='DS', DSp='DS', Dz='DD', TI='TU', VS='HU', NS='MU', NZ='AU', NP='NU', NPd='ZK', NL='LU', W='WT'),
        barvy={'#ff9999': 'BV', '#ffb3b3': 'BV', '#ffadeb': 'BV', '#ff2929': 'BP', '#ff3d3d': 'BP', '#ffbd7a': 'SV', '#ffbf7f': 'SV!', '#dddd00': 'RZ', '#ff7f00': 'RI',
               '#ffff7f': 'RP', '#ffffad': 'PVk', '#ffff00': 'DSk', '#92c9c9': 'DSp', '#6edddd': 'DSp', '#b69eff': 'Dz', '#98b3cd': 'TI', '#bababa': 'VS', '#adadad': 'VS',
               '#dfff7f': 'NS', '#fff2cc': 'NZ', '#85ff5c': 'NP', '#00ff3f': 'NP', '#7fff9f': 'NPd', '#03ce62': 'NL', '#7fdfff': 'W'}),
    # výkres je v PDF jen jako obrázek (300 dpi, přesné barvy standardu)
    574643: dict(nazev='Vysokov', postup='obrazek', barvy={'#fff5dc': 'AU', '#6ab085': 'LU', '#e59999': 'SV', '#a0a0b9': 'HU', '#ffdcaf': 'DS', '#e5ffb2': 'MX', '#b969af': 'DD',
                 '#82aa00': 'ZK', '#89e519': 'ZU', '#ccd0d0': 'VD', '#fff0aa': 'AX', '#ffff7d': 'OS', '#faf5eb': 'PU', '#f7ebff': 'DL', '#6bebff': 'WU', '#d2286e': 'OK',
                 '#d2bcd4': 'TU', '#ffe600': 'RI', '#dc508c': 'OV', '#cdc396': 'OH'}),
    574708: dict(nazev='Žernov', postup='obrazek', barvy={'#fff9c6': 'AU', '#6ab085': 'LU', '#e59999': 'SV', '#50f0ff': 'WU', '#ffdcaf': 'DS', '#a0a0b9': 'HU', '#ffff7d': 'OS',
                 '#faf5eb': 'PU', '#d2286e': 'OK', '#cdc396': 'OH', '#e5ffb2': 'MU', '#dc508c': 'OV'}),
    # -- nejmenší obce ORP Náchod (12/2026) --
    573931: dict(nazev='Brzice', mrizka=[1.0], typ=dict(PZ='ZP', AZ='AU', LE='LU', MN='MU'), oznaceni=ZPK,
                 barvy={'#ffe600': 'RI', '#ffd732': 'RX', '#dc508c': 'OV', '#d2286e': 'OK', '#ffff7d': 'OS', '#cdc396': 'OH', '#739b00': 'PZ', '#93ff93': 'ZO', '#e59999': 'SV', '#faf5eb': 'DS',
                        '#d2bcd4': 'TW', '#beb991': 'VZ', '#6bebff': 'WT', '#fff9c6': 'AZ', '#6ab085': 'LE', '#e5ffb2': 'MN'}),
    573973: dict(nazev='Česká Čermná', mrizka=[0.96], navrh_body=[(1994.79, 990.6), (2037.83, 1043.64)], zkratky=[('TU', 'TO')], typ={'MU.pz': 'MU'}, oznaceni=ZPK,
                 barvy={'#e01616': 'BH', '#ffaa0f': 'BV', '#ffe600': 'RI', '#ffc80f': 'RH', '#dc2878': 'OU', '#ffff7d': 'OS', '#cdc396': 'OH', '#e59999': 'SV', '#ffdcaf': 'DS', '#d2bcd4': 'TU',
                        '#beb991': 'VZ', '#a0a0b9': 'HU', '#bebecd': 'HU', '#faf5eb': 'PU', '#648700': 'ZP', '#a0dc6e': 'ZZ', '#93ff93': 'ZO', '#6bebff': 'WT', '#fff9c6': 'AU', '#6ab085': 'LU',
                        '#a0d2a0': 'NU', '#e5ffb2': 'MU.pz'}),
    573388: dict(nazev='Litoboř', mrizka=[0.6], typ=dict(MINIS, OM='OK', NSpz='MU'),
                 barvy={'#e59a9a': 'SV', '#ff00ff': 'OV', '#ff9aff': 'OM', '#ffff00': 'OS', '#656565': 'TI', '#9a6500': 'VZ', '#a58341': 'VX', '#339a00': 'ZS', '#9acc00': 'ZP', '#00b265': 'ZV',
                        '#e5e5e5': 'PV', '#cccccc': 'DS', '#65ffff': 'W', '#ffe5cc': 'NZ', '#9aff9a': 'NL', '#e5ffb2': 'NSpz', '#b2ffe5': 'NP'}),
    574210: dict(nazev='Machov', mrizka=[0.72], typ=dict(MINIS, OV='OU', OSX='OS', ZV='ZU'), oznaceni=r'^[ZPK]\d+[a-z]?(?:/\d)?$',
                 barvy={'#ff8080': 'BV', '#ff9900': 'RI', '#ff00ff': 'OV', '#ffff00': 'OS', '#b4dc64': 'OSX', '#66cc99': 'OH', '#e5e5e5': 'PV', '#ff0099': 'SC', '#e59999': 'SV', '#cccccc': 'DS',
                        '#7f7f7f': 'TI', '#997f7f': 'TO', '#b2b2b2': 'VL', '#996600': 'VZ', '#00b266': 'ZV', '#339900': 'ZS', '#dcf082': 'ZP', '#c8f0ff': 'W', '#ffe5cc': 'NZ', '#fff0e1': 'NZ',
                        '#96be82': 'NL', '#bee6b4': 'NP'}),
    574236: dict(nazev='Mezilečí', mrizka=[0.72], typ=dict(MINIS, OV='OU'), oznaceni=r'^[BK]\d+[a-z]?$',
                 barvy={'#cc0000': 'BH', '#ff8080': 'BV', '#ff00ff': 'OV', '#ffff00': 'OS', '#e59999': 'SV', '#ffadad': 'SV', '#cccccc': 'DS', '#7f7f7f': 'TI', '#b2b2b2': 'VL', '#996600': 'VZ',
                        '#00b266': 'ZV', '#339900': 'ZS', '#66ffff': 'W', '#afffff': 'W', '#ffe5cc': 'NZ', '#80b46e': 'NL', '#c4feb3': 'NP', '#a6d98c': 'NP', '#f0ffd1': 'NSp', '#e5ffb2': 'NSp'}),
    574422: dict(nazev='Slatina nad Úpou', mrizka=[0.72], typ=dict(MINIS, NS='MU'),
                 barvy={'#cc0000': 'BH', '#ff6565': 'BV', '#ff9a00': 'RI', '#ff00ff': 'OV', '#ffff00': 'OS', '#65cc9a': 'OH', '#9a6500': 'VZ', '#7e7eff': 'VD', '#656565': 'TI', '#339a00': 'ZS',
                        '#00b265': 'ZV', '#e5e5e5': 'PV', '#cccccc': 'DS', '#65ffff': 'W', '#ffe5cc': 'NZ', '#9aff9a': 'NL', '#e5ffb2': 'NS', '#b2ffe5': 'NP'}),
    574481: dict(nazev='Studnice', mrizka=[0.72], navrh_body=[(508, 367)], zkratky=[('VZ', 'VZx')], typ=dict(MINIS, SR='SX', VZx='VZ'), oznaceni=r'^[ZPK] ?\d+[a-z]?$',
                 barvy={'#cc0000': 'BH', '#ff6666': 'BV', '#ffaf00': 'RI', '#cd00ff': 'OV', '#cd00cd': 'OV', '#ffff00': 'OS', '#66cc99': 'OH', '#e5e5e5': 'PV', '#32c878': 'ZV', '#e59999': 'SV',
                        '#ffaf6e': 'SR', '#cccccc': 'DS', '#b2b2cc': 'DZ', '#7f7f7f': 'TI', '#b2b2b2': 'VL', '#7f7fff': 'VD', '#996600': 'VZ', '#f0ffc8': 'ZO', '#afdc4b': 'ZS', '#96e691': 'ZP',
                        '#e1ffff': 'W', '#fff0e1': 'NZ', '#a0c8d1': 'NL', '#a0f7aa': 'NP'}),
    574562: dict(nazev='Velká Jesenice', mrizka=[0.72],
                 # severní a východní cíp obce se na list nevešly, jsou na něm zvlášť jako výřezy A, B a C ve stejném měřítku (posun ze shodných vrcholů, sedí na hranici obce)
                 vyrezy=[((.0028, .0020, .2660, .1235), (2197.74, -273.0)), ((.0028, .1259, .1288, .3127), (1571.26, -579.01)), ((.8707, .3365, .9955, .5305), (363.12, -676.90))],
                 typ=dict(MINIS, NSzp='MU', NSrs='MU'), oznaceni=r'^[ZPK]\d+[a-z]?(?:/\d)?$',
                 barvy={'#cc0000': 'BH', '#ff8080': 'BV', '#ff9900': 'RI', '#ffcc33': 'RH', '#ff00ff': 'OV', '#ffff00': 'OS', '#66cc99': 'OH', '#e5e5e5': 'PV', '#00b266': 'ZV', '#e59999': 'SV',
                        '#cccccc': 'DS', '#7f7f7f': 'TI', '#b2b2b2': 'VL', '#996600': 'VZ', '#99997f': 'VX', '#339900': 'ZS', '#99cc00': 'ZP', '#afffff': 'W', '#ffe5cc': 'NZ', '#80b46e': 'NL',
                        '#c4feb3': 'NP', '#f0ffd1': 'NSzp', '#ffff7f': 'NSrs'}),
    573981: dict(nazev='Česká Metuje', mrizka_cary=[('#fafafa', .48), ('#666666', .36), ('#950025', .24)], typ=dict(MINIS, BR='BI', PVk='PU', DSk='DS', DX='DS', VS='HU', ZV='ZP', NZs='MU'),
                 barvy={'#ff8a99': 'BI', '#ff7083': 'BI', '#ffccff': 'BV', '#ffb3ff': 'BV', '#ffbb99': 'BR', '#bb99ff': 'OV', '#ffaa00': 'OS', '#ffff70': 'PVk', '#ffff7f': 'PVk', '#ff884d': 'DS',
                        '#ff571a': 'DS', '#ffff00': 'DSk', '#e699ff': 'DZ', '#ffcc33': 'DX', '#79a6d2': 'TO', '#a3938f': 'VL', '#bfbfbf': 'VD', '#bababa': 'VD', '#e0896c': 'VZ', '#c9a082': 'VS',
                        '#c59877': 'VS', '#b3ffb9': 'ZV', '#ddff57': 'ZS', '#bed2a2': 'ZP', '#99e6ff': 'W', '#fff7e0': 'NZ', '#e7ffc2': 'NZs', '#e0ffb3': 'NZs', '#8ee085': 'NL', '#9cfcc4': 'NP'}),
    574465: dict(
        # výkres 1:14 880, transformace v data/vykresy.json počítá s jemnějším rastrem (100 dpi × 14 880 / 5000); návrh je bílá plocha s mřížkou v barvě typu
        nazev='Stárkov', dpi=297.6, tol=9, bily_navrh='BV RI RN OM SV DS TI VZ ZS NSsz'.split(), typ=dict(MINIS, RN='RO', OM='OK', NS='MU', NSsz='MU'),
        barvy={'#f86064': 'BV', '#f89800': 'RI', '#e87c00': 'RH', '#f8c830': 'RN', '#ff00ff': 'OV', '#f898f8': 'OM', '#ffff00': 'OS', '#60c898': 'OH', '#e89898': 'SV', '#f860c8': 'SM', '#c4c4c4': 'DS',
               '#988080': 'TI', '#b0b0b0': 'VL', '#8080f8': 'VD', '#986400': 'VZ', '#e4e4e4': 'PV', '#d8d8d8': 'PV', '#e8f0e8': 'PV', '#98cc00': 'ZP', '#98c000': 'ZP', '#309800': 'ZS', '#64f8f8': 'W', '#f8e4c8': 'NZ', '#98f898': 'NL', '#b0f8e4': 'NP',
               '#e4f8b4': 'NS', '#c8c800': 'NSsz'}),
    # -- výkresy uložené jako obrázek --
    573884: dict(nazev='Bezděkov nad Metují', postup='rastr', perioda=5.0, sit='BV SV OV OM DS TI', spoj={'W': 6, 'NSpvo': 3}, typ=dict(MINIS, OM='OK', VS='HU', NSpvo='MU', NT='GU'),
                 barvy={'#ff6666': 'BV', '#e59999': 'SV', '#ff9900': 'RI', '#ff00ff': 'OV', '#ff99ff': 'OM', '#ffff00': 'OS', '#66cc99': 'OH', '#996600': 'VZ', '#999999': 'VS', '#e5e5e5': 'PV',
                        '#00b266': 'ZV*', '#00cc00': 'ZO*', '#cccccc': 'DS', '#b2b2cc': 'DZ', '#b2b2e5': 'DX*', '#7f7f7f': 'TI', '#997f7f': 'TO*', '#66ffff': 'W', '#ffe5cc': 'NZ', '#99ff99': 'NL',
                        '#e5ffb2': 'NSpvo', '#ccccb2': 'NT'}),
    574066: dict(nazev='Horní Radechová', postup='rastr', perioda=5.0, tol=11, sit='SV DS TI W', navrh_v=[('W', (1797152, 6529246, 1797254, 6529510)), ('SV', (1797716, 6529665, 1797750, 6529701))], ramy=['SV'], spoj={'W': 5, 'NSp': 4}, typ=dict(MINIS, VS='HU'),
                 barvy={'#e8999c': 'SV', '#ff00fe': 'OV', '#989898': 'VS', '#976600': 'VZ', '#744c00': 'VZ*', '#cccccc': 'DS', '#7e7e7e': 'TI', '#02b365': 'ZV', '#349800': 'ZS', '#65ffff': 'W',
                        '#ffe4cc': 'NZ', '#e5ffb4': 'NSp', '#97ff9b': 'NL', '#a5f778': 'NL*'}),
    574635: dict(nazev='Vysoká Srbská', postup='rastr', perioda=2.4, ramy=['BV'], ram_px=17, typ=dict(MINIS, BC='BI', OM='OU', OR='OK', NZp='AP', NZl='AL', NPi='NU'), oznaceni=r'^(?:[ZP]\d+[a-z]?|K-[LV]\d+)$',
                 barvy={'#cc0000': 'BH', '#ff0000': 'BC', '#ff6666': 'BV', '#ff9900': 'RI', '#ff99ff': 'OM', '#ff00ff': 'OR', '#ffff00': 'OS', '#66cc99': 'OH', '#e59999': 'SV', '#cccccc': 'DS',
                        '#7f7f7f': 'TI', '#997f7f': 'TO', '#996600': 'VZ', '#e5e5e5': 'PV', '#00cc00': 'ZO', '#339900': 'ZS', '#66ffff': 'W', '#ffe5cc': 'NZp', '#e5ffb2': 'NZl', '#99ff99': 'NL',
                        '#b2ffe5': 'NPi'}),
    574651: dict(nazev='Zábrodí', postup='rastr', perioda=4.92, tol=12, sit='BV OV OM SV TI VD ZV ZS NSx', sit_prisne=['NSx'], ram_px=19, navrh_v=[('BV', (1794109, 6527168, 1794153, 6527220))], ramy=['BV', 'VD'], ramy_v=[('VD', (1795576, 6527886, 1795781, 6527946)), ('BV', (1793408, 6526919, 1793463, 6526974)), ('BV', (1793503, 6526930, 1793637, 6526982))], spoj={'PV': 3}, pruhy_cary={'#4d4d4d': ('DS', 7)}, typ=dict(MINIS, RN='RO', OM='OK', X='VE', NSx='MU'),
                 barvy={'#cc0001': 'BH', '#ff4100': 'BV', '#fe9900': 'RI', '#fecc35': 'RN', '#ff00ff': 'OV', '#ff9aff': 'OM', '#ffff01': 'OS', '#fc8d93': 'SV', '#cdcdcd': 'DS', '#7f7f7f': 'TI',
                        '#807ffe': 'VD', '#9a6600': 'VZ', '#804cb1': 'X', '#e5e5e5': 'PV', '#00b266': 'ZV', '#339a03': 'ZS', '#b1ffff': 'W', '#ffeee0': 'NZ', '#7cc559': 'NL', '#0fff9a': 'NP',
                        '#d6ff80': 'NSx'}),
}
# Náchod: barva a krytí výplně -> typ (None = jakékoli krytí). Šedá v plném krytí je síť veřejných prostranství, poloviční je výroba,
# poloviční černá je navržené veřejné prostranství v Bražci (jediná taková plocha, popsaná PV).
NACHOD = {('#ff0000', None): 'BH', ('#f36e65', None): 'BI', ('#ff8205', None): 'BV', ('#ffbe0a', None): 'RI', ('#a19b03', None): 'RZ', ('#e57f00', None): 'RH',
          ('#ffcc33', None): 'RX', ('#4ba4ff', None): 'OV', ('#f04a8c', None): 'OM', ('#ffff00', None): 'OS', ('#00adad', None): 'OH', ('#9966cc', None): 'OK',
          ('#e5b2e5', None): 'OL', ('#ab5907', .5): 'SM', ('#ab5907', 1.): 'VZ', ('#ff9966', None): 'SR', ('#1b8c68', None): 'ZV', ('#adff0a', None): 'ZS',
          ('#829650', None): 'ZO', ('#99cc00', None): 'ZP', ('#ffffe0', None): 'DS', ('#ffd700', None): 'DS', ('#636363', None): 'DS', ('#ff00ff', None): 'DZ',
          ('#690069', None): 'TI', ('#997f7f', None): 'TO', ('#969696', 1.): 'PV', ('#969696', .5): 'VL', ('#000000', .5): 'PV', ('#73729b', None): 'VD', ('#00bfff', None): 'W',
          ('#c9ff98', None): 'NZ', ('#005a00', None): 'NL', ('#b2ffe5', None): 'NP', ('#008700', None): 'NSp', ('#e5ffb2', None): 'NSk', ('#dcffdc', None): 'NSv',
          ('#7f4cb2', None): 'X'}
NACHOD_NAVRH = set('BH BI BV RI RZ OV OM OS OH OL PV SM SR ZV ZS ZP DS TI VL VD VZ'.split())

# ---------------------------------------------------------------------------------------------------------------------
# Geometrie
# ---------------------------------------------------------------------------------------------------------------------
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def plochy(g):
    if g is None or g.is_empty:
        return []
    if g.geom_type == 'Polygon':
        return [g]
    return [x for k in getattr(g, 'geoms', []) for x in plochy(k)]


def sjednot(gs):
    """Sjednocení, které přežije i skoro rovnoběžné strany trojúhelníků."""
    gs = np.asarray(list(gs), dtype=object)
    if not len(gs):
        return Polygon()
    for grid in (None, .002, .01):
        try:
            return shapely.union_all(gs if grid is None else shapely.make_valid(gs), grid_size=grid)
        except Exception:
            pass
    return shapely.union_all(shapely.buffer(gs, .005), grid_size=.01)


def krouzky(items):
    """Cesta z PDF jako uzavřené kroužky (Bézierovy křivky po šesti úsecích)."""
    R, cur = [], []
    t = np.linspace(0, 1, 7)[1:, None]

    def navaz(a):
        nonlocal cur
        if not cur or abs(cur[-1][0] - a[0]) > 1e-3 or abs(cur[-1][1] - a[1]) > 1e-3:
            if len(cur) >= 3:
                R.append(cur)
            cur = [tuple(a)]
    for it in items:
        if it[0] == 'l':
            navaz(it[1]); cur.append(tuple(it[2]))
        elif it[0] == 'c':
            navaz(it[1]); p = [np.array(q) for q in it[1:5]]
            cur += [tuple(q) for q in ((1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]).tolist()]
        else:
            if len(cur) >= 3:
                R.append(cur)
            cur = []
            if it[0] == 're':
                x0, y0, x1, y1 = it[1]; R.append([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
            elif it[0] == 'qu':
                q = it[1]; R.append([tuple(q[0]), tuple(q[1]), tuple(q[3]), tuple(q[2])])
    if len(cur) >= 3:
        R.append(cur)
    return R


def vypln(items):
    """Výplň jako mnohoúhelník, díry vyjdou pravidlem sudé-liché."""
    ps = []
    for r in krouzky(items):
        try:
            q = Polygon(r)
        except Exception:
            continue
        if q.area > 0:
            ps.append(q if q.is_valid else shapely.make_valid(q))
    if not ps:
        return None
    ps.sort(key=lambda q: -q.area)
    g = ps[0]
    for q in ps[1:]:
        g = g.symmetric_difference(q)
    return g


def hranice(kod):
    """Hranice obce (data/hranice_obci.json, zjednodušená na desítky metrů) v EPSG:3857."""
    out = None
    for r in HRANICE['o'][str(kod)]:
        x = y = 0; pts = []
        for i in range(0, len(r), 2):
            x += r[i]; y += r[i + 1]; pts.append((x * HRANICE['krok'], y * HRANICE['krok']))
        if len(pts) >= 3:
            q = shapely.make_valid(Polygon(pts)); out = q if out is None else out.symmetric_difference(q)
    return out


def hranice_presna(kod):
    """Hranice obce zjednodušená jen na 3 m (data/js_hranice.json, scripts/js_hranice.py), None, když tam obec ještě není."""
    o = PRESNE['o'].get(str(kod)); out = None
    for r in o['g'] if o else []:
        q = shapely.make_valid(Polygon(np.cumsum(np.array(r, float).reshape(-1, 2), axis=0) * PRESNE['krok'])); out = q if out is None else out.symmetric_difference(q)
    return out


class Vlicovani:
    """Body PDF (1/72 palce) <-> EPSG:3857 přes transformaci z pixelů rastru do S-JTSK (data/vykresy.json)."""
    def __init__(s, trans, dpi=100, posun_px=(0, 0)):
        M = np.array(trans, float); M[:, 2] -= M[:, 0] * posun_px[0] + M[:, 1] * posun_px[1]
        s.A, s.b = M[:, :2] * dpi / 72, M[:, 2]; s.I = np.linalg.inv(s.A)

    def do_mapy(s, g):
        def f(c):
            j = c @ s.A.T + s.b; x, y = J2M.transform(j[:, 0], j[:, 1]); return np.c_[x, y]
        return shapely.transform(g, f)

    def do_pdf(s, g):
        def f(c):
            x, y = M2J.transform(c[:, 0], c[:, 1]); return (np.c_[x, y] - s.b) @ s.I.T
        return shapely.transform(g, f)


# ---------------------------------------------------------------------------------------------------------------------
# Výkres: výplně, texty, bílé čáry, obrázek po dlaždicích
# ---------------------------------------------------------------------------------------------------------------------
def pismeno(items):
    """Obrys písmene: jedna cesta z navazujících úseček. Čáry mřížky na sebe nenavazují, ani když jsou v jedné cestě všechny."""
    c = [i for i in items if i[0] in 'lc']
    return len(c) > 3 and sum(math.dist(a[-1], b[1]) < .02 for a, b in zip(c, c[1:])) >= .5 * (len(c) - 1)


class Vykres:
    def __init__(s, cesta):
        s.doc = fitz.open(cesta); s.p = s.doc[0]; s._dl = s._tm = None
        if s.p.rotation:                    # list otočený příznakem: cesty a texty by zůstaly v souřadnicích neotočeného listu
            s.p.remove_rotation()
        s.w, s.h = s.p.rect.width, s.p.rect.height
        s.vyplne, s.bile, s.obrysy = [], [], []           # (pořadí, barva, krytí, obdélník, cesta), (šířka, úsečka), je úsečka z obrysu písmene
        for d in s.p.get_cdrawings():
            f = d.get('fill')
            if d['type'] in ('f', 'fs') and f and len(f) == 3:
                s.vyplne.append((d['seqno'], '#%02x%02x%02x' % tuple(round(v * 255) for v in f), 1 if d.get('fill_opacity') is None else d['fill_opacity'], d['rect'], d['items']))
            c = d.get('color')
            if d['type'] in ('s', 'fs') and c and len(c) == 3 and min(c) > .97:
                s.bile += [(round(d.get('width') or 0, 2), i[1], i[2]) for i in d['items'] if i[0] == 'l']
                s.obrysy += [pismeno(d['items'])] * sum(i[0] == 'l' for i in d['items'])
        s.texty = [(sp['text'].strip(), box(*sp['bbox'])) for b in s.p.get_text('dict')['blocks'] for l in b.get('lines', []) for sp in l['spans'] if sp['text'].strip()]

    def cary(s, styly):
        """Úsečky v zadaných barvách a šířkách: mřížka návrhu nemusí být bílá ani rovnoběžná s listem."""
        st = {(rgb(h), w) for h, w in styly}
        return [(i[1], i[2]) for d in s.p.get_cdrawings() if d['type'] in ('s', 'fs') and d.get('color') and len(d['color']) == 3
                and (tuple(round(v * 255) for v in d['color']), round(d.get('width') or 0, 2)) in st for i in d['items'] if i[0] == 'l']

    def tmave(s):
        """Tmavé čáry výkresu (hranice parcel, obrysy ploch) a strom k hledání v nich."""
        if s._tm is None:
            L = [(a, b) for d in s.p.get_cdrawings() if d['type'] in ('s', 'fs') and d.get('color') and max(d['color']) < .45 for i in d['items'] if i[0] == 'l' for a, b in [i[1:3]] if a != b]
            c = shapely.linestrings(L) if L else np.array([], dtype=object); s._tm = (c, STRtree(c))
        return s._tm

    def obraz(s, clip, z):
        s._dl = s._dl or s.p.get_displaylist()
        q = s._dl.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(*clip), alpha=False)
        return np.frombuffer(q.samples, np.uint8).reshape(q.height, q.width, q.n)[..., :3], (q.x, q.y)

    def dlazdice(s, b, z, krok=1500):
        k = krok / z
        for y in np.arange(b[1], b[3], k):
            for x in np.arange(b[0], b[2], k):
                c = (x, y, min(x + k, b[2]), min(y + k, b[3]))
                if c[2] - c[0] > .5 and c[3] - c[1] > .5:
                    yield (*s.obraz(c, z), c)


def id_mapa(G, tvar, z, off=(0, 0)):
    """Rastr s číslem plochy v každém pixelu (-1 = nic)."""
    M = np.full(tvar, -1, np.int32)
    for i, g in enumerate(G):
        for q in plochy(g):
            cv2.fillPoly(M, [np.round((np.asarray(r.coords) * z - np.array(off)) * 16).astype(np.int32) for r in [q.exterior, *q.interiors]], int(i), lineType=8, shift=4)
    return M


def k_bile(px, zaklad):
    """Je pixel směsí výplně a bílé? Ve všech kanálech stejný díl cesty k bílé, barevná čára tak neprojde."""
    d = (px - zaklad).astype(np.float32); r = (255 - zaklad).astype(np.float32); t = np.where(r >= 12, d / np.maximum(r, 1), np.nan)
    with np.errstate(all='ignore'):
        lo, hi = np.fmin.reduce(t, axis=1), np.fmax.reduce(t, axis=1)
    return (lo > .3) & (hi - lo < .3) & (px >= zaklad - 6).all(1)


def podil_bile(V, P, zaklad, z=3.0, presne=None):
    """Podíl bílé (nebo přesné barvy) v každé ploše, měřený ve vykresleném obrázku."""
    G = np.array([p[2] for p in P], dtype=object); T = STRtree(G); C, N = np.zeros(len(G)), np.zeros(len(G))
    B = np.array([zaklad[p[0]] for p in P], np.int16); b = shapely.total_bounds(G)
    for img, off, c in V.dlazdice(b, z):
        j = np.sort(T.query(box(*c)))
        if not len(j):
            continue
        M = id_mapa(G[j], img.shape[:2], z, off); v = M >= 0
        if not v.any():
            continue
        ids, px = M[v], img[v].astype(np.int16)
        li = (np.abs(px - np.array(presne)) <= 5).all(1) if presne else k_bile(px, B[j][ids])
        C[j] += np.bincount(ids, minlength=len(j)); N[j] += np.bincount(ids[li], minlength=len(j))
    return N / np.maximum(C, 1)


def puvodni(P, okoli=15, mezera=12):
    """Číslo původního mnohoúhelníku: exporty z ArcGIS rozsekají plochu na trojúhelníky, které jdou po sobě a dotýkají se."""
    sk, g, cur, prev = np.zeros(len(P), int), -1, [], None
    for i in sorted(range(len(P)), key=lambda i: P[i][0]):
        if not (prev is not None and P[prev][1] == P[i][1] and P[i][0] - P[prev][0] <= mezera and any(P[j][2].distance(P[i][2]) < .3 for j in cur[-okoli:])):
            cur = []; g += 1
        cur.append(i); sk[i] = g; prev = i
    return sk


def delka_mrizky(V, P, sk, styly):
    """Délka čar mřížky v zadaných barvách a šířkách na jednotku plochy (čáry jsou ve výkresu oříznuté na plochy změn)."""
    L = V.cary(styly); G = np.array([p[2] for p in P], dtype=object); n = sk.max() + 1; A = np.bincount(sk, shapely.area(G), minlength=n)
    if not L:
        return np.zeros(n)
    S = shapely.linestrings(L); a, b = STRtree(G).query(S, predicate='intersects')
    return np.bincount(sk[b], shapely.length(shapely.intersection(S[a], G[b])), minlength=n) / np.maximum(A, 1e-6)


def videne_cary(V, Q, W, zaklad, z=3.0, krok=.4):
    """Které kusy čar mřížky jsou ve výkresu vidět: [(čára, konec, konec, 1 vidět, 0 nejisté, 2 zakryté)].
    Kde je na místě čáry čistá výplň, zakryla ji později nakreslená plocha. Čára je bílá s výplní po obou stranách,
    bílý okraj písma ji tak nenapodobí; místo pod popiskem je nejisté."""
    d = np.abs(Q[:, 1] - Q[:, 0]).sum(1); n = np.maximum(2, np.ceil(d / krok).astype(int) + 1); i = np.repeat(np.arange(len(Q)), n); o = np.r_[0, np.cumsum(n)]
    t = (np.arange(len(i)) - o[i]) / (n[i] - 1); B = Q[i, 0] + (Q[i, 1] - Q[i, 0]) * t[:, None]; st = np.zeros(len(B), np.int8); vod = np.abs(Q[:, 1, 0] - Q[:, 0, 0]) > np.abs(Q[:, 1, 1] - Q[:, 0, 1])
    kolmo = np.where(vod[:, None], (0, 1), (1, 0))[i]; Z = np.array(zaklad, np.int16)[i]; jas = (255 - Z).max(1); mez = np.clip(.45 * jas, 3, 12); bok = W[i] / 2 + .8
    for img, off, c in V.dlazdice((B[:, 0].min() - 3, B[:, 1].min() - 3, B[:, 0].max() + 3, B[:, 1].max() + 3), z):
        j = np.nonzero((B[:, 0] >= c[0]) & (B[:, 0] < c[2]) & (B[:, 1] >= c[1]) & (B[:, 1] < c[3]))[0]
        if not len(j):
            continue

        def bod(posun):
            r = np.floor((B[j] + posun[:, None] * kolmo[j]) * z - np.array(off)).astype(int); return img[np.clip(r[:, 1], 0, img.shape[0] - 1), np.clip(r[:, 0], 0, img.shape[1] - 1)].astype(np.int16)
        nula = np.zeros(len(j)); P3 = [bod(nula + u / z) for u in (0, -1, 1)]; jevypln = lambda px: np.abs(px - Z[j]).max(1) <= mez[j]
        bila = np.any([k_bile(px, Z[j]) for px in P3], axis=0); st[j] = np.where(bila & jevypln(bod(bok[j])) & jevypln(bod(-bok[j])), 1, np.where(jevypln(P3[0]) & ~bila, 2, 0))
    st[jas < 14] = 1; tenke = W[i] < .3; st[tenke] = 1             # na skoro bílé výplni a u vlasových čar se viditelnost poznat nedá, platí výkres
    schov = (st == 2).sum() > .02 * max(1, (st > 0).sum()); out = []
    for k in range(len(Q)):
        w = st[o[k]:o[k + 1]]; m = d[k] / (n[k] - 1); N = len(w); v = (Q[k, 1] - Q[k, 0]) / (N - 1); usek = lambda x, y, dr: out.append((k, Q[k, 0] + v * x, Q[k, 0] + v * y, dr)) if y > x else None
        if not schov:
            usek(0, N - 1, 1); continue
        h = np.flatnonzero(np.diff(np.r_[False, w == 2, False].astype(np.int8))).reshape(-1, 2); h = [(x, y) for x, y in h if (y - x) * m >= 1.5 or y - x == N]; z0 = 0; kusy = []
        for x, y in h:                           # čistá výplň delší než 1,5 bodu čáru přeruší
            kusy.append((z0, x - 1)); z0 = y; usek(x, y - 1, 2)
        kusy.append((z0, N - 1))
        for x, y in kusy:
            if y <= x:
                continue
            q = np.flatnonzero(w[x:y + 1] == 1)
            if len(q) < 2 or len(q) < .5 * (w[x:y + 1] > 0).sum():
                usek(x, y, 0); continue
            f, l = x + q[0], x + q[-1]; f = x if x == 0 and (f - x) * m < 3 else f; l = y if y == N - 1 and (y - l) * m < 3 else l; usek(f, l, 1); usek(x, f, 0); usek(l, y, 0)
    return out


class Mrizka:
    """Bílá mřížka návrhu v souvislých plochách jednoho typu (U): kam sahá (R), rozteč čar (D) a důkaz pro libovolný kus plochy."""
    def __init__(s, V, U, zaklad, sirky):
        q = [(a, b, w) for (w, a, b), o in zip(V.bile, V.obrysy) if w in sirky and not o and min(abs(a[0] - b[0]), abs(a[1] - b[1])) < .05 and abs(a[0] - b[0]) + abs(a[1] - b[1]) > .3]
        s.D, s.R, s.C = 0, {}, {}
        if not q:
            return
        L, W = np.array([x[:2] for x in q], float), np.array([x[2] for x in q]); S = shapely.linestrings(L); a, b = STRtree(U).query(S, predicate='intersects'); x, j = shapely.get_parts(shapely.intersection(S[a], np.array(U, dtype=object)[b]), return_index=True)
        m = (shapely.get_type_id(x) == 1) & (shapely.length(x) > .3); x, W, u = x[m], W[a[j[m]]], b[j[m]]
        if not len(x):
            return
        Q = np.array([(np.asarray(k.coords)[0], np.asarray(k.coords)[-1]) for k in x]); C = collections.defaultdict(list)
        for k, e, f, druh in videne_cary(V, Q, W, [zaklad[i] for i in u]):
            t = int(abs(Q[k, 1, 0] - Q[k, 0, 0]) <= abs(Q[k, 1, 1] - Q[k, 0, 1])); C[(u[k], t, druh)].append(((e[1 - t] + f[1 - t]) / 2, *sorted((e[t], f[t]))))     # t = 0 vodorovná, 1 svislá: (poloha, od, do)
        rozt = []
        for k, c in C.items():                   # čáry ve stejné poloze dohromady
            r = []
            for p, x, y in sorted(c):
                if not r or p - r[-1][0] >= .3:
                    r.append([p, []])
                r[-1][1].append((x, y))
            for l in r:
                iv = []
                for x, y in sorted(l[1]):
                    if iv and x <= iv[-1][1] + .3:
                        iv[-1][1] = max(iv[-1][1], y)
                    else:
                        iv.append([x, y])
                l[1] = iv
            s.C[k] = r
            if k[2]:
                rozt += [n[0] - l[0] for l, n in zip(r, r[1:]) if any(min(y, y2) > max(x, x2) for x, y in l[1] for x2, y2 in n[1])]
        rozt = np.array([x for x in rozt if x < 40])
        if len(rozt):
            h = collections.Counter(np.round(rozt * 4) / 4); D = max(k for k, n in h.items() if n >= .2 * max(h.values())); s.D = float(np.median(rozt[np.abs(rozt - D) < .3]))
            for i in {k[0] for k in s.C if k[2]}:
                s.R[i] = s._dosah(U[i], s.C.get((i, 0, 1), []), s.C.get((i, 1, 1), []))

    def _dosah(s, U, vod, svi):
        """Mezi sousedními čarami, které leží proti sobě, je návrh. Konce čar tak dají i hranici uvnitř výplně, která je navržená jen zčásti."""
        kusy = []; D = s.D; shapely.prepare(U)
        for t, r, kol in ((0, vod, svi), (1, svi, vod)):
            for m, (p, iv) in enumerate(r):
                for x, y in iv:
                    for p2, iv2 in r[m + 1:]:
                        if p2 - p > 1.35 * D:
                            break
                        nasel = False
                        for x2, y2 in iv2:
                            o = min(y, y2) - max(x, x2)
                            if o < .5 * min(y - x, y2 - x2) and not (o > -D and max(y - x, y2 - x2) < 1.6 * D):
                                continue
                            h = np.array([(x, p), (y, p), (y2, p2), (x2, p2)]); h = Polygon(h[:, ::-1] if t else h); h = h if h.is_valid else h.convex_hull; g = h.intersection(U)
                            if g.area < .75 * h.area:
                                continue
                            stred, a1, a2 = (p + p2) / 2, max(x, x2), min(y, y2); k = [any(e <= stred <= f for e, f in l) for q, l in kol if a1 < q < a2 and any(e - 2 * D < stred < f + 2 * D for e, f in l)]
                            if k and np.mean(k) < .5:            # kolmé čáry tu mají mezeru: mezi dvěma návrhy je pruh dnešního stavu
                                continue
                            kusy.append(g); nasel = True
                        if nasel:
                            break
        return sjednot(kusy).buffer(.05) if kusy else Polygon()

    def dukaz(s, i, X):
        """Délka čar mřížky v kusu X souvislé plochy i: (chybí proti pravidelné síti, vidět, nejisté, zakryté). Čáry po samém okraji se nepočítají."""
        X = X.buffer(-min(.8, .5 * X.area / max(X.length, 1e-6))); cekam, L = 0, {1: 0, 0: 0, 2: 0}
        if X.is_empty:
            return 0, 0, 0, 0
        b = X.bounds
        for t in (0, 1):
            lo, hi = b[1 - t], b[3 - t]; stred = (lo + hi) / 2; usecka = lambda p, x, y: ((x, p), (y, p)) if t == 0 else ((p, x), (p, y)); C = s.C.get((i, t, 1))
            if C:
                vzd = lambda l: min(np.hypot(max(lo - l[0], 0, l[0] - hi), max(b[t] - y, 0, x - b[t + 2])) for x, y in l[1]); ref = min(C, key=lambda l: (vzd(l), abs(l[0] - stred)))[0]
                P = ref + s.D * np.arange(np.ceil((lo - ref) / s.D), np.floor((hi - ref) / s.D) + 1)
                cekam += shapely.length(shapely.intersection(shapely.linestrings([usecka(p, b[t] - 1, b[t + 2] + 1) for p in P]), X)).sum() if len(P) else 0
            for druh in L:
                q = [usecka(p, x, y) for p, l in s.C.get((i, t, druh), []) if lo <= p <= hi for x, y in l if y > b[t] and x < b[t + 2]]
                L[druh] += shapely.length(shapely.intersection(shapely.linestrings(q), X)).sum() if q else 0
        return max(cekam - L[0] - L[1], 0), L[1], L[0], L[2]


def podle_mrizky(V, P, zakl, sirky, pasy=()):
    """Stav výplní podle bílé mřížky: [(pořadí, kód, plocha, navržená)]. Navržené je místo, kam mřížka opravdu sahá:
    výplň navrženou jen zčásti rozdělí čáry výkresu (hranice parcel, obrys plochy změny), jinak konce čar mřížky."""
    G = np.array([p[2] for p in P], dtype=object); sk = np.arange(len(P)) if len(P) < 2500 else puvodni(P); TY = collections.defaultdict(list); U, KU = [], []
    for i, p in enumerate(P):
        TY[p[1]].append(i)
    for k, ii in TY.items():
        for g in plochy(sjednot(G[ii]).buffer(.12)):
            U.append(g); KU.append(k)
    a, b = STRtree(U).query(shapely.point_on_surface(G), predicate='intersects'); m = np.array([P[i][1] == KU[j] for i, j in zip(a, b)], bool); ku = np.full(len(P), -1); ku[a[m]] = b[m]; zaklad = [(0, 0, 0)] * len(U)
    for i in np.argsort(shapely.area(G)):
        if ku[i] >= 0:
            zaklad[ku[i]] = zakl[P[i][0]]
    M = Mrizka(V, U, zaklad, sirky); D = M.D; print(f'  mřížka po {D:.2f} bodech')
    if not D:
        return [(*p, False) for p in P]
    if len(P) >= 2500 and np.mean([len(e) <= 5 and (np.abs(np.diff(e[:, 1])) < .005).any() for e in (shapely.get_coordinates(g) for g in G)]) > .5:
        sk = np.where(ku >= 0, ku, len(U) + np.arange(len(P)))        # export rozřezaný na vodorovné pruhy: hranice původních výplní dají jen čáry výkresu
    chybi = lambda u, x: x.area > .15 * D * D and (lambda c, v, n, _: c >= max(2.5, .3 * D, n) and v < .5 * c)(*M.dukaz(u, x))       # čáry mřížky by tu být měly a nejsou
    S, smes, st = collections.defaultdict(list), collections.defaultdict(list), np.zeros(len(P), int); pas = np.zeros(len(P), bool)
    for k, *body in pasy:                        # pás návrhu tak úzký, že v něm čáry mřížky nic nedokážou: výplně kolem zadané lomené čáry
        pas |= np.array([p[1] == k for p in P]) & (shapely.distance(shapely.point_on_surface(G), shapely.linestrings(body)) < 1.5)
    st[pas] = 1
    for i, g in enumerate(sk):
        if not pas[i]:
            S[g].append(i)
    for ii in S.values():
        u = ku[ii[0]]; r = M.R.get(u, Polygon()); g = sjednot(G[ii]) if len(ii) > 1 else G[ii[0]]; c, v, n, z = M.dukaz(u, g) if u >= 0 else (0, 0, 0, 0)
        if v < .8:                               # žádná čára jistě vidět není: rozhodne okolní mřížka, nebo čáry schované jen pod popiskem a obrysem
            st[ii] = (not r.is_empty and g.intersection(r).area >= .6 * g.area) or (n >= 2 and z <= .25 * (n + z) and n >= .9 / D * g.area)
        elif any(chybi(u, x) for x in plochy(g.difference(r))):
            smes[u].extend(ii); st[ii] = 2
        else:
            st[ii] = v >= .7 * c or g.intersection(r).area >= .5 * g.area
    out = [(*P[i], bool(st[i])) for i in range(len(P)) if st[i] < 2]
    if smes:
        cary, TC = V.tmave(); nc = 0
        for u, ii in smes.items():
            r = M.R[u]
            for g in plochy(sjednot(G[ii])):
                c = cary[TC.query(g, predicate='intersects')]; F = [x for x in shapely.get_parts(shapely.polygonize([shapely.unary_union([g.boundary, *shapely.intersection(c, g)])])) if g.contains(x.representative_point())] if len(c) else [g]; por, k = P[ii[0]][0], KU[u]; nc += 1
                if sum(f.area for f in F) < .9999 * g.area:      # skoro rovnoběžné čáry: kus, který se nepodařilo složit, nesmí vypadnout
                    F += [x for x in plochy(g.difference(sjednot(F))) if x.area > .01]
                for f in F:
                    q = f.intersection(r); d = [x for x in plochy(f.difference(r)) if chybi(u, x)]; c_, v, _, _ = M.dukaz(u, f)
                    if d and q.area > .3 * D * D and v >= .8:
                        out += [(por, k, x, True) for x in plochy(f.difference(sjednot(d)))] + [(por, k, x, False) for x in d]
                    else:
                        out.append((por, k, f, v >= .7 * c_ if c_ + v >= 2.5 else q.area >= .5 * f.area))
        print(f'  výplní navržených jen zčásti {nc}')
    return out


def vyber(V, typ, H, do=None, oblast=None, krome=None):
    """Výplně, kterým legenda dává typ: [(pořadí, kód, plocha)] a barva výplně na bílém papíře."""
    pr = prep(H); b = H.bounds; P, zaklad = [], {}
    uvnitr = lambda a, o: o[0] <= a[0] and a[2] <= o[2] and o[1] <= a[1] and a[3] <= o[3]
    for s, barva, kr, a, items in V.vyplne:
        if a[2] < b[0] or a[0] > b[2] or a[3] < b[1] or a[1] > b[3] or (a[2] - a[0]) * (a[3] - a[1]) < .25 or (do and s >= do):
            continue
        if (oblast and not uvnitr(a, oblast)) or (krome and uvnitr(a, krome)):
            continue
        k = typ(barva, kr, s)
        g = vypln(items) if k else None
        if g is None or g.area < .25 or not pr.intersects(g):
            continue
        zaklad[s] = tuple(int(round(kr * v + (1 - kr) * 255)) for v in rgb(barva)); P.append((s, k, g))
    P.sort(key=lambda x: x[0])
    return P, zaklad


def prekryvy(P):
    """Později nakreslená výplň má přednost. Překryvy stejného typu vyřeší až sjednocení."""
    G = np.array([p[2] for p in P], dtype=object); K = np.array([p[1] for p in P]); shapely.prepare(G)
    a, b = STRtree(G).query(G, predicate='intersects'); m = (b > a) & (K[a] != K[b]); a, b = a[m], b[m]
    m = shapely.area(shapely.intersection(G[a], G[b])) > .02; d = collections.defaultdict(list)
    for i, j in zip(a[m], b[m]):
        d[i].append(j)
    R = [(s, k, g.difference(sjednot(G[d[i]])) if i in d else g) for i, (s, k, g) in enumerate(P)]
    return [r for r in R if not r[2].is_empty and r[2].area > .1]


def podle_zkratek(V, P, zmeny, podil=.6):
    """Barva patří víc typům: rozhodne zkratka vytištěná uvnitř plochy."""
    z = collections.defaultdict(set)
    for a, b in zmeny:
        z[a].add(b)
    G = [p[2] for p in P]; T = STRtree(G); H = [collections.Counter() for _ in P]; zk = set(z) | {b for s in z.values() for b in s}
    for t, b in V.texty:
        if t in zk:
            for i in T.query(b, predicate='intersects'):
                if G[i].intersection(b).area >= podil * b.area:
                    H[i][t] += 1
    out = []
    for (s, k, g), h in zip(P, H):
        kand = [(n, t) for t, n in h.items() if k in z and t in z[k]]
        out.append((s, max(kand)[1] if kand and not h.get(k) else k, g))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# Obrázek -> plochy
# ---------------------------------------------------------------------------------------------------------------------
def polygony(f, tridy, mina, z, off=(0, 0), sieve=60):
    """Rastr tříd (1.. = index do tridy) na mnohoúhelníky v bodech PDF."""
    if f.max() == 0:
        return []
    f = rasterio.features.sieve(f, sieve, connectivity=4) if sieve and f.size > sieve else f
    return [(*tridy[int(v) - 1], shapely.transform(shape(s), lambda c: (c + np.array(off)) / z)) for s, v in rasterio.features.shapes(f, mask=f > 0, connectivity=4) if shape(s).area >= mina]


def nejblizsi(lab, dosah):
    """Pixely bez třídy (čáry, písmo) dostanou třídu nejbližšího pixelu do vzdálenosti dosah."""
    d, li = cv2.distanceTransformWithLabels((lab == 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ids = np.zeros(li.max() + 1, lab.dtype); ids[li[lab > 0]] = lab[lab > 0]
    f = ids[li]; f[d > dosah] = 0
    return f


def trida_barvy(img, barvy, tol, maska=None):
    a = img.astype(np.int16); lab = np.zeros(a.shape[:2], np.uint8)
    for i, c in enumerate(barvy):
        lab[(np.abs(a - np.array(c, np.int16)) <= tol).all(2)] = i + 1
    if maska is not None:
        lab[~maska] = 0
    return lab


def z_der(V, P, H, pal, z=5.0, tol=6, okno=260):
    """Místa bez vektorové výplně (návrh je ve výkresu vyplněný vzorkem): typ se přečte z barvy v obrázku."""
    # hranice obce v datech je zjednodušená na desítky metrů, u kraje obce proto s přesahem
    U = sjednot(p[2] for p in P).buffer(.25).buffer(-.25); G = [g for g in plochy(H.buffer(20).difference(U)) if g.area > 6 and 2 * g.area / g.length > .9]
    obrys = sjednot(Polygon(x.exterior) for x in plochy(U.buffer(1))); barvy = [rgb(h) for h, _ in pal]; tridy = [(k, 2) for _, k in pal]; out = []
    for g in G:
        b = g.bounds
        for x in np.arange(b[0] - 2, b[2] + 2, okno):
            for y in np.arange(b[1] - 2, b[3] + 2, okno):
                c = (x, y, min(x + okno, b[2] + 2), min(y + okno, b[3] + 2))
                if min(c[2] - c[0], c[3] - c[1]) < 1 or not g.intersects(box(*c)):
                    continue
                img, off = V.obraz(c, z); m = id_mapa([g.buffer(1)], img.shape[:2], z, off) >= 0; lab = trida_barvy(img, barvy, tol, m)
                for i in np.unique(lab[lab > 0]):          # drobné náhodné shody pryč
                    n, cc, st, _ = cv2.connectedComponentsWithStats((lab == i).astype(np.uint8), connectivity=4); bad = st[:, 4] < 12; bad[0] = False; lab[bad[cc]] = 0
                if not lab.any():
                    continue
                f = nejblizsi(lab, 4 * z); f[~m] = 0
                # skutečná plocha má barvu typu na podstatné části, náhodná shoda (čára, písmo, okolí obce) jen na kousku
                n, cc = cv2.connectedComponents((f > 0).astype(np.uint8), connectivity=4)
                f[(np.bincount(cc[lab > 0], minlength=n) < .15 * np.bincount(cc.ravel(), minlength=n))[cc]] = 0
                f = cv2.medianBlur(f, 9); f[~m] = 0
                for k, s, h in polygony(f, tridy, 20, z, off):
                    for t in plochy(h.intersection(g.buffer(.3))):
                        # šedý pás za hranicí obce má barvu výroby, plocha to není
                        if t.area > 1 and 2 * t.area / t.length > 1.2 and not (k == 'VL' and t.intersection(obrys).area < .5 * t.area):
                            out.append((k, s, t))
    return out


def z_obrysu(V, P, X, pal, sirka, z=6.0, tol=6):
    """Plocha změny vyplněná vzorkem přes starší výplň: v obrysu změny je ve výkresu vidět jiný typ, než má výplň pod ním."""
    O = [g for d in V.p.get_cdrawings() if d['type'] == 's' and d.get('color') and max(d['color']) < .05 and round(d.get('width') or 0, 2) == sirka for g in [vypln(d['items'])] if g is not None and g.area > 20]
    N = sjednot([g for _, s, g in X if s == 2]).buffer(.4); barvy = [rgb(h) for h, _ in pal]; kody = [k for _, k in pal]; G = [p[2] for p in P]; T = STRtree(G); out = []
    for o in O:
        for x in plochy(o.difference(N)):
            if x.area < 12 or 2 * x.area / x.length < 1.2:
                continue
            img, off = V.obraz(x.buffer(1).bounds, z); lab = trida_barvy(img, barvy, tol, id_mapa([x.buffer(-.3)], img.shape[:2], z, off) >= 0); c = collections.Counter({kody[i - 1]: 0 for i in np.unique(lab) if i})
            for i, n in zip(*np.unique(lab[lab > 0], return_counts=True)):
                c[kody[i - 1]] += int(n)
            if not c:
                continue
            (k, n), pod = c.most_common(1)[0], collections.Counter()
            for i in T.query(x, predicate='intersects'):
                pod[P[i][1]] += G[i].intersection(x).area
            if n >= .6 * sum(c.values()) and n > .8 * z * z and pod and pod.most_common(1)[0][0] != k and pod.get(k, 0) < .3 * x.area:
                print(f'  změna přes starší výplň: {k} místo {pod.most_common(1)[0][0]}, {x.area:.0f} bodů, [{x.centroid.x:.0f}, {x.centroid.y:.0f}]'); out.append((k, 2, x))
    return out


def z_mrizek(V, P, H, pal, tol, zkratky, z=6.0):
    """Návrh je bílá plocha s řídkou mřížkou v barvě typu: díru mezi výplněmi rozdělí černé čáry výkresu a každý kus dostane typ podle barvy čar uvnitř."""
    U = sjednot(p[2] for p in P).buffer(.15).buffer(-.15); barvy = [rgb(h) for h, _ in pal]; kody = [k for _, k in pal]; ZK = [(t, b.centroid) for t, b in V.texty if t in kody or t == 'PV']; out = []
    cary = shapely.linestrings([(a, b) for d in V.p.get_cdrawings() if d['type'] in ('s', 'fs') and d.get('color') and max(d['color']) < .05 for i in d['items'] if i[0] == 'l' for a, b in [i[1:3]] if a != b]); T = STRtree(cary)
    for g in plochy(H.difference(U)):
        if g.area < .8 or 2 * g.area / g.length < .5:
            continue
        b = g.buffer(1).bounds; img, off = V.obraz(b, z); m = id_mapa([g.buffer(-.2)], img.shape[:2], z, off) >= 0; lab = trida_barvy(img, barvy, tol, m)
        for i in np.unique(lab[lab > 0]):              # náhodné shody na hranách písma pryč
            n, cc, st, _ = cv2.connectedComponentsWithStats((lab == i).astype(np.uint8), connectivity=8); bad = np.maximum(st[:, 2], st[:, 3]) < 1.2 * z; bad[0] = False; lab[bad[cc]] = 0
        K = [q for q in shapely.get_parts(shapely.polygonize([shapely.unary_union([g.boundary, *shapely.intersection(cary[T.query(g, predicate='intersects')], g)])])) if g.contains(q.representative_point())]
        M = id_mapa(K, img.shape[:2], z, off); typ = [None] * len(K)
        for i in range(len(K)):
            c = collections.Counter()
            for l, n in zip(*np.unique(lab[(M == i) & (lab > 0)], return_counts=True)):
                c[kody[l - 1]] += int(n)
            if c and sum(c.values()) >= max(10, .012 * K[i].area * z * z):
                typ[i] = c.most_common(1)[0][0]
        for t, q in ZK:                                # kus bez čar mřížky: zkratka vytištěná uvnitř
            for i, k in enumerate(K):
                if typ[i] is None and k.area > 8 and k.contains(q):
                    typ[i] = t
        for _ in range(4):                             # drobky (písmo, kousky pod čarami) po sousedovi s nejdelší společnou hranicí
            nove = {}
            for i, k in enumerate(K):
                if typ[i] is None:
                    s = [(k.boundary.intersection(K[j].buffer(.02)).length, j) for j in range(len(K)) if typ[j] and K[j].distance(k) < .02]
                    if s and max(s)[0] > .2 * k.length:
                        nove[i] = typ[max(s)[1]]
            if not nove:
                break
            for i, t in nove.items():
                typ[i] = t
        vsechny = [(t, b.centroid) for t, b in V.texty if t in zkratky]
        for i, k in enumerate(K):                      # pás bez čar mřížky má zkratku vedle sebe; drobná plocha bez výplně (kaple) je dnešní stav
            if typ[i] is None and k.area > .8:
                s = [(k.distance(q), t) for t, q in (ZK if k.area > 15 else vsechny) if k.distance(q) < 10]
                if s:
                    t = min(s)[1]; out.append((t, 2 if k.area > 15 or t == 'DS' else 1, k))
        out += [(t, 2, k) for t, k in zip(typ, K) if t]
    return out


def sit_mrizky(a, m, z):
    """Mřížka návrhu v obrázku leží na jedné pravidelné síti přes celý list: perioda a fáze v obou směrech."""
    w = ((a >= 250).all(2) & m).astype(np.uint8); tl = cv2.dilate(cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), np.ones((5, 5), np.uint8)); w &= 1 - np.minimum(tl, 1); L = int(8 * z)

    def perioda(s):
        x = np.nonzero(s > 0)[0]; q = s[x].astype(float); P = np.arange(30, 60, .005); r = np.array([abs((q * np.exp(2j * np.pi * x / p)).sum()) for p in P])
        p = P[r.argmax()]; return p, (np.angle((q * np.exp(2j * np.pi * x / p)).sum()) / (2 * np.pi) * p) % p, r.max() / q.sum()
    return perioda(cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((L, 1), np.uint8)).sum(0)), perioda(cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((1, L), np.uint8)).sum(1))


def z_obrazku(V, c, L, H0, H):
    """Celý výkres je obrázek: souvislé kousky přesné barvy, návrh podle bílých čar na síti, čáry a písmo doplní okolí."""
    info = V.p.get_image_info(xrefs=True)[0]; pix = fitz.Pixmap(V.doc, info['xref']); a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3]; z = pix.width / V.w
    (px, fx, rx), (py, fy, ry) = sit_mrizky(a, id_mapa([H0], a.shape[:2], z) >= 0, z); print(f'  obrázek {pix.width} × {pix.height}, mřížka po {px:.2f} a {py:.2f} px (shoda {rx:.2f}, {ry:.2f})')
    kody = list(c['barvy'].values()); lab = trida_barvy(a, [rgb(h) for h in c['barvy']], 1); bila = (a >= 250).all(2) & (lab == 0)
    x, y = np.arange(a.shape[1]), np.arange(a.shape[0]); sit = np.zeros(a.shape[:2], bool); sit[:, np.abs((x - fx + px / 2) % px - px / 2) <= 1.2] = True; sit[np.abs((y - fy + py / 2) % py - py / 2) <= 1.2, :] = True
    k3 = np.ones((3, 3), np.uint8); u_cary = cv2.dilate(cv2.dilate((bila & sit).astype(np.uint8), np.ones((5, 5), np.uint8)) & bila.astype(np.uint8), k3) > 0
    mimo = id_mapa([H], a.shape[:2], z) < 0; lab[mimo] = 0; f = np.zeros(a.shape[:2], np.uint8)
    for i in range(1, len(kody) + 1):
        m = lab == i
        if m.any():
            n, cc, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=4); na, u = np.bincount(cc[m & sit], minlength=n), np.bincount(cc[m & u_cary], minlength=n)
            ok = st[:, 4] >= 10; ok[0] = False; nv = ok & (u > 1.5 * na) & (u >= 6); f[ok[cc]] = 2 * i - 1; f[nv[cc]] = 2 * i
    f = nejblizsi(f, 14); f[mimo] = 0; f = cv2.medianBlur(f, 5); tridy = [(k, s) for k in kody for s in (1, 2)]
    # tenké rámy územních rezerv (jen obrys v barvě typu) nejsou plochy: pryč a doplnit okolím
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)); ram = np.zeros(f.shape, bool)
    for v, (k, s) in enumerate(tridy, 1):
        m = (f == v).astype(np.uint8)
        if k in ('SV', 'HU', 'OK', 'OV', 'DD', 'BI', 'BV') and m.any():
            r = m & (1 - np.minimum(cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_OPEN, K), np.ones((5, 5), np.uint8)), 1)); n, cc, st, _ = cv2.connectedComponentsWithStats(r, connectivity=8)
            ok = (st[:, 4] >= 700) & (np.maximum(st[:, 2], st[:, 3]) > 67); ok[0] = False; ram |= ok[cc]
    g = f.copy(); g[ram] = 0; f = np.where(ram, nejblizsi(g, 1e9), f).astype(np.uint8)
    return polygony(f, tridy, 12, z, sieve=80)


def mozaika(V):
    """Výkres uložený jako obrázek, i rozřezaný na pruhy a dlaždice: jeden rastr celého listu a kolik pixelů má bod."""
    I = V.p.get_image_info(xrefs=True); hl = max(I, key=lambda i: i['width'] * i['height']); z = hl['width'] / (hl['bbox'][2] - hl['bbox'][0])
    a = np.full((int(round(V.h * z)) + 2, int(round(V.w * z)) + 2, 3), 255, np.uint8)
    for i in I:
        x, y = int(round(i['bbox'][0] * z)), int(round(i['bbox'][1] * z))
        if abs(i['width'] / (i['bbox'][2] - i['bbox'][0]) / z - 1) > .01:          # znak obce a jiné vložené obrázky
            continue
        q = fitz.Pixmap(V.doc, i['xref']); q = q if q.n == 3 and q.colorspace.name == 'DeviceRGB' else fitz.Pixmap(fitz.csRGB, q)
        d = np.frombuffer(q.samples, np.uint8).reshape(q.height, q.width, q.n)[max(0, -y):, max(0, -x):, :3]; y, x = max(0, y), max(0, x); d = d[:a.shape[0] - y, :a.shape[1] - x]; a[y:y + d.shape[0], x:x + d.shape[1]] = d
    return a, z


def bila_mrizka(a, uvnitr, p, prah):
    """Čáry bílé mřížky v obrázku: jas bílé, světlejší než okolí po obou stranách, rovné a stejná čára leží i o periodu vedle. Bílé okraje písmen tím neprojdou."""
    jas = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY); jas[~uvnitr] = 0; n, dl = int(round(p)), max(6, int(.6 * p)); out = np.zeros_like(jas)
    for svisle in (0, 1):
        t = np.ascontiguousarray(jas.T) if svisle else jas; w = ((cv2.morphologyEx(t, cv2.MORPH_TOPHAT, np.ones((9, 1), np.uint8)) >= 10) & (t >= prah)).astype(np.uint8)
        h = cv2.morphologyEx(cv2.morphologyEx(w, cv2.MORPH_CLOSE, np.ones((1, 5), np.uint8)), cv2.MORPH_OPEN, np.ones((1, dl), np.uint8)); s = cv2.dilate(h, np.ones((5, 1), np.uint8)); v = np.zeros_like(h); v[n:] |= s[:-n]; v[:-n] |= s[n:]; h &= v
        out |= h.T if svisle else h
    # osamocené rovné kousky (písmo) pryč: shluk musí mít čar aspoň za čtyři periody
    k = int(p) | 1; m, cc, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(out, np.ones((k, k), np.uint8)), connectivity=8); dost = np.bincount(cc[out > 0], minlength=m) >= 4 * p * 2.5; dost[0] = False
    out[~dost[cc]] = 0
    return out


def spolecna_sit(a, uvnitr, p0):
    """Perioda a fáze mřížky návrhu, když leží na jedné síti přes celý list: [(perioda, fáze) řádků, sloupců]. Měří se jen shluky čar, které samy periodu drží."""
    mn = cv2.min(cv2.min(a[..., 0], a[..., 1]), a[..., 2]); mn[~uvnitr] = 0; out = []
    for t in (mn, np.ascontiguousarray(mn.T)):
        w = ((cv2.morphologyEx(t, cv2.MORPH_TOPHAT, np.ones((9, 1), np.uint8)) >= 24) & (t >= 170)).astype(np.uint8); h = cv2.morphologyEx(cv2.morphologyEx(w, cv2.MORPH_CLOSE, np.ones((1, 5), np.uint8)), cv2.MORPH_OPEN, np.ones((1, int(1.6 * p0)), np.uint8))
        k = int(p0) | 1; n, cc, _, _ = cv2.connectedComponentsWithStats(cv2.dilate(h, np.ones((k, k), np.uint8)), connectivity=8); y, x = np.nonzero(h); l = cc[y, x]; e = np.exp(2j * np.pi * y / p0)
        m = np.bincount(l, minlength=n); sh = np.hypot(np.bincount(l, e.real, n), np.bincount(l, e.imag, n)) / np.maximum(m, 1); q = np.bincount(y[((m >= 300) & (sh > .75))[l]], minlength=len(t)).astype(float); r = np.nonzero(q)[0]; q = q[r]
        P = np.arange(p0 * .99, p0 * 1.01, .0005); R = np.array([abs((q * np.exp(2j * np.pi * r / u)).sum()) for u in P]) / q.sum(); p = P[R.argmax()]
        out.append((p, np.angle((q * np.exp(2j * np.pi * r / p)).sum()) / (2 * np.pi) * p % p)); print(f'  síť mřížky: perioda {p:.3f} px, shoda {R.max():.2f}')
    return out


def doklady_site(a, K, zname, pal, sit):
    """Podél čar sítě: kde je na barvě plochy bílá čára (návrh) a kde je barva plochy bez ní (stav)."""
    plus, minus = np.zeros(K.shape, np.uint8), np.zeros(K.shape, np.uint8); pal = pal.astype(np.float32)
    for osa, (p, f) in enumerate(sit):
        A, k, zn = (a, K, zname) if osa == 0 else (np.ascontiguousarray(a.transpose(1, 0, 2)), np.ascontiguousarray(K.T), np.ascontiguousarray(zname.T)); pl, mi = np.zeros(k.shape, np.uint8), np.zeros(k.shape, np.uint8)
        for y in np.arange(f, k.shape[0] - 8, p):
            y = int(round(y))
            if y < 8 or not k[y].any():
                continue
            # 0 barva plochy, 1 bílá; rozhoduje nejhorší kanál, modrá hranice zastavěného území jinak na zelené ploše vypadá jako bílá
            B = pal[k[y]]; D = 255 - B; podil = lambda dy: np.where(D >= 24, (A[y + dy].astype(np.float32) - B) / np.maximum(D, 24), np.where(A[y + dy] >= B - 40, 9, -1)).min(1)
            t = np.max([podil(d) for d in (-2, -1, 0, 1, 2)], axis=0); vedle = np.minimum(podil(-6), podil(6)); v = ((t >= .3) & (vedle < .5) & (k[y] > 0)).astype(np.uint8)[None]
            v = cv2.morphologyEx(cv2.morphologyEx(v, cv2.MORPH_CLOSE, np.ones((1, 3), np.uint8)), cv2.MORPH_OPEN, np.ones((1, 6), np.uint8))[0]; pl[y - 1:y + 2, v > 0] = 1; mi[y, (t < .2) & (zn[y] > 0)] = 1
        plus |= pl if osa == 0 else pl.T; minus |= mi if osa == 0 else mi.T
    return plus, minus


def z_rastru(V, c, L, H0, H):
    """Výkres jako obrázek s barvami legendy (i mírně zašuměnými z JPEG): typ dá barva, čáry a písmo doplní okolí, návrh se pozná podle bílé mřížky."""
    a, z = mozaika(V); b = H.bounds; o = (max(0, int(b[0] * z)), max(0, int(b[1] * z))); a = np.ascontiguousarray(a[o[1]:int(b[3] * z) + 1, o[0]:int(b[2] * z) + 1]); p = c['perioda'] * z
    tol = c.get('tol', 1); jpeg = tol > 4; uvnitr = id_mapa([H], a.shape[:2], z, o) >= 0; m3 = np.ones((3, 3), np.uint8); elip = lambda d: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(d) | 1,) * 2)
    print(f'  obrázek {a.shape[1]} × {a.shape[0]}, {z:.3f} px na bod'); s = cv2.medianBlur(a, 3) if jpeg else a; kody = list(dict.fromkeys(c['barvy'].values())); lab = np.zeros(a.shape[:2], np.uint8); shluky = lambda m, co=4: cv2.connectedComponentsWithStats(m, connectivity=co)
    v_mezich = lambda h: cv2.inRange(s, tuple(int(v) for v in np.maximum(np.array(rgb(h)) - tol, 0)), tuple(int(v) for v in np.minimum(np.array(rgb(h)) + tol, 255))) // 255
    for i, k in enumerate(kody):
        m = np.zeros(a.shape[:2], np.uint8)
        for h in (h for h, x in c['barvy'].items() if x == k):
            m |= v_mezich(h)
        # hrany písma a čar mají v JPEG náhodné barvy, zůstane jen to, kam se vejde 3 × 3 px
        lab[(cv2.morphologyEx(m, cv2.MORPH_OPEN, m3) if jpeg else m) > 0] = i + 1
    lab[~uvnitr] = 0

    def ramy(f, trida):                          # územní rezerva je jen tenký rám v barvě typu, uvnitř platí dnešní plocha
        ram = np.zeros(f.shape, bool)
        for t in trida:
            m = (f == t).astype(np.uint8)
            if m.any():
                m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) if jpeg else m; r = m & (1 - np.minimum(cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_OPEN, elip(c.get('ram_px', 13))), np.ones((5, 5), np.uint8)), 1)); n, cc, st, _ = shluky(r, 8)
                dl = np.maximum(st[:, 2], st[:, 3]) > (2 * p if jpeg else 6 * p); dl[0] = False; ram |= dl[cc]
        return ram

    def cisti(f, i, mensi=1.1):                             # popisek uvnitř návrhu mřížku přeruší a naopak bílé okraje písma ji napodobí
        n2, n1 = (f == 2 * i + 2).astype(np.uint8), (f == 2 * i + 1).astype(np.uint8)
        if n2.any():
            n, cc, st, _ = shluky(cv2.dilate(n2, elip(.45 * p)), 8); px = np.bincount(cc[n2 > 0], minlength=n); malo = px < mensi * p * p; malo[0] = False; f[(n2 > 0) & malo[cc]] = 2 * i + 1; n2[malo[cc]] = 0
            R = cv2.morphologyEx(n2, cv2.MORPH_CLOSE, elip(1.7 * p)); n, cc, st, _ = shluky(n1); uv = np.bincount(cc[(n1 > 0) & (R > 0)], minlength=n)
            dovnitr = (uv > .7 * st[:, 4]) & (st[:, 4] < 3 * p * p); dovnitr[0] = False; f[dovnitr[cc]] = 2 * i + 2

    f = np.zeros(a.shape[:2], np.uint8); tridy = [(k, s) for k in kody for s in (1, 2)]
    for i, k in enumerate(kody):
        m = (lab == i + 1).astype(np.uint8)
        if m.any():
            n, cc, st, _ = shluky(m); ok = st[:, 4] >= (24 if jpeg else 10); ok[0] = False; f[ok[cc]] = 2 * i + 1
    if not c.get('sit'):                         # mřížka bez společné sítě: kousek návrhu má bílé čáry kolem sebe
        u_cary = cv2.dilate(bila_mrizka(a, uvnitr, p, c.get('bila', 250)), np.ones((5, 5), np.uint8)) > 0
        for i, k in enumerate(kody):
            m = (f == 2 * i + 1).astype(np.uint8)
            if m.any():
                n, cc, st, _ = shluky(m); okraj = (m > 0) & (cv2.erode(m, m3) == 0); u, ob = np.bincount(cc[okraj & u_cary], minlength=n), np.bincount(cc[okraj], minlength=n)
                nv = (u >= 6) & (u >= .3 * ob) & (st[:, 4] <= 3 * p * p); nv[0] = False; f[nv[cc]] = 2 * i + 2; cisti(f, i)
    if c.get('ramy'):
        f[ramy(f, [t + 1 for t, (k, st) in enumerate(tridy) if k in c['ramy']])] = 0
    for k, okno in c.get('ramy_v', []):          # zbytek rámu, který srostl s plochou vedle: opsáno z výkresu (EPSG:3857)
        i = kody.index(k); f[((f == 2 * i + 1) | (f == 2 * i + 2)) & (id_mapa([L.do_pdf(box(*okno))], f.shape, z, o) >= 0)] = 0
    for k, d in c.get('spoj', {}).items():                    # úzký pruh (potok) přerušovaný čarami přes něj
        i = kody.index(k); m = cv2.morphologyEx((f == 2 * i + 1).astype(np.uint8), cv2.MORPH_CLOSE, elip(d * z)); f[(m > 0) & (f == 0) & (lab == 0)] = 2 * i + 1
    for h, (k, sire) in c.get('pruhy_cary', {}).items():      # silnice nakreslená jen jako silná čára
        f[(cv2.morphologyEx(v_mezich(h), cv2.MORPH_OPEN, elip(sire)) > 0) & uvnitr] = 2 * kody.index(k) + 1
    f = nejblizsi(f, c.get('dosah', 12) * z); f[~uvnitr] = 0; f = cv2.medianBlur(f, 5)
    if c.get('sit'):                             # mřížka na jedné síti přes celý list: stav nebo návrh podle čar sítě v okně jedné periody, zvlášť pro každý typ
        K = rasterio.features.sieve((f + 1) // 2, 120, connectivity=4); sit = spolecna_sit(a, uvnitr, p); plus, minus = doklady_site(a, K, lab, np.array([(255, 255, 255)] + [rgb(next(h for h, x in c['barvy'].items() if x == k)) for k in kody]), sit); S = np.zeros(K.shape, np.uint8); w = (int(p * 1.15) | 1,) * 2
        for i, k in enumerate(kody):
            m = K == i + 1
            if k not in c['sit'].split():        # legenda návrh tohoto typu nemá
                S[m] = 1
            elif m.any():
                ep, em = (cv2.boxFilter(((q > 0) & m).astype(np.float32), -1, w, normalize=False) for q in (plus, minus)); S[m & (ep + 3 * em >= 25)] = 1; S[m & (ep >= 25) & (ep > 3 * em)] = 2
        S = np.maximum(nejblizsi(S, 1e9), 1); S[K == 0] = 0; cary = np.zeros(K.shape, np.uint8)
        for osa, (q, u) in enumerate(sit):
            for y in np.arange(u, K.shape[osa] - 1, q):
                y = int(round(y)); cary[(slice(max(0, y - 1), y + 2), slice(None)) if osa == 0 else (slice(None), slice(max(0, y - 1), y + 2))] = 1
        for i, k in enumerate(kody):             # shluk návrhu musí mít bílou na většině svých čar sítě, okraj popisku ji má jen na kousku
            m = ((K == i + 1) & (S == 2)).astype(np.uint8)
            if m.any():
                n, cc, st, _ = shluky(m, 8); je, ma = np.bincount(cc[(m > 0) & (plus > 0)], minlength=n), np.bincount(cc[(m > 0) & (cary > 0)], minlength=n); podil = je / np.maximum(ma, 1)
                vel = st[:, 4] / p / p; je = (podil >= .5) & (vel >= 15) | (podil >= .58) & (vel >= 7)
                if k in c.get('sit_prisne', ''):          # světle zelená plocha a bílý okraj popisku: rozhodne jen skoro úplná mřížka
                    je = (podil >= .76) & (vel >= 2.5)
                je[0] = True; S[(m > 0) & ~je[cc]] = 1
        for k, okno in c.get('navrh_v', []):     # návrh menší než dvě oka mřížky: opsáno z výkresu (EPSG:3857)
            q = L.do_pdf(box(*okno)); S[(K == kody.index(k) + 1) & (id_mapa([q], K.shape, z, o) >= 0)] = 2
        f = np.where(K > 0, 2 * (K.astype(np.uint8) - 1) + S, 0).astype(np.uint8)
        for i, k in enumerate(kody):
            if k in c['sit'].split():
                cisti(f, i, 0)
        f = cv2.medianBlur(f, 5)
    return [(k.rstrip('*'), 2 if k.endswith('*') else s, g) for k, s, g in polygony(f, tridy, 12, z, o, sieve=c.get('sito', 80))]


# ---------------------------------------------------------------------------------------------------------------------
# Skládání výsledku
# ---------------------------------------------------------------------------------------------------------------------
def sloz(X, zac=.15, mina=.5):
    """Plochy stejného kódu a stavu dohromady, mezery užší než 0,3 bodu (půl metru) se zacelí."""
    G = collections.defaultdict(list)
    for k, s, g in X:
        G[(k, int(s))].append(g)
    return [(k, s, q) for (k, s), gs in G.items() for q in plochy(shapely.make_valid(sjednot(gs).buffer(zac, join_style='mitre').buffer(-zac, join_style='mitre'))) if q.area >= mina]


def uhlad(Q, mala=15, tenka=1.6):
    """Drobky stavu u návrhu stejného typu (a naopak) převezmou stav většího souseda."""
    for _ in range(2):
        G = [q[2] for q in Q]; T = STRtree(G); n = 0; out = []
        for i, (k, s, g) in enumerate(Q):
            if g.area < mala or 2 * g.area / max(g.length, 1e-6) < tenka:
                o = g.buffer(.4); S = {1: 0., 2: 0.}
                for t in T.query(o, predicate='intersects'):
                    if t != i and Q[t][0] == k and G[t].area > g.area:
                        S[Q[t][1]] = max(S[Q[t][1]], G[t].boundary.intersection(o).length)
                if S[3 - s] > .12 * g.length and S[3 - s] > S[s]:
                    s = 3 - s; n += 1
            out.append((k, s, g))
        Q = sloz(out)
        if not n:
            break
    return Q


def zapln(Q, sirka=6.0, z=4.0):
    """Úzké mezery uvnitř obce (lem ÚSES, rám rezervy, čára) doplní nejbližší plocha, široké prázdné místo zůstane prázdné."""
    U = sjednot(q[2] for q in Q); obrys = sjednot(Polygon(x.exterior) for x in plochy(U)); G = [q[2] for q in Q]; T = STRtree(G); nove, n = [], 0
    for g in plochy(obrys.difference(U)):
        if g.area < .3 or (2 * g.area / g.length > sirka and g.area > 60):
            continue
        n += 1; o = g.buffer(.6); j = [i for i in T.query(o, predicate='intersects')]
        if not j:
            continue
        if g.area < 12 or len({Q[i][:2] for i in j}) == 1:
            i = max(j, key=lambda i: G[i].intersection(o).area); nove.append((*Q[i][:2], g)); continue
        b = g.buffer(2).bounds; off = (int(b[0] * z), int(b[1] * z)); tv = (int((b[3] - b[1]) * z) + 3, int((b[2] - b[0]) * z) + 3)
        if tv[0] * tv[1] > 4e7:
            continue
        t = sorted({Q[i][:2] for i in j}); lab = np.zeros(tv, np.uint8); M = id_mapa([G[i] for i in j], tv, z, off)
        lab[M >= 0] = np.array([t.index(Q[i][:2]) + 1 for i in j], np.uint8)[M[M >= 0]]; f = nejblizsi(lab, 1e9); f[id_mapa([o], tv, z, off) < 0] = 0
        for k, s, h in polygony(f, t, 4, z, off, sieve=0):
            nove += [(k, s, x) for x in plochy(h.intersection(g)) if x.area > .05]
    print(f'  úzké mezery: {n}'); return sloz(list(Q) + nove)


def oznac(V, Q, vzor, jen):
    """Označení konkrétní plochy změny (Z12, P2/n…) vytištěné uvnitř plochy návrhu.

    Kde označení říká i typ (K-PV-12: skupina typ ve vzoru, D09 = doprava: slovník jen), dostane ho jen plocha toho typu. Popisek úzké
    plochy (silnice, prostranství) bývá vedle ní, proto se v tom případě hledá i kousek opodál.
    """
    I = [[] for _ in Q]
    if vzor:
        G = [q[2] for q in Q]; T = STRtree(G); r = re.compile(vzor)
        for t, b in V.texty:
            m = r.match(t)
            if not m:
                continue
            typ = m['typ'] if 'typ' in r.groupindex else None; zac = next((z for p, z in jen.items() if t.startswith(p)), None)
            sedi = lambda i: Q[i][1] == 2 and (typ is None or Q[i][0] == typ) and (zac is None or Q[i][0][0] in zac)
            j = [i for i in T.query(b, predicate='intersects') if sedi(i)] or ([i for i in T.query(b, predicate='dwithin', distance=6) if sedi(i)] if typ or zac else [])
            if j:
                i = max(j, key=lambda i: (G[i].intersection(b).area, -G[i].distance(b)))
                if t not in I[i]:
                    I[i].append(t)
    cisla = lambda t: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', t)]
    return [', '.join(sorted(x, key=cisla)) or None for x in I]


def zjednodus(gm, tol):
    """Společná hranice dvou ploch zůstane po zjednodušení společná."""
    def ocisti(g):
        out = [Polygon(q.exterior, [r for r in q.interiors if Polygon(r).area > 4]) for q in plochy(shapely.make_valid(shapely.remove_repeated_points(g, .3)))]
        return [q for q in out if q.area > 4]
    parts = [(i, p) for i, g in enumerate(gm) for q in ocisti(g) for p in plochy(shapely.set_precision(q, .05))]; A = np.array([p for _, p in parts], dtype=object); S = np.empty(len(A), dtype=object)

    def zkus(I):
        try:
            S[I] = shapely.coverage_simplify(A[I], tol)
        except Exception:
            if len(I) == 1:
                S[I[0]] = A[I[0]].simplify(tol * .4)
            else:
                zkus(I[:len(I) // 2]); zkus(I[len(I) // 2:])
    if len(A):
        zkus(np.arange(len(A)))
    out = [[] for _ in gm]
    for (i, _), g in zip(parts, S):
        out[i] += plochy(shapely.make_valid(g))
    return out


def prvky(Q, L, H, typ, ozn, tol):
    """Plochy v bodech PDF jako záznamy souboru: t typ standardu, r kód v plánu (když se liší), c stav, i označení, g kroužky v EPSG:3857."""
    shapely.prepare(H); gm = [L.do_mapy(q[2]) for q in Q]; gm = [g if H.contains(g) else g.intersection(H) for g in gm]; F = []
    for (k, s, _), l, i in zip(Q, zjednodus(gm, tol), ozn):
        t = typ.get(k, k)
        if t not in STD:
            raise SystemExit(f'typ {t} (kód plánu {k}) není v jednotném standardu')
        for q in l:
            if q.area >= 8:
                q = orient(q, -1)          # vnější kroužek po směru hodin, díry proti (jako ArcGIS), appka podle toho kreslí obrys
                g = [[[round(x, 1), round(y, 1)] for x, y in r.coords] for r in [q.exterior, *q.interiors] if Polygon(r).area > 4]
                F.append({'t': t, **({'r': k} if k != t else {}), 'c': s, 'i': i, 'g': g})
    return F


KROK = .1


def rozdily(r):
    """Kroužek jako posuny mezi body v násobcích kroku (jako data/hranice_obci.json), soubor je tak poloviční. Uzavírací bod se nepíše."""
    o = []; x = y = 0
    for a, b in r[:-1]:
        i, j = round(a / KROK), round(b / KROK); o += [i - x, j - y]; x, y = i, j
    return o


# ---------------------------------------------------------------------------------------------------------------------
# Obec
# ---------------------------------------------------------------------------------------------------------------------
def nachod(V, H, body=()):
    """Náchod: typ podle barvy a krytí, návrh je šrafa skoro bílou barvou #fffafa, od 586100. objektu se kreslí jen popisky."""
    P, zakl = vyber(V, lambda b, kr, s: NACHOD.get((b, round(kr, 1))) or NACHOD.get((b, None)), H, do=586100)
    # technická infrastruktura je ve výkresu složená z ploch VD, TI a VL přes sebe, platí fialová TI
    P = sorted([(9999.5 if k == 'TI' and s < 9999 else s, 'PVn' if k == 'PV' and s > 8000 else k, g) for s, k, g in P], key=lambda x: x[0]); zakl[9999.5] = (0, 0, 0)
    P = podle_zkratek(V, P, [('PVn', 'PV'), ('PVn', 'VL'), ('PVn', 'DS3'), ('VL', 'DS3'), ('VL', 'PV'), ('SM', 'VZ'), ('VZ', 'SM')]); P = prekryvy([(s, 'PV' if k == 'PVn' else k, g) for s, k, g in P])
    # garáže (DS3) mají stejnou barvu jako TI, odliší je zkratka vedle
    ZK = {(t, round(b.bounds[0]), round(b.bounds[1])): b for t, b in V.texty if t in ('DS1', 'DS2', 'DS3', 'DS4', 'TI')}
    gar = [g for g in plochy(sjednot(p[2] for p in P if p[1] == 'TI').buffer(.15).buffer(-.15)) if {k[0] for k, b in ZK.items() if g.distance(b) < 4} == {'DS3'}]
    P = [(s, 'DS3' if k == 'TI' and any(g.intersection(x.buffer(.3)).area > .5 * g.area for x in gar) else k, g) for s, k, g in P]
    f = podil_bile(V, [(s, k, g.buffer(-.4)) for s, k, g in P], zakl, 2.0, (255, 250, 250)); X = [(s, k, 2 if k in NACHOD_NAVRH and x >= .045 else 1, g) for (s, k, g), x in zip(P, f)]
    return [(k, n, g) for s, k, st, h in X for n, g in (bez_srafy(V, s, h, zakl, body) if st == 2 else [(1, h)])]


def bez_srafy(V, s, g, zakl, body=(), z=3.0, okno=11):
    """Výplň se šrafou návrhu jen na části: kus mezi čarami výkresu, kde šrafa chybí, je dnešní stav."""
    b = g.buffer(2).bounds; img, off = V.obraz(b, z); m = (id_mapa([g.buffer(-.4)], img.shape[:2], z, off) >= 0).astype(np.float32); px = img.astype(np.int16)
    bila = ((np.abs(px - (255, 250, 250)) <= 5).all(2) & (m > 0)).astype(np.float32); n = int(okno * z); de, nu = (cv2.boxFilter(x, -1, (n, n), normalize=False, borderType=cv2.BORDER_CONSTANT) for x in (m, bila))
    prazdno = ((nu < .01 * de) & (de > .12 * n * n) & (m > 0)).astype(np.uint8)      # v okně širším než rozteč šrafy není nic bílého
    if not prazdno.any() and not any(g.contains(Point(*q)) for q in body):
        return [(2, g)]
    # dělicí čáry: hranice parcel a bílý obrys šrafy, o kousek prodloužené, protože ke kraji výplně přesně nedosahují
    cary, TC = V.tmave(); o = box(*b); L = [np.asarray(q.coords) for q in cary[TC.query(o, predicate='intersects')]] + [np.array([p, q]) for _, p, q in V.bile if min(p[0], q[0]) < b[2] and max(p[0], q[0]) > b[0] and min(p[1], q[1]) < b[3] and max(p[1], q[1]) > b[1] and p != q]
    c = [LineString([p - u, q + u]) for p, q in L for u in [(q - p) / max(np.hypot(*(q - p)), 1e-9) * 1.2]]; c = [x for x in shapely.intersection(np.array(c, dtype=object), g) if not x.is_empty] if c else []
    F = [x for x in shapely.get_parts(shapely.polygonize([shapely.unary_union([g.boundary, *c])])) if g.contains(x.representative_point())] if c else [g]
    M = id_mapa(F, img.shape[:2], z, off); i = np.arange(len(F)); A = np.bincount(M[M >= 0], minlength=len(F)); pr = np.bincount(M[(M >= 0) & (prazdno > 0)], minlength=len(F)) / np.maximum(A, 1); bi = np.bincount(M[(M >= 0) & (bila > 0)], minlength=len(F)) / np.maximum(A, 1)
    stav = sjednot([F[k] for k in i if (bi[k] < .012 and pr[k] > .25) or any(F[k].contains(Point(*q)) for q in body)]).buffer(.6).buffer(-.6)
    if stav.is_empty or stav.area < 25:
        return [(2, g)]
    stav = sjednot([stav, *[F[k] for k in i if bi[k] < .012 and F[k].area < 60 and F[k].intersection(stav.buffer(.8)).area > .02 and F[k].boundary.intersection(stav.buffer(.8)).length > .55 * F[k].length]]).buffer(.6).buffer(-.6).intersection(g)
    return [(1, x) for x in plochy(stav)] + [(2, x) for x in plochy(g.difference(stav)) if x.area > .05]


def bez_prekryvu(X):
    """Stav a návrh téhož typu přes sebe: platí návrh, jinak by se plocha v podílech na pozemku počítala dvakrát."""
    N = collections.defaultdict(list)
    for k, s, g in X:
        if s == 2:
            N[k].append(g)
    T = {k: (STRtree(v), v) for k, v in N.items()}; out = []
    for k, s, g in X:
        if s == 1 and k in T:
            j = T[k][0].query(g, predicate='intersects')
            if len(j):
                out += [(k, 1, x) for x in plochy(g.difference(sjednot([T[k][1][i] for i in j]))) if x.area > .02]; continue
        out.append((k, s, g))
    return out


def plochy_vykresu(V, c, L, H0, H, cast):
    """Plochy z vektorového výkresu: [(kód, stav, plocha v bodech PDF)]."""
    std = c.get('std'); pal = {h: k for k, h in STD.items() if k not in STEJNA_BARVA and (std == '*' or k in (std or '').split())} if std else {}
    pal.update(c.get('barvy', {}))
    vz = [(np.array(rgb(h)), k) for h, k in pal.items()]; tol = c.get('tol', 2); memo = {}

    def typ(b, kr, s):
        if b not in memo:
            r = np.array(rgb(b)); d, k = min(((int(np.abs(r - q).max()), k) for q, k in vz), key=lambda x: x[0]); memo[b] = k if d <= tol else None
        k = memo[b]
        return None if k and c.get('do') and s >= c['do'] and k not in c.get('do_krome', []) else k
    oblast = lambda o: [o[0] * V.w, o[1] * V.h, o[2] * V.w, o[3] * V.h] if o else None
    P, zakl = vyber(V, typ, H, oblast=oblast(cast.get('oblast')), krome=oblast(cast.get('krome'))); kryti = {s: kr for s, _, kr, _, _ in V.vyplne}; n0 = len(P); P = prekryvy(P)
    if c.get('zkratky'):
        P = podle_zkratek(V, P, c['zkratky'])
    print(f'  výplní {n0}, po překryvech {len(P)}')
    if c.get('mrizka'):
        X = podle_mrizky(V, P, zakl, c['mrizka'], c.get('navrh_pasy', ())); P, st = [x[:3] for x in X], np.array([x[3] for x in X])
    elif c.get('mrizka_cary'):
        sk = np.arange(len(P)) if len(P) < 2500 else puvodni(P); st = delka_mrizky(V, P, sk, c['mrizka_cary'])[sk] >= .15
    elif c.get('vzor') or c.get('bily_navrh'):
        st = np.zeros(len(P), bool)          # návrh má vzorek místo výplně, doplní ho z_der
    else:
        st = podil_bile(V, P, zakl) >= c['navrh']
        if c.get('navrh_typy'):
            st &= np.array([p[1] in c['navrh_typy'] for p in P])
        if c.get('pruhlednost'):
            st |= np.array([kryti[p[0]] < .95 for p in P])
    if c.get('navrh_body'):                  # proužek změny tak úzký, že se do něj čáry mřížky nevešly
        st = np.array([bool(n) or any(p[2].contains(Point(*q)) for q in c['navrh_body']) for p, n in zip(P, st)])
    X = z_der(V, P, H0, sorted({(h, k) for h, k in pal.items()})) if c.get('vzor') else []
    if c.get('obrys_zmen'):
        Y = z_obrysu(V, P, X, sorted({(h, k) for h, k in pal.items()}), c['obrys_zmen'])
        if Y:
            U = sjednot([y[2] for y in Y]); PS = [(p[0], p[1], x, n) for p, n in zip(P, st) for x in (plochy(p[2].difference(U)) if p[2].intersects(U) else [p[2]]) if x.area > .1]; P, st = [x[:3] for x in PS], np.array([x[3] for x in PS]); X += Y
    if c.get('bily_navrh'):
        X = z_mrizek(V, P, c['_presne'], sorted({(h, k) for h, k in pal.items() if k in c['bily_navrh']}), tol, set(pal.values()))
    if X:                                    # doplněné plochy mají na okraji přesah, vedlejší výplň platí
        TP = STRtree([p[2] for p in P]); X = [(k, n, x) for k, n, g in X for j in [TP.query(g, predicate='intersects')] for x in plochy(g.difference(sjednot([P[i][2] for i in j])) if len(j) else g) if x.area > .3]
    if c.get('pruhy'):                       # bílé šikmé pruhy: mezery mezi nimi patří k ploše, celá je změnou využití
        k0 = c['pruhy']; A = sjednot(p[2] for p in P if p[1] == k0); U = sjednot(p[2] for p in P); mez = [g for g in plochy(A.buffer(3.2).buffer(-3.2).difference(U.buffer(.05))) if g.area > 3]
        R = sjednot(mez).buffer(4).buffer(6).buffer(-6); X += [(k0, 2, g) for g in mez]; st = np.array([bool(n) or (k == k0 and g.intersection(R).area > .6 * g.area) for (s, k, g), n in zip(P, st)])
    if c.get('diry_zkratka'):                # plocha bez výplně (jen mřížka), pozná se podle vytištěné zkratky
        k0 = c['diry_zkratka']; ZK = [b.buffer(-1) for t, b in V.texty if t == k0]; U = sjednot(p[2] for p in P).buffer(.3).buffer(-.3)
        X += [(k0, 1, g) for g in plochy(H0.buffer(3).difference(U)) if g.area > 6 and any(g.intersects(b) for b in ZK)]
    for (s, k, g), n in zip(P, st):
        if k.endswith('!'):
            if not n:
                continue
            k = k[:-1]
        k = next((nk for a, lo, hi, nk in c.get('poradi', []) if a == k and lo <= s <= hi), k)
        X.append((k, 2 if n else 1, g))
    jn, nz = c.get('jen_navrh', {}), c.get('nazvy', {}); X = [(jn[k] if s == 2 and k in jn else nz.get(k, k), s, g) for k, s, g in X]
    for o, (dx, dy) in c.get('vyrezy', []):  # kus obce za okrajem listu je na něm nakreslený zvlášť ve stejném měřítku, jen posunutý
        pos = lambda g, k=1: shapely.transform(g, lambda q: q + k * np.array([dx, dy])); U = sjednot(g for _, _, g in X).buffer(.05)
        X += [(k, s, t) for k, s, g in plochy_vykresu(V, {**c, 'vyrezy': []}, L, pos(H0, -1), pos(H, -1), {'oblast': o}) for t in plochy(pos(g).difference(U)) if t.area > .3]
    return X


def obec(kod, pdf, out):
    c = OBCE[kod]; v = VYKRESY[kod]; t0 = time.time(); print(f'{kod} {c["nazev"]}', flush=True); V = Vykres(os.path.join(pdf, f'{kod}.pdf')); kusy = sorted(plochy(hranice(kod)), key=lambda g: -g.area)
    F, Z, tol = [], [], 2.6 if c.get('postup') in ('obrazek', 'rastr') else 1.0
    for i, cast in enumerate(c.get('casti') or [{}]):
        o = cast.get('oblast'); raster_h = V.p.get_pixmap(matrix=fitz.Matrix(100 / 72, 100 / 72), alpha=False).height if o else 0; raster_w = V.w * 100 / 72
        L = Vlicovani(v['casti'][i]['transformace'] if c.get('casti') else v['transformace'], c.get('dpi', 100), (int(o[0] * raster_w), int(o[1] * raster_h)) if o else (0, 0))
        hm = kusy[cast['kus']] if 'kus' in cast else sjednot(kusy); hp = hranice_presna(kod); H0, H = L.do_pdf(hm), L.do_pdf(hm.buffer(150))
        X = nachod(V, H, c.get('bez_srafy', ())) if c.get('postup') == 'nachod' else z_obrazku(V, c, L, H0, H) if c.get('postup') == 'obrazek' else z_rastru(V, c, L, H0, L.do_pdf(hp.buffer(3)) if hp else H) if c.get('postup') == 'rastr' else plochy_vykresu(V, {**c, '_presne': L.do_pdf(hp.buffer(-3)) if hp else H0}, L, H0, H, cast)
        Q = uhlad(sloz(bez_prekryvu(X)), *((25, 2.5) if c.get('postup') in ('obrazek', 'rastr') else ()))
        for x, y, k, s in c.get('rucne', []):
            Q = [(k or a, s or b, g) if g.contains(Point(x, y)) else (a, b, g) for a, b, g in Q]
        Q = [q for q in zapln(Q) if q[2].area > 1.5]
        for x, y, k in c.get('bez_vyplne', []):    # silnice, kterou výkres nechal bílou
            U = sjednot(q[2] for q in Q); Q += [(k, 1, g) for g in plochy(sjednot(Polygon(p.exterior) for p in plochy(U)).difference(U)) if g.contains(Point(x, y))]
        if not c.get('casti') or 'kus' in cast:
            U = sjednot(q[2] for q in Q); print(f'  pokrytí {100 * U.intersection(H0).area / H0.area:.1f} % (hranice obce je zjednodušená)')
        F += prvky(Q, L, hm.buffer(150), c.get('typ', {}), oznac(V, Q, c.get('oznaceni'), c.get('oznaceni_jen', {})), tol)
        if c.get('zrusene'):
            diry = plochy(H0.difference(sjednot(q[2] for q in Q).buffer(.3)).buffer(.3))
            Z = [[rozdily(r.coords) for r in [q.exterior, *q.interiors]] for x, y in c['zrusene'][1] for g in diry if g.contains(Point(x, y)) for q in [orient(L.do_mapy(g).simplify(1), -1)]]
    d = {'obec': kod, 'zdroj': v['pdf'], 'verze': v['verze'], 'puvod': 'obrázek výkresu v PDF' if c.get('postup') in ('obrazek', 'rastr') else 'vektorový výkres v PDF',
         'pocet': len(F), 'krok': KROK, **({'zruseno': {'co': c['zrusene'][0], 'g': Z}} if Z else {}),
         'f': [{**x, 'g': [rozdily(r) for r in x['g']]} for x in F]}
    s = json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode(); os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, f'{kod}.json'), 'wb') as f:
        f.write(s)
    ha = collections.Counter()
    for x in F:
        ha[x['c']] += Polygon(x['g'][0], x['g'][1:]).area * .4058 / 1e4
    print(f'  ploch {len(F)}, stávající {ha[1]:.0f} ha, navržené {ha[2]:.0f} ha, {len(s) / 1024:.0f} kB (gzip {len(gzip.compress(s, 6)) / 1024:.0f} kB), {time.time() - t0:.0f} s', flush=True)
    return d


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--pdf', required=True, help='adresář s výkresy <kód obce>.pdf')
    ap.add_argument('--obec', type=int, nargs='*', help='jen tyto obce')
    ap.add_argument('--out', default=os.path.join(ROOT, 'data', 'js'))
    a = ap.parse_args()
    for k in a.obec or OBCE:
        obec(k, a.pdf, a.out)

# Regulativy: Brtnice (586943)

Výtah číselných podmínek pro kartu parcely, soubor `data/regulativy/586943.json`. Okres Jihlava, Kraj Vysočina. Vytěženo 16. 12. 2026.

## Zdroj a ověření verze

| | |
|---|---|
| Plán | Územní plán Brtnice, **úplné znění po změně č. 2**: ÚP účinný od 9. 11. 2010, změna č. 1 od 3. 1. 2012, změna č. 2 od **29. 8. 2016** |
| Soubor | `TXT_39176577_Z2_2_UZ.pdf`, v registru kraje „Textová část“ úplného znění, 60 stran, 735 375 B. Titul „PRÁVNÍ STAV PO ZMĚNĚ Č. 2“, říjen 2016, projektant Ing. arch. Jiří Hašek |
| URL | https://gispbox.kr-vysocina.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=4173 (server ho posílá jako `inline`, odkaz `#page=` funguje) |
| Čísla stran | **pdfPosun = 1**: strana PDF = tištěné číslo + 1. Ověřeno na 59 z 60 stran (PDF 2 nese „- 1 -“, PDF 14 „- 13 -“, PDF 45 „- 44 -“, PDF 60 „- 59 -“). |

Ověření verze:

1. **Evidence NGÚP** (`byTerritory/v2?codeMunicipality=586943`) má ÚP (účinnost 2010-11-09), změnu č. 1 (2012-01-03), změnu č. 2 (2016-08-29) a „Změnu č. 3 Územního plánu Brtnice“ ve stavu **Projednávaná dokumentace** (lastUpdated 2026-05-21).
   - Údaj „3 změny, poslední 7. 7. 2025“ v `docs/regulativy/leady.md` a v `dist/obce.json` je chybný.
   - Pochází ze záznamu **„Změna č. 14 ÚP Chotěboř“** (eupc 973891953285, účinnost 2025-07-07), který NGÚP chybně vede i u Brtnice. Týž záznam je správně u Chotěboře (568759).
2. **Registr ÚPD Kraje Vysočina** (`ag_service.php?command=content&UZEMNI_PUSOBNOST_KOD=586943`):
   - datum účinnosti 29. 8. 2016, úplné znění ano;
   - `idZmenyUplneZneni` = `idZmenyPoslPlatna` = 2, `idZmenyPoslNeplatna` = 3;
   - změna č. 3 zahájena 6. 3. 2024, bez data účinnosti. Poznámka registru: zveřejněno 21. 5. 2026, veřejná projednání 22. a 24. 6. 2026, „Nyní se vyhodnocují stanoviska dotčených orgánů a řeší se dohody.“
3. **Návrh změny č. 3** (DIS projekt s.r.o., květen 2026; text v rozsahu změn FILE_ID=54958, text s vyznačením změn FILE_ID=54959) má prázdné „Datum nabytí účinnosti“. **Hodnoty z něj jsem nepřebíral.**
4. **Web obce** (brtnice.cz) automatickému přístupu vrací mezistránku na ochranu proti „nadměrnému automatizovanému přístupu“ s odkazem „klikněte zde“. Neobcházel jsem ji.

Závěr: platné je úplné znění po změně č. 2. Změna č. 3 se projednává.

Co by změna č. 3 změnila (jen pro představu, z návrhu FILE_ID=54959):
- převede kódy na jednotný standard (BR → BI, BD → BH, RR → RI, KV → OK, PD → PU, H → WT, LK → ZK aj.);
- přidá nové typy, např. SX (nejvýš 2 NP + podkroví, s. 75 návrhu), VL.x (21,5 m, s. 80) a HU (8 m, s. 82);
- přidá limity zastavěné plochy 40 m² (rekreační chaty, zázemí zahrad).

Až nabude účinnosti, změní se kódy v datech kraje a JSON bude potřeba přepracovat.

## Párování s daty kraje

- **Vrstva** `UPD_Hlavni_vykres_vse/MapServer/7`, RC_UPD 39176577, RC_ZMENY 2: 28 kódů KOD (BD, BR, DP, DS, DU, DX, DZ, H, KV, LK, LP, OP, OS, OV, PD, RH, RR, RZ, SC, SV, TI, VD, VP, VZ, ZO, ZS, ZT, ZZ). To je přesně 21 + 7 typů plánu (s. 42 a 43), `kody` proto nejsou potřeba.
- **Čísla ploch data nemají**, OZNACENI se rovná KOD. `plochy` proto nejsou. Podmínky zastavitelných ploch jsou u typu v `navrh`, jeden řádek na skupinu se stejnou podmínkou.
- **STAV_ID je u všech 2 740 ploch 1**, i u zastavitelných. Například KV má v datech jen 2 plochy, a to zastavitelné KV 1 a KV 2.
  - Karta tak podle dnešního `regPlan` bere každou plochu jako stabilizovanou a řádky `navrh` neukáže.
  - Hlavní řádky (výška, zeleň) proto uvádějí obojí, stabilizované i zastavitelné plochy. `stabilizovane` jsem nepoužil, karta by je ukázala i na zastavitelných plochách.
- Brtnice ve vrstvě jednotného standardu není. Karta dostane typ z vrstvy 7 (KOD).

## Tabulka typů

Citace jsou doslovné z PDF, včetně překlepů, nejvýš 15 slov. Zastavitelnost (KZP), zeleň u bydlení a minimální výměru pozemku plán Brtnice nestanoví u žádného typu.

| Kód | Plocha | Hodnota | Str. | Citace |
|---|---|---|---|---|
| BR | Bydlení v rodinných domech | stabilizované: podle převládající výšky v sídle, bez čísla | 44 | „U stabilizovaných ploch BR výšková hladina zástavby musí respektovat převládající výšku zastavění v sídle.“ |
| BR | | zastavitelné: podle tabulky ploch | 44 | „U nově vymezených zastavitelných ploch je maximální počet nadzemních podlaží v podmínkách využití zastavitelných ploch.“ |
| BR | BR 2 Niva II | RD nejvýš 2 NP + podkroví, bytové domy 3 NP + podkroví | 13 | „Výstavba bytových domů o max. 3 nadzemním podlaží + podkroví.“ |
| BR | BR 2 | 2 ha → veřejné prostranství 1000 m² | 13 | „Pro každé 2 ha plochy bude vymezena plocha veřejného prostranství 1000 m2“ |
| BR | BR 3, 4, 5, 7 (Brtnice) | nejvýš 2 NP + podkroví | 13 | „Výstavba RD o max. 2 nadzemním podlaží + podkroví.“ |
| BR | BR 6, 8, 9 (Brtnice), BR 15 až 65 (místní části) | nejvýš 1 NP + podkroví | 13–25 | „Výstavba RD o max. 1 nadzemním podlaží + podkroví.“ |
| BR | BR 16, 55, 60 | 2 ha → veřejné prostranství 1000 m² (územní studie) | 16–24 | „V územní studii bude pro každé 2 ha plochy vymezena plocha veřejného prostranství 1000 m2“ |
| BD | Bydlení v bytových domech | nejvýš 4 NP (zastavitelné plochy BD nejsou) | 44 | „musí respektovat převládající výšku zastavění v sídle, max. 4 NP“ |
| RH | Hromadná rekreace | nejvýš 1 NP + podkroví | 45 | „Výstavba objektů o max. 1 nadzemním podlaží + podkroví.“ |
| RR | Rodinná rekreace | nejvýš 1 NP + podkroví, totéž v RR 10 a RR 11 (s. 16, 20) | 45 | „Výstavba objektů o max. 1 nadzemním podlaží + podkroví.“ |
| RZ | Rekreační zahrady | nejvýš 1 NP + podkroví | 45 | „Výstavba objektů o max. 1 nadzemním podlaží + podkroví.“ |
| OV | Veřejná občanská vybavenost | stabilizované a přestavby bez čísla | 46 | „nová zástavby svým výškovým členěním výrazně nepřesáhne výškovou hladinu stávající zástavby občanské vybavenosti“ |
| OV | OV 1 (přestavba), OV 2 | nejvýš 2 NP + podkroví | 14 | „Případná výstavba objektů o max. 2 nadzemním podlaží + podkroví“ (OV 2) |
| OV | OV 10, OV 11 | nejvýš 1 NP + podkroví | 16–20 | „Výstavba objektů o max. 1 nadzemním podlaží + podkroví.“ (OV 11, s. 20) |
| KV | Komerční občanská vybavenost | KV 1, KV 2 nejvýš 2 NP + podkroví | 14 | „Výstavba objektů o max. 2 nadzemním podlaží + podkroví“ |
| KV | | velkoplošný prodej nad 200 m² jen podmíněně přípustný | 46 | „Areály velkoplošného prodeje a služeb nad 200m2 prodejní nebo odbytové plochy“ |
| OS | Sport a tělovýchova | stabilizované bez podmínky, plochy změn podle tabulky | 47 | „U ploch změn podle podmínek využití zastavitelných ploch.“ |
| OS | OS 1, OS 11 | nejvýš 2 NP + podkroví | 14–19 | „Výstavba objektů o max. 2 nadzemních podlažích + podkroví.“ (OS 11, s. 19) |
| OS | OS 4, 5, 19, 10, 13, 15, 16, 20 | nejvýš 1 NP + podkroví | 14–25 | „Zástavba do 1 nadzemního podlaží + podkroví.“ (OS 19, s. 15) |
| OS | OS 17, OS 18 | 2 ha → veřejné prostranství 1000 m² | 22 | „V územní studii bude pro každé 2 ha plochy vymezena plocha veřejného prostranství 1000 m2“ |
| OS | OS 20 | provozní pásmo toku 6 m | 25 | „Respektovat provozní pásmo toku 6 m od břehové hrany“ |
| SC | Smíšené centrální | velkoplošný prodej nad 200 m² nepřípustný; výška bez čísla | 48 | „Nepřípustné jsou areály velkoplošného prodeje a služeb nad 200m2 prodejní nebo odbytové plochy“ |
| SV | Smíšené venkovské | nejvýš 2 NP + podkroví (zastavitelné plochy SV nejsou) | 49 | „U stabilizovaných ploch max. výška 2 NP + podkroví.“ |
| VD | Drobná a řemeslná výroba | stabilizované nejvýš 8 m | 51 | „U stabilizovaných ploch VD je max. výška staveb stanovena na 8 m.“ |
| VD | VD 1, 2, 3 (Brtnice) | nejvýš 10 m | 15 | „Maximální výška staveb bude 10 m.“ |
| VD | VD 10 (přestavba), 11, 12, 13 | nejvýš 8 m | 17–20 | „Maximální výška staveb bude 8 m.“ |
| VP | Průmyslová výroba a skladování | stabilizované nejvýš 10 m | 51 | „U stabilizovaných ploch je max. výška staveb stanovena na 10 m.“ |
| VP | VP 1 Jihlavská | nejvýš 12 m, zeleň nejméně 25 % | 16 | „Maximální výška staveb bude 12 m.“ / „Minimální podíl zeleně v ploše bude 25%.“ |
| VP | VP 2 U mrazíren | nejvýš 10 m, zeleň nejméně 25 % | 16 | „Maximální výška staveb bude 10 m.“ / „Minimální podíl zeleně v ploše bude 25%.“ |
| VZ | Zemědělská výroba | stabilizované nejvýš 10 m | 51 | „U stabilizovaných ploch je max. výška staveb stanovena na 10 m.“ |
| VZ | VZ 10, VZ 15 | nejvýš 12 m | 19–25 | „Maximální výška staveb bude 12 m.“ |
| VZ | VZ 11 Malé | nejvýš 8 m | 19 | „Maximální výška staveb bude 8 m.“ |
| VZ | VZ 12, VZ 14, VZ 16 | nejvýš 10 m | 20–24 | „Výška zástavby do 10 m.“ (VZ 16, s. 20) |

Bez číselné podmínky (`bezPodminek`):
- PD, ZS, DS, DU, DP, DZ, DX, TI mají „Nejsou stanoveny.“ (s. 47 až 50);
- H, ZO, ZT, ZZ, LP, OP, LK nemají oddíl prostorového uspořádání (s. 52 až 55);
- zastavitelné plochy těchto typů (PD 1, ZS 2, DS 3, TI 1, DP 10 aj.) číselnou podmínku nemají.

## Obecné číselné podmínky (`obecne`)

| Podmínka | Str. | Citace |
|---|---|---|
| Plochy pro trvalé bydlení nejméně 25 m od lesa, OP lesa 50 m | 7 | „Ve vzdálenosti min. 25 m od lesních pozemků … neumísťovat plochy pro trvalé bydlení“ |
| OP ČOV 50 m (Brtnice) a 30 m (místní části), bez bydlení | 7 | „ochranné pásmo ploch pro ČOV Brtnice je navrženo 50 m, ČOV Dolní Smrčné 30 m“ |
| Plochy nad 2 ha: 1000 m² veřejného prostranství na 2 ha | 34–35 | „vymezena veřejná prostranství o výměře nejméně 1000 m2 na každé dva hektary“ |
| 2. etapa až po zahájení výstavby na 75 % ploch 1. etapy | 59 | „přípustné po zahájení výstavby na 75 % ploch 1. etapy“ |

Koridory silnic (K2 a K4: 30 m v zastavěném území, 80 m mimo něj, s. 25 a 30) do JSON nejdou, karta je bere z jiných vrstev.

## Nejistoty

1. **Změna č. 3 se projednává.** Po vydání se změní kódy typů v datech kraje (BR → BI atd.) a nejspíš i hodnoty. JSON pak bude potřeba přepracovat.
2. **STAV_ID je v datech kraje všude 1.** Karta proto nepozná zastavitelnou plochu a `navrh` neukáže. Hlavní řádky nesou rozpětí pro stabilizované i zastavitelné plochy. Konkrétní hodnotu pro plochu musí uživatel dohledat podle lokality (Brtnice, nebo místní část).
3. **Čísla ploch data nemají** (OZNACENI = KOD). Plochy BR 2, VD 1 apod. tak karta nerozliší, `plochy` jsou prázdné.
4. Výška ve stabilizovaných plochách BR, OV, KV, OS a SC je **bez čísla** („podle převládající výšky v sídle“, „nepřesáhne výškovou hladinu…“). Karta tam ukáže slovní podmínku, nebo „neurčuje“.
5. **Infotext v datech kraje** má u BR chybné lokality: BR9 jako „Dolní Smrčné“ (v PDF Rokštýnská, k. ú. Brtnice, s. 13) a BR16 jako „Jestřebí u Brtnice“ (v PDF Dolní Smrčné, s. 16). Hodnoty jsem bral jen z PDF.
6. Plán píše „nadzemním podlaží“ i „nadzemních podlažích“ nejednotně. V JSON je jednotně „NP“.
7. NGÚP vede u Brtnice chybně změnu č. 14 ÚP Chotěboř (viz výše). Opravu NGÚP neřeším, jen upozorňuji pro `leady.md`.

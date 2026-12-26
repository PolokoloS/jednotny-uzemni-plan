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

## Využití ploch a co se smí (20. 12. 2026)

Klíče `vyuziti` a `smi` u typů v `data/regulativy/586943.json` (hlavní, přípustné, podmíněně přípustné a nepřípustné využití se stranou; verdikty pro rodinný dům, bytový dům, chatu, obchod a služby, dílnu a výrobu: 0 ne, 1 za podmínek, 2 ano).

### Zdroj

- Textová část úplného znění ÚP Brtnice po změně č. 2 (znovu stažená ze stejné adresy jako regulativy). Tištěná strana = PDF − 1 (sedí s patičkou „- m -“).
- Kapitola 6 na s. 41 až 55: výčet typů s. 42 a 43, podmínky typů od s. 43 (BR) do s. 55 (konec LK).
- Doplňkově: s. 13 (BR 2 Niva II připouští bytové domy), s. 40 (podmínky pro části ploch v ÚSES), s. 42 (obecná pravidla stupňů přípustnosti), s. 58 (územní rezervy).

### Rozsah

- 28 typů: 13 z `typy` a 15 z `bezPodminek`. Všechny jsou v textu pod stejným kódem, žádný nechybí.
- `nazev`: u 13 typů z regulativů ponechán, u 15 ostatních podle nadpisu v textu (např. „9) Komunikační plochy veřejných prostranství - PD“).
- DS, DU, DP, DZ a DX nemají oddíl podmíněně přípustného využití, proto prázdný seznam.

### Postřehy k textu

- Zjevné překlepy jsem ve výtahu opravil: „zřízení“ na zařízení (DS až DX), „trávní“ na travní (LK), „sociálních péči“ na sociální péči (OV), „ze silným“ na se silným (VZ).
- OP (s. 54): ve větě o podmíněně přípustných činnostech chybí „nesmí“. Vytěženo v tomto smyslu (jako u LK) a uvedeno v položce.
- TI (s. 50): věta „…je pouze zařízení sloužící obsluze těchto území“ je useknutá, vedená jako přípustné „jen zařízení sloužící obsluze těchto území“.
- KV (s. 46): v podmíněně přípustném se sport a hromadná rekreace opakují dvakrát, vytěženo jednou.

### Sporné verdikty

1. BR, bytový dům 1: podmíněně přípustný jen tam, kde to uvádí regulativ plochy. V tabulce ploch to má jen BR 2 Niva II (s. 13), v ostatních plochách BR fakticky ne.
2. BD, dílna 0: plán uvádí jen zařízení služeb souvisejících s bydlením, řemesla ani výrobu ne.
3. RH, bytový dům 1: bydlení je podmíněně přípustné bez určení typu domu. Bytové domy plán výslovně neuvádí.
4. RH, chata 0: plocha je pro hromadnou rekreaci, individuální chaty plán neuvádí (na rozdíl od RR a RZ).
5. RZ, chata 1: rekreační objekty jsou přípustné, individuální rekreační chaty ale plán výslovně řadí do podmíněně přípustných.
6. SV, chata 1: rekreace je přípustná obecně, rekreační chalupy ale jen podmíněně, a to ve stávajících objektech.
7. OV a OS, rodinný dům 1: bydlení jen jako byt správce (v OV podmíněně, v OS přípustně). Podle pravidel verdiktů (`docs/regulativy/regulativy.md`) je služební byt 1. Bytový dům dostal 0.
8. VD, VP a VZ, rodinný dům 0: bydlení je výslovně nepřípustné, podmíněně přípustné jsou jen byty správců. Kdyby měl i tady platit výklad „služební byt = 1“, bylo by to u VP a VZ 1. U VD to zůstává 0, protože VD výslovně vylučuje bydlení v RD.
9. KV, obchod 1, a SC, obchod 1: obchod je v přípustném (KV), resp. hlavním využití (SC), velkoplošný prodej nad 200 m² je ale v KV jen podmíněně přípustný a v SC nepřípustný (26. 12. 2026 přísnější pravidlo: limit nebo podmínka v textu znamená Za podmínek).
10. VP, obchod 1: přípustné jsou jen plošně a dopravně náročné komerční aktivity a služby, občanská vybavenost je nepřípustná.
11. VZ, obchod 1: plán si tu odporuje. Obchod a služby jsou v přípustném, obchodní a komerční aktivity zároveň v podmíněně přípustném. Zvolil jsem opatrnější verdikt.
12. PD, obchod 0: přípustné je občanské vybavení slučitelné s účelem veřejného prostranství, zástavba budovami je ale nepřípustná.
13. Plochy dopravy (DS, DU, DP, DZ, DX), OP a LK, vše 0 s důvodem „plán … neuvádí“: nepřípustné je tu formulováno jen obecně (narušení hlavního využití, rozpor s ochranou přírody, nevratné znehodnocení zeleně). Stavby, které neodpovídají členění ploch, navíc vylučuje s. 42.

### Poznámky k vytěžení

- Všech 28 kódů je v kapitole 6 definováno pod stejným zápisem (výčet typů s. 42 a 43, podmínky s. 43 až 55); číslování odstavců v textu nesedí (VD má 20, VP i VZ 21), na obsahu to nic nemění.
- BR: bytové domy jsou podmíněně přípustné jen v plochách, jejichž regulativ to uvádí; v tabulce zastavitelných ploch je to jen BR 2 Niva II (s. 13, bytové domy nejvýš 3 NP + podkroví).
- V částech ploch zařazených do ÚSES (biocentra, biokoridory) platí místo podmínek typu podmínky ÚSES ze s. 40: stavby tam nelze umísťovat ani v zastavěném území a zastavitelných plochách, kromě vodohospodářských, dopravních a technických staveb za stanovených podmínek. V územních rezervách R1, R2 a RK6 platí podmínky rezerv (s. 58).
- Obecně na s. 42: stavby, které vymezenému členění ploch neodpovídají, nelze umístit, a výčet nepřípustného nevyjmenovává činnosti v jasném rozporu s hlavním využitím. Verdikty s důvodem „plán … v ploše neuvádí“ proto znamenají Ne.

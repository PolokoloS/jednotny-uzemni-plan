# Regulativy: Územní plán Kostelní Radouň (509108)

Audit k `data/regulativy/509108.json`. Hodnoty jsou ručně vytěžené z textové části úplného znění. Citace z PDF jsou doslovné (sloučené jen mezery), nejvýš 15 slov. Názvy z registru a NGÚP a hodnoty z dat kraje jsou doslovné z těchto zdrojů.

## Zdroj a ověření verze

| | |
|---|---|
| Obec | Kostelní Radouň, kód obce **509108**, okres Jindřichův Hradec (ORP Jindřichův Hradec) |
| Plán | Územní plán Kostelní Radouň, **úplné znění po změně č. 2** (ÚP účinný od 28. 10. 2010, změna č. 1 od 8. 8. 2014, změna č. 2 od 29. 12. 2021) |
| Soubor | `KostRa ÚZ.pdf`, v registru textová část úplného znění po změnách č. 1 a 2, 16 stran, 445 905 B, projektant Ing. arch. Zuzana Hudcová, pořizovatel MěÚ Jindřichův Hradec |
| URL | https://twist-gp.kraj-jihocesky.gov.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=52091 |
| Čísla stran | **pdfPosun 0**: tištěné číslo je první řádek každé strany a shoduje se s číslem strany PDF (16 ze 16). |

Ověření, že jde o platnou verzi:

1. **Registr ÚPD Jihočeského kraje** (`ag_service.php?command=content&UZEMNI_PUSOBNOST_KOD=509108`), záznam „Územní plán Kostelní Radouň“ (id 51923769):
   - datum účinnosti 29.12.2021, úplné znění ano,
   - `idZmenyPoslPlatna` = `idZmenyUplneZneni` = 3, tedy změna č. 2, rozpracovaná změna není,
   - text ÚP FILE_ID 12044, změny č. 1 FILE_ID 12050, změny č. 2 FILE_ID 52084, úplné znění FILE_ID 52091.
2. **Změna č. 3**: v registru je jen záznam „Změna č. 3 ÚP Kostelní Radouň (informativní evidence krajského úřadu)“ (id 1000000000232) bez dat a bez dokumentů, poznámka odkazuje na zprávu o uplatňování na webu jh.cz. Evidence NGÚP (`byTerritory/v2?codeMunicipality=509108`):
   - ÚP (2010-10-28), změna č. 1 (2014-08-08) a č. 2 (2021-12-29) jsou vydané,
   - „3. zpráva o uplatňování ÚP Kostelní Radouň“ schválena 4. 6. 2026 (usnesení č. 23/2026 bod č. 6), obsahuje zadání,
   - změna č. 3 jako dokumentace v NGÚP vůbec není. **Změna č. 3 neplatí a v úplném znění není.**
3. **Pokyny pro změnu č. 3** (zpráva FILE_ID 69365, strany 11 a 12 z 13): převod do jednotného standardu a na nový stavební zákon, „Definovat minimální velikost stavebních pozemků min. 1000 m2.“, definovat charakter zástavby (např. „rodinné domy se sedlovou nebo valbovou střechou s 1 NP s podkrovím“), upřesnit podmínky v nezastavěném území (§ 122), podmínky pro obnovitelné zdroje, podnět č. 2 (p. č. 612/23 na zahradu). Podnět č. 3 (pozemky 700 až 800 m² místo minima 1 000 m²) zastupitelstvo zamítlo. Změna č. 3 tedy regulativy SO změní (minimální výměra), dnes ale minimální výměra neplatí.
4. **PDF**: titul „ÚPLNÉ ZNĚNÍ ÚZEMNÍHO PLÁNU KOSTELNÍ RADOUŇ PO ZMĚNĚ Č. 2“, záznam o účinnosti: pořadové číslo poslední změny 2, datum nabytí účinnosti nevyplněné (29. 12. 2021 je z registru a NGÚP). Zastavěné území k 1. 5. 2020 (s. 3).

## Párování s daty kraje

Vrstvy 18 (stav) a 19 (návrh) služby ÚAP Jihočeského kraje (`UAP_ORP`) Kostelní Radouň mají (dotaz 16. 12. 2026): 225 a 33 ploch s OBEC „Kostelní Radouň“, ZDR_POPIS „Kostelní Radouň, zm2, účinnost 29.12.2021“, DATUM_VYD 29. 12. 2021, tedy stav po změně č. 2. CISLO i FV_ARCH jsou prázdné, typ je jen ve FUNKCE_KOD (jednopísmenné kódy minimálního standardu). Ve vrstvě 7 (`UP_PlochyRZV_P`) Kostelní Radouň není, 34 ploch v polygonu obce patří sousednímu Jindřichovu Hradci na hranici.

| FUNKCE_KOD | Stav / návrh | Kód v plánu | Poznámka |
|---|---|---|---|
| SO | 44 / 17 | SO | |
| V | 2 / 1 | V | návrh je L18 |
| NZ | 47 / 0 | NZ | |
| NL | 23 / 0 | NL | |
| NP | 46 / 3 | PP | plochy přírodní včetně PP ÚSES |
| O | 4 / 0 | OV | data nerozlišují OVs (sport) |
| D | 35 / 2 | DI | data nerozlišují DX (polní a lesní cesty) |
| T | 3 / 2 | TI | |
| W | 21 / 0 | VV | |
| P | 0 / 7 | VP | |
| Z | 0 / 1 | VP | jedna návrhová plocha 5 666 m² s obvodem 303 m, podle tvaru nejspíš L4 (VPz, veřejná zeleň) |

Pole `kody` převádí O, D, T, W, NP, P a Z na kódy plánu. Označení lokalit (L1 až L25, P2) data nemají, `plochy` proto v JSON nejsou.

## Struktura podmínek v plánu

Kapitola f) (s. 11 až 15) má definice pojmů (lehký přístřešek, drobné služby), typy ploch SO, OV a OVs, VP a VPz, DI, DX, TI, V, VV, NZ, NL, PP a PP ÚSES a výstupní limity. Číselná je jen výšková regulace SO a V, limit přístaveb v NL a limity 25 m od lesa a 6 m podél toků. Koeficient zastavění, podíl zeleně ani minimální výměru plán nestanoví; urbanistická koncepce (s. 4, bod 7) jen slovně žádá řidší zástavbu s dostatkem zahrad.

## Hodnoty po typech

| Typ | Údaj | Hodnota v JSON | Str. | Citace |
|---|---|---|---|---|
| SO | výška | jedno nadzemní podlaží a podkroví | 12 | „Výšková regulace: jedno nadzemní podlaží + podkroví.“ |
| SO | zastavitelnost, zeleň, výměra | neurčuje (null) | 12, 4 | s. 12: „zástavba nesmí být koncentrovaná, s minimálními plochami parcel (viz kap.c. – Urban. koncepce bod 7.)“; s. 4: „Hustota zástavby nově navržených lokalit musí umožňovat dostatečné plochy pro soukromou zeleň.“ |
| SO | další | drobná výroba, služby a chov zvířat s vlivem nejvýš po hranici vlastního pozemku | 11 | „max. hranice negativního vlivu na hranici vlastního pozemku, parkování na vlastním pozemku“ |
| SO | návrh | v L12, L13, L14 a L19 bydlení jen po prokázání hlukových limitů | 6 (také 11 a 15) | „Bydlení v L12,13, 14 a 19 je možné za podmínky prokázání dodržení hygienických limitů“ |
| SO | stabilizované | v cenné ploše H 1 další zástavba nepřípustná | 3 | „Ve vymezené cenné ploše je nepřípustná další zástavba.“ |
| V | výška | stavby pro výrobu 1 nadzemní podlaží, sedlová střecha | 13 | „Stavby pro výrobu budou mít jedno nadzemní podlaží, sedlovou střechu výrazně nepřevyšující sousední stavby.“ |
| V | zeleň | číselně neurčuje, ochranná zeleň na vlastním pozemku | 13 | „zajistit dostatečnou plochu pro ochrannou zeleň na vlastním pozemku majitele“; „vysoká zeleň po vnějším obvodu areálu“ |
| V | další | ochranné pásmo nejvýš po hranici negativního vlivu | 12–13 | „hranice, kterou nesmí v budoucnu vyhlašované ochranné pásmo překročit“ |
| NL | zastavitelnost | přístavby stávajících trvalých staveb nejvýš o 20 % | 13 | „(nárůst plochy o max. 20% prvně zkolaudované plochy)“; „(max. nárůst o 20% prvně zkolaudované podlahové plochy)“ |
| NZ | výška | včelíny, seníky, přístřešky jen jako lehké přístřešky, přízemní | 11 (13) | s. 13: „přístřešků pro chovaná zvířata a zvěř formou lehkých přístřešků“; s. 11: „Prostorové uspořádání: stavba přízemní, podlaha na úrovni terénu.“ |
| NZ | další | stavby pro bydlení a rekreaci nepřípustné | 13 | „Nepřípustné jsou zejména stavby pro rekreaci, bydlení“ |
| PP | výška | včelíny a seníky jen jako lehké přístřešky, přízemní | 11 (9, 13) | s. 13: „zřizování účelových staveb včelínů a seníků, pokud neohrozí hlavní funkci“; s. 9: „vždy formou lehkých přístřešků“ |
| VP | zastavitelnost | nejsou určeny k zastavění | 12 | „Plochy veřejných prostranství nejsou určeny k zastavění s výjimkou výše uvedeného přípustného a podmíněného využití.“ |
| OV, OVs, DI, DX, TI, VV | – | bez číselných podmínek (`bezPodminek`) | 12–13 | OV: „Jiné plochy se nenavrhují, jejich realizace je umožněna v plochách SO.“ |

## Zastavitelné plochy

Tabulka na s. 5: L1, L2, L3, L5, L8, L9, L10, L12 až L17, L19, L23, L24 a L25 jsou SO; L4 je VPz; L11 je TI (kompostování, sběrný dvůr); L18 je V; L20 je DI (koridor místní komunikace s alejí). Plocha přestavby P2 mění OV na SO (s. 6). Číselné podmínky lokality nemají. Slovně: L1 a L5 přístup z místní komunikace, L3 přístup k L4, L8 až L10 ochranná zeleň, L24 respektovat záplavové území a biokoridor (s. 5), hluk v L12 až L14 a L19 (v `navrh` u SO). Územní studie, regulační plán ani dohoda o parcelaci nejsou (s. 16). Etapizace: nejdřív technická infrastruktura, potom stavba (s. 16).

## Obecné podmínky (`obecne`)

| Podmínka | Str. | Citace |
|---|---|---|
| Stavby nejméně 25 m od hranice lesa | 14 | „neumisťovat stavby blíže než 25 m od hranic ploch lesních (PUPFL)“ |
| Podél vodních toků jednostranný manipulační pruh 6 m | 15 | „respektovat 6 m široký jednostranný manipulační pruh podél vodních toků“ |
| Parkování na vlastním stavebním pozemku | 7 | „umístění odstavných a parkovacích stání je nutné řešit na vlastním stavebním pozemku“ |
| Záplavové území: žádné stavby ani oplocení, ke stávajícím stavbám žádné přístavby | 10 | „V ploše záplavového území nesmí být zřizovány ani žádné skládky, drobné stavby, oplocení apod.“; „k nim nebudou povolovány přístavby ani samostatně stojící drobné stavby“ |

Mimo `obecne` zůstaly nečíselné zákazy: chaty pro individuální rekreaci (s. 5, bod 10), větrné elektrárny (s. 4 a 9) a výčet staveb přípustných v nezastavěném území (s. 9, bod 11).

## Nejistoty

1. SO nemá koeficient zastavění, zeleň ani minimální výměru. Odkaz „s minimálními plochami parcel“ na s. 12 vede na bod 7 na s. 4, který číslo nemá. Minimální výměru 1 000 m² teprve žádají pokyny pro změnu č. 3.
2. Mapování dat: O → OV (OVs se nerozliší), D → DI (DX se nerozliší), NP → PP, Z → VP (jedna návrhová plocha, nejspíš L4 VPz). VP a VPz mají v plánu jedinou společnou podmínku, na kartě to nic nemění.
3. Podmínka „přízemní“ u NZ a PP je z definice lehkého přístřešku (s. 11). NZ na lehké přístřešky odkazuje přímo (s. 13), u PP platí přes bod 11 na s. 9 (nezastavěné území).
4. Podmíněně přípustné využití SO na s. 11 jmenuje jen L12, L13 a L14, s. 6 a 15 i L19. JSON drží verzi s L19.
5. L7 popisuje text (s. 5) jako zastavitelnou SO, v tabulce zastavitelných ploch chybí. Etapizace (s. 16) píše „Lokalita L 5, plocha pro výrobu“, ale L5 je SO a výroba je L18; zřejmě přežitek starší verze.
6. Datum účinnosti v záznamu o účinnosti v PDF chybí, 29. 12. 2021 je z registru a NGÚP.

## Využití ploch a co se smí (20. 12. 2026)

Klíče `vyuziti` a `smi` u typů v `data/regulativy/509108.json` (hlavní, přípustné, podmíněně přípustné a nepřípustné využití se stranou; verdikty pro rodinný dům, bytový dům, chatu, obchod a služby, dílnu a výrobu: 0 ne, 1 za podmínek, 2 ano).

### Zdroj

- textová část (úplné znění po změně č. 2), kapitola f „Stanovení podmínek pro využití ploch s rozdílným způsobem využití…“, **s. 11 až 15**: definice pojmů s. 11, SO s. 11 až 12, OV a OVs, VP a VPz, DI, DX a TI s. 12, V s. 12 až 13, VV, NZ a NL s. 13, PP s. 13 až 14, PP ÚSES s. 14, výstupní limity s. 14 až 15.
- Mimo kapitolu f, protože na ni typy odkazují nebo platí plošně: urbanistická koncepce s. 4 až 5 (bod 10: „Plochy pro individuální rekreaci formou chat jsou nepřípustné.“), koncepce krajiny s. 9 (bod 11: v nezastavěném území nepřípustné stavby pro bydlení a rekreaci; NZ na něj odkazuje).
- Z definic pojmů (s. 11) jsem do položek doplnil omezení: drobné služby (kapacitně malé, vliv po hranici pozemku, parkování na pozemku), chov a zemědělství v drobném měřítku (pro domácí potřebu), lehký přístřešek (NZ), stavby pro myslivost a hospodaření v lese (NL).

### Čísla stran

Tištěné číslo strany se shoduje s číslem strany PDF (pdfPosun 0).

### Rozsah

12 typů, všechny zadané kódy v textu nalezeny. OV a OVs mají společný nadpis i podmínky (OV dostal celé hlavní využití, protože data kraje OVs nerozlišují; OVs jen sportovní část). VPz je pod VP (společné podmínky, soubor obce VPz převádí na VP). Hlavní využití plán u VP nestanoví, nepřípustné u V, přípustné u TI a VV: seznamy jsou prázdné.

### Sporné verdikty

- **SO bytový dům 1**: plán říká jen „bydlení“; výška 1 NP + podkroví a koncepce (nezahušťovat zástavbu) bytové domy prakticky vylučují, text je ale výslovně nezakazuje (L2 leží u „stávající bytové zástavby“).
- **SO a V chata 0 se stranou 5**: opírá se o bod 10 urbanistické koncepce mimo kapitolu f; typy samy stavby pro rodinnou rekreaci neuvádějí.
- **V rodinný a bytový dům 1**: bydlení je podmíněně přípustné podle výstupních limitů (ojediněle, ochrana před negativními vlivy, hlukové limity); bytové domy plán neuvádí.
- **V obchod 1**: služby jsou podmíněně přípustné, prodej jen jako součást výroby v hlavním využití.
- **OV obchod 0**: hlavní využití vyjmenovává jen veřejnou správu, klubovnu, ochranu obyvatelstva a sport a nepřípustné je „jiné než uvedené“, přestože ve stávající ploše OV je obecní úřad s prodejnou.
- **OV a OVs rodinný dům 1, bytový dům 0**: přípustné jsou jen „byty v nezbytném rozsahu (v souvislosti s hlavní funkcí)“, tedy služební byt.
- **NL rodinný dům 0**: výstavba objektů bydlení je nepřípustná, podmíněně jen přístavby stávajících trvalých staveb do 20 %, což důvod uvádí.
- **PP 0 s odkazem na s. 9**: typ PP bydlení a rekreaci výslovně nezakazuje (nepřípustné jsou jen zásahy snižující retenci a ekologickou stabilitu), zakazuje je bod 11 pro celé nezastavěné území.
- **VV všechny 0**: podmíněně přípustné je obecné „využití nezhoršující životní prostředí a neomezující hlavní funkci“, stavby plán v ploše neuvádí.

### Poznámky k vytěžení

- OV a OVs mají v textu společný nadpis „Plochy občanského vybavení OV, OVs“ a společné podmínky (s. 12), sport je v hlavním využití označen (OVs). Data kraje OVs nerozlišují (kód O převádí kody na OV), proto má OV celé hlavní využití včetně sportu a OVs jen sportovní část; název OVs je doplněn o „sport“ podle tohoto označení.
- VPz (veřejná zeleň, lokalita L4) má s VP společný nadpis „Plochy veřejných prostranství VP, VPz“ a společné podmínky; soubor obce VPz samostatně nevede (kody převádějí VPz, P i Z na VP), proto jsou u VP přípustné položky VP i VPz. Hlavní využití plán u VP ani VPz nestanoví.
- DX (polní a lesní cesty) data kraje nerozlišují, kód D převádí kody na DI.
- PP: plochy přírodní zařazené do ÚSES (biocentra, biokoridory) mají vlastní regulaci PP ÚSES (s. 14), interakční prvky se řídí regulací PP; u typu PP jsou jen obecné podmínky ploch přírodních (s. 13 až 14).
- Plán u V nestanoví nepřípustné využití a u TI a VV přípustné využití, příslušné seznamy jsou prázdné. Podmíněně přípustné využití V odkazuje na výstupní limity kapitoly f, jejich podmínky jsou u V uvedeny se stranou 14 a 15.

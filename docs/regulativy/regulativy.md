# Regulativy ploch: atributy ve zdrojích (část A) a Staré Hodějovice (část B)

Průzkum ke dni 14. 12. 2026. Průzkum pro zpětnou vazbu BARTL Group (krok 4, jen průzkum).

## Shrnutí

- **Část A:** Číselné regulativy jako samostatná pole má jen Olomouc (`max__výška_zástavby__m_`, `max__zastavěnost`, `min__podíl_zeleně`, `struktura_zástavby`). Jako text je nesou ještě tyto zdroje:
  - Kraj Vysočina: pole `infotext` s celým textem podmínek včetně KZP, výšky a minimální výměry.
  - Ústecký kraj, ÚAP ORP: pole `INTENZITA`, vyplněné jen u 11 obcí ORP Chomutov (KZP, % zeleně, minimální pozemek). Appka ho zatím nepoužívá.
  - Zlín: výška v NP a koeficient zeleně ve volném textu, jen u ploch změn.
  - Mohelnice a ORP Hranice (WFS T-MAPY): jen název PDF s regulativem typu plochy.
  - Znojmo (WMS ÚAP, mimo `info`): odkaz na TXT s podmínkami.

  Ostatní zdroje regulativy nenesou. Mají jen typ a kód plochy, rastry nebo odkazy na dokumentaci.
- **Část B:** Pro Staré Hodějovice (545074) platí ÚP v úplném znění po změně č. 1, účinné od 4. 10. 2022. Text je v registru ÚPD Jihočeského kraje, NGÚP soubory nemá.
- **Parcela 308/2:** Celá leží v zastavitelné ploše **Z7**, typ **BR, Plochy bydlení – rodinné domy**, ve speciální ploše **SP 03** (lokalita U Veselských). Platí:
  - zastavitelnost do 35 %, nejvýš 350 m², na parcele 1 282 m² tedy rozhoduje strop 350 m²,
  - výška do 10,5 m,
  - výstavba podmíněná napojením na veřejnou kanalizaci,
  - stavby v přední polovině pozemku,
  - pravděpodobně poddolované území.

  KZ, podlažnost ani minimální výměru plán pro BR neurčuje.

---

## Část B: Územní plán Staré Hodějovice

### Zdroj a ověření verze

| | |
|---|---|
| Obec | Staré Hodějovice, kód obce **545074**, k. ú. Staré Hodějovice **754331**, okres České Budějovice |
| Plán | Územní plán Staré Hodějovice, **úplné znění po vydání změny č. 1** (ÚP účinný od 18. 12. 2020, změna č. 1 účinná od 4. 10. 2022; PDF s. 2 a 4) |
| Soubor | `STHOD I-00 text ÚZ_2022_09_14.pdf`, v registru „ÚPLNÉ ZNĚNÍ po změně č. 1 - Textová část“, 28 stran, 1 413 830 B, zpracováno 2022/09, projektant Ing. arch. Petr Žížala, pořizovatel Magistrát města České Budějovice |
| URL | https://twist-gp.kraj-jihocesky.gov.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=55992 |
| Čísla stran | Strana PDF = tištěné číslo strany (PDF s. 17 nese tištěné číslo „17“). |

Ověření, že jde o platnou verzi:

1. **Evidence NGÚP** (`byTerritory/v2?codeMunicipality=545074`): dva záznamy, oba „Vydaná dokumentace“:
   - Územní plán Staré Hodějovice, účinnost 2020-12-18,
   - Změna č. 1, účinnost 2022-10-04.

   U obou je `fullTextValidity` „Nepublikováno“ a `documentations` je prázdné, NGÚP tedy soubory nemá. Jiná změna v evidenci není.
2. **Registr ÚPD Jihočeského kraje** (`ag_service.php?command=content&UZEMNI_PUSOBNOST_KOD=545074`):
   - datum účinnosti 04.10.2022, úplné znění ano,
   - `idZmenyPoslPlatna` = `idZmenyUplneZneni` = 973891950161, tedy změna č. 1,
   - rozpracovaná změna žádná (`idZmenyPoslNeplatna` = null), přezkum ne.
3. **Text změny č. 1** (FILE_ID=55984, s. 5 a 6): v kapitole f) změna jen přidala plochy RZ (nový bod 4) a SP 10 a upravila hlavní využití BZ. Podmínky BR, BZ, RCH, OV a SB jsou shodné s ÚP 2020 (FILE_ID=44487), což jsem ověřil porovnáním textů.
4. **Web obce** (starehodejovice.cz) automatickému přístupu vrací HTTP 466. Neobcházel jsem ho. Vyhledávač změnu č. 2 nenašel.

### Struktura podmínek v plánu

Kapitola f), PDF s. 16 až 27, má 21 typů ploch (body 1 až 21) a pak bod 22 se „speciálními plochami“ SP 01 až SP 10. Podmínky speciálních ploch jsou podle s. 16 nadřazené obecným podmínkám typu plochy. Plán nepoužívá zkratky KZP a KZ, píše „zastavitelnost pozemků“ a „biologicky aktivní plocha“.

### Tabulka ploch (kapitola f)

Citace jsou doslovné z PDF, včetně překlepů. Nejvýš 15 slov.

| Kód | Plocha | Zastavitelnost (KZP) | Zeleň (KZ) | Max. výška | Min. výměra pozemku | Další číselné podmínky |
|---|---|---|---|---|---|---|
| BR | Plochy bydlení – rodinné domy (bod 1) | **do 35 %, max. 350 m²** nadzemními objekty. s. 17: „zastavitelnost pozemků (nadzemními objekty) – do 35 %, max. 350 m2“ | neurčuje | **10,5 m** od přilehlého upraveného terénu, podlažnost neurčuje. s. 17: „výška zástavby max. 10,5 m od přilehlého upraveného terénu“. V SP 04 a SP 07 **8,5 m**, s. 17: „ve speciálních plochách SP 04 a SP 07 max. 8,5 m“. Vždy i podle OP letiště, s. 17: „v souladu s ochranným pásmem vzletového a přibližovacího prostoru letiště Planá“ | neurčuje | Nebytové funkce do 100 m², s. 17: „nebytové funkce do 100 m2 samostatně nebo jako součást rodinných domů“. Nepřípustné jsou bytové a řadové domy, s. 17: „bytové domy a řadové rodinné domy“ |
| BZ | Plochy bydlení – zahrady u RD (bod 2) | neurčuje (jen zastavěná plocha objektu do **16 m²**). s. 17: „výška přízemí nad praveným terénem max. 0,6 m, zastavěná plocha do 16 m2“ | neurčuje | Přízemní, podlaží do **2,6 m**, celkem do **4 m** od nejvyššího místa terénu. s. 17: „objekty přízemní s maximální výškou podlaží 2,6 m a celkovou výškou do 4 m“ | neurčuje | Přízemí nejvýš 0,6 m nad terénem (s. 17). Nepřípustné jsou stavby k bydlení a garáže, s. 17: „stavby k bydlení trvalému i přechodnému, garáže, parkovací a odstavná stání“ |
| RCH | Plochy rekreace – chaty (bod 3) | neurčuje (zastavěná plocha chaty do **35 m²**). s. 18: „celková zastavěná plocha do 35 m2 s výškou objektu do 6,5 m“ | neurčuje | Přízemní s podkrovím nebo půdou, podlaží do **3 m**, objekt do **6,5 m**. s. 18: „hlavních objektů chat přízemní (s podkrovím nebo půdou), výška podlaží do 3 m“ | neurčuje | Jeden doplňkový objekt, s. 18: „jeden doplňkový objekt k hlavnímu využití“. Stávající chaty bez nástaveb a přístaveb, s. 18: „nástavby a přístavby nejsou pro stávající chaty přípustné“ |
| RZ | Plochy rekreace – zahrádky (bod 4, přidáno změnou č. 1) | neurčuje (zastavěná plocha objektu do **20 m²**). s. 18: „výška přízemí nad upraveným terénem max. 0,6 m, zastavěná plocha objektu do 20 m2“ | neurčuje | Přízemní do **4,5 m** od nejvyššího místa terénu. s. 18: „objekty přízemní s celkovou výškou do 4,5 m od nejvyššího místa přilehlého upraveného terénu“ | **400 m²**. s. 18: „velikost pozemku: min. 400 m2“ | Na pozemku 1 hlavní a 1 doplňkový objekt, s. 18: „jeden objekt hlavního využití a jeden doplňkový objekt k hlavnímu využití“. Ploty průhledné, s. 18: „ploty musí být průhledné“ |
| OV | Plochy občanského vybavení – tělovýchova a sport (bod 5) | **max. 40 %**. s. 19: „zastavitelnost pozemku nadzemními objekty max. 40 %“ | neurčuje | neurčuje | neurčuje | žádné |
| VP | Plochy veřejných prostranství – náves a komunikace (bod 6) | neurčuje | neurčuje | neurčuje | neurčuje | Drobné stavby do 10 m², s. 19: „objekty sloužící přípustné funkci do 10 m2“. Stávající bydlení bez nástaveb, s. 19: „stávající objekt bydlení bez možnosti nástavby a přístavby“ |
| ZP | Plochy veřejných prostranství – zeleň pobytová (bod 7, s. 19 a 20) | neurčuje | neurčuje | neurčuje | neurčuje | žádné |
| ZI | Plochy veřejných prostranství – zeleň izolační (bod 8, s. 20) | neurčuje | neurčuje | neurčuje | neurčuje | žádné |
| SB | Plochy smíšené obytné (bod 9) | **max. 50 %**. s. 21: „zastavitelnost pozemků objekty maximálně 50 %, biologicky aktivní plocha minimálně 20 %“ | Biologicky aktivní plocha **min. 20 %** (s. 21, citace vlevo) | Obytné stavby nejvýš **2 NP** s konstrukční výškou do 3,5 m, s podkrovím, do **11 m** od nejvyššího místa terénu. s. 21: „výška obytné zástavby maximálně dvě nadzemní podlaží s konstrukční výškou do 3,5 m s podkrovím“ a „od nejvyššího místa přilehlého upraveného terénu do 11 m“. Stavby pro podnikání: okap **7 m**, hřeben **11 m**, s. 21: „výška staveb pro podnikání od původního terénu: okap maximálně 7 m, hřeben maximálně 11 m“ | neurčuje | Objekty pro podnikání do 1 500 m², s. 20: „pohostinství, ubytování, rekreace, objekty pro podnikání do 1500 m2“ |
| DD | Plochy dopravní infrastruktury – dálnice D3 (bod 10, s. 21) | neurčuje | neurčuje | neurčuje | neurčuje | Bez podmínek prostorového uspořádání |
| DZT | Plochy dopravní infrastruktury – IV. TŽK (bod 11, s. 21 a 22) | neurčuje | neurčuje | neurčuje | neurčuje | dtto |
| DZ | Plochy dopravní infrastruktury – železnice (bod 12, s. 22) | neurčuje | neurčuje | neurčuje | neurčuje | dtto |
| II | Plochy dopravní infrastruktury – silnice II. třídy (bod 13, s. 23) | neurčuje | neurčuje | neurčuje | neurčuje | dtto |
| III | Plochy dopravní infrastruktury – silnice III. třídy (bod 14, s. 23) | neurčuje | neurčuje | neurčuje | neurčuje | dtto |
| IV | Plochy dopravní infrastruktury – místní a účelové komunikace (bod 15, s. 23 a 24) | neurčuje | neurčuje | neurčuje | neurčuje | dtto |
| TI | Plochy technické infrastruktury (bod 16, s. 24) | neurčuje | neurčuje | neurčuje | neurčuje | dtto |
| SV | Plochy smíšené výrobní – podnikání (bod 17, s. 24) | neurčuje | neurčuje | neurčuje | neurčuje | Bod nemá oddíl podmínek prostorového uspořádání. Plocha je jen přestavba P2. |
| VV | Plochy vodní a vodohospodářské (bod 18, s. 24 a 25) | neurčuje | neurčuje | neurčuje | neurčuje | žádné |
| PZ | Plochy zemědělské (bod 19, s. 25) | neurčuje | neurčuje | neurčuje | neurčuje | žádné |
| PL | Plochy lesní (bod 20, s. 25) | neurčuje | neurčuje | neurčuje | neurčuje | žádné |
| PS | Plochy smíšené nezastavěného území (bod 21, s. 25 a 26) | neurčuje | neurčuje | neurčuje | neurčuje | žádné |

**Chráněná zóna** (jádro obce, plochy SB, hranice je v hlavním výkresu), s. 21:
- biologicky aktivní plocha min. 20 %, citace: „biologicky aktivní plocha minimálně 20 %, zachovat architektonický koncept“,
- novostavby jako přízemní domy s využitelným podkrovím do **10 m**, citace: „navrhovat jako přízemní domy s využitelným podkrovím“ a „s výškou nad nejvyšším místem přilehlého upraveného terénu do 10 m“.

### Podmínky podle konkrétních ploch (speciální plochy SP, bod 22, s. 26 a 27)

Přiřazení SP k plochám Z a P je z tabulek na s. 8 a 9. Z9 = SP 04 a polohu SP 05, SP 07 a SP 08 jsem odečetl z rastru hlavního výkresu (DMVS_upd/UP_Stare_Hodejovice, vrstva 12), text je neuvádí.

| SP | Plocha | Podmínka | Str. | Citace |
|---|---|---|---|---|
| SP 01 | Z1 (BR, 0,35 ha) | 1 rodinný dům, respektovat OP silnice II/156, zachovat dřeviny u lesa | 26 | „v ploše bude umístěn 1 rodinný dům“ |
| SP 02 | P5 (BR, 0,32 ha) | nejvýš 2 rodinné domy, poddolování | 26 | „v ploše budou umístěny max. 2 rodinné domy“ |
| SP 03 | Z5 (0,60 ha), Z6 (1,21 ha), Z7 (1,62 ha), vše BR, a stabilizovaná BR U Veselských | Výstavba podmíněná veřejnou kanalizací. Stavby v přední polovině pozemku. Zachovat stromořadí. Poddolování | 26 (také 11, 13, 16) | „nová výstavba je podmíněna napojením lokality U Veselských na veřejnou kanalizaci“ / „objekty na jednotlivých stavebních pozemcích musí být umisťovány vždy v jejich první polovině“ |
| SP 04 | Z9 (BR, 0,16 ha), podle hlavního výkresu | výška nejvýš **8,5 m** | 26 | „výška zástavby max. 8,5 m od přilehlého upraveného terénu“ |
| SP 05 | stabilizovaná BR v zastavěném území | VKP, interakční prvek, poddolování, bez číselné podmínky | 26 | n/a |
| SP 06 | Z10 (BR, 0,35 ha) | 1 rodinný dům, poddolování | 26 | „v ploše bude umístěn 1 rodinný dům“ |
| SP 07 | stabilizovaná BR jihovýchodně od návsi (hlavní výkres) | Výška nejvýš **8,5 m**. Vjezd na pozemek u IP U Hodějovic jen na jeho západním okraji. | 26 | „výška zástavby max. 8,5 m od přilehlého upraveného terénu“ |
| SP 08 | stabilizovaná BZ (hlavní výkres) | vedlejší stavby nezděné, OP produktovodu ČEPRO | 27 | „zahrady u RD (RZ) nesmí být zděné“ (v textu zřejmě překlep RZ místo BZ) |
| SP 09 | P6 (SB, 0,28 ha) | útulek pro zvířata přípustný, nejvýš **1 NP + obytné podkroví a 8,5 m** | 27 | „výška zástavby max. 1 nadzemní podlaží s možností obytného podkroví a max. 8,5 m“ |
| SP 10 | Z25/z-1 (RZ, 2,18 ha) | v OP přírodní památky Tůně u Špačků žádné ploty ani objekty | 27 | „nesmí být umístěny oplocení a jakékoliv objekty“ |

Další rozdíly mezi plochami Z:
- **Z8** (BR, 2,54 ha) nemá SP. Hlavní výkres u ní ale vyznačuje „střet … ploch bydlení s OP vzletového a přibližovacího prostoru z hlediska max. výšky stavby“ (legenda hlavního výkresu). Výšku tam omezuje i nadmořská výška OP z koordinačního výkresu.
- Z2, Z3, Z4 a Z8 mají jen obecné podmínky BR, Z11 obecné podmínky BZ, Z12 a P4 obecné podmínky OV, Z26/z-1 obecné podmínky RZ, Z27/z-1 obecné podmínky RCH a P2 podmínky SV, tedy žádné.
- Tabulka ploch přestavby uvádí u P2 „Plochy smíšené výrobní – podnikání (SB)“ (s. 9). Zkratka SB je překlep, z textu na s. 9 jde o SV.

### Obecné číselné podmínky mimo kapitolu f)

| Podmínka | Str. | Citace |
|---|---|---|
| Stavby pro bydlení a podnikání nejméně 30 m od lesa (lze snížit) | 13 | „ve vzdálenosti nejméně 30 m od okraje pozemků určených k plnění funkcí lesa“ |
| Oplocení nejméně 7 m od lesa | 13 | „minimálně ve vzdálenosti 7 m od lesa“ |
| Parkování jen na vlastním pozemku | 10 | „musí být řešeny výhradně na vlastních pozemcích“ |
| Nová zástavba nepřevýší stávající | 6 | „nesmí překročit svou výškou výškový horizont stávající zástavby“ |
| V aktivní zóně záplavového území Malše žádné stavby | 16 | „v aktivní zóně záplavového území není přípustné umisťovat žádné stavby“ |
| Poddolování (Z5, Z6, Z7, Z10, SP 02, SP 05) | 16 | „v zastavitelných plochách Z5, Z6, Z7 a Z10 (speciální plochy SP 03 a SP 06)“ |

### Parcela 308/2, k. ú. Staré Hodějovice

**Parcela (RÚIAN, `ags.cuzk.cz/.../Prohlizeci_sluzba_nad_daty_RUIAN/MapServer/5`):**
- parc. č. 308/2, k. ú. 754331, ID 5342918301,
- výměra 1 282 m², druh pozemku trvalý travní porost (kód 7).

Sousední 308/3, 308/10 až 308/13 vznikly nebo se změnily v letech 2024 a 2026, v lokalitě se parceluje a staví.

**Plocha:** celá parcela leží v ploše **BR, Plochy bydlení – rodinné domy**, zastavitelná plocha **Z7** (1,62 ha), speciální plocha **SP 03**.
- **Vektor:** ÚAP Jihočeského kraje `gis.kraj-jihocesky.cz/gis/rest/services/UP/UAP_ORP/MapServer/19` (základní funkční plochy, návrh). Polygon pokrývá 100 % parcely (průnik jsem počítal rastrováním po 5 cm):
  - `CISLO` = „BR_Z7“,
  - `FV_ARCH` = „plochy bydlení- rodinné domy“,
  - `ZDR_POPIS` = „ÚP Staré Hodějovice, Ing. arch. Petr Žížala, účinnost- 18.12.2020;“.

  Vrstva 18 (stav) se dotýká jen 1 m² hrany u místní komunikace, vrstva 7 nic. Data jsou z ÚP 2020, ale změna č. 1 plochu Z7 neměnila.
- **Kontrola v rastru** hlavního výkresu úplného znění po změně č. 1 (`DMVS_upd/UP_Stare_Hodejovice/MapServer`, vrstva 12, s obrysem parcely z katastru): parcela leží v šrafované BR Z7 uvnitř hranice SP 03 a nemá fialové křížky, střet s OP letiště tedy vyznačen není. Obrázky:
  - `...\bartl\json\jck\parcela_308_2_HV_UZ.png`
  - `...\bartl\json\jck\ctx_HV_UZ_260.png`
  - `...\bartl\json\jck\ctx_KV_UZ_90.png` (koordinační výkres)

**Regulativy pro parcelu:**

| Regulativ | Hodnota | Str. |
|---|---|---|
| Hlavní využití | Rodinné domy individuální a dvojdomy, bytové a řadové domy nepřípustné | 17 |
| Zastavitelnost (KZP) | do 35 %, max. 350 m² nadzemními objekty. Pro celou parcelu: 35 % × 1 282 m² = 448,7 m², rozhoduje strop **350 m²**. Při dělení platí pro každý pozemek zvlášť. | 17 |
| Zeleň (KZ) | neurčuje | 17 |
| Max. výška | **10,5 m** od přilehlého upraveného terénu, podlažnost neurčuje. SP 03 nemá snížení na 8,5 m, to mají jen SP 04 a SP 07. | 17, 26 |
| OP letiště Planá | Podmínka platí, ale Z7 nemá vyznačený střet. Terén je asi 452 m n. m. (DMR 5G), omezení OP v okolí asi 490 m n. m. a víc (koordinační výkres, odečteno orientačně). Pro dům do 10,5 m to nerozhoduje. | 17 |
| Min. výměra pozemku | neurčuje | 17 |
| Nebytové funkce | do 100 m² | 17 |
| SP 03 | výstavba podmíněna napojením lokality U Veselských na veřejnou kanalizaci | 11, 26 |
| SP 03 | stavby v první polovině pozemku blíže ke komunikaci, zachovat stávající řady vzrostlých stromů | 13, 26 |
| Poddolování | Pravděpodobné poddolované území. Koordinační výkres: záměry konzultovat s geologem. | 16, 26 |
| Infrastruktura | napojení na veřejnou kanalizaci a vodovod, dešťové vody zasakovat nebo akumulovat na pozemku, parkování na vlastním pozemku | 10, 11 |
| Les | Nejbližší lesní pozemek (KN 258/2) je 136 m daleko, podmínka 30 m se parcely netýká. | 13 |
| Limity z koordinačního výkresu | Podél západní hrany parcely vede hranice II. vnějšího PHO vrtu Vidov Vi-2. U jihozápadního rohu vede nadzemní vedení VN 22 kV s OP 7 m. Odečteno z rastru, je potřeba ověřit. | výkres II.2.1 |


## Doplněk: Liberec (data v jednotném standardu od města)

Při opravě kroku 1 se ukázalo, že balíček úplného znění ÚP Liberec v jednotném standardu (`docs.liberec.cz`, 8. úplné znění po Z22 a Z31) nese regulativy v poli `Ident` tabulky ploch (`PlochyRZV_p`): kód `výšková hladina-Kn-Kz-charakter`, například `2-20-60-z` = výšková hladina 2 (budovy zhruba do 13 m), koeficient zastavění Kn 20, koeficient zeleně Kz 60. Vyplněný je u 2 873 z 5 886 ploch. Karta ho u Liberce rozluští (výška = hladina × 3,25 m + 6,5 m podle textové části ÚP Liberec).

---

## Část A: Nesou zdroje regulativy jako atributy?

Prošel jsem všechny záznamy `regionalni_mozaiky.json` s `info[]` nebo vrstvou `arcgisVector` (16 vrstev ArcGIS a 5 serverů WFS T-MAPY). U každé vrstvy jsem přečetl `?f=json` (seznam polí) a 300 záznamů (výplň polí), u textových polí počty přes `returnCountOnly`. Navíc jsem orientačně zkusil vrstvy bez `info` (rastry JČK a Plzeňského kraje, Liberecký kraj, WMS GetFeatureInfo Pardubického kraje, KHK, Znojma a Pohořelic). Mapovou službu NGÚP jsem nezkoušel, je za tokenem.

| Zdroj (záznam) | Vrstva | Pole | Co nese | Vzorová hodnota | Regulativy? |
|---|---|---|---|---|---|
| Olomouc (500496) | `services3.arcgis.com/.../Plochy_UP_OL/FeatureServer/26` | `max__výška_zástavby__m_`, `max__zastavěnost`, `min__podíl_zeleně`, `struktura_zástavby`, `zpřesnění_podmínek_využití`, `kód_plochy`, `kód_návrhové_plochy`, `poznámky` | Číselné regulativy po plochách. Výška je dvojice v m, zastavěnost a zeleň jsou podíl 0 až 1, struktura je kód (Be, Bn, Se, Vn). Výška je vyplněná u 2 356 z 3 646 ploch, část hodnot je „Prp“, „–“ nebo odkaz. | SU.09-066 (Z.0907): výška „7/10“, zastavěnost „0,4“, struktura „Bn“, zeleň „0,3“ | **ANO, strukturovaně.** Appka je ukazuje přes `extra`. Význam dvojice X/Y je v textové části ÚP Olomouc, neověřoval jsem ho. |
| Ústecký kraj, ÚAP ORP (60) | `ags.kr-ustecky.cz/.../UAP_ORP_jevy/MapServer/3` (stav), `/4` (návrh) | `INTENZITA` | Volný text o intenzitě využití: KZP, % zeleně, minimální pozemek. 3 893 záznamů ve stavu, 731 v návrhu, 11 obcí ORP Chomutov (Blatno, Boleboř, Březno, Chomutov, Droužkovice, Hora Sv. Šebestiána, Jirkov, Otvice, Spořice, Výsluní, Všestudy), jinde „0“ nebo prázdné. | „KZP=60, minimální % ozelenění plochy 35“ (Otvice, BH); „Minimální velikost pozemku pro rodinný domek 600 m2, plocha zeleně min. 50%“ | **ANO, jako text, jen část obcí.** Appka pole zatím nečte, šlo by přidat do `extra`. Data mohou být stará (ÚP Otvic s datem vydání 2007). |
| Zlín (585068) | `services-eu1.arcgis.com/.../FeatureServer/51` | `Hlavní_využití_1`, `Přípustné_využití_1…9`, `Nepřípustné_využití_1…5`, `Podmíněně_přípustné_využití_1…3` (už v `rulesFields`), `Doplňující_podmínky_p_změn_1…9`, `Podmínky_pro_pořízení_úz_stud`, `REGULATIV`, `Regulativ_KOD1` | Podmínky využití po větách. U ploch změn jsou doplňující podmínky, mezi nimi výška v NP a koeficient zeleně jako text. `REGULATIV` je jen název souboru .docx. `Plocha_popis` rozlišuje stabilizované plochy a plochy změn. | „výšková regulace zástavby – max. 1 NP s podkrovím, max. 2 NP bez podkroví“; „koeficient zeleně minimálně 0,5“; „298_1185a.docx“ | **ČÁSTEČNĚ.** Výška a KZ jen jako text u části ploch změn, KZP ani minimální výměra jako pole nejsou. |
| Kraj Vysočina (108) | `maps.kr-vysocina.cz/.../UPD_Hlavni_vykres_vse/MapServer/7` | `infotext` (+ `KOD`, `OZNACENI`, `RC_UPD`, `RC_ZMENY`) | Celý text podmínek plochy včetně prostorového uspořádání: 207 568 záznamů, 527 plánů. V textu se objevuje „výšk“ 60 049×, „podlaž“ 32 723×, „výměr“ 21 531×, „koeficient“ 14 181×, „KZP“ 937×. | BV (RC_UPD 6249637): „koeficient zastavění pozemku KZP = 0,25“, k tomu minimální pozemek 850 m² a výšková hladina 10 m | **ANO, jako text.** Appka ho ukazuje jako `text`, čísla by šla vytáhnout regexem. |
| Kraj Vysočina, jednotný standard | `.../%C3%9APD__...standardu/MapServer/2` | `typ`, `index_`, `cas_h`, `obec_kod` | typ podle standardu, `index_` je číslování nebo specifikace | `index_` „001“, „pz“ | NE |
| ORP Chrudim, MINIS (94) | `services1.arcgis.com/.../UPD_databaze_pro_dotazy/FeatureServer/9` | `TYP`, `INDEX_`, `POPIS`, `INFORMACE`, `Poznámka` | typ a index MINIS, název, číslo silnice | `INDEX_` „zp“, `POPIS` „PLOCHA OBČANSKÉHO VYBAVENÍ - tělovýchovná a sportovní zařízení“ | NE |
| ORP Chrudim, jednotný standard | `.../upd_novy_standard_gdb/FeatureServer/2` | `Typ`, `Index_`, `Označení`, `Typ_MINIS` | typ a index specifikace (1 až 4, l, p, pz, r, s, u, v, z) | `Index_` „pz“, `Označení` „III/35810“ | NE |
| Jihočeský kraj, ÚAP ORP (35) | `gis.kraj-jihocesky.cz/gis/rest/services/UP/UAP_ORP/MapServer/7`, `/18`, `/19` | `CISLO`, `FV_ARCH`, `FUNKCE_KOD`, `NAZEV_JEVU`, `ZDR_POPIS`, `INTENZITA`, `POZN_OST`, `LABEL` | `CISLO` je kód a označení plochy z ÚP, `FV_ARCH` původní název typu, `ZDR_POPIS` plán a účinnost. `INTENZITA` je použitá pro stav území, ne pro regulativ. | `CISLO` „BR_Z7“, `FV_ARCH` „plochy bydlení- rodinné domy“, `INTENZITA` „zastavitelná plocha“ | **NE.** Hodí se jako klíč k dohledání v textu (Z7 → SP 03). |
| České Budějovice (544256) | `.../UAP_jevyA_CB_DQ_URBAN/MapServer/149`, `/150` | `POZN_OST`, `CISLO`, `FV_ARCH` (`INTENZITA` prázdné) | místní kód plochy okolních obcí | „Bv-1/Z1“ | NE |
| Plzeň (554791) | `ags.plzen.eu/.../ukr_UPP_V2_z4_navrh/MapServer/9` | `RZV_Typ`, `kod_lokalita`, `Urb_Struktura`, `Urb_Strukt_cas`, `OV_typ`, `popis_parky` | typ plochy, lokalita, typ urbanistické struktury (kvalitativní regulativ) | `Urb_Struktura` „zahradní vilová“, `kod_lokalita` „1_41“ | NE číselně |
| Karlovarský kraj (51) | `geo-ags.kr-karlovarsky.cz/.../UAP_kompletni.../MapServer/9` | `ZpVyuz`, `Typ`, `PrvekNaz`, `Popis`, `Poznamka` | typ, popis, odkaz na OOP | „ÚP VÚH, OOP č. MO 252396/2018-1122, vydáno: 15.1.2019…“ | NE. Vrstva `doc` (`Hosted/UP_legendy/FeatureServer/0`) má v poli `text` URL textové části PDF (121 obcí). Hodí se k automatickému stažení. |
| Ústecký kraj, uap_projekt | `ags.kr-ustecky.cz/.../uap_projekt/MapServer/4` | `typ`, `NAZEV_JEVU`, `POZN_OST`, `index_` (prázdné) | typ | „BH“ | NE |
| Jeseník (WFS T-MAPY) | `mapy.jesenik.cz/.../gservice`, `rzv-all-p` | `kod_fp`, `info_title`, `typ_fp`, `nazev_up` (`link` a `infotext` prázdné) | typ | „BH - bydlení hromadné“ | NE |
| Mohelnice (WFS) | `gis.mohelnice.cz/.../gservice`, `rzv-all-p` | `link` | název PDF s regulativem typu plochy | „R_540471_BI.pdf“ | **NEPŘÍMO.** Adresu souboru WFS nedává, v aplikaci T-MAPY se skládá z konfigurace, kterou jsem nedohledal. |
| ORP Šumperk (WFS) | `gis.sumperk.cz/.../gservice`, `rzv-all-p` | `infotext`, `datum_vyd`, `obec`, `pripona` | `infotext` je jen název plochy | „SV - Plochy smíšené obytné – venkovské“ | NE |
| ORP Hranice (WFS) | `mapy.mesto-hranice.cz/.../gservice`, `rzv-all-p` | `link` | PDF regulativu typu plochy, u Polomu jeden PDF na obec | „R_513750_BI.pdf“, „R_516911.pdf“ | **NEPŘÍMO** (jako Mohelnice) |
| ORP Zábřeh (WFS) | `gis.zabrezsko.cz/.../gservice`, `regulativy_p` | n/a | Neověřeno. První dotaz vrátil 403, další po pauze timeout. Neobcházel jsem. | n/a | ? |
| Znojmo, WMS ÚAP (mimo `info`) | `mapy.muznojmo.cz/.../index.php?project=uap_hsl_2024`, GetFeatureInfo | „Popis regulativu plochy“ (odkaz) | TXT s úplnými podmínkami typu plochy | `/mapserv/znojmo/platna_upd/R_593711_510.txt`: „…v rozsahu 10 %“ (minimální zastoupení zeleně) | **ANO, jako text (odkaz)** |
| Pardubický kraj, WMS | GetFeatureInfo `upd_pk_wms` | `NAZEV`, `ICZUJ`, `NAZ_ORP`, `LEGENDA` | obec a odkaz na legendu | „Žlebské Chvalovice“ | NE |
| Královéhradecký kraj, WMS | GetFeatureInfo `zd_hlv` | `NAME`, `LEG_L_SOUBOR`, `ALIAS`, `PARAM`, `UPD_KU_NAZEV` | obec, legenda, odkaz na výkresy | `PARAM` „Není dle standardu“ | NE |
| JČK DMVS_upd (Vodňany, Dačice, …, Staré Hodějovice) | `gis.kraj-jihocesky.cz/arcgis/rest/services/DMVS_upd/UP_<Obec>/MapServer` | žádná (Raster Layer) | rastry výkresů, v popisu vrstvy URL legendy | n/a | NE |
| Plzeňský kraj, po obcích | `ags.plzensky-kraj.cz/.../UPD/<obec>/MapServer` | žádná (Raster Layer) | rastry výkresů | n/a | NE |
| Liberecký kraj | `maparcgis.kraj-lbc.cz/.../HlavniVykresyUPvLK/MapServer/259`, `/260` | dotaz neprojde (400) | mozaika rastrů, `doc` vrstva 257 jen obec a legenda | n/a | NE |
| Pohořelice (GEPRO WMS) | GetFeatureInfo `A001a_UU05P00_PlRZV_S_p` | n/a | v testovaném bodě prázdná odpověď | n/a | neověřeno |
| NGÚP (mapy.gov.cz) | n/a | n/a | Nezkoušeno (token od 11/2026). Podle zadání Liberec v NGÚP měl kód specifikace plochy (výšková hladina-Kn-Kz). | n/a | n/a |


---

## Co šlo, co ne, a jak spolehlivé by to bylo u dalších obcí

**Šlo:**
- **Dohledání platné verze a PDF.** Registr ÚPD Jihočeského kraje dává u každé obce datum účinnosti, příznak úplného znění, poslední platnou a rozpracovanou změnu i přímé odkazy na PDF. Pro celý Jihočeský kraj to jde automatizovat. NGÚP dal data a pořadí změn, ale soubory u této obce nemá.
- **Vytažení textu.** PDF je z Wordu s textovou vrstvou a PyMuPDF dal čistý text. Čísla stran odpovídají tištěným.
- **Přiřazení parcely k ploše.** Katastr ČÚZK dal polygon parcely, vektor ÚAP JčK dal plochu a označení Z7, rastr hlavního výkresu úplného znění to potvrdil. Polohu speciálních ploch, které text nepřiřazuje k plochám Z, šlo dohledat jen v rastru.

**Nešlo nebo jen částečně:**
- Web obce automatický přístup blokuje (HTTP 466).
- WFS Zábřehu neodpovídá (403, pak timeout).
- Adresu PDF regulativů z WFS Mohelnice a Hranic jsem nedohledal.
- Nadmořskou výšku OP letiště a hranici PHO u parcely jsem jen orientačně odečetl z rastru.
- NGÚP mapovou službu jsem nezkoušel (token).

**Spolehlivost u dalších obcí:**
- **Najít PDF:** Jihočeský kraj vysoká (registr), Karlovarský kraj vysoká (pole `text` s URL), Středočeský kraj střední (odkazy na složky). Jinde závisí na webu obce, často s ochranou proti robotům, a NGÚP často soubory nemá.
- **Vytáhnout hodnoty automaticky:**
  - Kapitola f) má díky vyhlášce 500/2006 stejné členění, ale formulace se liší: „zastavitelnost“, „koeficient zastavění“ i „% zastavění“; výška v m, v NP, s podkrovím i bez; měří se od upraveného terénu, od nejvyššího místa nebo od původního terénu; někdy jsou podmínky v tabulkách nebo v odkazech „viz kapitola“.
  - Regex na procenta, m, NP a m² podle mě zachytí většinu hodnot, ale spolehlivě nepřiřadí výjimky. Jsou to speciální plochy, chráněné zóny, podmínky u konkrétních ploch Z v tabulkách kapitoly c), absolutní stropy vedle procent („35 %, max. 350 m²“) a překlepy (P2 „SB“, SP 08 „RZ“).
  - Doporučuju poloautomatický postup: PDF, pak kapitola f), pak bloky po typech ploch a speciálních plochách, pak kandidáti hodnot se stranou a citací a nakonec ruční kontrola.
  - Naskenovaná PDF potřebují OCR a spolehlivost u nich klesá.
- **Plocha pro konkrétní parcelu:** Jihočeský kraj dobře (vektor ÚAP s označením Z). Data ale mohou zaostávat za poslední změnou, proto je kontrola proti rastru úplného znění nutná. Kraje jen s rastry potřebují vlícování výkresu (`scripts/vykresy.py`).
- **Celkově:** U obcí s úplným zněním v krajském registru a textovým PDF je jedna obec na desítky minut s ruční kontrolou. Plná automatika bez kontroly by u podmínek vázaných na konkrétní plochy chybovala.

## Krok 5: regulativy v kartě (14. 12. 2026)

Výsledek průzkumu je v kartě pozemku, sekce Regulativy:
- Staré Hodějovice: `data/regulativy/545074.json` z tabulky výše.
- Olomouc: `data/regulativy/500496.json`, vytvoří `scripts/regulativy_olomouc.py` z PDF úplného znění.
- Kraj Vysočina: text podmínek plochy z dat kraje.

Návrh a odhad pro další obce (obce leadů) je v `docs/regulativy/leady.md`.

## Krok 6: využití ploch a co se tu smí (20. 12. 2026)

U obcí s vytěženými regulativy karta ukazuje i využití plochy podle textové části a pět verdiktů „Co se tu smí podle územního plánu“, každý s odkazem na stranu. Dřív to měly jen Staré Hodějovice, teď i 11 obcí leadů, Olomouc, Náchod a od 26. 12. 2026 pět měst kolem něj (Hronov, Červený Kostelec, Nové Město nad Metují, Česká Skalice, Police nad Metují).

### Data

U typu plochy v `data/regulativy/<kód>.json`:
- `vyuziti`: seznamy `hlavni`, `pripustne`, `podminene` a `nepripustne`, položka je `[text, strana]`. Strana je tištěná, odkaz do PDF přičte `pdfPosun`. Kategorie, kterou plán nestanoví, je prázdný seznam a karta napíše „plán neurčuje“.
- `smi`: pět položek `[verdikt, důvod, strana]` v pořadí rodinný dům, bytový dům, chata (stavba pro rodinnou rekreaci), obchod a služby, dílna a výroba. Verdikt 2 je Ano, 1 Za podmínek, 0 Ne.

V hlavičce souboru jsou kromě `verze`, `pdf`, `pdfPosun` a `porizuje` volitelně:
- `vykres`: hlavní výkres s legendou. U měst Náchodska jsou z něj přečtené i plochy s typem (`scripts/plochy_vykres.py`), jinde by podle něj typ plochy vybíral uživatel.
- `schema`: [věta, popis odkazu, adresa], když se hodnoty liší podle lokality ze zvláštního schématu (Hronov).
- `pdfStahne: true`: web obce PDF neotevře v prohlížeči, jen ho stáhne. Odkaz na stranu by nefungoval, karta proto ukáže jen číslo strany (Nové Město nad Metují).

### Pravidla verdiktů

- 2: je v hlavním využití, nebo v přípustném, a text k tomu využití neuvádí žádný limit ani podmínku.
- 1: přípustné jen s omezením (velikost, podlažnost, „nerušící“, „slučitelné s hlavním využitím“, „pro potřeby plochy“, jen místního významu, jen stávající stavby, jen v některých plochách), nebo podmíněně přípustné, i když jde jen o část využití. Platí i pro hlavní využití.
- 0: výslovně nepřípustné, nebo to plán v ploše vůbec neuvádí (důvod pak zní „plán … v ploše neuvádí“).
- Důvod začíná kategorií z plánu („hlavní využití:“, „přípustné:“, „podmíněně přípustné:“, „nepřípustné:“) a drží se textu plánu.
- Obecné bydlení bez určení typu domu: rodinný dům 2, bytový dům 1, protože plán bytové domy výslovně neuvádí. Bydlení „v rodinných domech“: bytový dům 0.
- Služební byt, byt správce nebo majitele: rodinný dům 1, bytový dům 0. Když plán bydlení (v rodinných domech) výslovně zakazuje a služební byt připouští jen jako výjimku, je rodinný dům 0 a výjimka je v důvodu. Podle toho se 26. 12. 2026 sjednotil i Náchod: VL a RH mají rodinný dům 0 (dřív 1).
- Když hlavní využití samo omezuje (jen nerušící výroba, jen prodej pohonných hmot, jen zemědělská výroba), dostane širší kategorie 1. Od 26. 12. 2026 přísněji: velikostní strop obchodu (nové prodejny do 400 m², maloobchod do 800 m²) i limit velikosti chaty (do 35 m², 1 NP) znamenají 1. Do té doby verdikt 2 neměnily, změnilo se 25 verdiktů v 11 obcích.
- Běžné omezení, které platí pro celou plochu, verdikt 2 nemění: provozy bez negativních vlivů za hranicí pozemku (Větřní HU), těžký průmysl v ploše lehkého průmyslu, řadové domy v ploše individuálních rodinných domů. Výška a zastavitelnost společná pro všechny stavby v ploše patří do Regulativů, ne do verdiktu.
- Zahrádkářská osada, kde jsou zahrádkové nebo zahrádkářské chaty hlavní využití, má u chaty 1: jen na zahrádkaření a do velikosti z plánu (Police nad Metují, Nové Město nad Metují, Česká Skalice). Kde plán stavby pro rekreaci nebo nové chaty výslovně zakazuje, je 0 (Náchod, Hronov, Nové Město RZx).
- Občanské vybavení obecně zahrnuje obchod a služby, veřejné vybavení (školy, zdravotnictví, správa) ne. Řemeslná a drobná výroba, výrobní služby a nerušící výroba patří k dílně a výrobě.
- Plochy, kde se nestaví (zeleň, les, zemědělské a vodní plochy, doprava): verdikty většinou 0, podle textu plánu.
- Podmínky konkrétních ploch (Z, P), které využití typu mění, jsou v položkách s označením plochy. Verdikt platí pro typ.

Sporné verdikty každé obce jsou s jednou větou proč v jejím auditu.

### Postup

1. Text PDF po stranách s tištěnými čísly připraví `scripts/regulativy_pdf.py`.
2. Kapitolu s podmínkami využití ploch jsme prošli ručně do `vyuziti.json` (`typy` s `nazev`, `vyuziti` a `smi`, k tomu `kapitola` a `poznamky`).
3. `scripts/vyuziti_merge.py` zkontroluje tvar, pokrytí kódů a strany a vloží klíče do souboru obce, aniž by ho přeformátoval.

Typy ze seznamu `bezPodminek` dostaly v `typy` položku s prázdnými regulativy a v `bezPodminek` zůstávají. Kód, pro který plán podmínky využití nestanoví, v `typy` není (VD v Kameni). Olomouc má `typy` podle předpony kódu plochy (SU.01-003 je typ SU); `scripts/regulativy_olomouc.py` je při novém běhu zachová. Audit obce (kapitola, strany, sporné verdikty, poznámky) je na konci jejího souboru v `docs/regulativy/obce/`, Olomouc má vlastní `obce/500496_olomouc.md`.

### Počty

| Obec | Kód | Typů | Ano | Za podmínek | Ne | Kapitola |
|---|---|---|---|---|---|---|
| Staré Hodějovice | 545074 | 21 | 4 | 7 | 94 | kapitola f (už v předchozím kole) |
| Lužnice | 508501 | 15 | 3 | 11 | 61 | kapitola F, s. 29 až 37, a E.9 (s. 27 až 29) |
| Kostelní Radouň | 509108 | 12 | 2 | 8 | 50 | kapitola f, s. 11 až 15 |
| Větřní | 545830 | 20 | 13 | 33 | 54 | kapitola 1.f), s. 24 až 44 |
| Bartoušov | 548260 | 19 | 5 | 8 | 82 | kapitola 6, s. 16 až 26 |
| Litochovice | 551341 | 15 | 3 | 6 | 66 | kapitola 6, s. 10 až 14 |
| Kámen | 568821 | 20 | 5 | 11 | 84 | kapitola 6, s. 14 až 24 |
| Štoky | 569593 | 31 | 10 | 31 | 114 | kapitola 6, s. 30 až 46 |
| Brtnice | 586943 | 28 | 12 | 23 | 105 | kapitola 6, s. 41 až 55 |
| Polná | 587711 | 31 | 14 | 29 | 112 | kapitola f, s. 26 až 54 |
| Rouchovany | 591629 | 26 | 7 | 24 | 99 | kapitola F, s. 18 až 30 |
| Škrdlovice | 596876 | 21 | 7 | 20 | 78 | kapitola I.6.2, s. 21 až 39 |
| Olomouc | 500496 | 12 | 0 | 15 | 45 | část šest, oddíl I. a II., s. 45 až 62 |
| Náchod | 573868 | 33 | 11 | 43 | 111 | kapitola 6, s. 78 až 105 (i regulativy) |
| Hronov | 574082 | 31 | 12 | 28 | 115 | kapitola 6, s. 37 až 60 (i regulativy) |
| Červený Kostelec | 573965 | 27 | 21 | 25 | 89 | kapitola 1f, s. 46 až 71 (i regulativy) |
| Nové Město nad Metují | 574279 | 34 | 8 | 33 | 129 | kapitola 6.2, s. 44 až 72 (i regulativy) |
| Česká Skalice | 573990 | 26 | 14 | 35 | 81 | kapitola 6, s. 24 až 57 (i regulativy) |
| Police nad Metují | 574341 | 31 | 12 | 41 | 102 | kapitola 6, s. 19 až 52 (i regulativy) |

### Náchod a města kolem něj

Náchod nemá plán v jednotném standardu a zdroj ploch s typem jsme nenašli (bezešvý výkres kraje vrací jen údaje o obci, `nachod.gis.cz` odpovídá „Access Forbidden“, podrobně v `obce/573868_nachod.md`). Soubor `573868.json` obsahuje regulativy i využití všech 33 typů z kapitoly 6. Typ plochy čte karta od 26. 12. 2026 z ploch, které z hlavního výkresu v PDF vytáhl `scripts/plochy_vykres.py` (`data/js/573868.json`). Kód plochy je zkratka z legendy, podtypy převádí `kody`. Stejně je to u Hronova, Červeného Kostelce, Nového Města nad Metují, České Skalice a Police nad Metují: každý kód, který je ve výkresu, má v souboru obce podmínky (hlídá smoke test).

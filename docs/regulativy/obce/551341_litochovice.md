# Regulativy: Litochovice (kód obce 551341)

Data pro kartu: `data/regulativy/551341.json`. Vytěženo ručně 16. 12. 2026 z textové části úplného znění, citace jsou doslovné z PDF (včetně překlepů), nejvýš 15 slov.

## Zdroj a ověření verze

| | |
|---|---|
| Obec | Litochovice, kód obce **551341**, okres Strakonice, ORP Strakonice (k. ú. Litochovice u Volyně, Střítež u Volyně, Neuslužice) |
| Plán | Územní plán Litochovice, **úplné znění po změně č. 2**, datum 10/2024. Podle s. 2 „Úplné znění obsahuje Změnu č. 1 a Změnu č.2.“ ÚP účinný od 24. 11. 2010, změna č. 1 od 28. 10. 2017, změna č. 2 od **7. 12. 2024** (data z registru). |
| Soubor | `ÚZ po zm2-551341_text.pdf`, v registru „ÚPLNÉ ZNĚNÍ po změně č. 2 - Textová část.pdf“, 15 stran, 231 488 B. Textová vrstva v pořádku. |
| URL | https://twist-gp.kraj-jihocesky.gov.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=64615 |
| Čísla stran | **pdfPosun 0**: tištěné číslo strany = strana PDF (PDF 10 nese „10“), ověřeno na všech 15 stranách. |
| Kapitoly | 3b) plochy a zastavitelné plochy s. 4 a 5, 4d) obrana státu s. 6 a 7, 6. podmínky ploch s. 10 až 14 |

Ověření, že jde o platnou verzi:

1. **Registr ÚPD Jihočeského kraje** (`UZEMNI_PUSOBNOST_KOD=551341`): záznam „Územní plán Litochovice“ (id 62821596), datum účinnosti 07.12.2024, úplné znění ano, `idZmenyUplneZneni` = `idZmenyPoslPlatna` = 973891951676 (změna č. 2, zahájena 12. 5. 2023). Rozpracovaná změna v tomto záznamu žádná (`idZmenyPoslNeplatna` = null). Změna č. 1 (účinná 28. 10. 2017) úplné znění neměla.
2. **Změna č. 3 neplatí, je jen v návrhu:**
   - V registru je samostatný záznam „Změna č. 3 ÚP Litochovice (informativní evidence krajského úřadu)“ (id 1000000000047). Nemá datum zahájení ani účinnosti a nemá žádné dokumenty. Poznámka uvádí, že společné jednání bylo oznámeno a návrh je zveřejněn na webu města Strakonice.
   - Stránka strakonice.eu „Územně plánovací dokumentace obce Litochovice“ (čteno 16. 12. 2026) uvádí u změny č. 3 stav „pořizovaná“. O pořízení rozhodlo zastupitelstvo 30. 5. 2025 (usnesení č. 03/2025). Veřejná vyhláška byla vyvěšena 29. 5. 2026, společné jednání a veřejné projednání byly svolány na 1. 7. 2026. O vydání změny tam zmínka není.
   - Návrh výroku (`551341_text.pdf` na strakonice.eu, 8 stran) je označený jako „návrh pro společné jednání a veřejné projednání“, datum 23. 4. 2026. Záznam o účinnosti je prázdný.
   - Zadání změny č. 3 je ve Zprávě o uplatňování ÚP za období 2010 až 2025 (v registru FILE_ID=66406, 36 stran, schválena 30. 5. 2025, s. 22 až 26).
3. **Co by změna č. 3 v regulativech změnila** (podle návrhu výroku, s. 6 a 7). V JSON to není, po vydání změny bude potřeba soubor přepracovat:
   - SV, podmínka e): místo „na každé 2ha … min. 1000m2“ nově „v ploše bydlení o rozloze větší než 20000 m2 platí požadavek na vymezení veřejného prostranství“ o výměře „nejméně 5 % této návrhové plochy“, bez pozemních komunikací.
   - AX, AU, LU a MU: nové podmínky prostorového uspořádání „max. 1 stavbu … o max. zastavěné ploše 80 m2, jednopodlažní, s výškou max 7m“ nad přilehlým terénem.
   - WU: z přípustného využití se vypouští „lesy a malými vodními plochami do 0,5 ha“. U AU, LU a MU se upřesní, že 0,5 ha platí jen pro malé vodní plochy.
   - MU se přejmenuje na „smíšené krajinné všeobecné“. U SV, PU, OS, OV, DS.m, TU, VU a VZ přibude přípustné využití pro soustřeďování odpadu.
   - Přibudou zastavitelné plochy Z.25 a Z.26 (VU) a Z.27 (OS), transformační plocha T.1 (OV) a plochy změn v krajině K.1 až K.4 (AX). Z.20 se vypouští, u Z.6 a Z.22 se mění typy.
   - Výšky a zastavitelnost v SV, OS, VU a VZ návrh nemění.
4. **Data kraje** mají stejnou verzi: 393 ploch vrstvy 7 s `UP_KOD` 62821596, `POSKYT` „Obec Litochovice“ a `DATUM_VYD` 7. 12. 2024.

## Párování s daty

- **Vrstvy 18 a 19 (ZFP stav a návrh) ověřit nešlo.** Prostorový dotaz s polygonem obce 16. 12. 2026 ve 14:07 nevrátil žádnou plochu Litochovic (vrstva 19: 4 plochy, vrstva 18: 63 ploch, vše sousední obce). Podle koordinátora se data kraje v té době přenahrávala (chyběla i celé ORP České Budějovice) a chyběla i při dokončení auditu, kontrola proti těmto vrstvám tedy neproběhla. Plán po změně č. 2 je v jednotném standardu, takže ve vrstvách 18 a 19 být nemusí.
- **Vrstva 7** (UP_PlochyRZV_P, jednotný standard) ve 14:07 vrátila 393 ploch ÚP Litochovice. Kód plánu je v **`LABEL`** ve tvaru `s-PLOCHY_<kód>`. Návrh má příponu `_n` (`STAV_ID` 2, `ZAMER_TYP` ZAM_OBCI), polní cesty ze změny č. 1 mají příponu `-zm1`. Výskyt `LABEL`:
  - s-PLOCHY_AU 70, s-PLOCHY_AX 1, s-PLOCHY_LU 40, s-PLOCHY_MU 110, s-PLOCHY_WU 20
  - s-PLOCHY_DS.c 12, s-PLOCHY_DS.c-zm1 24, s-PLOCHY_DS.m 16, s-PLOCHY_DS.m_n 3, s-PLOCHY_DS.s 2
  - s-PLOCHY_OS 2, s-PLOCHY_OV 1, s-PLOCHY_PU 11, s-PLOCHY_PU_n 5
  - s-PLOCHY_SV 33, s-PLOCHY_SV_n 29
  - s-PLOCHY_TU 1, s-PLOCHY_TU_n 2, s-PLOCHY_VU 7, s-PLOCHY_VU_n 1, s-PLOCHY_VZ 1, s-PLOCHY_VZ_n 2
- `TYP` a `NAZEV_JEVU` nesou kód jednotného standardu, ne kód plánu: AU = „AZ - zemědělské“, LU = „LE - lesní“, MU = „MN - smíšené nezastavěného území“, PU = „PP - vybraná VP s převahou zpevněných ploch“, TU = „TW - vodní hospodářství“, VU = „VD - výroba drobná a služby“, WU = „WT - vodní plochy a toky“. Podle `NAZEV_JEVU` se proto párovat nedá.
- **Klíče `typy`** jsou kódy plánu ze s. 4 a z kapitoly 6, shodné s kódy v `LABEL`: SV, OV, OS, PU, DS.s, DS.m, DS.c, TU, VU, VZ, WU, AU, AX, LU, MU.
- **`kody`** v JSON převádí všech 22 hodnot `LABEL` na kód plánu. Karta (`regPlan`, `known(h.raw)` s `D.kody`) pak typ najde, bez toho by `s-PLOCHY_SV_n` nespárovala. Ověřeno simulací pro všech 22 hodnot.
- **Označení zastavitelných ploch** (Z.1 až Z.24) data nemají. Vrstva 7 pole pro označení nemá a vrstva 8 (plochy změn) pro Litochovice nevrátila nic (atributový dotaz kolem 14:22). Klíč `plochy` proto v JSON není. Podmínka veřejného prostranství platí pro zastavitelné plochy, je proto v `typy.SV.navrh`.
- Nekonzistence v datech: 2 z 5 ploch `s-PLOCHY_PU_n` mají `STAV_ID` 1 (stav), ačkoli přípona značí návrh.

## Struktura podmínek v plánu

Kapitola 6 (s. 10 až 14) má 15 typů. U každého je A) hlavní, B) přípustné, C) podmíněně přípustné a D) nepřípustné využití a E) podmínky prostorového uspořádání. AX nemá oddíl C ani E. Zastavitelnost plán píše jako „zastavitelná plocha pozemku“. Výšku dává v nadzemních podlažích a u výroby a hospodářských staveb i v metrech. Zeleň ani min. výměru pozemku neurčuje u žádného typu.

## Tabulka po typech

| Typ | Údaj | Hodnota v JSON | Str. | Citace z PDF |
|---|---|---|---|---|
| SV smíšené obytné venkovské | zastavitelnost | v zastavěném území nejvýš 90 % pozemku (vlastnické celky), v zastavitelných plochách nejvýš 40 % | 10 | „v zastavěném území obce – zastavitelná plocha pozemku –max. 90% , platí pro vlastnické celky“; „v navržené zastavitelné ploše – zastavitelná plocha pozemku max. 40%“ |
| SV | výška | obytné stavby nejvýš 2 NP včetně podkroví, hospodářské a provozní nejvýš 10 m v hřebeni | 10 | „max. výška obytných objektů – 2NP včetně podkroví“; „max. výška hospodářských a provozních staveb – 10m v hřebeni, sedlové střechy“ |
| SV | další | stávající stavby vyšší než 2 NP jen ve stávajícím objemu | 10 | „u stávajících staveb vyšších než 2 nadzemní podlaží lze využít stávající objem stavby“ |
| SV | návrh | na každé 2 ha zastavitelné plochy veřejné prostranství nejméně 1 000 m² | 10 | „na každé 2ha zastavitelné plochy musí být vymezeno veřejné prostranství o ploše min. 1000m2“ |
| OS občanské vybavení – sport | výška | nejvýš 2 nadzemní podlaží | 11 | „stavby max. 2np“ |
| VU výroba všeobecná | výška | nejvýš 12 m a 2 nadzemní podlaží | 12 | „Max. výška objektů 12m“; „Max. 2 nadzemní podlaží“ |
| VU | další | služební a pohotovostní byty nejvýš 10 % plochy pozemku (podmíněně) | 12 | „služební a pohotovostní byty (plocha bytů max. 10% z plochy pozemku)“ |
| VZ výroba zemědělská a lesnická | výška | nejvýš 13 m a 2 nadzemní podlaží | 13 | „Max. výška objektů 13 m“; „Max. 2 nadzemní podlaží“ |
| VZ | další | služební a pohotovostní byty nejvýš 10 % plochy pozemku (podmíněně) | 13 | „služební a pohotovostní byty (plocha bytů max. 10% z plochy pozemku)“ |
| WU vodní a vodohospodářské | další | změna kultury včetně malých vodních ploch do 0,5 ha | 13 | „změna kultury mezi poli, sady, loukami, pastvinami, lesy a malými vodními plochami (do 0,5ha)“ |
| AU zemědělské všeobecné | další | větrné a fotovoltaické elektrárny nad 50 kW nepřípustné | 13 | „Nepřípustné jsou větrné a fotovoltaické elektrárny s výkonem nad 50 kW.“ |
| AU | další | změna kultury, malé vodní plochy do 0,5 ha | 13 | jako u WU |
| LU lesní všeobecné | další | elektrárny nad 50 kW nepřípustné; změna kultury do 0,5 ha | 14 | jako u AU |
| MU smíšené nezastavěného území | další | elektrárny nad 50 kW nepřípustné; změna kultury do 0,5 ha | 14 | jako u AU |
| PU veřejná prostranství všeobecná | bez podmínek | – | 10 | „E) Podmínky prostorového uspořádání:– nestanovují se“ |
| OV občanské vybavení veřejné | bez podmínek | – | 11 | „Nestanovuje se.“ |
| DS.s, DS.m, DS.c doprava silniční | bez podmínek | – | 11 a 12 | „pro plošné dopravní stavby se neuvádějí“ |
| TU technická infrastruktura všeobecná | bez podmínek | – | 12 | „Pro stavbu ČOV se nestanovují.“ |
| AX zemědělské jiné | bez podmínek | – | 13 | oddíl E chybí |

## Obecné podmínky (`obecne`)

| Podmínka v JSON | Str. | Citace z PDF |
|---|---|---|
| stavby vysoké 30 m a více jen se závazným stanoviskem Ministerstva obrany | 7 | „výstavba objektů a zařízení vysokých 30 m a více nad terénem“ (výčet začíná na s. 6 větou o závazném stanovisku Ministerstva obrany) |

Jiná obecná číselná pravidla (odstup od lesa, parkování, výšková hladina v celé obci) plán nemá. Veřejné prostranství v plochách Z.1 a Z.22 (s. 6) je nečíselné a v JSON není.

## Nejistoty

1. SV: 90 % platí v zastavěném území „pro vlastnické celky“ (zřejmě všechny pozemky jednoho vlastníka dohromady), 40 % v navržené zastavitelné ploše. Obě čísla jsou v jedné hodnotě, protože karta v hlavním řádku návrh a stav nerozliší.
2. „2NP včetně podkroví“ znamená, že podkroví se počítá do dvou nadzemních podlaží.
3. U 0,5 ha z věty není jasné, jestli limit platí jen pro malé vodní plochy, nebo pro každou změnu kultury. Zpráva o uplatňování (s. 14 a 24) to vede jako podnět k upřesnění. V JSON je věta doslova.
4. Změna č. 3 je ve fázi návrhu. Až nabude účinnosti, změní podmínky SV, AX, AU, LU, MU a WU (viz výše) a JSON bude potřeba přepracovat.
5. Vrstvy 18 a 19 ověřit nešlo, data kraje chyběla. Párování stojí na vrstvě 7 z dotazu ve 14:07.
6. TU: „Pro stavbu ČOV se nestanovují.“ Jiné stavby v ploše TU text neřeší, typ je proto v `bezPodminek`.
7. VZ má v Litochovicích hlavní využití jen zahradnictví (s. 12). Podmínky výšky platí podle textu pro celý typ.

## Využití ploch a co se smí (20. 12. 2026)

Klíče `vyuziti` a `smi` u typů v `data/regulativy/551341.json` (hlavní, přípustné, podmíněně přípustné a nepřípustné využití se stranou; verdikty pro rodinný dům, bytový dům, chatu, obchod a služby, dílnu a výrobu: 0 ne, 1 za podmínek, 2 ano).

### Zdroj

- Textová část úplného znění ÚP Litochovice po změně č. 2 (10/2024), textová část. Tištěná strana = PDF.
- Kapitola 6 na s. 10 až 14: SV a PU na s. 10; OS, OV, DS.s a DS.m na s. 11 (DS.m končí na s. 12); DS.c, TU, VU a VZ na s. 12 (VZ končí na s. 13); AX, WU a AU na s. 13; LU na s. 13 a 14; MU na s. 14.
- Doplňkově: s. 9 (regulativy pro biocentra a biokoridory ÚSES).

### Rozsah

- 15 typů: 8 z `typy` a 7 z `bezPodminek`. Všechny jsou v textu pod stejným kódem (DS.s, DS.m a DS.c s tečkou), žádný nechybí.
- `nazev`: u 8 typů z regulativů ponechán. U 7 ostatních podle nadpisu, se slovem „Plochy“ na začátku jako v souboru regulativů (např. „AX – ZEMĚDĚLSKÉ JINÉ“ je Plochy zemědělské jiné).

### Postřehy k textu

- U PU, OS, OV, WU, AU, LU a MU plán píše, že se podmíněně přípustné využití nestanovuje. AX oddíl C (ani E) vůbec nemá. Ve všech případech prázdný seznam.
- U AU a LU je věta „Jiné než přípustné využití není povoleno.“ dvakrát, vytěženo jednou.
- VZ má hlavní využití jen „výhradně pro provoz zahradnictví“ (s. 12).

### Sporné verdikty

1. SV, bytový dům 1: hlavní využití je bydlení v rodinných domech, přípustné je ale i bydlení v nízkopodlažní zástavbě bez určení typu domu. Bytové domy plán výslovně neuvádí.
2. SV, obchod 1: občanské vybavení je přípustné, rozsáhlá obchodní zařízení (supermarkety, hypermarkety) ale nepřípustná a podnikatelské aktivity jen podmíněně přípustné (hygienické limity na hranici pozemku) (26. 12. 2026 přísnější pravidlo: limit nebo podmínka v textu znamená Za podmínek).
3. OS a OV, chata 0: přípustné jsou „stavby pro turistiku a rekreaci“. Stavby pro rodinnou rekreaci plán výslovně uvádí jen v SV, tady je proto beru jako neuvedené.
4. OS, obchod 0: plocha je pro sport a rekreaci, obchod a služby plán neuvádí (jen stavby k zajištění užívání občanského vybavení).
5. OV, obchod 1: hlavní využití zahrnuje „občanskou vybavenost“, plocha je ale vymezená pro veřejné vybavení (církev, školství, správa). Obchod plán výslovně neuvádí.
6. VU a VZ, rodinný dům 0: bydlení je výslovně nepřípustné kromě služebního bytu, který je podmíněně přípustný (byty nejvýš 10 % plochy pozemku). Při výkladu „služební byt = 1“ by šlo o 1.
7. VZ, obchod 1 a dílna 1: občanské vybavení jen jako součást staveb hlavních (zahradnictví). Z výroby jen stavby pro zemědělství a zemědělskou výrobu, jiné využití je nepřípustné.

### Poznámky k vytěžení

- Všech 15 kódů je v kapitole 6 definováno pod stejným zápisem (DS.s, DS.m a DS.c s tečkou).
- AX nemá v textu oddíl C ani E, podmíněně přípustné využití tedy plán neurčuje; u PU, OS, OV, WU, AU, LU a MU plán výslovně píše, že se podmíněně přípustné nestanovuje.
- V biocentrech a biokoridorech ÚSES platí navíc regulativy ze s. 9: umisťování staveb je tam nepřípustné, podmíněně jen nezbytné liniové stavby, vodohospodářská zařízení a ČOV.

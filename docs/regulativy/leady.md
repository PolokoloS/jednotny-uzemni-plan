# Regulativy pro obce leadů: návrh a odhad

## Výsledek (16. 12. 2026)

Hotovo všech 11 obcí (Kámen = 568821, okres Havlíčkův Brod). Soubor `data/regulativy/<kód>.json` a audit s citacemi z PDF v `docs/regulativy/obce/<kód>_<obec>.md`. Všech 387 hodnot ve 12 souborech (s Hodějovicemi) má svá čísla na uvedené straně PDF, kontrolu dělá `scratchpad/check_reg.py` nad textem z `scripts/regulativy_pdf.py`.

| Obec (kód) | Verze v souboru | Posun stran PDF | Bydlení: hlavní hodnoty | Pozor |
|---|---|---|---|---|
| Polná (587711) | úplné znění po změně č. 7, účinné 15. 5. 2026 | 0 | BI: nejvýš 30 % u nových pozemků, 2 NP + podkroví (s. 32); BH: 25 %, 15 m (s. 31) | zastavitelnost jen pro „nové pozemky“ |
| Rouchovany (591629) | původní znění bez změn, účinné 29. 12. 2018 | 2 | SV: koeficient zastavění 0,6, 1 až 2 NP + podkroví, vsakování 0,4 (s. 19) | PDF má za výrokem i odůvodnění (166 stran) |
| Brtnice (586943) | úplné znění po změně č. 2, účinné 29. 8. 2016 | 1 | BR: zastavitelné plochy 1 NP + podkroví, v Brtnici BR 2 až BR 5 a BR 7 2 NP + podkroví (s. 13 až 25); SV 2 NP + podkroví (s. 49) | změna č. 3 se projednává; data kraje mají všude STAV_ID 1, soubor proto má `stavZDat: false` |
| Štoky (569593) | úplné znění po změně č. 3, účinné 8. 7. 2026 | 2 | BI, BV: v zastavitelných plochách intenzita 60 % do 1 000 m², 50 % nad (s. 8 až 13); stabilizované BI nejvýš 2 NP, výjimečně 3 NP (s. 31) | vrstva standardu kraje je po změně č. 2 |
| Kámen (568821) | úplné znění po změně č. 3, účinné 8. 4. 2024 | 0 | SV: nová zástavba jednopodlažní s podkrovím, střecha 35 až 45° (s. 15) | jen SV a OV mají podmínky |
| Škrdlovice (596876) | úplné znění po změně č. 1, účinné 21. 10. 2022 | 0 | SV, SC: nejvýš 2 NP v kontextu okolí (s. 22, 24) | výška jen v podlažích |
| Bartoušov (548260) | úplné znění po změně č. 2, účinné 16. 6. 2020 | 2 | SV: 2 NP + podkroví (s. 19), 1 parkovací stání na byt (s. 18) | infotext kraje se s PDF shoduje, jen nadpisy má proložené mezerami |
| Lužnice (508501) | úplné znění po změně č. 3, účinné 31. 10. 2023 | 0 | BV: zastavěnost 50 %, v zastavitelných plochách 35 %, 2 NP, pozemek nejméně 1 000 m² v Z.1 až Z.4, Z.9, Z.10 (s. 33 až 36) | změna č. 4 se pořizuje |
| Kostelní Radouň (509108) | úplné znění po změně č. 2, účinné 29. 12. 2021 | 0 | SO: 1 NP + podkroví (s. 12); v celé obci stavby nejméně 25 m od hranice lesa (s. 14) | změna č. 3 má doplnit pozemek nejméně 1 000 m² |
| Větřní (545830) | úplné znění po změně č. 4, účinné 3. 4. 2024 | 3 | BU: u izolovaných RD v zastavitelných plochách 30 %, nejméně 500 m², 2 NP (s. 25); SV 30 %, 900 m² (s. 34) | evidence NGÚP zná jen 3 změny |
| Litochovice (551341) | úplné znění po změně č. 2, účinné 7. 12. 2024 | 0 | SV: v zastavěném území 90 %, v zastavitelných plochách 40 %, 2 NP včetně podkroví (s. 10) | změna č. 3 je v návrhu, mění veřejné prostranství v SV a stavby v AX, AU, LU a MU |

Rozpracované změny, které v souborech nejsou (po účinnosti je potřeba hodnoty převzít z nového úplného znění): Polná č. 9 (zahájena 27. 4. 2026), Rouchovany č. 1 (zahájena 30. 9. 2026), Brtnice č. 3 (projednává se, změní i kódy typů v datech kraje), Štoky č. 4 a 5 (projednávají se), Škrdlovice č. 2, Lužnice č. 4 (zadání schváleno 25. 11. 2026), Kostelní Radouň č. 3 (zpráva o uplatňování s pokyny schválena 4. 6. 2026, má zavést pozemek nejméně 1 000 m²), Litochovice č. 3 (v návrhu). Kámen, Bartoušov a Větřní nic nepořizují. Karta u těchto obcí ukáže nahoře v sekci Regulativy větu, že obec pořizuje změnu a podmínky se můžou změnit (`porizuje` v souboru obce). Odkaz na podklady vede u obcí v Jihočeském kraji na konkrétní dokument (Lužnice a Kostelní Radouň zpráva o uplatňování se zadáním nebo pokyny, Litochovice návrh na webu MěÚ Strakonice), u obcí na Vysočině na evidenci NGÚP, kde je každá z těch změn jako „Projednávaná dokumentace“.

Párování v kartě:
- Vysočina: typ z `KOD` (Polná a Štoky z pole `typ` jednotného standardu). Podmínky konkrétních ploch Z a P jsou u typu v `navrh` a každá řádka začíná označením plochy, karta je ukáže u návrhové plochy toho typu. Kdyby `OZNACENI` neslo číslo plochy (Z12, P3), karta ho vezme. Ve Škrdlovicích jsou NZ1 a NZ2 kódy typů, ne čísla ploch.
- Jižní Čechy: Kostelní Radouň z vrstev 18 a 19 (`FUNKCE_KOD` převádí `kody`). Lužnice, Větřní a Litochovice má i vrstva 7 (jednotný standard), kterou karta čte přednostně. Typ je v `LABEL` (Větřní kód plánu, Litochovice „s-PLOCHY_SV_n“ přes `kody`), u Lužnice jen na začátku `NAZEV_JEVU` („BV - bydlení venkovské“).

Chyby v evidenci NGÚP: u Brtnice je jako poslední změna přiřazená změna č. 14 ÚP Chotěboř (7. 7. 2025), u Škrdlovic změna č. 10 ÚP Žďáru nad Sázavou (25. 11. 2025). Tabulka níže je převzatá z evidence a tyhle údaje v ní jsou špatně.

Registr ÚPD Kraje Vysočina (`gispbox`) 16. 12. 2026 odpoledne vracel chybu 500 na všechno, i na PDF textových částí. Odkazy na PDF a na strany v kartách obcí na Vysočině do jeho návratu nefungují.

Výpadek dat kraje 16. 12. 2026: služba ÚAP Jihočeského kraje nevrací vrstvy 18 a 19 pro 139 z 534 obcí kraje. 56 z nich má vrstva 7 (mezi nimi Lužnice, Větřní a Litochovice), 83 nemá nic, hlavně ORP České Budějovice včetně Starých Hodějovic. Tam karta plochu nenajde, dokud kraj data nevrátí.

Pojistka proti výpadkům krajů (16. 12. 2026): v `data/zaloha_karet.json` je uložený poslední funkční výsledek karty pro jednu zkušební parcelu v každé obci (body z ověření regulativů) a pro pozemky z inzerátů (body od zadavatele 16. 12. 2026). Když zdroj kraje pro parcelu nic nevrátí, karta ho ukáže s větou „Zdroj kraje je teď nedostupný, údaje jsou ke dni X.“ Další pozemek se doplní záznamem s bodem v parcele a `node scripts/zaloha_karet.js`.

Pozemky z inzerátů (bod → parcela podle katastru, plocha uložená 16. 12. 2026):

| Obec | Bod | Parcela | Plocha na parcele |
|---|---|---|---|
| Brtnice | 49.345480, 15.697670 | 607/56, k. ú. Střížov (silnice, 289 m²) | PD 100 % (veřejné prostranství) |
| Brtnice, vedlejší zahrada | 49.345765, 15.697786 | 607/53, k. ú. Střížov (875 m²) | BR 100 % (rodinné domy) |
| Staré Hodějovice | 48.952904, 14.520519 | 308/2 (stejný záznam jako z průzkumu 14. 12.) | BR, Z7, 100 % |
| Lužnice | 49.056960, 14.752870 | 190/115 | BV návrh 100 % |
| Kostelní Radouň | 49.228139, 15.008528 | 53/13 | SO návrh 99 % |
| Škrdlovice | 49.631470, 15.927030 | 637/4 | SV návrh 100 % |
| Větřní | 48.728290, 14.334100 | 21/9, k. ú. Zátoňské Dvory | SV návrh 100 % |
| Litochovice | 49.162360, 13.942770 | 382/40 | SV návrh 100 % |
| Rouchovany | 49.053340, 16.117180 | 155/1, k. ú. Šemíkovice | SV 100 % |
| Kámen | 49.730140, 15.532950 | 71/5, k. ú. Jiříkov u Kamene | SV návrh 99 % |
| Bartoušov | 49.580970, 15.643570 | 250/23 | SV návrh 100 % |
| Štoky | 49.495910, 15.587320 | st. 460 (46 m²) | BI 100 % |
| Polná | 49.491320, 15.713040 | 2753/3 | SM návrh 100 % |
| Náchod | 50.417503, 16.163372 | st. 7, k. ú. Náchod | nic k uložení |
| Náchod | 50.398207, 16.150555 | 335/12, k. ú. Bražec | nic k uložení |

Bod v Brtnici leží 17 cm od hranice na silniční parcele 607/56. Hned vedle je zahrada 607/53 v ploše BR, nejspíš pozemek z inzerátu; pro ukázku je lepší bod uvnitř ní. Náchod: obec nemá plán v jednotném standardu a Královéhradecký kraj ho má jen v bezešvém hlavním výkresu, tedy jako obrázek bez ploch s typem. Karta ukáže výkres a katastr, plochu ani podíly z obrázku určit nejde, uložit není co (v záznamu je důvod v `neulozeno`).

Náchod od 20. 12. 2026: zdroj ploch s typem pořád není (bezešvý výkres kraje vrací v GetFeatureInfo jen údaje o obci, mapa obce v `upd_akt` jen pasport, INSPIRE služba kraje „Využití území“ jen jev ze ZÚR, město mapový portál nemá a `nachod.gis.cz` odpovídá „Access Forbidden“). Karta proto nabídne výběr typu plochy podle legendy výkresu a pro vybraný typ ukáže „co se tu smí“, využití a regulativy z textové části úplného znění po změně č. 4, účinné od 15. 5. 2024 (`data/regulativy/573868.json`, audit v `obce/573868_nachod.md`); město pořizuje změnu č. 5. Podle výkresu kraje (odečteno okem, ne z dat) leží bod 1 (st. 7, k. ú. Náchod) v ploše SM, smíšené obytné městské, a bod 2 (335/12, k. ú. Bražec) v navržené ploše BI, bydlení v rodinných domech, zastavitelná plocha Z1/br. Od 26. 12. 2026 je v mapě místo výkresu kraje hlavní výkres vlícovaný z PDF města, výběr typu plochy zůstává.

## Návrh z 14. 12. 2026

Stav k 14. 12. 2026, před vytěžením. Podklady jsem ověřil dotazy na data Kraje Vysočina (`UPD_Hlavni_vykres_vse`, vrstva 7, pole `infotext`), na registr ÚPD Jihočeského kraje a na evidenci NGÚP (snímek z 29. 10. 2026 v `dist/obce.json`).

## Co karta ukáže už teď

Vysočina: od kroku 5 karta čte podmínky prostorového uspořádání z textu podmínek plochy v datech kraje. Čísla stran ani obecná pravidla obce v nich nejsou.

Jižní Čechy: data kraje (ÚAP) regulativy nenesou, karta ukáže jen odkaz na textovou část.

| Obec (kód, okres) | Plán podle evidence NGÚP | Plochy bydlení v textu kraje | Karta dnes |
|---|---|---|---|
| Polná (587711, Jihlava) | ÚP 2. 10. 2014, 8 změn, poslední 15. 5. 2026 | BH, BI, SC, SM, SV: zastavitelnost nových pozemků, výška (BH a SM 15 m, BI 2 NP + podkroví) | regulativy bez stran |
| Rouchovany (591629, Třebíč) | ÚP 29. 12. 2018, bez změn | SV: 1 až 2 NP + podkroví, koeficient zastavění, vsakování; BH: 1 až 3 NP + podkroví | regulativy bez stran |
| Brtnice (586943, Jihlava) | ÚP 9. 11. 2010, 3 změny, poslední 7. 7. 2025 | BR, BD, SC, SV: jen výška (SV 2 NP + podkroví). Zastavitelné plochy BR2, BR3 a další mají v textu max. 2 NP + podkroví, v datech ale nemají číslo, takže je k pozemku nepřiřadím | obecná výška |
| Štoky (569593, Havlíčkův Brod) | ÚP 6. 1. 2015, 4 změny, poslední 8. 7. 2026 | BH, BI, BV, SM, SV: výška podle okolní zástavby s horní mezí (např. do 3 NP + podkroví) | výška. Data kraje jsou platná od 16. 10. 2025, změna z 8. 7. 2026 v nich nejspíš chybí |
| Kámen (568821, Havlíčkův Brod) | ÚP 27. 6. 2008, 3 změny, poslední 8. 4. 2024 | SV: nová zástavba na okraji obce jednopodlažní, BH nic | skoro nic |
| Škrdlovice (596876, Žďár nad Sázavou) | ÚP 5. 8. 2020, 2 změny, poslední 25. 11. 2025 | SC, SV bez číselných podmínek | jen odkaz |
| Bartoušov (548260, Havlíčkův Brod) | ÚP 23. 11. 2012, 2 změny, poslední 16. 6. 2020 | podmínky prostorového uspořádání v textu nejsou | jen odkaz |
| Kámen (548103, Pelhřimov) | ÚP 6. 10. 2015, 1 změna, 7. 6. 2024 | podmínky prostorového uspořádání v textu nejsou | jen odkaz |
| Lužnice (508501, Jindřichův Hradec) | ÚP 19. 11. 2011, 3 změny, poslední 31. 10. 2023 | data kraje regulativy nenesou | jen odkaz |
| Kostelní Radouň (509108, Jindřichův Hradec) | ÚP 28. 10. 2010, 2 změny, poslední 29. 12. 2021 | nenesou | jen odkaz |
| Větřní (545830, Český Krumlov) | ÚP 21. 10. 2009, 3 změny, poslední 30. 3. 2023. Registr kraje má úplné znění po změně č. 4, účinné 3. 4. 2024 | nenesou | jen odkaz |
| Litochovice (551341, Strakonice) | ÚP 24. 11. 2010, 2 změny, poslední 7. 12. 2024 | nenesou | jen odkaz |

Obce Kámen jsou v Česku tři: 568821 v okrese Havlíčkův Brod (sousedí se Štoky a Bartoušovem), 548103 v okrese Pelhřimov a 546453 v okrese Děčín. Nevím, o kterou jde.

## Návrh postupu

Stejně jako u Starých Hodějovic. Z PDF úplného znění textové části se pro každý typ plochy vytáhne zastavitelnost, výška, zeleň, minimální výměra a další číselné podmínky se stranou. K tomu podmínky jednotlivých zastavitelných ploch a obecná pravidla obce. Všechno se zapíše do `data/regulativy/<kód>.json`. Karta pak ukáže hodnoty se stranami a verzí. Text kraje zůstane jen tam, kde soubor není.

1. **Zdroj a verze.**
   - Jižní Čechy: registr ÚPD kraje má úplná znění. Lužnice po změně č. 3 (1,4 MB), Kostelní Radouň po změnách č. 1 a 2 (0,4 MB), Větřní po změně č. 4 (0,5 MB), Litochovice po změně č. 2 (0,2 MB). U Lužnice, Kostelní Radouně a Litochovic registr navíc eviduje další změnu (č. 4, 3 a 3) bez data účinnosti. Je potřeba ověřit, jestli už platí a co mění.
   - Vysočina: úplná znění na portálu kraje (`pupo.kr-vysocina.cz`) nebo v NGÚP.
   - U Štok ověřit změnu z 8. 7. 2026.
2. **Pomocný skript `scripts/regulativy_pdf.py`**, napíše se jednou. Stáhne PDF a vypíše text po stranách s tištěnými čísly stran. Najde nadpisy typů ploch a zastavitelných ploch a navrhne hodnoty do JSON (zastavitelnost, KZP, výška, NP, výměra, zeleň). U Vysočiny navíc najde v PDF věty z `infotext` a doplní k nim stranu.
3. **Ruční kontrola** každé hodnoty proti PDF, s citacemi jako u Hodějovic.
4. **Párování s mapou.**
   - Jižní Čechy přes `CISLO` (`BR_Z7`) a `FV_ARCH`, to už karta umí.
   - Vysočina přes kód typu (`KOD`, ve std vrstvě `typ`). Číslo zastavitelné plochy (`OZNACENI`) mají data jen u některých obcí, třeba ve Škrdlovicích. Kde chybí (Brtnice), karta vypíše podmínky zastavitelných ploch jako seznam „v plochách BR2, BR3 platí…“. Úprava karty je v odhadu.
5. **Smoke test** na jednu parcelu v obci, kde to jde, a zápis do POSTUP.md.

## Odhad

| Část | Obce | Čas |
|---|---|---|
| Pomocný skript (PDF na návrh JSON, strany k textu kraje) a úprava karty pro Vysočinu | jednou | 3 až 4 h |
| Jižní Čechy, data kraje nic nenesou | Lužnice, Kostelní Radouň, Větřní, Litochovice | 1 až 1,5 h na obec, 4 až 6 h |
| Vysočina, v textu kraje skoro nic | Škrdlovice, Bartoušov, Kámen | 1 až 1,5 h na obec, 3 až 4,5 h |
| Vysočina s textem kraje: strany, zastavitelné plochy, obecná pravidla | Polná, Rouchovany, Brtnice, Štoky | 0,5 až 1 h na obec, 2 až 4 h |
| Testy a dokumentace | | 1 h |
| **Celkem** | 11 obcí | **13 až 19,5 h**, zhruba 2 až 2,5 pracovního dne |

Doporučené pořadí: nejdřív sedm obcí, kde karta dnes nic neukáže (čtyři jihočeské, Škrdlovice, Bartoušov, Kámen). To je asi 10 až 14 h včetně skriptu. Strany a podrobnosti pro Polnou, Rouchovany, Brtnici a Štoky pak dalších 3 až 5 h.

Rizika, která můžou odhad zvednout:
- PDF je sken místo textu. Podle velikosti souborů (0,2 až 1,4 MB) jde spíš o text.
- Změna, která ještě nemá úplné znění. Pak je potřeba skládat text změny s původním plánem, asi +1 h na obec.
- Plán bez číselných podmínek. Karta pak poctivě napíše „neurčuje“.

# Regulativy: Územní plán Lužnice (508501)

Audit k `data/regulativy/508501.json`. Hodnoty jsou ručně vytěžené z textové části úplného znění. Citace z PDF jsou doslovné (sloučené jen mezery), nejvýš 15 slov. Názvy z registru a NGÚP a poznámky z dat kraje jsou doslovné z těchto zdrojů.

## Zdroj a ověření verze

| | |
|---|---|
| Obec | Lužnice, kód obce **508501**, okres Jindřichův Hradec (ORP Třeboň) |
| Plán | Územní plán Lužnice, **úplné znění po vydané změně č. 3 (se zahrnutými změnami č. 1, 2 a 3)** (ÚP účinný od 19. 11. 2011, změna č. 2 od 3. 5. 2019, změna č. 1 od 20. 11. 2021, změna č. 3 od 31. 10. 2023) |
| Soubor | textová část úplného znění, 42 stran PDF (s. 42 je prázdná), 1 410 065 B, říjen 2023, zpracovatel ARCHUM architekti s.r.o., pořizovatel MěÚ Třeboň |
| URL | https://twist-gp.kraj-jihocesky.gov.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=59328 |
| Čísla stran | **pdfPosun 0**: záhlaví „n / 41“ na PDF s. 2 až 41 se shoduje s číslem strany PDF (skript 40 ze 42 stran, ručně s. 2, 28, 29 až 37 a 39). |

Ověření, že jde o platnou verzi:

1. **Registr ÚPD Jihočeského kraje** (`ag_service.php?command=content&UZEMNI_PUSOBNOST_KOD=508501`), záznam „Územní plán Lužnice“ (id 53652590):
   - datum účinnosti 31.10.2023, úplné znění ano,
   - `idZmenyPoslPlatna` = `idZmenyUplneZneni` = 973891950743, tedy změna č. 3, `idZmenyPoslNeplatna` null,
   - textová část úplného znění po změně č. 3 je FILE_ID 59328,
   - dále Regulační plán Lužnice pro lokality BV1 a BV2 (dnes Z.1 a Z.2), účinný od 20. 11. 2021 (text FILE_ID 51481), a územní studie pro BV3, BV9 a BV10 (Z.3, Z.9, Z.10) schválené 9. 7. 2019.
2. **Změna č. 4**: v registru je jen záznam „Změna č. 4 ÚP Lužnice (informativní evidence krajského úřadu)“ (id 1000000000364) bez dat a bez dokumentů. Evidence NGÚP (`byTerritory/v2?codeMunicipality=508501`):
   - ÚP (2011-11-19), změna č. 2 (2019-05-03), č. 1 (2021-11-20) a č. 3 (2023-10-31) jsou vydané,
   - zpráva o uplatňování za 2022 až 2026 schválena 30. 9. 2026 (usn. 04/3009/2026),
   - „Lužnice - ÚP - Změna č. 4“ je ve stavu „Projednávaná dokumentace“, jediná fáze je „Schválení zadání“ 25. 11. 2026 (usn. 08/2511/2026), jediný dokument je zadání. Návrh ani vydání není, **změna č. 4 neplatí a v úplném znění není**.
3. **Obsah zadání změny č. 4** (zpráva o uplatňování včetně dodatku č. 1, FILE_ID 71053, s. 12): změna prověří mimo jiné „aktuální stanovení podmínek ploch s rozdílným způsobem využití“ (nový stavební zákon, stavby v nezastavěném území podle § 122), úpravu podmínek plochy VZ kvůli NKP Rožmberská bašta, převod do současného jednotného standardu, aktualizaci zastavěného území, ÚSES po 4b. aktualizaci ZÚR a podněty L1 až L4. Tabulka na s. 4 doporučuje prověřit Z.4, kde „dle regulativů nelze umístit rodinný dům“, a převést Z.12 na stabilizovanou plochu. Regulativy se tedy změnou č. 4 změnit mohou, dnes platí znění po změně č. 3.
4. **PDF**: titul „Úplné znění územního plánu Lužnice po vydané změně č. 3“, záznam o účinnosti na s. 2: pořadové číslo poslední změny 3, datum nabytí účinnosti 31.10.2023.

## Párování s daty kraje

- **Vrstvy 18 a 19** služby ÚAP Jihočeského kraje (`UAP_ORP`, základní funkční plochy stav a návrh s poli CISLO, FV_ARCH, FUNKCE_KOD) pro Lužnici 16. 12. 2026 **nevracejí žádné plochy**, ani při prostorovém dotazu polygonem obce z RÚIAN. Podle koordinátora ve stejné době chybí i celé ORP České Budějovice, Větřní a Litochovice, nejspíš kraj data přenahrává (kolem 14 h); Kostelní Radouň tam je. Dotaz jsem neopakoval. **Kontrola proti CISLO a FV_ARCH proto nešla.** Klíče `typy` jsou kódy ploch z textu plánu (BV, OV, …).
- **Vrstva 7** (`UP_PlochyRZV_P`, plochy v jednotném standardu) Lužnici má: 518 ploch, POSKYT „Obec Lužnice“, DATUM_VYD 31. 10. 2023 (účinnost změny č. 3). LABEL je prázdný, kód typu je jen na začátku NAZEV_JEVU, stav je v STAV_ID (1 stav, 2 návrh). Označení zastavitelných ploch (Z.1 …) data nemají, proto `plochy` v JSON nejsou a podmínky lokalit jsou u typu.

| Kód v datech (NAZEV_JEVU) | Stav / návrh | Kód v plánu | Poznámka v datech (POZN_OST) |
|---|---|---|---|
| BV – bydlení venkovské | 82 / 16 | BV | – |
| OV – občanské vybavení veřejné | 6 / 0 | OV | – |
| OS – občanské vybavení – sport | 4 / 2 | OS | – |
| OK – občanské vybavení komerční | 2 / 0 | OK | – |
| RI – rekreace individuální | 9 / 1 | RI | – |
| VZ – výroba zemědělská a lesnická | 3 / 0 | VZ | – |
| DS – doprava silniční | 36 / 0 | DU | „DU z územního plánu je DS v datovém modelu“ |
| DD – doprava drážní | 2 / 0 | DU | bez poznámky; DU v plánu zahrnuje „stavby a zařízení pro železniční dopravu“ (s. 31) |
| TX – technická infrastruktura jiná | 3 / 0 | TU | „TU z územního plánu je TX v datovém modelu“ |
| PX – vybraná VP jiná | 100 / 0 | PU | bez poznámky |
| ZU – zeleň – parky a parkově upravené plochy | 12 / 0 | ZP | „ZP z územního plánu je ZU v datovém modelu“ |
| WT – vodní plochy a toky | 24 / 0 | WU | „WU z územního plánu je WT v datovém modelu“ |
| AZ – zemědělské | 63 / 0 | AU | „AU z územního plánu je AZ v datovém modelu“ |
| LE – lesní | 143 / 0 | LU | „LU z územního plánu je LE v datovém modelu“ |
| LX – lesní jiné | 2 / 0 | LX | – |
| NP – přírodní | 0 / 8 | NU | „NU z územního plánu je NP v datovém modelu“ |

Pole `kody` převádí kódy dat na kódy plánu (AZ, DS, DD, LE, NP, PX, TX, WT, ZU). Karta dnes typ z vrstvy 7 nenajde: bere `raw` z LABEL, který je prázdný. Potřebuje kód ze začátku NAZEV_JEVU. Typ odvozený z názvu (`stdFromName`) by z LX udělal LU a ukázal by podmínky E.9, které pro LX neplatí.

## Struktura podmínek v plánu

- Kapitola E.9 (s. 27 a 28) dává pro plochy NU, LU, AU a WU podmínky staveb v nezastavěném území, nadřazené podmínkám typu. Pro LX neplatí.
- Kapitola F.1 (s. 29 až 33) dává po typech jen funkční využití. Číselné jsou jen kapacity (lůžka, m² hrubé podlažní plochy).
- Prostorovou regulaci dává F.2 „ZASTAVĚNÉ ÚZEMÍ OBCE“ (s. 33) jedním odstavcem pro celé zastavěné území a F.3 (s. 33 až 36) po zastavitelných lokalitách Z.1 až Z.13 (Z.6 neexistuje). Plochy přestavby nejsou.
- Hodnoty F.2 jsou v řádcích typů se stavbami (BV, OV, OS, OK, RI, VZ) s dovětkem „v zastavěném území“. U DU, PU, TU, ZP a WU je nepoužívám (komunikace, prostranství, vody).

## Hodnoty po typech

| Typ | Údaj | Hodnota v JSON | Str. | Citace |
|---|---|---|---|---|
| BV | zastavitelnost | v zastavěném území nejvýš 50 % parcely nadzemními objekty, v Z.1 až Z.11 nejvýš 35 % | 33–36 | s. 33: „max. zastavěnost parcely (nadzemními objekty): 50%, minimální zastoupení zeleně: 25%“; Z.1 až Z.11: „max. zastavěnost parcely (nadzemními objekty): 35%;“ |
| BV | výška | nejvýš 2 nadzemní podlaží včetně využitého podkroví | 33–36 | s. 33: „max. podlažnost: 2 nadzemní podlaží (včetně využitého podkroví - v případě zastřešení šikmou střechou)“; Z.1 až Z.11: „max. podlažnost: 2 nadzemní podlaží (včetně využitého podkroví)“ |
| BV | zeleň | v zastavěném území nejméně 25 %, v Z.1 až Z.11 nejméně 40 % | 33–36 | s. 33 viz zastavitelnost; Z.1 až Z.11: „minimální zastoupení zeleně: 40%;“ |
| BV | výměra | v zastavěném území neurčuje; Z.1 až Z.4, Z.9, Z.10 nejméně 1 000 m², Z.11 nejméně 1 500 m², u Z.2, Z.4, Z.9 až Z.11 výjimka | 33–36 | s. 33 (Z.1): „min. velikost parcely: 1.000 m2;“; s. 34 (Z.2): „výjimka z min. velikosti parcely je připuštěna v případě již existující stávající parcelace“; s. 36 (Z.11): „min. velikost parcely: 1.500 m2“ |
| BV | další | ubytování 10 lůžek, obchod 250 m²; podmíněně 25 lůžek, 1 000 m² | 29 | „malá ubytovací zařízení (do kapacity 10 lůžek jedné provozní jednotky)“; „obchodní zařízení a zařízení služeb (do kapacity 250 m2 hrubé podlažní plochy“; „výroba nerušící (do kapacity 1.000 m2 hrubé podlažní plochy jedné provozní jednotky)“ |
| BV | stabilizované | dělení a scelování jen bez překročení 50 % | 33 | „lze připustit dělení, nebo zcelování pozemků – za předpokladu, že nedojde ke překročení max. zastavěnosti“ |
| OV | zastavitelnost, výška, zeleň | F.2 v zastavěném území (50 %, 2 NP, 25 %) | 33 | viz BV |
| OV | další | podmíněně 50 lůžek, obchod a služby 500 m² | 29 | „ubytovací zařízení (do kapacity 50 lůžek jedné provozní jednotky)“; „obchodní zařízení a zařízení služeb (do kapacity 500m2 hrubé podlažní plochy jedné provozní jednotky)“ |
| OS | zastavitelnost | F.2, v Z.12 nejvýš 20 % lokality | 33–36 | s. 36: „max. zastavěnost lokality nadzemními objekty: 20%;“ |
| OS | výška | F.2, v Z.12 nejvýš 10 m | 33–36 | s. 36: „max. výška nadzemních objektů: 10 m od průměrné hladiny terénu v půdorysu objektu;“ |
| OS | zeleň | F.2, v Z.12 nejméně 20 % lokality | 33–36 | s. 36: „minimální zastoupení zeleně v lokalitě: 20%.“ |
| OS | další | 50 lůžek a 500 m², podmíněně 100 lůžek a 1 000 m² | 29–30 | s. 30: „ubytovací zařízení (do kapacity 100 lůžek jedné provozní jednotky)“ |
| OK | zastavitelnost, výška, zeleň | F.2 v zastavěném území | 33 | viz BV; text typu OK (s. 30) čísla nemá |
| RI | zastavitelnost, zeleň | F.2 v zastavěném území | 33 | viz BV |
| RI | výška | F.2, v Z.13 nejvýš 8 m | 33–36 | s. 36: „max. výška nadzemních objektů: 8 m od průměrné hladiny terénu v půdorysu objektu;“ |
| RI | další | podmíněně bydlení, 20 lůžek, 100 m² | 30 | „ubytovací zařízení (do kapacity 20 lůžek), obchodní zařízení a zařízení služeb (do kapacity 100 m2“ |
| VZ | zastavitelnost, výška, zeleň | F.2 v zastavěném území | 33 | „připuštěn je další rozvoj uvnitř stávajících areálů – ploch občanského vybavení a ploch výroby a skladování“ |
| VZ | další | 50 lůžek, podmíněně obchod a služby 1 000 m² | 30 | „Přípustné funkční využití: ubytovací zařízení (do kapacity 50 lůžek jedné provozní jednotky)“ |
| DU | další | obchod 200 m², podmíněně 50 lůžek a 1 000 m² | 31 | „Přípustné funkční využití: obchodní zařízení a zařízení služeb (do kapacity 200 m2 hrubé podlažní plochy).“ |
| PU | zastavitelnost | nezastavitelné, jen drobný mobiliář | 31 | „Hlavní funkční využití: nezastavitelné plochy veřejných prostranství bez omezení přístupu.“ |
| AU, LU, NU, WU | zastavitelnost | stavby pro zemědělství a rybolov nepodsklepené, do 60 m² zastavěné plochy | 28 | s. 27: „Pro využití nezastavěného území se stanovují pro plochy NU, LU, AU a WU následující podmínky“; s. 28: „Mohou jimi být pouze nepodsklepené stavby do 60 m2 zastavěné plochy“ |
| AU, LU, NU, WU | výška | nejvýš 1 NP a 5 m | 28 | „do výšky max. 1 NP a max. výšky 5 m“ |
| AU, LU, NU, WU | další | bez pobytových místností, oplocení vyloučeno | 27–28 | s. 27: „Stavby nesmí mít pobytové či obytné místnosti“; s. 28: „Oplocení je v nezastavěném území výslovně vyloučeno kromě ploch a funkcí“ |
| LU | další | pro lesnictví jen krmelec, posed | 28 | „Mohou jimi být pouze jednoduché stavby typu krmelec, posed tradičního charakteru, apod.“ |
| LX | další | sport a rekreace jen bez staveb; E.9 neplatí | 32 (27) | s. 32: „nebudou v souvislosti se sportovním a rekreačním využitím realizovány žádné stavby“; s. 27: „Podmínky se neuplatňují pro plochu s rozdílným způsobem využití LX“ |
| TU, ZP | – | bez číselných podmínek (`bezPodminek`) | 31 | ZP: „drobné zahradní stavby, stavby a zařízení pro provoz a údržbu dané plochy“ |

## Podmínky zastavitelných ploch (`navrh`)

Všechny lokality Z.1 až Z.11 jsou BV s doplňující funkční regulací „bydlení v rodinných domech“ a s hodnotami 35 %, zeleň 40 %, 2 NP včetně využitého podkroví. Rozdíly:

| Lokalita | Typ | Podmínka navíc | Str. | Citace |
|---|---|---|---|---|
| Z.1 (47 058,76 m²) | BV | parcela min. 1 000 m², veřejná prostranství 15 %, uliční prostor 10 m, regulační plán spolu se Z.2 | 33 | „minimální plocha veřejných prostranství: 15% z celkové plochy lokality;“ |
| Z.2 (29 598 m²) | BV | jako Z.1, výjimka z výměry pro existující parcelaci, regulační plán kromě p. č. 190/12 a 208/105 | 33–34 | „minimální šířka uličního prostoru bude 10 m (mezi hranicemi protilehlých pozemků).“ |
| Z.3 (10 708 m²) | BV | jako Z.1, místo regulačního plánu územní studie | 34 | „Podmínkou pro rozhodování o budoucím rozvoji této lokality je pořízení územní studie.“ |
| Z.4 (645 m²) | BV | min. 1 000 m² s výjimkou | 34 | „min. velikost parcely: 1.000 m2, výjimka z min. velikosti parcely je připuštěna“ |
| Z.5 (1 729 m²) | BV | jeden rodinný dům | 35 | „Lokalita je určena pro výstavbu jednoho rodinného domu.“ |
| Z.7 (624 m²) | BV | jeden rodinný dům | 35 | dtto |
| Z.8 (3 316 m²) | BV | nejvýš dva rodinné domy | 35 | „Lokalita je určena pro výstavbu max. dvou rodinných domů.“ |
| Z.9 (16 975 m²) | BV | min. 1 000 m² s výjimkou, navázat na zástavbu, bez nových obslužných komunikací, územní studie | 35 | „pro rozvoj lokality nebudou zřizovány nové obslužné komunikace.“ |
| Z.10 (11 164 m²) | BV | jako Z.9 | 35–36 | dtto |
| Z.11 (5 837 m²) | BV | min. 1 500 m² s výjimkou | 36 | „min. velikost parcely: 1.500 m2, výjimka z min. velikosti parcely je připuštěna“ |
| Z.12 (1 719 m²) | OS | 20 % lokality, výška 10 m, zeleň 20 %, přednostně venkovní sportoviště | 36 | „přednostně venkovní sportovní plochy; výjimečně přípustné stavby pro provoz a údržbu“ |
| Z.13 (50 m²) | RI | dostavba stávajícího rekreačního objektu, výška 8 m | 36 | „Doplňující funkční regulace: dostavba stávajícího rekreačního objektu.“ |
| Z.1 a Z.2; Z.3, Z.9, Z.10 | BV | regulační plán RP.1 + RP.2; územní studie US.1 až US.3, podmínka platí do 9. 7. 2027 | 38–39 | s. 39: „Výše uvedená podmínka platí do 9.7.2027.“ |

## Obecné podmínky (`obecne`)

| Podmínka | Str. | Citace |
|---|---|---|
| Nové místní komunikace: uliční prostor nejméně 10 m, obytné ulice nejméně 8 m | 8 | „šířku uličního prostoru nejméně 10,0m mezi hranicemi protilehlých pozemků“; „nejméně 8,0m mezi hranicemi protilehlých pozemků.“ |
| V zastavěném území odstavování vozidel na vlastním pozemku | 33 | „odstav motorových vozidel nutno zajistit na vlastním pozemku“ |
| Žádné nové samoty, stávající jen v rozsahu zastavěného území k 31. 1. 2019 | 5 | „samoty budou rozvíjeny pouze v rozsahu zastavěného území ve stavu ke dni 31. 1. 2019“ |
| Fotovoltaické a větrné elektrárny se nepovolují | 5 | „V řešeném území nebudou povolovány fotovoltaické elektrárny a větrné elektrárny.“ |

Mimo `obecne` zůstalo: parkování podle vyhlášky 268/2009 Sb. a ČSN 73 6110 (s. 8, bez čísel), dešťové vody podle § 20 odst. 5 písm. c) vyhlášky 501/2006 Sb. (s. 9) a zákaz mobilheimů, tiny housů a podobných obytných objektů v nezastavěném území (s. 28 a 29; u AU, LU, NU a WU je v JSON zkráceně jako stavby bez pobytových a obytných místností).

## Nejistoty

1. F.2 platí podle nadpisu pro celé zastavěné území, ne pro typ plochy. Do řádků typů se stavbami jsem ji dal s dovětkem „v zastavěném území“. Že se týká i OV, OS, OK, RI a VZ, text výslovně neříká; zmiňuje jen „další rozvoj uvnitř stávajících areálů“ občanského vybavení a výroby.
2. Základ minimálního zastoupení zeleně (25 %, 40 %) text u F.2 a u Z.1 až Z.11 neuvádí (u Z.12 je „v lokalitě“). V JSON je proto jen `zeleň nejméně … %`.
3. E.9 platí pro všechny čtyři typy NU, LU, AU a WU. Limit 60 m², 1 NP a 5 m je u staveb pro zemědělství a rybolov, pro lesnictví jsou přípustné jen krmelce a posedy. Jestli lze zemědělskou stavbu do 60 m² umístit i v LU, NU nebo WU, text jednoznačně neříká.
4. Data kraje: vrstvy 18 a 19 Lužnici 16. 12. 2026 nevracejí (viz výše), kontrola CISLO a FV_ARCH nešla. Vrstva 7 nemá označení lokalit, takže `plochy` nejsou a hodnoty lokalit jsou slovně v řádcích BV, OS a RI. Kdyby vrstvy 18 a 19 po obnovení nesly CISLO typu `BV_Z.1`, lze `plochy` doplnit z tabulky výše.
5. DD → DU je můj závěr z textu DU (s. 31), POZN_OST u DD chybí.
6. Z.1 a Z.2 řídí vydaný regulační plán (účinný od 20. 11. 2021), Z.3, Z.9 a Z.10 schválené územní studie. Jejich podrobnější podmínky vytěžené nejsou, JSON nese jen podmínky územního plánu.
7. Výměry lokalit se mezi C.2 a F.3 liší: Z.2 30 277,04 m² proti 29 598 m², Z.9 20 239,5 m² proti 16 975 m², Z.12 1 797,6 m² proti 1 719 m². Regulativů se to netýká.
8. C.2 nazývá Z.1 až Z.11 „plochy smíšené obytné – bydlení venkovské“, F.1.1 řadí kód BV do ploch bydlení. Data i JSON používají BV.

## Využití ploch a co se smí (20. 12. 2026)

Klíče `vyuziti` a `smi` u typů v `data/regulativy/508501.json` (hlavní, přípustné, podmíněně přípustné a nepřípustné využití se stranou; verdikty pro rodinný dům, bytový dům, chatu, obchod a služby, dílnu a výrobu: 0 ne, 1 za podmínek, 2 ano).

### Odkud

- Textová část: kapitola F Stanovení podmínek pro využití ploch s rozdílným způsobem využití: F.1 funkční plochy s. 29 až 33, F.2 zastavěné území s. 33, F.3 zastavitelné plochy s. 33 až 37. Popis souboru regulativů uvádí s. 29 až 36; na s. 37 jsou jen překryvné koridory ze ZÚR a F.4 (žádné plochy přestavby), koridory nejsou typ plochy, vytěžené nejsou.
- E.9 Využití nezastavěného území s. 27 až 29: nadřazené podmínky pro NU, LU, AU a WU, u těchto typů jako položky s předponou podle E.9. Pro LX se podle textu neuplatňují.
- `data/regulativy/508501.json` jen čtený: názvy 13 typů převzaté. TU a ZP (bezPodminek) pojmenované podle nadpisů F.1.6 a F.1.8.

### Výsledek

- 15 typů, všechny zadané kódy v textu nalezené a vytěžené. Nenalezené kódy: žádné.
- Strany jsou tištěná čísla 27 až 36 (pdfPosun 0, tištěná strana = strana PDF).
- Doplňující regulace lokalit Z.12 (OS) a Z.13 (RI) jsou v položkách s označením plochy. Lokalita Z.6 v textu není.

### Sporné verdikty

- BV bytový dům 0: hlavní využití začíná obecně stavbami pro bydlení, upřesňuje je ale na bydlení individuální v rodinných domech a F.2 i lokality Z.1 až Z.11 to potvrzují.
- RI rodinný dům 1, bytový dům 1: stavby pro bydlení jsou podmíněně přípustné bez určení typu; F.2 ale pro zastavěné území uvádí bydlení v rodinných domech a podmínka zachování charakteru území bytové domy prakticky vylučuje, takže bytový dům může být i 0.
- VZ výroba 1: hlavní využití je zemědělské hospodaření, skladování a provoz a údržba; jinou výrobu ani dílny plán neuvádí, proto jen za podmínek.
- AU, LU, NU a WU výroba 0: E.9 připouští jen nepodsklepené stavby pro zemědělství a rybolov do 60 m², což není dílna ani výroba; které položky E.9 se hodí ke kterému typu, rozhoduje soulad s charakterem plochy (s. 27).
- AU, LU a NU dopravní a technická infrastruktura: E.9 ji vede jako přípustnou, podmínky typů jako podmíněně přípustnou (neexistence alternativního řešení); vytěžené obojí.
- LX chata 0: rekreace je podmíněně přípustná jen jako sportovní a rekreační plochy (tábořiště, kempink) bez jakýchkoli staveb.

### Poznámky k vytěžení

- E.9 Využití nezastavěného území (s. 27 až 29) je podle textu nadřazené hlavnímu, přípustnému i podmíněně přípustnému využití ploch NU, LU, AU a WU; jeho položky jsou u těchto typů s předponou podle E.9; pro LX se neuplatňuje
- E.9 dále žádá, aby všechny stavby, zařízení a opatření byly v souladu s charakterem plochy a nezastavěného území (s. 27), takže ne každá položka E.9 se hodí do každého z typů NU, LU, AU a WU
- E.9 uvádí veřejnou dopravní a technickou infrastrukturu jako přípustnou, podmínky typů AU, LU a NU ji vedou jako podmíněně přípustnou (neexistence alternativního řešení); uvedeno obojí
- F.2 Zastavěné území obce (s. 33): doplňující funkční regulace bydlení v rodinných domech, podmíněně doplnění základním občanským vybavením bez zhoršení standardu bydlení; bydlení a občanské vybavení jsou zapracované do BV
- F.2 (s. 33) dále připouští další rozvoj uvnitř stávajících areálů občanského vybavení a výroby a skladování, vždy s respektem k charakteru obce; k typům OV, OS, OK a VZ to není přidané jako položka
- zastavitelné plochy Z.1 až Z.5 a Z.7 až Z.11 (bydlení venkovské) mají doplňující funkční regulaci bydlení v rodinných domech (s. 33 až 36); lokalita Z.6 v textu není
- doplňující funkční regulace lokalit Z.12 (OS) a Z.13 (RI) jsou u typů s označením plochy (s. 36); data konkrétní plochy neoznačují
- F.1 (s. 29): přípustné ani podmíněně přípustné využití nesmí svým charakterem narušovat obytnou funkci nad zákonem stanovené limity
- BV: u podmíněně přípustného výčtu obchodní zařízení a zařízení služeb, výroba nerušící text nerozlišuje, zda limit 1 000 m² platí pro obojí; položka je ponechaná vcelku
- kapitola F končí na s. 37 překryvnými koridory ze ZÚR (CNZ.D10/1 a CNZ.D10/2 pro silnici I. třídy, CNZ.D15 pro železnici) s vlastním hlavním a podmíněně přípustným využitím; koridory nejsou typem plochy, proto nejsou vytěžené

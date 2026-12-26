# Regulativy a využití: Územní plán Police nad Metují (574341)

Audit k `data/regulativy/574341.json` (26. 12. 2026). Hodnoty jsou ručně vytěžené z textové části úplného znění po změně č. 5. Pravidla verdiktů „co se tu smí“ jsou v `docs/regulativy/regulativy.md` (Krok 6), v přísnějším znění z 26. 12. 2026.

## Zdroj a verze

| | |
|---|---|
| Obec | Police nad Metují, kód obce **574341** |
| Plán | Územní plán Police nad Metují, **úplné znění po změně č. 5** |
| Titulní strana | „Územní plán Police nad Metují, Úplné znění po Změně č. 5, Textová část“, září 2025; zpracovatel Ing. arch. Pavel Metelka, pořizovatel Městský úřad Náchod |
| Účinnost | podle evidence NGÚP (26. 12. 2026): ÚP 14. 10. 2014, změna č. 1 12. 2. 2021, č. 3 6. 5. 2021, č. 4 3. 1. 2022, č. 2 6. 10. 2023, č. 5 **16. 10. 2025** |
| Pořizuje se | změny č. 7 a 8, v evidenci NGÚP „Projednávaná dokumentace“; změnu č. 6 evidence nemá |
| Text | https://www.mestonachod.cz/urad/vystavba/up-obci/prilohy/24_3764132625.pdf, 58 stran, **pdfPosun 2** (strana PDF = tištěná strana + 2) |
| Výkres | https://www.mestonachod.cz/urad/vystavba/up-obci/prilohy/24_7534132657.pdf, hlavní výkres I.2 - b1, „Úplné znění po změně č. 5“, 09. 2025, 1 : 5000 |

- Záznam o účinnosti PDF nemá. Datum 16. 10. 2025 ve verzi je z evidence NGÚP.
- Zastavěné území je v plánu i ve výkresu k 1. 5. 2023 (s. 2 a legenda).

## Rozsah

- Kapitola 6, tištěné s. 19 až 52. Na s. 19 je seznam typů a obecné pravidlo, na s. 20 a 21 zákazy v nezastavěném území a podmínky pro Pěkov, Hony, Končiny, Hlavňov a Radešov, na s. 22 až 52 typy.
- Typy (31), každý celý na jedné straně: BH 22, BI 23, BV 24, RI 25, RH 26, RZ 27, RX 28, OV 29, OK 30, OS 31, OH 32, OX 33, SC 34, SM 35, SV 36, PV 37, ZV 38, DS 39, DZ 40, TI 41, VL 42, VD 43, VZ 44, ZS 45, ZO 46, ZP 47, W 48, NZ 49, NL 50, NP 51, NSp 52.
- Mimo kapitolu 6 jsem vzal podmínky ze s. 4 (kap. 3.1), 9 (4.1), 11 (4.2.3), 17 a 18 (5.2, 5.5, 5.6) a 56 (11, dohoda o parcelaci). Tabulky kap. 3.2 (s. 5 až 8), 3.3 (s. 8) a 5.1 (s. 13 a 14) jsou jen odkazem.
- Verdikty: 155, z toho Ano 12, Za podmínek 41, Ne 102.
- Kontrola úplnosti: porovnání skriptem našlo v datech protějšek pro všech 394 odrážek ze s. 22 až 52, 20 nejvíc zkrácených jsem porovnal ručně. Druhé čtení proti textu jsem udělal typ po typu.

## Platné znění

- „vypouští“, „vypuštěn“, „zrušuje“, „zrušen“, „nahrazuj“, „nahrazen“, „účinn“, „nabyl“, „usnesen“ ani „záznam o“ v textu nejsou. „ruší“ je jen uvnitř slova „nerušící“.
- Přeškrtnutí: vodorovné čáry a tenké obdélníky v PDF jsem porovnal s polohou slov. Přes střed písma neleží žádná, slov se dotýkají jen u spodního okraje (podtržení, linky tabulek). Veškerý text je černý, anotace PDF nemá.
- Strany PDF 21 až 54 jsem prohlédl i jako obrázky, žádný text na nich není vložený jako obrázek.
- Závěr: text kapitoly 6 je platné znění.

## Legenda výkresu proti textu

- Legenda má 30 typů. Zkratky i názvy se s textem shodují, `kody` je proto prázdné.
- **V legendě chybí OH (hřbitovy).** Text ho má (s. 32) a ve výkresu je plocha s popiskem OH u ulice Hvězdecké. V datech je.
- **Ve výkresu jsou 4 popisky „NZs“** na jihu území (jeden v trati Na dolcích). Plochy mají světle zelenou barvu, kterou nemá žádný typ v legendě. Zkratka NZs není v legendě ani v textu, podmínky pro tyto plochy plán nestanoví a v datech nejsou. Kdo má pozemek v takové ploše, typ v seznamu nenajde; že by šlo o NZ nebo NSp, jsem si nedomýšlel.
- RZ: seznam na s. 19 a legenda mají „zahrádkářské osady“, nadpis na s. 27 „zahrádkové osady“. V názvu je znění z legendy.
- Zkratky v závorce, ve výkresu (BI), (SV), (VL) a (DS), jsou územní rezervy R01, R02, R04/1, R05/1, R06/2 a R07/2 (kap. 10, s. 55 a 56). Rezerva není plocha tohoto typu, například v R05/1 je vedle (VL) popisek NSp.
- Legenda má návrhovou šrafu i u ZV a ZP, tabulky 3.2, 3.3 a 5.1 ale žádnou takovou plochu nemají. Všechny plochy z tabulek (74) ve výkresu popisek mají.

## Sporné verdikty

- **BV a SV, rodinný dům 1:** rodinné domy jsou hlavní využití a odrážka limit nemá. Podmínky uspořádání ale zakazují nové stavby na pozemkových parcelách pod 2 000 m², které tvoří souvislý celek s obytnými a hospodářskými budovami. Beru to jako podmínku stejně jako u SR v Náchodě. Kdyby výměra patřila jen do regulativů, byl by verdikt 2; tak je to u BV v Lužnici a u BU a SV ve Větřní, tam ale výměra platí jen pro zastavitelné plochy.
- BV, chata 1: přípustná je jen přestavba stávajících staveb, nové stavby pro individuální rekreaci jsou nepřípustné.
- SV, chata 1: plán si odporuje, „stavby pro rodinnou rekreaci“ jsou přípustné a „nové stavby pro individuální rekreaci“ nepřípustné (obojí s. 36). Šlo by obhájit i 0 pro nové stavby.
- RI, chata 1: je to hlavní využití, ale jen do 80 m² a s 1 nadzemním podlažím a podkrovím. Limit platí pro celou plochu, podle přísnějšího pravidla z 26. 12. 2026 ale limit velikosti chaty znamená Za podmínek.
- RX, chata 1: hlavní využití jsou jen stávající stavby, nová zástavba je do 25 m².
- RZ, chata 1: hlavní využití jsou zahrádkové chaty, jen do 25 m² a s 1 nadzemním podlažím a podkrovím. Stavby pro rodinnou rekreaci plán neuvádí, na zahrádkovou chatu ale odpověď „Ne“ neplatí.
- BH, BI a BV, dílna 1: výrobu ani dílny plán nejmenuje, připouští ale „další stavby a zařízení (včetně podnikání)“ slučitelné s bydlením. Šlo by obhájit 0. BH v Náchodě má 0, v jeho datech ale podnikání není.
- BH, rodinný dům 1: jen „skupinové formy rodinných domů“.
- SC a SM, rodinný i bytový dům 2: bydlení v obojím je přípustné bez limitu. U SM platí průkaz limitů hluku jen pro B22, B39 a plochy podél ulice Bělská, je v podmíněně přípustném a verdikt platí pro typ. Stejně jsem postupoval u BI (B20, B32, B44/1, B45/1, B50/2, B54/2).
- SC, obchod 1: jen občanské vybavení netvořící ucelené areály, monofunkční komerční stavby nad 1 000 m² jsou nepřípustné.
- SM, obchod 2: odrážka „stavby a zařízení občanského vybavení“ limit nemá, i když úvodní věta typu mluví o „obslužné sféře místního významu“.
- OV, OS, RH, VL, VZ a DZ, rodinný dům 1 a bytový dům 0: bydlení „např. služební, zaměstnanecké“ jen jako provozní součást staveb nebo areálů beru jako služební bydlení. U bytového domu by šlo obhájit 1, výčet v závorce je (kromě DZ) jen příklad. VD bydlení neuvádí, má 0.
- VD, dílna 1: drobná a řemeslná výroba je hlavní využití, ale jen „do 25 zaměstnanců“. VD v Náchodě má 2, v jeho datech ale takový strop není.
- VL, dílna 2: výroba s vlivy uvnitř areálu je hlavní využití plochy výroby, omezení platí pro celou plochu. Kontrolní skript kvůli slovu „drobná“ v důvodu hlásí jediné zbylé varování.
- DS, dílna 1: „servisy, opravny“ jsou přípustné bez limitu, výrobu ale plán neuvádí, jde jen o část (DS ve Větřní má také 1).
- TI, obchod 1 a dílna 1: jen řemeslná výroba a služby související se správou staveb a sítí. Šlo by obhájit i 0, TU v Polné má ale při obdobné vazbě na správu sítí 1.
- VZ, obchod 1 a dílna 1: jen doplňková občanská vybavenost související s hlavním využitím, zemědělské služby a přidružená drobná výroba.
- PV, obchod 1: jen vybavení slučitelné s veřejným prostranstvím a tržiště. ZV má 0, plán tam obchod ani služby neuvádí.
- RI, obchod 0: „další stavby slučitelné s rekreací“ obchod ani služby nejmenují.

## Sporné regulativy a volby

- OK, OX, PV, ZV a DZ nemají v plánu oddíl „Nepřípustné využití“. Doplnil jsem jim jednu položku s obecným pravidlem ze s. 19 (nepřípustné je vše nesouvisející), jinak by karta psala „plán neurčuje“, což není pravda.
- BH a BI mají v podmínkách uspořádání „není stanoveno“ a hned pod tím strop 500 m² pro nebytovou zástavbu. Vzal jsem ten strop.
- Výška: u BI, BV a SV ji plán stanoví jen pro bytové domy, Hlavňov a přístavbu v B58/5. Pro ostatní domy je v datech napsáno, že ji podmínky plochy neuvádějí. V samostatných sídelních částech se má podle s. 4 respektovat převládající hladina zástavby, to je v `obecne`.
- Výměra u BV a SV není obecné minimum pozemku, ale zákaz pro parcely, které tvoří souvislý celek s budovami na stavební parcele. V datech je to napsané celé.
- **B56/2:** tabulka 3.2 (s. 7) i výkres ji mají jako BI, podmínka hluku pro ni je ale u SM (s. 35). Přidal jsem ji k BI do dalších podmínek a nechal i u SM. Jestli se „plochy podél ulice Bělská“ mají týkat i ostatních ploch BI v této ulici (třeba B33), z textu nepoznám.
- V tabulce 3.2 mají B14 a B58/5 (SV) nejvýš 0 rodinných domů a B49/2 (BV) počet nemá. V datech je jen odkaz na tabulku.
- Tabulky odkazují na „kapitolu F“ a s. 15 na „kapitolu E.1“, dnešní čísla jsou 6 a 5.1.
- Opravené překlepy: „zavodněně“ (W), „eventuelně“ (NZ). Zkratku TTP u NSp jsem rozepsal na trvalé travní porosty.
- `obecne` má 12 položek, víc by kartu zahltilo. Nejsou tam: limity hluku v chráněném venkovním prostoru (s. 9), vodovod a kanalizace v předstihu a dešťové vody u rodinných domů přednostně na vlastním pozemku (s. 10), občanské vybavení i na plochách smíšených obytných (s. 12), výsadba zeleně na všech plochách (s. 13), zákaz staveb snižujících přirozenou akumulaci vod nebo vedoucích k erozi (s. 18) a zásada nelegalizovat nepovolené stavby pro trvalé bydlení a rekreaci na plochách určených k jinému využití (s. 4).
- Zákazy v nezastavěném území (s. 20): plynojemy, vodojemy, výrobny elektřiny, vysílací zařízení a plochy nad 300 m² plán uvádí pod odrážkou „stavby pro veřejnou dopravní a technickou infrastrukturu“. V `obecne` je kvůli délce jen „z veřejné infrastruktury“.

## Co jsem nenašel

- Datum účinnosti v textu ani ve výkresu.
- Vymezení pojmů: plán nedefinuje podlaží, podkroví, drobnou ani nerušící výrobu, doplňkovou stavbu ani zastavěnou plochu.
- Koeficient ani procento zastavění a nejmenší podíl zeleně, nestanoví je žádný typ (`zelen` je všude `null`).
- Zmínku o záplavovém území, v textu není.
- Podmínky pro plochy NZs.

# Regulativy a využití: Územní plán Česká Skalice (573990)

Audit k `data/regulativy/573990.json` (26. 12. 2026). Hodnoty jsou ručně vytěžené z textové části úplného znění po změnách č. 1 a 3, strany jsou tištěné. Pravidla verdiktů „co se tu smí“ jsou v `docs/regulativy/regulativy.md` (Krok 6).

## Zdroj a verze

| | |
|---|---|
| Obec | Česká Skalice, kód obce **573990** |
| Plán | Územní plán Česká Skalice, **úplné znění po vydání změn č. 1 a 3** (titulní list: leden 2025), zpracovatel URBAPLAN s.r.o., pořizovatel Městský úřad Náchod |
| Účinnost | **17. 2. 2025**, z razítka „Záznam o účinnosti územního plánu“ na hlavním výkresu (usnesení č. ZM/13/417/01/2025, číslo poslední změny 3, minulé změny 1). V textové části datum účinnosti není. |
| Text | https://www.mestonachod.cz/urad/vystavba/up-obci/prilohy/13_430517036.pdf, 66 stran PDF |
| Výkres | https://www.mestonachod.cz/urad/vystavba/up-obci/prilohy/13_351517155.pdf (I.2-b1, hlavní výkres s legendou) |
| Čísla stran | **pdfPosun 1**: strana PDF = tištěná strana + 1, ověřeno na vykreslených stranách |
| Pořizovaná změna | č. 2 podle evidence NGÚP (26. 12. 2026), v souboru je proto `porizuje` a karta napíše, že se podmínky můžou změnit. V textové části ani ve výkresu o ní zmínka není. |

## Rozsah

- Kapitola 6 je na s. 24 až 57: výčet typů 6.1 (s. 24), koridory 6.2 (s. 24), úvod kapitoly 6.3 (s. 25 a 26), typy (s. 27 až 53), prvky regulačního plánu 6.4 (s. 54 až 57).
- Typy (26): BH s. 27, BI 28, RH 29, RZ 30, OS 31 a 32, OH 32, OU 33, SC 34, SM 35 a 36, SV 36 a 37, DS.m 38, DS 39, DD 40, TU 41, VL 42, VD 43, VZ 44, PU 45, PX 46, ZP 47, ZS 48, LU 49, NU 50, MU 51, AU 52, WU 53. Pořadí i počet sedí s výčtem v kapitole 6.1.
- Mimo kapitolu 6 jsem použil: 3.1 (s. 8 a 9), 4.2.1 (s. 17), 4.2.3 (s. 18), 5 (s. 19 a 20), 5.5 a 5.6 (s. 23), 11 (s. 61), 12 a 13 (s. 62), 14 (s. 63 a 64).
- Tabulky 3.2 (s. 9 až 14), 3.3 (s. 15) a 5.1 (s. 21) jsem použil jen pro stranu odkazu a pro typ plochy, po jednotlivých plochách je nevytěžoval.

## Platné znění

- „Vypouští se“, „ruší se“ ani „zrušen“ v textu nejsou.
- Všech 66 stran jsem prošel skriptem přímo v PDF: žádná čára přes písmo ve výšce textu, všechen text je černý, bez poznámek. Závěr: jde o čistý text platného znění.

## Legenda výkresu proti textu

- Legenda má stejných 26 typů se stejnými zkratkami i názvy jako kapitola 6 (včetně DS.m), proto je `kody` prázdné.
- PX má v legendě jen plochy změn, stabilizované ne.
- Legenda má navíc jevy, které nejsou typem plochy, mimo jiné území se zásadami zvýšené památkové ochrany, lokalitu s povinným využitím územní studie (Nad Pivovarem), koridor CNZ a územní rezervu DZ1r. První dva jsou v datech u typů, u kterých je plán uvádí, CNZ je v `obecne`, rezerva v datech není.
- Lokalita U.1 (prvky regulačního plánu) v hlavním výkresu vyznačená není, její plochy Z.55a až Z.55d, Z.109, Z.110, Z.111 a P.7 ano. Leží v Malé Skalici, centra města se prvky regulačního plánu netýkají.
- P.1c má v tabulce 3.3 starou zkratku OV, ve výkresu OU.

## Verdikty

Ano 14, Za podmínek 35, Ne 81. Pořadí je rodinný dům, bytový dům, chata, obchod a služby, dílna a výroba.

### Sporné verdikty

- BH a BI, dílna 1: přípustné jsou „další stavby a zařízení (včetně pro podnikání)“ slučitelné s bydlením, výrobu ale plán nejmenuje; šlo by obhájit 0.
- BH a BI, obchod 1: jen „lokální“ občanské vybavení a stavby pro podnikání slučitelné s bydlením, nebytová zástavba do 300 m² (BH) a 200 m² (BI).
- RH, OS, OU, DD, VL, VD a VZ, rodinný dům 1 a bytový dům 0: „stavby pro bydlení (zejména služební či zaměstnanecké)“ jen jako provozní součást staveb nebo areálů beru jako služební bydlení; typ domu plán neurčuje, u bytového domu by šlo obhájit 1.
- RH a OS, dílna 0: servis sportovního vybavení beru jako službu, ne jako výrobu.
- RZ, chata 1: plán sám označuje zahrádkářské chaty jako stavby pro rodinnou rekreaci a připouští je s limitem 25 m², 1 NP a podkroví a 8 m výšky.
- RZ, dílna 1: přípustné jsou jen stavby pro zpracování plodin zahrádkářů (např. moštárny); šlo by obhájit 0.
- OS, chata 1: „stavby pro rekreaci“ bez rozlišení rodinné a hromadné, jen v pěti plochách ve Spytě.
- OH, obchod 1: jen maloobchod související s provozem hřbitova.
- SC, obchod 1: občanské vybavení jen „netvořící ucelené areály“, monofunkční komerční stavby nad 200 m² jsou nepřípustné.
- SM, obchod 1: samotná odrážka limit nemá, ale nové monofunkční komerční stavby nad 300 m² jsou nepřípustné.
- SM a SV, dílna 1: drobná řemeslná a nerušící výroba je sice v hlavním využití, nejde ale o plochu výroby, takže výjimku pro verdikt 2 jsem nepoužil.
- SV, rodinný dům 2: bydlení je nepřípustné jen v ploše Z.101 (s. 37), verdikt platí pro typ a výjimka je v důvodu.
- SV, bytový dům 1: podmíněně, nejvýš 2 NP a podkroví a jen mimo Babiččino údolí a plochy na něj navazující.
- SV, chata 2: stavby pro rodinnou rekreaci jsou přípustné bez omezení, zákaz nové individuální rekreace na s. 23 platí pro volnou krajinu.
- DS, obchod 1 a dílna 1: jen doplňková zařízení pro motoristy, servisy a opravny. DS.m nic takového neuvádí, má 0.
- DD, obchod 1 a dílna 0: maloobchod a stravování jen jako doplněk péče o cestující; skladování a nakládání s odpady za výrobu nepočítám.
- TU, obchod 1 a dílna 1: jen řemeslná výroba a služby související se správou technického vybavení; obchod plán neuvádí, u obchodu by šlo obhájit 0.
- VL, dílna 2: „bez negativních účinků“ za hranicí pozemku nebo areálu je běžné omezení celé plochy.
- VD, dílna 2: drobná a řemeslná výroba je sama hlavním využitím plochy výroby.
- VZ, obchod 1 a dílna 1: jen vybavení související s hlavním využitím, zemědělské služby, zemědělská a přidružená drobná výroba.
- PU, PX a ZP, obchod 1: tržiště a vybavení slučitelné s veřejným prostranstvím (PU), doplňkové stavby občanské vybavenosti do 25 m² (PX, ZP).
- LU, NU, MU a AU, chata 0: důvod je obecný zákaz nových objektů individuální rekreace ve volné krajině (s. 23), v podmínkách typu chaty nejsou.
- AU, dílna 0: stavby pro zemědělství plán v nezastavěném území vylučuje (s. 25, výjimkou jsou jen pastevní přístřešky, včelnice a včelníky).

## Sporné regulativy

- BI a SV, výška: 2 NP a podkroví, římsa 7 m a hřeben 12 m platí jen pro „zástavbu nebytového charakteru“. Pro rodinné domy mimo U.1 plán číslo nedává, v textu pole to píšu výslovně, stejně u SM.
- BH, BI a SM: koeficienty zastavěné plochy a zeleně a výšky z kapitoly 6.4 platí jen pro plochy lokality U.1, v textu jsou vždy s označením plochy. Popis BH a BI mluví o „odpovídajícím“ a „vysokém“ podílu zeleně, číslo plán jinde neuvádí.
- PX a DS.m: plochy Z.109 a Z.110 leží v U.1, podle poznámek 1 a 2 v kapitole 6.3 z toho pro ně žádné podrobnější podmínky neplynou.
- Pole s hodnotami ze dvou míst mají dvě strany („27, 55“), odkaz vede na první.
- ZS, LU, NU, MU, AU a WU: do nepřípustného využití jsem přidal jednu položku ze s. 25 (stavby vyloučené v nezastavěném území), protože na úvod kapitoly 6.3 jejich podmínky výslovně odkazují. Celý výčet s výjimkami je v `obecne`.
- AU: zákaz staveb omezujících funkčnost ÚSES u něj plán na rozdíl od ostatních krajinných typů neuvádí, proto ho nemá ani v datech.
- Odstup 25 m od lesa je v kapitole 6.3 jen u SM a SV, obecně platí podle s. 20, proto je i v `obecne`.
- SC, OH, DS, DD, TU, PU, DS.m, LU, NU, MU a AU: plán píše, že podmínky prostorového uspořádání nejsou stanoveny. SC má v `dalsi` jen obecné opatření ze s. 8.
- VL a VD: první položka v `dalsi` je z popisu typu, ne z odrážek. U VL je tam i výklad pojmu lehká výroba (s. 63).
- Dohody o parcelaci (s. 61), územní studie a etapizace (s. 62) jsou v `dalsi` u typů, do kterých plochy podle tabulek patří.
- Označení ploch nechávám jako v kapitole 6.3, i když je zkrácené: Z.29 je v tabulce Z.29a a Z.29b, Z.95 je Z.95-II, Z.96 je Z.96-II.
- SV: před „zástavba zastavitelných ploch Z.85 a Z.91“ (s. 36) chybí v plánu odrážka, beru ji jako samostatnou položku s vlastní podmínkou.
- Pojmy „drobná“, „nerušící“ a „místního významu“ plán nevymezuje.
- Opravené zjevné překlepy: „podmínečně“, „školící“, „plochy zeleň“, „pro údržbou“, „zavodněně“, „všeobecní (MU)“.

## Kontrola

- Kontrola pravidel skriptem: chyb 0, varování 4. Všechna jsem ověřil v textu a nechávám je: BH rodinný dům 2 (slovo „slučitelné“ je v jiné odrážce), VL dílna 2 a VD dílna 2 (dvakrát), důvody výše.
- Skript porovnal všechny odrážky s. 27 až 53 s položkami: žádná nechybí, strany sedí. Druhý skript ověřil, že každé číslo a označení plochy stojí na uvedené straně (jen název lokality U.1 u hodnot ze s. 55 je o stranu dřív, na s. 54).
- Strany 27, 28, 31, 35, 36, 37, 55 a 56 jsem porovnal i s vykresleným PDF.

## Co jsem nenašel

- Nejmenší výměru pozemku a počty parkovacích stání u žádného typu.
- Nejmenší podíl zeleně mimo lokalitu U.1.
- Kde přesně v lokalitě U.1 vedou stavební čáry a jakého jsou druhu: zakreslené jsou ve výkresu I.2-e, který jsem neměl, text to naznačuje jen u Z.55b, Z.55c (otevřená) a Z.55d (uzavřená).
- Datum účinnosti v textové části a zmínku o změně č. 2.

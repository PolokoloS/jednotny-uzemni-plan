# Regulativy: Rouchovany (kód obce 591629)

Audit k `data/regulativy/591629.json`. Hodnoty jsou ručně vytěžené z výrokové části územního plánu, citace jsou doslovné (nejvýš 15 slov). Textová vrstva PDF má místo „ž“ znak „ţ“ (např. „vyuţití“), v citacích je „ž“ tak, jak je vytištěné.

## Zdroj a ověření verze

| | |
|---|---|
| Obec | Rouchovany, kód obce **591629**, okres Třebíč, ORP Třebíč |
| Plán | Územní plán Rouchovany, **původní znění bez změn**, účinný od **29. 12. 2018** (datum z registru, v PDF uvedené není) |
| Soubor | `TXT_24039424_Z0.pdf`, v registru „Textová část“, 166 stran, 6 610 908 B. **Textová vrstva je v pořádku, nejde o sken.** |
| URL | https://gispbox.kr-vysocina.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=11108 |
| Obsah PDF | PDF 1 a 2: titulní list opatření obecné povahy (číslo usnesení a datum zasedání jsou nevyplněné tečkami, plán ruší ÚP Rouchovany z 24. 11. 2009, OOP č. 1/2009). PDF 3 až 34: výrok, tištěné s. 1 až 32 (DISprojekt s.r.o., Ing. arch. M. Grygar, Ing. Lukáš Petr, 06/2018, pořizovatel Městský úřad Třebíč). PDF 35 a dál: odůvodnění projektanta od s. 33, na konci část pořizovatele s vlastním číslováním „Strana x (celkem 46)“. |
| Registr ÚPD kraje (ověřeno 16. 12. 2026) | ÚP Rouchovany (id 24039424) účinný od 29. 12. 2018, úplné znění neexistuje, žádná platná změna. Změna č. 1 je zahájená 30. 9. 2026, bez účinnosti a bez dokumentů. |
| Čísla stran | **pdfPosun 2**: tištěná s. 1 = PDF 3. Ověřeno záhlavím na PDF 9 (s. 7), 20 (s. 18), 21 (s. 19), 34 (s. 32) a 35 (s. 33). Výrok sám uvádí 32 číslovaných stran (s. 32, bod 181). |
| Kapitoly | C.3 struktury zástavby s. 11 a 12, F podmínky ploch s. 18 až 29, F.2 obecné podmínky s. 29 a 30, N etapizace s. 32 |

## Párování s daty

Obec není v jednotném standardu kraje (vrstva 2 vrací jen sousední obce), karta dostane `KOD` z vrstvy `UPD_Hlavni_vykres_vse/MapServer/7` (`RC_UPD` 24039424, `RC_ZMENY` 0, 559 ploch). Kódy v datech (26: BH, DS, DZ, NL, NP, NS, NZ, NZp, OH, OM, OS, OV, PV, RH, RI, SV, TI, TO, VD, VS, VT, VX, VZ, W, ZS, ZV) se přesně shodují s tabulkou ploch na s. 9, takže `kody` není potřeba. `OZNACENI` číslo plochy nenese, JSON proto nemá `plochy`. Kód NZp má malé písmeno, karta ale kód hledá přesnou shodou (regulární výraz s velkými písmeny používá jen pro označení s podtržítkem), takže to nevadí. V JSON je 10 typů v `typy` a 16 v `bezPodminek`.

## Tabulka po typech

| Typ | Údaj | Hodnota v JSON | Str. | Citace z PDF |
|---|---|---|---|---|
| BH | výška | 1 až 3 NP a podkroví | 19 | „výšková regulace zástavby - 1-3 NP a podkroví“ |
| BH | zastavitelnost | neurčuje | 19 | „intenzita využití pozemků - nestanovuje se.“ |
| SV | zastavitelnost | koeficient zastavění nejvýš 0,6 (budovy i zpevněné plochy) | 19 | „koeficient zastavění, tj. poměr plochy zastavěné budovami a zpevněnými plochami“; „k ploše pozemků jednoho vlastníka v této funkční ploše, bude maximálně 0,6“ |
| SV | zeleň | nejméně 0,4 pozemků schopných vsakovat | 19 | „poměr výměry části pozemku schopné vsakování dešťové vody“ … „bude minimálně 0,4“ |
| SV | výška | 1 až 2 NP a podkroví | 19 | „výšková regulace zástavby - 1-2 nadzemní podlaží a podkroví“ |
| SV | další | struktura vesnická centrální a suburbánní | 11 | „Rouchovany - kompaktní nízkopodlažní zástavba s jedním, výjimečně se dvěma nadzemními podlažími“; „Šemíkovice - kompaktní jednopodlažní zástavba“; suburbánní „jedno výjimečně dvoupodlažní“ |
| SV | návrh | Z1.2 a Z1.3 až po využití 75 % ploch I. etapy | 32 | „minimálně 75% zastavitelných ploch SV v k. ú. Rouchovany zařazených do I. etapy využito“; tabulka „Z1.2 - Z1.3“ „II. etapa“ |
| RI | zastavitelnost | zastavěná plocha objektu 60 až 90 m² | 12 | „je limitující zastavěná plocha rekreačním objektem v rozmezí 60-90 m2“ |
| RI | výška | 1 až 2 NP a podkroví | 20 | „výšková regulace zástavby - 1-2 nadzemní podlaží a podkroví“ |
| RI | další | struktura: 1 NP a podkroví | 12 | „Zástavba s jedním nadzemním podlažím a podkrovím, střechy sklonité.“ |
| RH | výška | hladina 1 až 2 NP + podkroví | 20 | „respektovat hladinu zástavby odpovídající výšce 1-2 NP + podkroví staveb obytného charakteru“ |
| RH | další | struktura: jednopodlažní | 12 | „Zástavba jednopodlažní, převážně se sklonitými střechami s případně využitým podkrovím.“ |
| TO | výška | hladina 1 až 2 NP + podkroví | 23 | „respektovat hladinu zástavby odpovídající výšce 1-2 NP + podkroví staveb obytného charakteru“ |
| VD | výška | hladina 1 až 3 NP | 23 | „respektovat hladinu zástavby odpovídající výšce 1-3 NP staveb obytného charakteru“ |
| VX | výška | hladina 1 až 2 NP + podkroví | 24 | „respektovat hladinu zástavby odpovídající výšce 1-2 NP + podkroví staveb obytného charakteru“ |
| VZ | další | struktura výroby a služeb 1 až 3 NP, průmyslová cca 16 m | 12 (odkaz s. 24) | „Průměrná výšková hladina zástavby přiměřeně odpovídá výškové hladině 1-3 nadzemních podlaží“; „výška staveb nepřesahuje cca 16 m nad terénem (areál Rouchovany)“; s. 24: „respektovat strukturu a charakter zástavby "výroby a služeb" a "průmyslová"“ |
| VS | další | jako VZ | 12 (odkaz s. 25) | citace jako u VZ, odkaz na struktury je v F.17 na s. 25 |
| ZS | výška | 1 NP a podkroví | 26 | „výšková regulace zástavby - 1 nadzemní podlaží a podkroví“ |

Minimální výměru stavebního pozemku výrok nestanoví u žádného typu (`vymera` je všude `null`), koeficient zeleně jen u SV.

Typy bez číselných podmínek (`bezPodminek`): OV, OM a OS (s. 21, výšková regulace i intenzita „nestanovuje se“, u OS navíc bez výškových dominant), OH, DS, DZ a TI (s. 22), VT (s. 23), PV a ZV (s. 25), W (s. 26), NZ a NZp (s. 27), NL a NP (s. 28), NS (s. 29). U ploch N a W text odkazuje na krajinné typy v E.1 (s. 15 a 16), které čísla nemají.

## Obecné podmínky (`obecne`)

| Podmínka | Str. | Citace |
|---|---|---|
| Do 50 m od okraje lesa nenarušit funkci lesa | 30 | „využití území do vzdálenosti 50 m od okraje lesa nesmí narušit funkci lesa“ |
| Stavby 30 m a vyšší nesmějí dotknout zájmy obrany státu (celé území) | 30 | „objektů a zařízení vysokých 30 m a více nad terénem“ |

## Nejistoty

- **Stav PDF.** PDF je textové (ne sken), výrok je celý čitelný. Titulní list opatření obecné povahy má nevyplněné číslo usnesení a datum zasedání, jde tedy o vyhotovení bez doplněných údajů o vydání. Kraj ho eviduje jako textovou část platného plánu a datum účinnosti 29. 12. 2018 je z registru. V jednom souboru je výrok i odůvodnění; vytěžen je jen výrok (s. 7 až 32).
- **F proti C.3.** U RI uvádí kapitola F „1-2 nadzemní podlaží a podkroví“, struktura rekreační v C.3 „s jedním nadzemním podlažím a podkrovím“; u RH F „1-2 NP + podkroví“, C.3 „jednopodlažní“. Do `vyska` šla hodnota z F (výšková regulace typu), struktura je v `dalsi`. Zastavěná plocha chaty 60 až 90 m² je z C.3 (platí „při změnách staveb nebo pro novostavby (náhradou za demolované stavby)“), přestože F.3 uvádí „intenzita využití pozemků - nestanovuje se“. Do RI ji beru proto, že F.3 na strukturu z C.3 výslovně odkazuje.
- **Struktury zástavby** platí „ve vymezených lokalitách“ podle schématu A grafické části, které karta nezná. Proto jsou u SV, RI, RH, VZ a VS jen v `dalsi`. Výška cca 16 m je v textu výslovně u areálu Rouchovany; areál Jaderné elektrárny Dukovany (VT) číslo nemá a VT je v `bezPodminek`.
- **Koeficient zastavění SV** počítá budovy i zpevněné plochy a vztahuje se k pozemkům jednoho vlastníka v ploše, ne k jednomu stavebnímu pozemku. V JSON je 0,6 a 0,4 i v procentech (60 % a 40 %).
- **Etapizace** se týká ploch Z1.2 a Z1.3. Data čísla ploch nenesou, proto ji karta ukáže u všech návrhových ploch SV.
- **Změna č. 1** se pořizuje (zahájena 30. 9. 2026). Po nabytí účinnosti bude potřeba hodnoty převzít z nové dokumentace.
- Územní studie Rouchovany – lokalita Za Plachovýma (2021), Územní studie krajiny ORP Třebíč a studie k rozšíření JE Dukovany nejsou součástí ÚP a nevytěžovaly se.

## Využití ploch a co se smí (20. 12. 2026)

Klíče `vyuziti` a `smi` u typů v `data/regulativy/591629.json` (hlavní, přípustné, podmíněně přípustné a nepřípustné využití se stranou; verdikty pro rodinný dům, bytový dům, chatu, obchod a služby, dílnu a výrobu: 0 ne, 1 za podmínek, 2 ano).

### Zdroj

- Výroková část ÚP Rouchovany (původní znění, účinné od 29. 12. 2018), textová část PDF 20 až 32 = tištěné s. 18 až 30. Odůvodnění za výrokem (od s. 33) nepoužito.
- Kapitola F: úvodní definice kategorií bod (52) na s. 18, typy F.1 až F.26 na s. 19 až 29, obecné podmínky F.2 na s. 29 a 30 (do typů nepromítnuté, jen v `poznamky`).
- Mimo kapitolu F použito jen u RI: koncepce rekreace E.6, bod (50) b) na s. 18 (rozšiřování a intenzifikace ploch RI se nepřipouští) a struktura rekreační v C.3 na s. 12, na kterou F.3 odkazuje.
- Strany typů: BH a SV s. 19; RI, RH, OV s. 20; OM, OS, OH s. 21; DS, DZ, TI s. 22; TO, VT, VD s. 23; VZ, VX s. 24; VS s. 24 a 25; PV, ZV s. 25; ZS s. 25 a 26; W s. 26; NZ s. 26 a 27; NZp s. 27; NL s. 27 a 28; NP s. 28; NS s. 28 a 29.
- Všech 26 zadaných kódů je v textu pod stejným kódem, nic nechybí. Žádný typ nemá podmíněně přípustné využití kromě SV.

### Zásady, které platí pro více typů

- Bydlení správce nebo majitele, služební byty a byty pro správu zařízení (RH, VD, VX, VZ, VS, OV, OS): rodinný dům 1 (služební bydlení je podle pravidel verdiktů za podmínek), bytový dům 0 (plán ho neuvádí a služební bydlení ho neopravňuje).
- Kde plán vyjmenovává jen některé služby (sport, hromadná rekreace, veřejná vybavenost, výrobní a nevýrobní služby bez obchodu), je obchod a služby 1 s poznámkou, co chybí; postup jako u OV ve vzoru 545074.
- U typů s nepřípustným „vše nesouvisející“ je u neuvedených staveb důvod ve tvaru „plán … v ploše neuvádí“.

### Sporné verdikty

1. **RI chata 1 (ne 2).** Rekreační chaty jsou hlavní využití, ale E.6 (s. 18) nepřipouští intenzifikaci ploch RI a C.3 (s. 12) počítá s novostavbou jen náhradou za zbořenou stavbu, takže novou chatu na volném pozemku plán fakticky nepřipouští.
2. **BH obchod a služby 1.** Přípustné je jen občanské vybavení veřejné infrastruktury (zdravotní a sociální služby, školství, kultura, správa), komerční obchod plán neuvádí; obhajitelná je i 0.
3. **BH chata 0.** E.6 (s. 18) obecně připouští stavby pro rekreaci i v BH, ale F.1 uvádí jen sportovně-rekreační stavby, samostatnou chatu ne.
4. **OM rodinný dům 1 a bytový dům 1.** Bydlení je v hlavním využití jen jako nájemní a sociální v rámci komerční vybavenosti; bytové domy plán výslovně neuvádí.
5. **RH obchod a služby 1.** Hlavní využití jsou stavby pro hromadnou rekreaci a cestovní ruch (ubytování, služby), jiný obchod plán neuvádí.
6. **PV obchod a služby 1.** Přípustné jsou jen přístavby a přestavby stávajících objektů občanského vybavení, nová stavba obchodu ne.
7. **DS obchod a služby 0.** Čerpací stanice pohonných hmot je přípustná jako stavba pro provoz komunikací (dopravní stavba), ne jako obchod; obhajitelná je i 1.
8. **VD, VZ, VS obchod a služby 1.** Výrobní a nevýrobní služby jsou hlavní nebo přípustné využití bez omezení, obchod plán neuvádí.
9. **VZ dílna a výroba 2.** Přidružená výroba, výrobní služby a opravny zemědělských strojů jsou přípustné bez dalšího omezení.
10. **VT dílna a výroba 2.** Hlavní využití je těžký průmysl a energetika (v praxi areál JE Dukovany), přípustné jsou i výrobní služby.
11. **VX dílna a výroba 1.** Hlavní využití je rybářství, pastevectví a myslivost; výroba jen jako související zpracování produktů živočišné výroby.

### Poznámky k vytěžení

- Všech 26 kódů je v kapitole F definováno pod stejným kódem (F.1 až F.26 na s. 19 až 29). Nadpis TO v textu zní Plochy pro stavby a zařízení pro nakládání s odpady, název ze souboru obce je zachovaný.
- RI: koncepce rekreace v kapitole E.6 (s. 18) nepřipouští rozšiřování a intenzifikaci ploch RI a struktura rekreační v C.3 (s. 12), na kterou F.3 odkazuje, počítá s novostavbami chat jen náhradou za zbořené; proto je chata za podmínek a omezení je i v nepřípustném.
- Kapitola E.6 (s. 18) obecně připouští stavby a zařízení pro rekreaci také v plochách SV, BH, OV, OS, OM a PV. Podmínky typů v kapitole F to rozvádějí jen jako sportovně-rekreační zařízení, relaxaci nebo hromadnou rekreaci; samostatnou chatu neuvádí žádný z těchto typů, u SV jen přestavby stávajících staveb na rodinnou rekreaci.
- Bod (52) f) na s. 18: dosavadní způsob využití, který neodpovídá plánu, je možný, pokud nenarušuje koncepci rozvoje území, neznemožňuje navržené využití a neomezuje veřejné zájmy.
- Obecné podmínky F.2 (s. 29 a 30) zpřísňují využití ploch v koridorech dopravní a technické infrastruktury, v ÚSES, do 50 m od okraje lesa a v zájmových územích obrany státu; do jednotlivých typů promítnuté nejsou.

# Regulativy: Územní plán Škrdlovice (596876)

Audit k `data/regulativy/596876.json`. Hodnoty jsou ručně vytěžené z textové části úplného znění. Citace jsou doslovné z PDF, nejvýš 15 slov.

## Zdroj a ověření verze

| | |
|---|---|
| Obec | Škrdlovice, kód obce **596876**, okres Žďár nad Sázavou |
| Plán | Územní plán Škrdlovice, **úplné znění po vydání změny č. 1** (ÚP účinný od 5. 8. 2020, změna č. 1 účinná od 21. 10. 2022) |
| Soubor | `TXT_41838801_Z1_1_UZ.pdf`, 42 stran, 564 835 B, září 2022, zpracovatel Atelier A.VE Brno, pořizovatel MěÚ Žďár nad Sázavou |
| URL | https://gispbox.kr-vysocina.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=30828 |
| Čísla stran | **pdfPosun 0**: strana PDF = tištěné číslo. Ověřeno na PDF s. 2, 22, 23 a 41 („Strana 2“ atd.). |

Ověření, že jde o platnou verzi:

1. **Registr ÚPD Kraje Vysočina** (`ag_service.php?command=content&UZEMNI_PUSOBNOST_KOD=596876`):
   - ÚP (id 41838801) účinný 05.08.2020,
   - změna č. 1 (id 2343, zahájena 22.12.2021) účinná **21.10.2022**, úplné znění ano,
   - rozpracovaná změna v registru není (`idZmenyPoslNeplatna` null), přezkum ne,
   - textová část úplného znění je FILE_ID 30828,
   - v registru je i „Územní studie Škrdlovice - lokalita Z-II“, účinná od 30.09.2021.
2. **Evidence NGÚP** (`byTerritory/v2?codeMunicipality=596876`):
   - ÚP (2020-08-05) a změna č. 1 (2022-10-21) jsou vydané,
   - „Změna č. 2 Územního plánu Škrdlovice“ se pořizuje (IN_PROGRESS), účinná není.
   - Záznam „Změna č. 10 územního plánu Žďár nad Sázavou“ (vydaná 2025-11-25) je ke Škrdlovicím přiřazený omylem, jde o změnu ÚP Žďáru. Odtud pochází údaj „2 změny, poslední 25. 11. 2025“ v `data/stav_up.json` a v `docs/regulativy/leady.md`.
3. **Titulní strana PDF**: „ÚZEMNÍ PLÁN ŠKRDLOVICE ÚPLNÉ ZNĚNÍ PO VYDÁNÍ ZMĚNY č.1“, září 2022. Zastavěné území je vymezené k 1. 5. 2022 (s. 5).
4. **Data kraje** (vrstva 7 služby `UPD_Hlavni_vykres_vse`): RC_UPD 41838801, RC_ZMENY 1, 182 ploch, AKTUAL 15. 9. 2020 (viz nejistoty).

## Párování s daty kraje

Kódy v datech (počet ploch stav/návrh): DS 6/1, NL 17/0, NP 9/2, NZ1 28/10, NZ2 12/0, OH 1/1, OM 7/0, OS 1/0, OV 4/0, OX 1/0, PV 1/1, RI 4/0, RN 1/0, SC 0/1, SV 48/8, TI 2/0, VS 4/3, VZ 2/0, W 4/0, ZO 0/2, ZV 0/1. Shodují se s kódy v textu, `kody` proto není potřeba. Všechny jsou v `typy` (11) nebo v `bezPodminek` (10).

OZNACENI se ve všech 182 záznamech rovná KOD. Číslici obsahuje 50 záznamů, jsou to ale kódy typů NZ1 (38) a NZ2 (12), ne označení ploch. `plochy` je proto prázdné. Plán značí plochy římskými číslicemi (Z-I až Z-XI, P-I, N-I až N-XIII) a v datech nejsou. Podmínky zastavitelných ploch jsou v `typy[X].navrh` a karta je ukáže u všech návrhových ploch daného typu, proto každá začíná označením plochy.

Infotext kraje u SV, SC, RI a OM se shoduje s PDF.

## Struktura podmínek v plánu

Kapitola I.6.2 (s. 21 až 38) má u každého typu „Podmínky využití“ (hlavní, přípustné, podmíněně přípustné a nepřípustné využití) a „Podmínky prostorového uspořádání a ochrany krajinného rázu“ s výškovou regulací. Koeficient zastavění, podíl zeleně ani minimální výměru pozemku plán nestanovuje u žádného typu. Plošná omezení má jen RI.

## Hodnoty po typech

| Kód | Pole | Hodnota | Str. | Citace |
|---|---|---|---|---|
| SC | vyska | nejvýš 2 NP, v kontextu okolních staveb | 22 | „výška objektu max. 2 nadzemní podlaží – bude řešeno vždy v kontextu s okolními stavbami“ |
| SV | vyska | nejvýš 2 NP, v kontextu okolních staveb | 24 | stejné znění jako u SC |
| SV | dalsi | pěstitelství, chovatelství, agroturistika a podnikání jen na méně než 50 % pozemku | 23 | „slučitelné s bydlením a jeho rozsah je menší než 50% plochy pozemku“ |
| OV | vyska | nejvýš 2 NP, sakrální stavby vyjma | 25 | „výška objektu max. 2 NP (vyjma sakrálních objektů)“ |
| OH | vyska | nejvýš 2 NP, sakrální stavby vyjma | 26 | „výška objektu max. 2 NP (vyjma sakrálních objektů)“ |
| OM | vyska | nejvýš 2 NP | 27 | „výška objektu max. 2 NP – bude řešeno vždy v kontextu s okolními stavbami“ |
| OM | dalsi | maloobchod do 400 m² prodejní plochy | 26 | „v případě obchodu pouze maloobchod do 400 m2 prodejní plochy“ |
| OS | vyska | nejvýš 2 NP | 28 | stejné znění jako u OM |
| OX | vyska | nejvýš 2 NP | 29 | „výška objektu max. 2 NP– bude řešeno vždy v kontextu s okolními stavbami“ |
| RI | zastavitelnost | stavby do 30 m², podmíněně do 50 m² při zastavění nejvýš 10 % pozemku | 29 | „pozemky staveb pro individuální rekreaci (stavby do 30 m2 plochy)“, „Stavby ind. rekreace do 50 m2 plochy“, „nebude zastavěno více než 10% plochy pozemku“ |
| RI | vyska | nejvýš 1 NP a využité podkroví | 30 | „výška objektu max. jedno nadzemní podlaží a využité podkroví“, „v zastavěných plochách řešit návaznosti na výšku okolní zástavby“ |
| VZ | vyska | nejvýš 2 NP | 31 | stejné znění jako u OM |
| VS | vyska | nejvýš 2 NP | 32 | stejné znění jako u OM |
| TI | vyska | nejvýš 1 NP | 33 | „výška objektu max. 1 NP“ |

Bez číselných podmínek (`bezPodminek`): PV (s. 33) a ZV (s. 34) mají „nejsou stanoveny“. RN (s. 30), DS (s. 34), NL (s. 35), NZ1 (s. 35), NZ2 (s. 36), NP (s. 37), ZO a W (s. 38) nemají žádnou číselnou podmínku. VL (průmyslová výroba) je jen ve výčtu na s. 7, v kapitole I.6 ani v datech není.

## Podmínky zastavitelných ploch a přestavby (`navrh`)

| Plocha | Typ | Podmínka | Str. | Citace |
|---|---|---|---|---|
| Z-I (8,265 ha) | SC | obytné stavby jen po prokázání, že je nezasáhne nadlimitní hluk ze silnice I/37 | 22 | „nebudou ovlivněny nadlimitní hladinou hluku z provozu dopravy po komunikaci I/37“ |
| Z-II (5,428 ha), Z-VI (3,327 ha) | SV | totéž vůči hluku z ploch VS | 23 | „nebudou ovlivněny nadlimitní hladinou hluku z provozu firem podnikajících na plochách VS“ |
| Z-III (1,126 ha), pozemek p. č. 475/10 | SV | jen 1 NP a využité podkroví, doplnit vzrostlou zeleň | 24 | „možná výstavba pouze objektů s výškou 1 nadzemní podlaží + využité podkroví“, „bude doplněna vzrostlou zelení, která bude tvořit přechodový prvek do volné krajiny“ |
| Z-VII (0,626 ha) | VS | zeleň na jihozápadním okraji plochy VS | 32 | „v případě plochy VS (Z-VII) bude na jejím jihozápadním okraji vysazena zeleň“ |
| Z-I, Z-II, Z-V, Z-VI, Z-XI, P-I | SC, SV | rozhodování podmíněno územní studií, lhůta 10 let od vydání ÚP | 40 | „K prověření územní studií jsou navrženy tyto zastavitelné plochy: Z-I (US-I), Z-II (US-II)“ |
| Z-I (50 + 50 %), Z-II (50 + 50 %), Z-VI (60 + 40 %) | SC, SV | II. etapa až po zastavění 75 % I. etapy, platí i pro infrastrukturu | 41 | „K výstavbě II. etapy může být přistoupeno po zastavění minimálně 75% plochy I. etapy“ |

Z-IV (SV), Z-VIII (OH), Z-IX a Z-X (VS) mají jen podmínky svého typu (tabulka na s. 8 a 9).

## Obecné podmínky (`obecne`)

| Podmínka | Str. | Citace |
|---|---|---|
| Parkování u nových a přestavovaných obytných staveb jen na stavebním pozemku | 11 | „parkovací kapacity rekonstruovaných či nových obytných staveb budou řešeny výhradně na stavebním pozemku“ |
| Žádné nové sjezdy na silnici I. třídy | 10 | „Budování nových sjezdů na silnici I. třídy není možné.“ |
| Koridor výtlačného vodovodního řadu 50 m | 13 a 14 | „koridor pro umístění výtlačného vodovodního řadu v šířce 50m“, „Jakékoliv využití, které by v budoucnu znemožnilo výstavbu výtlačného vodovodního řadu, je nepřípustné.“ |
| Žádné stavby v plochách ÚSES | 18 | „Do vymezených ploch ÚSES nelze umísťovat stavby, a to ani v zastavěném území“ |

## Nejistoty

1. **Data kraje mohou být starší než změna č. 1.** RC_ZMENY je 1, ale AKTUAL je 15. 9. 2020, tedy před vydáním změny (2022). Typ plochy se pak může u některých parcel lišit od výkresu úplného znění. Proti výkresu jsem to neověřoval.
2. **Územní studie u Z-V.** Tabulka na s. 8 u Z-V studii neuvádí („-“) a u Z-XI píše ÚS-V. Kapitola I.12 na s. 40 uvádí Z-V (US-V) i Z-XI (US-VI). JSON se řídí kapitolou I.12. Pro Z-II je studie v registru kraje zaevidovaná (účinná od 30. 9. 2021).
3. **Počet zastavitelných ploch.** Text na s. 8 píše „Je vymezeno 10 zastavitelných ploch“, tabulka jich má 11 (Z-I až Z-XI).
4. **NZ1 a NZ2.** Podle kapitoly I.6.1 a dat jsou NZ1 louky a NZ2 orná půda. Tabulka změn v krajině na s. 9 ale u N-IV až N-XII píše „NZ2 – louky a pastviny /zatravnění“, data je vedou jako návrh NZ1. Na číselné podmínky to vliv nemá, oba typy jsou v `bezPodminek`.
5. **Výška jen v podlažích.** Metry plán neuvádí. Podkroví zmiňuje jen u RI a u pozemku 475/10, u ostatních typů zůstává otevřené.
6. **Změna č. 2 se pořizuje** a podmínky může změnit. Její obsah jsem nezjišťoval.

# Regulativy: Územní plán Bartoušov (548260)

Audit k `data/regulativy/548260.json`. Hodnoty jsou ručně vytěžené z textové části úplného znění. Citace jsou doslovné z PDF, nejvýš 15 slov.

## Zdroj a ověření verze

| | |
|---|---|
| Obec | Bartoušov, kód obce **548260**, okres Havlíčkův Brod |
| Plán | Územní plán Bartoušov, **úplné znění po vydání změn č. 1 a 2** (ÚP účinný od 23. 11. 2012, změna č. 1 od 15. 2. 2019, změna č. 2 od 16. 6. 2020) |
| Soubor | `TXT_3061641_Z2_2_UZ.pdf`, 32 stran, 296 663 B, textová část A1, pořizovatel MěÚ Havlíčkův Brod, odbor rozvoje města |
| URL | https://gispbox.kr-vysocina.cz/ost/filebox/ug_file.php?upload_modul=table&_set_sess_cache_limit_=1&FILE_ID=1984 |
| Čísla stran | **pdfPosun 2**: dvě úvodní strany číslo nemají. PDF s. 3 nese „strana 1“, PDF s. 4 „strana 2“, PDF s. 18 „strana 16“, PDF s. 31 „strana 29“. |

Ověření, že jde o platnou verzi:

1. **Registr ÚPD Kraje Vysočina** (`ag_service.php?command=content&UZEMNI_PUSOBNOST_KOD=548260`):
   - ÚP (id 3061641) účinný 23.11.2012,
   - změna č. 1 účinná 15.02.2019 (bez úplného znění),
   - změna č. 2 (id 2166) účinná **16.06.2020**, úplné znění ano, rozpracovaná změna není (`idZmenyPoslNeplatna` null),
   - textová část úplného znění je FILE_ID 1984.
2. **Evidence NGÚP** (`byTerritory/v2?codeMunicipality=548260`): ÚP, změna č. 1 a změna č. 2 jsou vydané. Rozpracovaná je jen „Zpráva č. 3 o uplatňování ÚP Bartoušov“, což není změna.
3. **Titulní strana PDF**: „Územní plán Bartoušov – úplné znění po vydání změn č.1 a 2“, pořadové číslo poslední změny 2. Datum účinnosti je jen v razítku, textová vrstva ho nemá. Zastavěné území je vymezené k 31. 1. 2020 (s. 4).
4. **Data kraje** (vrstva 7 služby `UPD_Hlavni_vykres_vse`): RC_UPD 3061641, RC_ZMENY 2, AKTUAL 16. 7. 2020 (po změně č. 2), 202 ploch.

## Párování s daty kraje

Kódy v datech (počet ploch stav/návrh): DS 2/0, DZ 5/0, NL 23/0, NPl 17/1, NPs 21/2, NPu 1/0, NPv 13/1, NS 39/0, NT 0/1, NZ 12/0, OS 1/1, OV 2/0, PV 4/0, RI 15/0, SV 19/12, TI 0/1, VS 0/1, VZ 1/0, W 5/2. Shodují se s kódy v textu (i NPu, NPl, NPv a NPs s malým písmenem), `kody` proto není potřeba. Všechny jsou v `typy` (10) nebo v `bezPodminek` (9).

OZNACENI se ve všech 202 záznamech rovná KOD, žádné označení plochy s číslicí v datech není, `plochy` je prázdné. Podmínky ploch Z1 až Z14 jsou proto v `typy[X].navrh`. Návrhové OS, TI a VS jsou v datech po jedné ploše a odpovídají Z14, Z12 a Z13. Návrhových SV je 12, stejně jako položek SV v tabulce (Z1 až Z7, Z9a až Z9c, Z10a, Z11).

Infotext kraje u SV, RI, VZ a NZ se shoduje s PDF. Nadpisy oddílů má proložené mezerami („P o d m í n k y …“).

## Struktura podmínek v plánu

Kapitola 6 (s. 16 až 26) má u každého typu hlavní, přípustný, případně podmíněně přípustný a nepřípustný způsob využití, podmínky pro umisťování staveb a podmínky prostorového uspořádání (obojí „a ochrany krajinného rázu“). Koeficient zastavění, podíl zeleně ani minimální výměru pozemku plán nestanovuje. Plochy přestavby nejsou (s. 7). Územní studie ani etapizace nejsou (s. 28).

## Hodnoty po typech

| Kód | Pole | Hodnota | Str. | Citace |
|---|---|---|---|---|
| SV | vyska | nejvýš 2 NP plus podkroví, respektovat výškovou hladinu okolí | 19 | „Maximální přípustná výška nově navržené zástavby činí dvě nadzemní podlaží plus podkroví.“, „musí respektovat výškovou hladinu stávající zástavby v okolí“ |
| SV | vyska | v souvislé uliční frontě uliční čára, výška a orientace střechy podle sousedů | 19 | „musí dodržovat uliční čáru, stejnou výškovou hladinu a stejnou orientaci střechy“ |
| SV | dalsi | nejméně 1 parkovací stání na byt | 18 | „pro jednu bytovou jednotku alespoň jedno parkovací stání pro osobní automobil“ |
| SV | dalsi | garáže nejvýš pro 3 stání | 18 | „jednotlivé garáže (maximálně 3 stání s jedním společným vjezdem)“ |
| RI | zastavitelnost | nejvýš 50 m² na pozemek, bez sdružování staveb | 16 | „Maximální velikost zastavěné plochy na jednom stavebním pozemku činí 50 m2.“, „Není přípustné sdružování staveb v rámci sousedních stavebních pozemků.“ |
| RI | vyska | nejvýš 1 NP plus podkroví | 16 | „Maximální přípustná výška nově navržené zástavby činí jedno nadzemní podlaží plus podkroví.“ |
| RI | dalsi | pozemek nejvýš 800 m² (je to maximum, proto ne `vymera`) | 16 | „maximální přípustná velikost plochy stavebního pozemku pro výstavbu jednoho rekreačního objektu 800 m2“ |
| OV | vyska | nejvýš 2 NP plus podkroví, respektovat výškovou hladinu okolí | 17 | stejné znění jako u SV |
| OS | – | podmínky prostorového uspořádání nestanoveny | 17 | „Nejsou stanoveny.“ |
| VZ | vyska | nejvýš 12 m od okolního terénu | 20 | „Maximální přípustná výška nově navržené zástavby je 12 m od úrovně okolního terénu.“ |
| VZ | dalsi | novostavby nad 800 m² oddělit pásem zeleně nejméně 5 m | 20 | „Novostavby o zastavěné ploše přesahující 800 m2“, „pásem izolační zeleně o minimální šířce 5 m“ |
| VS | vyska | nejvýš 12 m od okolního terénu | 21 | stejné znění jako u VZ |
| NZ | dalsi | zalesnění a nová vodní plocha pod 1 ha, budovy nepřípustné | 22 | „Zalesnění, pokud je zalesňovaná plocha menší než 1 ha“, „maximální výměra vzniklé vodní plochy menší než 1 ha“ |
| NS | dalsi | totéž | 23 | stejné znění jako u NZ |
| NT | dalsi | vodní toky a plochy celkem pod 1000 m² | 26 | „vodní toky a vodní plochy o celkové výměře menší než 1000 m2“ |

Bez číselných podmínek (`bezPodminek`): PV (s. 18), DS a DZ (s. 19), W (s. 21), NL (s. 22), NPu (s. 23), NPl a NPv (s. 24), NPs (s. 25).

## Podmínky zastavitelných ploch (`navrh`, tabulka na s. 7 a 8)

| Plocha | Typ | Podmínka | Str. | Citace |
|---|---|---|---|---|
| Z4 (0,40 ha) | SV | pásmo 50 m od okraje lesa | 7 | „Respektovat pásmo 50 m od okraje lesa“ |
| Z5 (0,43 ha) | SV | ochranné pásmo silnice III/03810 a vedení VN, koridor X1 | 7 | „Zachovávat koridor X1 pro provedení přeložky venkovního vedení VN.“ |
| Z6 (0,30 ha) | SV | ochranné pásmo silnice III/03810 a vedení VN | 7 | „Respektovat ochranné pásmo silnice III/03810.“ |
| Z10a (0,51 ha) | SV | ochranné pásmo silnice III/03810 | 8 | „Respektovat ochranné pásmo silnice III/03810.“ |
| Z12 (0,17 ha, ČOV) | TI | nezastavitelný pruh 6 m podél toku, nadzemní stavby nejméně 5 m od lesa | 8 | „Zachovávat nezastavitelný pruh o šířce 6 m podél břehu vodního toku.“ |
| Z13 (1,11 ha) | VS | budovy nejméně 25 m od lesa, VVTL plynovod, akustická studie vůči Z14 | 8 | „Budovy nesmí být umisťovány ve vzdálenosti menší než 25 m od katastrální hranice lesa.“ |
| Z14 (0,69 ha) | OS | budovy nejméně 25 m od lesa, VVTL plynovod | 8 | stejné znění jako u Z13 |

Z1, Z2, Z3, Z7, Z9a, Z9b, Z9c a Z11 (vše SV) mají v tabulce „-“, platí jen podmínky typu. Rezervy R1 (SV), R2 a R3 (RI) na s. 9 nejsou zastavitelné.

## Obecné podmínky (`obecne`)

| Podmínka | Str. | Citace |
|---|---|---|
| Zástavba respektuje výškovou hladinu okolí | 6 | „Zástavba musí respektovat výškovou hladinu stávající zástavby ve svém okolí“ |
| Stavby ne ve volné krajině, pozemek u veřejné komunikace | 6 | „Není dovoleno umisťovat stavby, s výjimkou dopravní a technické infrastruktury, ve volné krajině“ |
| Odstup 8 m od Šlapanky a 6 m od ostatních toků | 13 | „Ve vzdálenosti menší než 8 m od břehové čáry řeky Šlapanky.“ |
| Napojení na vodovod a kanalizaci při přípojce kratší než 50 m | 10 | „minimální možná délka vodovodní přípojky menší než 50 m, musí být napojena na veřejný vodovod“ |

Další čísla mimo JSON: koridor X1 pro přeložku VN široký 20 m (s. 10), koridor splaškové kanalizace 3 m (s. 11), rybníky K5 až K7 nejvýš 1,29 ha celkem (s. 13).

## Nejistoty

1. **Výška bydlení jen v podlažích.** Metry plán u SV, RI a OV neuvádí. Spojení „plus podkroví“ není blíž určeno.
2. **RI 800 m² je maximum** velikosti pozemku, ne minimum. Proto je v `dalsi` a `vymera` je null.
3. **OS** má číselnou podmínku jen u návrhové plochy Z14 (`navrh`). Stávající hřiště podmínky nemají.
4. **Ochranná pásma** silnice III/03810 a vedení VN u Z5, Z6 a Z10a plán číselně neuvádí, jsou dána zákonem.

## Využití ploch a co se smí (20. 12. 2026)

Klíče `vyuziti` a `smi` u typů v `data/regulativy/548260.json` (hlavní, přípustné, podmíněně přípustné a nepřípustné využití se stranou; verdikty pro rodinný dům, bytový dům, chatu, obchod a služby, dílnu a výrobu: 0 ne, 1 za podmínek, 2 ano).

### Zdroj

- Textová část úplného znění ÚP Bartoušov po změnách č. 1 a 2 (účinné od 16. 6. 2020), textová část PDF 18 až 28 = tištěné s. 16 až 26.
- Kapitola 6: u každého typu hlavní, přípustný, případně podmínečně přípustný a nepřípustný způsob využití. Podmínky pro umisťování staveb a prostorového uspořádání jsou v regulativech typu, do využití nešly (jen velikost chaty v důvodu verdiktu RI).
- Strany typů: RI s. 16; OV s. 16 a 17; OS s. 17; PV s. 18; SV s. 18 a 19 (využití celé na s. 18); DS s. 19; DZ s. 19 a 20 (využití celé na s. 19); TI, VZ s. 20; VS, W s. 21; NZ, NL s. 22; NS s. 23; NPu s. 23 a 24; NPl s. 24; NPv s. 24 a 25; NPs s. 25; NT s. 26. Kapitola 6.15 (územní rezervy, s. 26) není typ s kódem.
- Všech 19 zadaných kódů je v textu pod stejným kódem, nic nechybí. Podmínečně přípustné využití mají jen NZ, NS, NL, NPu, NPl a NPv.
- Nepřípustné „vše neuvedené nebo narušující okolní prostředí“ je rozdělené na dvě položky (neuvedené; narušující prostředí, i druhotně).

### Sporné verdikty

1. **SV dílna a výroba 1, ačkoli jde o hlavní využití.** Plán řadí výrobu a služby do hlavního využití jen „pokud svým provozem nebudou významně narušovat okolní životní prostředí“, což je obdoba podmínky „nerušící“; podle doslovného pravidla zadání by hlavní využití dalo 2.
2. **SV obchod a služby 1.** Občanské vybavení je v hlavním využití jen lokálního významu a služby jen bez významného narušení okolí (26. 12. 2026 přísnější pravidlo: limit nebo podmínka v textu znamená Za podmínek).
3. **SV bytový dům 1.** Hlavní využití je obecně bydlení, bytové domy plán výslovně neuvádí (podle pravidel verdiktů v `docs/regulativy/regulativy.md`).
4. **OV bytový dům 1, rodinný dům 0.** Rodinné domy jsou výslovně nepřípustné, bydlení je přípustné jen integrované do staveb občanského vybavení; samostatný bytový dům by přípustný nebyl.
5. **VS obchod a služby 0.** Občanské vybavení je výslovně nepřípustné; přípustné jsou jen služby související s výrobou a skladováním, které nepovažuji za obchod a služby pro veřejnost.
6. **VZ a VS chata 0.** Nepřípustné jsou stavby pro bydlení či ubytování; plán sám definuje rodinnou rekreaci (RI) jako stavby pro přechodné ubytování, takže zákaz se týká i chat.
7. **RI chata 1.** Hlavní využití jsou stavby pro přechodné ubytování individuálního charakteru, tedy chaty, ale jen do 50 m² zastavěné plochy, na pozemku do 800 m² a s 1 NP a podkrovím (26. 12. 2026 přísnější pravidlo: limit nebo podmínka v textu znamená Za podmínek).
8. **DS a DZ obchod a služby 1.** Občanské vybavení je přípustné jen integrované do staveb pro silniční či železniční dopravu.

### Poznámky k vytěžení

- Všech 19 kódů je v kapitole 6 definováno pod stejným kódem (oddíly 6.1 až 6.14 na s. 16 až 26).
- Kapitola 6.15 (s. 26) stanovuje podmínky pro plochy územních rezerv: nepřípustné jsou stavby a úpravy, které by podstatně ztížily nebo prodražily budoucí využití rezervy. Jde o překryvné plochy, ne o typ s kódem.
- NL: nepřípustné využití v plánu odkazuje jen na hlavní a přípustné využití, i když typ má i podmíněně přípustné využití (cyklostezky podle vyhledávací studie). Převzato doslovně.
- U SV plán řadí výrobu a služby do hlavního využití jen s podmínkou, že nebudou významně narušovat okolní životní prostředí; verdikt pro dílnu a výrobu je proto za podmínek.

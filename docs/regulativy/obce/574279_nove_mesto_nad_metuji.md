# Regulativy a využití: Územní plán Nové Město nad Metují (574279)

Audit k `data/regulativy/574279.json` (26. 12. 2026). Hodnoty jsou ručně vytěžené z textové části úplného znění po změně č. 6. Pravidla verdiktů „co se tu smí“ jsou v `docs/regulativy/regulativy.md` (Krok 6), v přísnějším znění z 26. 12. 2026.

## Zdroj a verze

| | |
|---|---|
| Obec | Nové Město nad Metují, kód obce **574279** |
| Titulní strana textu | „Územní plán, Nové Město nad Metují, textová část, úplné znění po vydání změny č. 6“, červenec 2024, objednatel město, pořizovatel OVRR, zpracovatel Ing. arch. Ivan Kaplan, AGORA STUDIO |
| Soubor textu | 80 stran, vytvořený 17. 7. 2024, https://www.novemestonm.cz/modules/file_storage/download.php?file=44c9f23f%7C3335 |
| Výkres | hlavní výkres č. 2, 1 : 5 000, červenec 2024, v razítku „Úplné znění zahrnuje Změny č. 1,2,4,5,6“, https://www.novemestonm.cz/modules/file_storage/download.php?file=793b0cb9%7C3328 |
| Čísla stran | **pdfPosun 0**: strana PDF = tištěné číslo v patičce. Web města posílá PDF jen ke stažení (`Content-Disposition: attachment`), odkaz na stranu by v prohlížeči nefungoval. V datech je proto `pdfStahne` a karta u stran ukazuje jen čísla. |
| Záznam o účinnosti | v textu není, na s. 5 je jen nevyplněné „vydává dne ........... usnesením č. ....“ |

Datum účinnosti 12. 8. 2024 a pořizovaná změna č. 8 jsou z evidence NGÚP (26. 12. 2026), v PDF nejsou.

## Rozsah

- Kapitola 6 je na s. 37 až 73: pojmy 6.1.A na s. 38 až 40, zásady 6.1.B na s. 40 až 42, obecné podmínky 6.1.C na s. 42 a 43, karty typů 6.2 na s. 44 až 72, podmínky ÚSES na s. 73.
- Typy (34): BH s. 44, BI 45, BV 46, RI 47, RZ 47, RZx 48, SC 49, SM 50, SV 51, OV 52, OM 53, OS 54, OH 55, VL 56, VD 57, VZ 58, PV 59, ZV 60, DS 61, DZ 61, DSd 62, DSg 62, DSp 63, DXl 63, TI 64, ZS 65, ZO 66, W 67, NZ 67, NL 68, NSr 69, NSp 70, NSz 71, NSs 72.
- Karty jsou ve dvou sloupcích. Text jsem vytáhl po sloupcích podle souřadnic a každou kartu porovnal i s vykreslenou stránkou, sloupce sedí.
- Mimo kapitolu 6 jsem použil: s. 6 (rozsudky), 9 a 11 (zásady pro VL, památkovou rezervaci a sesuvy), 12 (odkaz na tabulku 3.2), 14 (splněná studie P.M3), 16 (uliční zeleň), 18 a 19 (parkovací domy, parkoviště Na Bělidle), 20 (dešťové vody a kanalizace), 21 (vytápění), 23 (kde může být komerční vybavení), 35 (povodně), 36 (eroze), 76 až 78 (rezervy, studie, dohoda o parcelaci, regulační plány, hodnotné stavby).
- Tabulku zastavitelných ploch a ploch přestavby 3.2 (s. 12 až 16) jsem nevytěžoval, je jen jako odkaz u 18 typů, které v ní jsou (BH, BI, BV, RI, SM, OV, OM, OS, VL, VD, PV, ZV, DS, DSd, DSg, DSp, ZS, ZO). Kapacity v ní jsou podle s. 12 závazné, výměry jen orientační.

## Platné znění

- „Vypouští se“ v textu není. „Ruší“ je jen na s. 6 u dvou rozsudků: zrušená změna č. 3 je v úplném znění zohledněná, zrušené plochy Z.K6 a Z.K8 jsou vypuštěné z hlavního a koordinačního výkresu, v textu ale zůstaly (je to v `obecne`).
- Přeškrtnutí jsem hledal skriptem jako tenké čáry ve výšce písma: v celém PDF jsou dva nálezy a oba falešné (s. 1 okraj šedého pole, s. 59 spojovník v „celého prostranství - z toho obchod do 5 %“). Poznámky v PDF nejsou a červeně je jen „B.“ v nadpisu zásad na s. 40.
- Modrý text je podle s. 6 citace nebo orientační údaj. Modře jsou úvodní popisy karet (z nich jsem vzal jen popis VL a VD, označený „úvodní popis typu“) a poznámka k ploše Z.M4 na s. 45.

## Legenda výkresu proti textu

- Legenda má 34 zkratek, stejných jako karty v textu, proto je `kody` prázdné.
- Název se liší u dvou typů: NSz má v legendě „zemědělské, sady“, v kartě jen „sady“ (v datech podle karty), VZ má v legendě „výroba a skladování, zemědělská výroba“, v kartě jen „zemědělská výroba“ (v datech podle legendy).
- NSs je v legendě jen jako rezerva a v mapě jeho popisek není. Kapitola 10 (s. 76) má pro sportovní aktivity rezervu Z.r2, kterou pro tento účel nelze povolovat bez změny plánu. Je to u typu v `dalsi`.
- Vzorek pro rezervu má v legendě i BI, kapitola 10 ale žádnou rezervu pro BI neuvádí (jen BV, VL, vodojem, sportovní aktivity a silnice).
- Jen jako stav jsou v legendě RZx, OH, DZ, DXl, VZ a NZ. Popisek DZ jsem v textové vrstvě mapy nenašel.
- Zápis zkratek: ve výkresu je jednou „Dsd“, v tabulce na s. 12 „Ds“, letiště je „DXl“ v kartě a legendě, „DXI“ na s. 23 a 41.

Výkres a tabulky proti sobě (v datech jen odkazem na tabulku, pro konkrétní pozemek je to potřeba ověřit na úřadě):

- Z.V9 a Z.V10 jsou ve výkresu BI, v tabulce 3.2 (s. 15) BV. Podmínku pro Z.V10 má karta BI.
- P.M2 je ve výkresu DSg, v tabulce (s. 13) DSp „parkovací dům“. P.M4 má parkovací dům na s. 14 jako DSg, na s. 23 jako DSp.
- Z.M14 až Z.M17 a Z.V12 jsou v tabulce, jejich popisek jsem ve výkresu nenašel. Z.M12 se zmiňuje na s. 20, 42 a 77, v tabulce ani ve výkresu není.
- P.M3 má na s. 22 i plochu OV (areál SOŠ), v tabulce 3.2 ne.

## Sporné verdikty

- BH, rodinný dům 1: rodinné domy jsou možné jen na parc. č. 691/4, jinde v BH ne.
- BH, BI, SC a SM, dílna 0: „částečné nebytové využití“ plán blíž neurčuje, výrobu neuvádí a na s. 11 chce výrobu s bydlením nemísit.
- BV, rodinný dům 2: podmínky pro Z.V1 (hluk), Z.S7 (sesuv) a zákaz na parc. č. 995/28 platí jen pro tato místa, jsou v položkách.
- RI, chata 1: hlavní využití, ale jen do 60 m² půdorysu, 1 + P a 7 m.
- RZ, chata 1: hlavní využití jsou zahrádkářské chaty, jen výhradně pro zahrádkaření, do 35 m² půdorysu (v lokalitě Na Popluží do 60 m²) a na pozemcích od 350 m². Stavby pro rodinnou rekreaci plán neuvádí. RZx, chata 0: nové chaty výslovně zakazuje.
- SC, rodinný dům 1: karta uvádí rodinné domy jen „s částečným nebytovým využitím“. Šlo by obhájit 2.
- SM, rodinný dům 1 a bytový dům 1: rodinné domy jsou podmíněně přípustné a bytové funkce nejsou možné v záplavovém území. U bytového domu, který je hlavním využitím, by šlo obhájit 2.
- SV, rodinný dům 1: hlavní využití, bytové funkce jsou ale nepřípustné v záplavovém území pod úrovní Q100. Šlo by obhájit 2.
- SV, bytový dům 0: karta ho neuvádí, i když s bytovými domy v SV počítá pravidlo o parkování na s. 41.
- SV, obchod 1: hlavní využití, v celé ploše je ale povinných 30 % podlahových ploch pro bydlení.
- OM, obchod 2: karta u obchodu a služeb limit neuvádí, „malá a střední“ je jen v názvu a strop 2 000 m² půdorysu je společný pro všechny stavby.
- OS, rodinný dům 0 a chata 0: ubytování jen s přímou vazbou na provoz, autocampy za chatu nepovažuji.
- OH, obchod 1: prodej květin je přípustný bez limitu, ostatní komerční stavby jen podmíněně.
- VL, obchod 1: jen rozsáhlá komerční zařízení, například nad 2 000 m² prodejních ploch.
- VD, obchod 1: obchodní plochy jen „související“, nevýrobní a další služby jsou ale hlavní využití bez limitu. Šlo by obhájit 2.
- VD, dílna 2: drobná řemeslná výroba je hlavní využití plochy výroby (výjimka z pravidel).
- VZ, dílna 1: hlavní je zemědělská výroba, jiná jen jako přidružená a zpracování dřevní hmoty.
- ZV, obchod 1: stavby pro obchod jsou jen v podmínkách uspořádání (drobná zástavba), v přípustném využití jen informační centra. S. 23 ale ZV řadí k plochám, kde komerční vybavení být může.
- TI, obchod 1: karta má jen „doplňkové vybavení pro pracovníky“, s. 23 TI řadí k plochám, kde komerční vybavení za podmínek karty být může. Šlo by obhájit 0.
- TI, dílna 1: jen na parc. č. 618/2, jinde v TI ne.
- DSg a DXl, obchod 0: s. 23 je mezi plochami s komerčním vybavením jmenuje „za podmínek definovaných pro jednotlivé typy ploch“, jejich karty ale žádné neuvádějí a ostatní využití zakazují.
- DSd, dílna 0: autoservisy plán na s. 40 řadí mezi služby pro motoristy, ty jsou v položce obchod a služby.

## Sporné regulativy

- `zastavitelnost`: číslo plán nedává. Podle s. 41 je zbytek po nejmenším podílu zeleně největší zastavěná plocha včetně zpevněných ploch, píšu to slovně a procento nepočítám. Kde karta určuje velikost staveb (RI, RZ, RZx, OM, VD, VZ, PV, ZV, ZS), je v ní i strop v m² ze s. 38.
- NSr: 95 % zeleně platí na celou lokalitu včetně orné půdy a vod, `zastavitelnost` je proto prázdná.
- SC: výšku karta stanoví jen v městské památkové rezervaci (podle regulačního plánu), mimo ni žádnou neuvádí.
- RI: karta má „zástavbu středního charakteru“, pojem na s. 38 zní „zástavba střední velikosti“. Beru je jako totéž.
- BI: rozsah služeb „nepřevýší (nepřesáhne 50 %)“ plochy pro bydlení není jednoznačný, nechávám doslova.
- BI: řadové domy jen v lokalitách se studií, tabulka 3.2 má ale v Z.M10 řadové domy bez povinnosti studie.
- BV: řadová zástavba a trojdomy jsou podmíněně přípustné (se studií) a zároveň nepřípustné, uvádím obojí.
- NSz: přípustné jsou objekty související s hlavním využitím, v podmínkách uspořádání je „pozemky bez jakýchkoli staveb“, uvádím obojí.
- DSp: karta vylučuje nadzemní stavby, tabulka 3.2 má v DSp u Z.M7 a P.M2 parkovací dům.
- VL: velkokapacitní prodej je na s. 9 v plochách VL „na JZ města“, na s. 11 patří kapacitní komerční objekty do zóny na SZ. Plochy VL jsou ve výkresu na severozápadě a na západě, JZ je nejspíš překlep. V `dalsi` uvádím obojí.
- Střešní zeleň: s. 37 mluví o plochých střechách nad 300 m², s. 42 o všech nových objektech nad 300 m² zastavěné plochy. V `obecne` je znění ze s. 42.
- Územní studie: kapitola 12 je požaduje i pro Z.V9, Z.V10, Z.M11 a P.M6 až P.M8, tabulka 3.2 je u nich neoznačuje. V `obecne` je seznam z kapitoly 12.
- Opravené zjevné překlepy: „Kpt. Jartoše“ (s. 57), „OSmax.“ (s. 54), „pozemky s a plochy“ (s. 55), „komerčních zařízení malá a střední“ (s. 53, podle legendy).
- V `obecne` je 12 nejdůležitějších položek, nejsou tam: chráněná oblast vod Východočeská křída, ekologické zátěže, hluková a rozptylová studie u přeložky I/14 (s. 42), významné krajinné prvky, zvláště chráněná území, zařízení staveniště nejvýš na 2 roky (s. 43) a konverzní plochy s nárůstem výrobních areálů nejvýš o 5 % (s. 41).

## Kontrola

Kontrola skriptem (tvar, strany, čísla a slova proti textu PDF) nenašla žádnou chybu. Čtyři upozornění jsme ověřili v textu:

- SC, obchod: kontrola reaguje na slovo „nadmístního významu“, omezení to není.
- VD, dílna (dvakrát): slovo „drobná“, platí výjimka pro hlavní využití plochy výroby.
- NSr, zeleň: karta má zkratku „TTP“, v datech je rozepsaná.

Každé číslo v datech stojí na uvedené straně.

## Co jsem nenašel

- Datum účinnosti a číslo usnesení.
- Definici rodinného domu, na kterou karta BI odkazuje.
- Jiné typy ploch než uvedených 34.
- Popisky NSs a DZ v mapě a popisky rezerv Z.r2 až Z.r7 (textově jsou tam jen D.r1 a D.r2).

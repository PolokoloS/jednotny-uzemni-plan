# Regulativy a využití: Územní plán Červený Kostelec (573965)

Audit k `data/regulativy/573965.json` (26. 12. 2026). Hodnoty jsou ručně vytěžené z textové části úplného znění po změně č. 1. Pravidla verdiktů „co se tu smí“ jsou v `docs/regulativy/regulativy.md` (Krok 6), v přísnějším znění z 26. 12. 2026.

## Zdroj a ověření verze

| | |
|---|---|
| Obec | Červený Kostelec, kód obce **573965** |
| Plán | Územní plán Červený Kostelec, **úplné znění po změně č. 1** |
| Účinnost | ÚP od 11. 7. 2017, změna č. 1 od **30. 12. 2024** (evidence NGÚP, 26. 12. 2026); jiná změna v evidenci není |
| Titulní strana | „Územní plán Červený Kostelec, úplné znění po změně č. 1“, zadavatel Město Červený Kostelec, pořizovatel Městský úřad Náchod, projektant Ing. arch. Karel Novotný, listopad 2024 |
| Soubor | textová část, 81 stran (s. 81 je prázdná), vytvořený 3. 12. 2024 |
| URL | https://www.mestonachod.cz/urad/vystavba/up-obci/prilohy/10_69722165021.pdf |
| Výkres | https://www.mestonachod.cz/urad/vystavba/up-obci/prilohy/10_4312216534.pdf (hlavní výkres 1b1 s legendou, v titulu „úplné znění po změně č.1“, PDF z 27. 2. 2025) |
| Čísla stran | **pdfPosun 0**: strana PDF = tištěné číslo |

Záznam o účinnosti ani datum účinnosti v textu nejsou („nabyt“ a „usnesení“ mají 0 výskytů, „účinnost“ je jen na s. 8 u časového kritéria plánu). Zastavěné území je vymezené k 31. 1. 2024 (s. 5).

## Rozsah

- Kapitola 1f: nadpis na s. 46, obecné podmínky na s. 47 až 50, legenda jako obrázek na s. 51, přehled typů na s. 52 a 53, podmínky typů na s. 53 až 71. Celý dokument jsem přečetl.
- Typy (27) a strana, kde začínají: BH 53, BI 54, BV 55, RH 56, RI 56, RZ 57, OV 57, OS 58, OH 58, PV 59, ZV 59, SC 60, SCx 61, SM 61, SV 63, DS 63, DZ 64, TI 65, VL 65, VZ 66, VD 67, W 68, NZ 68, NL 69, ZP 70, ZO 70, ZS 71.
- Mimo kapitolu 1f jsem k typům doplnil:
  - 1c: výrobní kapacity ve smíšené městské struktuře (s. 11, u SM), velkoprodejny ve Lhotě a Stolíně (s. 12, u VL), rozvoj výroby v severní části města (s. 14, u VL),
  - 1d: L-SM-13 a L-SM-14 u železnice (s. 31),
  - 1e: protierozní opatření (s. 43 a 44, u NZ), srážkové vody u vybraných ploch (tabulka 9 na s. 44, u BV, SM a VL), manipulační pásmo u vodních toků (s. 45, u W), chráněné ložiskové území (s. 46, u ZV),
  - 1g: asanace textilní továrny (s. 75, u SC),
  - 2c: plochy s povinnou územní studií (tabulka 15 na s. 77 a 78) a podmínky studií (s. 78 a 79),
  - v `obecne`: charakter zástavby a stavby v krajině (s. 12), koridory CD-DS5 a VT V04 (s. 28 a 33), dešťové vody a manipulační pásmo (s. 45), lhůta pro územní studie (s. 79).
- Tabulky 1 a 1a (s. 16 až 24) jsou jen přehled zastavitelných ploch s výměrou, podmínky využití nemají.

## Platné znění

- „Vypouští se“, „ruší se“, „mění se“ ani „doplňuje se“ v textu nejsou. „Zrušeno“ je jen u jednotlivých dopravních ploch a staveb v tabulkách (s. 18, 20, 22, 23 a 30).
- Přeškrtnutí jsem hledal přímo v PDF (tenké čáry a pruhy ve výšce písma). Skutečně přeškrtnutá jsou jen dvě písmena „a“ na s. 10 („doplněna“) a na s. 12 („střecha“). Další čtyři zásahy (s. 22, 41 a 54) jsou linky tabulky, mezera a odrážková pomlčka; na s. 54 jsem okem ověřil, že výška 16 m u BH přeškrtnutá není.
- Text je černý, barevná je jen e-mailová adresa na s. 1, obě přeškrtnutá „a“ a jedno písmeno „m“ na s. 14. Poznámky (anotace) v PDF nejsou.
- Závěr: kapitola 1f je celá platné znění.

## Legenda výkresu proti textu

- Legenda má 27 zkratek a jsou to přesně ty, které mají podmínky v kapitole 1f. Všechny jsou i jako popisky v mapě. `kody` je proto prázdné.
- Jinak se jmenují tři typy: VL v legendě „průmyslová výroba a sklady - lehký průmysl“ (nadpis v kapitole „lehký průmysl“), VD „drobná výroba a výrobní služby“ (v kapitole „drobná řemeslná výroba“), VZ „zemědělská a lesnická výroba“ (v kapitole „zemědělská výroba“). V `nazev` je znění nadpisů kapitoly, delší názvy má i s. 3 a 52.
- PV a ZV jsou v legendě dvakrát, jednou u veřejných prostranství a jednou u zeleně.
- Seznam ploch na s. 3 nemá SCx, legenda, s. 52 i kapitola ho mají.

## Počty a kontrola

27 typů, 135 verdiktů: **Ano 21, Za podmínek 25, Ne 89**. Kontrola pravidel skriptem: chyb 0, varování 12, všechna ověřená v textu:
- RH, RI, RZ, SV, VD a ZS (výška nebo zeleň, 7 varování): v datech je „nejvýš“ a „nejméně“, plán píše „max.“ a „min.“, u ZS je navíc moje vysvětlivka v závorce. Čísla sedí.
- SC a SCx, obchod 2: „nerušící“ v úvodní větě typu patří k výrobě a službám, komerční vybavení v hlavním využití limit nemá (viz sporné verdikty).
- VD, dílna 2 (3 varování): drobná a řemeslná výroba je sama hlavním využitím plochy výroby, výjimka podle pravidel.

## Sporné verdikty smi

- BH, rodinný dům 1: přípustné je bydlení v nízkopodlažní zástavbě, rodinné domy plán v ploše nejmenuje; na s. 14 nízkopodlažní zástavbu popisuje jako izolované či řadové rodinné domy, takže by šlo obhájit i 2.
- BH, obchod 1: občanské vybavení je podmíněně přípustné pro potřeby území, i když s. 36 řadí BH mezi plochy, kde je komerční vybavenost přípustná.
- BI, bytový dům 0: plochy jsou i pro „nízkopodlažní zástavbu městského typu“, hlavní využití je ale jen bydlení v rodinných domech.
- RI, rodinný dům 0: „rekreační domy pro rodinnou rekreaci“ beru jako chatu, ne jako bydlení.
- RZ, chata 1: stavby pro rodinnou rekreaci jsou přípustné bez limitu, plochy jsou ale určené jako zahrádky pro denní rekreaci; šlo by obhájit 2.
- RH, obchod 1: „stravovací a obslužná zařízení“ beru jako služby, jejich rozsah omezuje charakter plochy.
- OS, obchod 2: maloobchod, veřejné stravování a nevýrobní služby jsou přípustné bez limitu, i když jde o plochu sportu.
- PV a ZV, obchod 1: jen drobné doplňkové služby (stánkový prodej), jiné občanské vybavení jen podmíněně; s. 36 přitom u ZV uvádí komerční i veřejnou vybavenost jako přípustnou.
- SC a SCx, bytový dům 1: plán uvádí bydlení bez typu domu.
- SC a SCx, obchod 2: komerční vybavení je v hlavním využití bez limitu; úvod typu mluví i o „objektech nerušící výroby a služeb“, kdo by to vztáhl na všechny služby, dal by 1.
- SM a SV, chata 2: „individuální rekreaci“ beru jako rodinnou rekreaci, plán ji tak používá i na s. 45 proti hromadné.
- SV, bytový dům 0: bydlení je v hlavním využití bez typu domu, úvod typu ho ale omezuje na bydlení venkovského typu v rodinných domech; šlo by obhájit 1.
- SV, obchod 1: komerční vybavení je v hlavním využití, občanské vybavení je ale zároveň podmíněně přípustné jen pro potřeby území.
- DS, obchod 1: občanské vybavení je přípustné bez podmínky a s. 36 potvrzuje i komerční, plochy jsou ale určené pro objekty související s provozem na komunikacích; šlo by obhájit 2.
- BI, BV, SC, SM, DS a VZ, dílna 1: smíšená výrobní činnost je přípustná jen za podmínek ze s. 67 (hluk, vibrace, prašnost, zápach, doprava, charakter zástavby); u BI a BV navíc jen podmíněně pro potřeby území.
- SCx, SM a SV, dílna 1: v hlavním využití je jen „nerušící výroba“.
- VL, obchod 2 a VZ, obchod 2: komerční vybavení (VL) a občanské vybavení bez rozlišení (VZ) je přípustné bez limitu; s. 36 to potvrzuje, u VL i s. 12 a 37 (velkoprodejny).
- VZ, dílna 1: hlavní je jen zemědělská a lesnická výroba, jiná výroba jen jako smíšená výrobní za podmínek.
- VD, dílna 2: výjimka pro drobnou a řemeslnou výrobu jako hlavní využití.
- ZS, rodinný dům 0: přípustné jsou jen stavby související s bydlením a stavby, které lze umístit na pozemku rodinného domu, samotný dům plán nejmenuje.

## Sporné regulativy

- zastavitelnost: procento ani koeficient zastavění kapitola 1f nestanoví u žádného typu, i když o něm mluví s. 6, 12, 41 a 42. Jedinou slovní podmínku má ZP („nezastavitelná území“).
- zelen: podíl zeleně je podle s. 47 podíl ploch bez nadzemních staveb a zpevněných ploch, fakticky tedy omezuje i zastavění pozemku. Definice je v `obecne`.
- ZS: plán stanoví „max. podíl zeleně 90%“, tedy horní mez. Nechal jsem to doslova s vysvětlením, může jít o chybu plánu.
- PV a ZV: plán má za oběma nadpisy jeden blok podmínek, dal jsem ho k oběma typům včetně podílu zeleně 80 %. U PV (ulice a prostranství s komunikacemi) je 80 % zeleně neobvyklé a podmínka občanského vybavení mluví jen o „ploše ZV“, plán ale podmínky pro PV a ZV nerozlišuje.
- SCx: podmíněně přípustná infrastruktura je v plánu „pro potřeby navazujícího území SC“, ponechal jsem to.
- Výška: u RI, RZ a SV plán uvádí počet podlaží bez slova „maximálně“. BH má podmínky výšky na dvou stranách (53 a 54). U SCx je v `vyska` slovní podmínka, celá věta je v `dalsi`.
- vymera: 700 m² (BI) a 800 m² (BV, SV) platí jen pro zastavitelné plochy vymezené plánem, je to v textu položky.
- Úvodní věty typů (před hlavním využitím) jsou jako položky hlavního využití. Výjimky: garáže a provozovny v suterénech a parterech (BH) a zemědělská činnost na navazujících parcelách (BV) jsou v přípustném, chov hospodářských zvířat (BI), jiné provozovny (TI) a inverzní stavy (VL) v nepřípustném, riziko havárií a hygienické limity (VL) v `dalsi`.
- U SC, SCx, SM a SV jsem dlouhou odrážku hlavního využití rozdělil do několika položek, obsah je stejný.
- Podmínky smíšené výrobní činnosti stojí v úvodu typu VD (s. 67), platí ale pro jiné plochy. Jsou proto v `dalsi` u BI, BV, SC, SCx, SM, DS, VL a VZ, u VD ne.
- VL: velkoprodejny (s. 12) a fotovoltaické panely na střechách (s. 50) jsou v přípustném využití, i když stojí mimo podmínky typu. Podmínka rozvoje výroby v severní části města (s. 14) je z urbanistické koncepce a vztahuji ji ke stávajícím výrobním plochám podle předchozí věty plánu.
- Plochy L-SM-13 a L-SM-14 mají podmínku hluku dvakrát (s. 31 a 62), uvedené je obojí.
- Pravidlo o 5 % veřejných prostranství u ploch s územní studií nad 2 ha (s. 78) je u SM (L-SM-01, 05, 11 a 12/2) a u BV (O-BV-10, 3,13 ha podle tabulky 1 na s. 22). Jiná plocha bydlení, smíšená obytná ani občanského vybavení v tabulce 15 nad 2 ha není.
- „Není stanoveno“ u přípustného (DZ, TI) a podmíněně přípustného využití (VL, VZ, W, ZS) je prázdný seznam.
- Podmínky uspořádání má plán „nestanoveny“ u OV, OS, OH, DS, DZ, TI, VZ, W, NZ, NL, ZP a ZO. Položky v `dalsi` jsou u DS ze specifických podmínek typu (s. 64) a z jiných částí plánu, u VZ, W a NZ jen z jiných částí plánu.
- obecne: kvůli rozsahu 12 položek jsem některé podmínky spojil. Vynechal jsem: projednání s vojenskou správou (stavby nad 30 m, v ochranných pásmech radioreléových spojů nad 50 m, vysílače, dálková vedení, nové komunikace, změny využití území, výstavba na pozemcích Ministerstva obrany, s. 47 a 48), ochranná pásma VN a plynovodů (s. 50), zákaz účelově dělit zastavitelné plochy (s. 47), dohodu o parcelaci (s. 47), podmínky napojení na konkrétní vodovodní řady a stoky (s. 32 a 33), obecné požadavky na obsah územních studií (s. 78 a 79: členění na parcely, průchodnost, místo pro sítě, přístup požární techniky) a zásady ochrany kulturního dědictví mimo smíšené centrální plochy (s. 49 a 50, u SC a SCx jsou v `dalsi`).

## Nesrovnalosti v plánu

- Dohoda o parcelaci: s. 11, 43, 47 a 50 s ní dál počítají, s. 77 říká, že její možnost novým stavebním zákonem zanikla.
- Odpadní vody v ochranných pásmech vodních zdrojů: s. 38 zakazuje rozstřik i zasakování úplně, s. 48 jen u nepředčištěných vod. V `obecne` je znění ze s. 48 (kapitola 1f).
- Přehled ploch s občanským vybavením na s. 36 uvádí u BI a BV jen veřejnou vybavenost (kapitola 1f podmíněně i komerční) a SV v něm chybí.
- L-VL-02 (s. 66) není v tabulkách 1 a 1a a nemá popisek ve výkresu, L-VL-06 je v tabulce 1 vedená jako zastavěná a popisek ve výkresu také nemá.
- L-OV-02 (s. 35 a 79) není v tabulkách a nemá popisek ve výkresu; pod územní studií US10 jsou v tabulce 15 plochy L-VL-08, L-VL-09 a L-VL-10. Podmínky studie ze s. 79 jsem proto uvedl jen u L-VL-08 a L-VL-10, které s. 79 jmenuje.
- S-BV-07 má na s. 79 podmínky územní studie, v tabulce 15 ale není.
- K-OV-01 je ve výkresu, v tabulkách 1 a 1a není. O-BV-15 má v tabulce 1a poznámku, že ji hodnocení SEA doporučilo nevymezovat, a popisek ve výkresu nemá.
- L-SM-14 má v tabulce 1a funkci „SM, ZS“.
- Výměry v tabulce 15 se u některých ploch liší od tabulky 1: L-VL-08 3,44 proti 0,44 ha, L-VL-01 17,37 proti 15,36 ha, L-SM-04 1,23 proti 1,02 ha, u dalších čtyř jen v setinách. Výměry v datech nejsou.
- S. 39 zmiňuje plochy NS, takový typ plán nemá.

## Co jsem nenašel

- Datum účinnosti v textové části (je v evidenci NGÚP).
- Koeficient nebo procento zastavění, odstupy, tvar střech a parkování u jednotlivých typů. Ke střechám a vzhledu je jen obecná věta na s. 12 (v `obecne`).
- Vymezení pojmů podlaží, podkroví, nízkopodlažní zástavba, nerušící výroba, drobná výroba a individuální rekreace. Seznam na s. 2 a 3 jsou jen zkratky.
- Podmínky pro prověření územních rezerv: s. 76 uvádí jen jejich seznam (R-01 až R-03, R-05 až R-07, R-09 až R-11), koridor R-04 pro jiné vedení přeložky silnice I/14 je popsaný na s. 30, také bez podmínek využití.

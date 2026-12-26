# Olomouc (500496): využití ploch a co se smí

Doplněno 20. 12. 2026. Klíč `typy` v `data/regulativy/500496.json`: u každého typu plochy (předpona kódu plochy, např. SU.01-003 je typ SU) název, hlavní, přípustné, podmíněně přípustné a nepřípustné využití se stranou a verdikty pro rodinný dům, bytový dům, chatu, obchod a služby, dílnu a výrobu (0 ne, 1 za podmínek, 2 ano). Ostatní klíče souboru vytváří `scripts/regulativy_olomouc.py`; skript při novém běhu `typy` z dosavadního souboru zachová. Pravidla verdiktů jsou v `docs/regulativy/regulativy.md`.

## Zdroj

- Textová část: ÚP Olomouc, úplné znění po souboru změn č. X/2A (tištěná strana = PDF − 2).
- Kapitola: část šest. Oddíl I. Obecné podmínky (s. 45 až 47) a oddíl II. Podmínky využití ploch s rozdílným způsobem využití (s. 47 až 62).
- Doplňkově:
  - výčet typů, s. 23;
  - oddíl III., zastavěnost Z% a U% pro rodinnou rekreaci, s. 65;
  - seznam zpřesnění podmínek využití, s. 67 až 68;
  - pojmy malobytový a polyfunkční dům, s. 101;
  - tabulka veřejného vybavení, s. 103.

Strany po typech: SU 47 až 49, HU 49 až 51, VE 51, RO 52 až 53, RI 53 až 54, OV 54 až 56, PU 56 až 57, DU 57 až 58, TU 58 až 59, AU 59 až 60, LU 60 až 61, WU 61 až 62.

## Kódy a společné podmínky

- Vytěženo všech 12 kódů. Typ je předpona kódu plochy před tečkou. Nenalezené kódy: žádné.
- Každý typ v nepřípustném využití odkazuje na „obecně přípustné“ využití z oddílu I. Proto je u každého typu jedna souhrnná položka přípustného využití se stranou 45; podrobný výčet je v poznámkách.
- U AU a LU je do nepřípustného využití doplněn obecný zákaz staveb pro bydlení a pobytovou rekreaci v nezastavěném území (s. 46).
- U SU a HU plán výslovně uvádí, že hlavní využití není stanoveno, proto je `hlavni` prázdné.
- Úvodní podmínku podmíněně přípustného využití, společnou pro celý odstavec, uvádím jako první položku.
- Podtypy (zpřesnění podmínek využití podle Přílohy č. 1) jsou vypsané po typech v poznámkách.

## Sporné verdikty

- **SU dílna a výroba 1:** výroba je podmíněně přípustná bez dalšího upřesnění; omezuje ji jen obecná podmínka, že nesmí zhoršit pohodu bydlení.
- **HU obchod a služby 1:** služby a stravování jsou přípustné bez omezení, což by dalo 2. Obchod je ale jen podmíněně přípustný, do 2 500 m² hrubé podlažní plochy.
- **HU dílna a výroba 1:** výroba je ve smíšené výrobní ploše přípustná, ale jen bez rušivých účinků vně plochy a s čistými technologiemi. Takové omezení dávám na 1.
- **HU rodinný a bytový dům 0:** bydlení plán v ploše neuvádí a polyfunkční domy připouští jen bez bydlení.
- **RI chata 1:** stavby pro rodinnou rekreaci jsou hlavním využitím, v plochách se zpřesněním „zahrady“ jsou ale přípustné jen úkryty na nářadí do 5 m² (26. 12. 2026 přísnější pravidlo: limit nebo podmínka v textu znamená Za podmínek).
- **SU rodinný dům 1:** rodinné domy jsou přípustné jen na pozemcích do 1 200 m², větší jen na hranici kompaktního sídla (s. 47) (26. 12. 2026 přísnější pravidlo: limit nebo podmínka v textu znamená Za podmínek).
- **OV a TU rodinný dům 1, bytový dům 0:** přípustné jsou jen byty správců budov či areálů (služební byt); bytový dům tím pokrytý není.
- **OV obchod a služby 1:** obchod, stravování a služby jsou přípustné jen do 600 m² a integrované do objektu s hlavním využitím. V plochách „jiné vybavení“ jsou nerušivé služby hlavním využitím, tam by bylo 2.
- **TU obchod a služby 1:** jediným obchodním využitím je podmíněně přípustná čerpací stanice pohonných hmot.
- **PU obchod a služby 1:** jediným obchodním využitím jsou podmíněně přípustná tržiště.
- **DU obchod a služby 1, dílna a výroba 1:**
  - podmíněně přípustné jsou jen služby související s dopravou, služby motoristům (autoservisy, pneuservisy) a čerpací stanice;
  - výroba jen v plochách „komerce“.
- **PU, DU, TU a WU rodinný a bytový dům 0:** zbytkovou část plochy lze po realizaci hlavního využití podmíněně využít podle sousední plochy, což může znamenat i bydlení. Verdikt tuto výjimku nezohledňuje.
- **VE dílna a výroba 0:** plocha slouží výrobě energie z fotovoltaiky; to jako dílnu ani výrobu nehodnotím.

## Rozpor v textu

U WU plán podmíněně připouští malé vodní elektrárny (s. 62) a zároveň v nepřípustném využití vylučuje stavby a zařízení pro výrobu energie z obnovitelných zdrojů (s. 62). Obě položky jsou převzaty tak, jak je plán uvádí.

## Poznámky k vytěžení

- Olomouc nemá v regulativech obce seznam typů; typ plochy je předpona kódu plochy před tečkou (např. SU.01-003 je typ SU). Všech 12 typů plán vymezuje ve výčtu na s. 23 a podmínky využití stanoví v části šest, oddíl II. (s. 47 až 62).
- Společné podmínky (část šest, oddíl I., s. 45 až 47) platí pro všechny typy a každý typ na ně odkazuje v nepřípustném využití. Obecně přípustné jsou v celém území: veřejná dopravní a technická infrastruktura, přípojky a účelové komunikace, související infrastruktura, ochrana přírody a krajiny, protipovodňová, retenční a protierozní opatření, zařízení pro rekreaci a cestovní ruch, krajinná a veřejná zeleň, vodní toky a plochy, fotovoltaika na střechách a fasádách a na rezervních plochách areálů (mimo památkově chráněná území) a pěší propojení (s. 45 až 46). U každého typu je to shrnuto jednou položkou přípustného využití.
- Další společné podmínky: v nezastavěném území jsou nepřípustné stavby s funkcí bydlení a pobytové rekreace (s. 46), u AU a LU je to doplněno do nepřípustného využití; ve stabilizovaných plochách v zastavěném území jsou na stávajících pozemcích staveb pro bydlení přípustné stavby podmiňující či doplňující bydlení, není-li u plochy stanoveno jinak (s. 46); rodinné domy jen na pozemcích do 1 200 m², na hranici kompaktního sídla i větších (s. 47); v SU se venkovní parkovací stání doplňují výsadbou stromů (s. 47); u překryvných prvků platí přísnější z podmínek (s. 47).
- Pro dokončené stavby, které nejsou v souladu s podmínkami ploch, plán připouští stavební úpravy, nezbytné přístavby a nástavby (s. 46); u staveb pro bydlení obklopených nezastavěným územím přístavby do 25 % zastavěné plochy (s. 47).
- U typů SU a HU plán výslovně uvádí, že hlavní využití není stanoveno (s. 47, 49); celou plochu lze pak využít pro přípustné a podmíněně přípustné využití (s. 45).
- Podmíněně přípustné využití má u každého typu úvodní podmínku (prokázat soulad s koncepcí hodnot a lokalit, bez negativního vlivu na krajinný ráz a bez nepřiměřené dopravní zátěže; u SU, HU a VE i bez vlivu na pohodu bydlení a veřejné zdraví, u PU bez omezení prostupnosti, u WU bez zhoršení odtokových poměrů). Je uvedena jako první položka podmíněně přípustného využití.
- Podtypy: plán rozlišuje zpřesnění podmínek využití, která se plochám přiřazují v Příloze č. 1 (Tabulka ploch), seznam s. 67 až 68. SU: obrana a bezpečnost, zemědělství, parkování 40, obchod nad 2 500 m², bez ČS PHM, těžba, garáž. HU: obrana a bezpečnost, zemědělství, fotovoltaika, biologický odpad, logistika, TI+, bez ČS PHM. RO: park, zeleň rekreační krajiny, jezdecký areál (určují hlavní využití), zázemí botanické zahrady a rozária. RI: lesní školka, zahrady (jen úkryty na nářadí).
- Podtypy OV: ZOO, hřbitov, kemp, sport, školství, základní škola, mateřská škola, obrana a bezpečnost, věda a výzkum, letiště1, sport a rekreace, jiné vybavení (hlavní využití podle označení plochy; na ostatních plochách veřejné vybavení), dále specifická rekreace a TI+. DU: vozovna HD, komerce. TU: odpadové hospodářství, bez ČS PHM. AU: ochranné zatravnění, poldr. WU: poldr. VE, PU a LU zpřesnění nemají.
- Veřejné vybavení plán vymezuje jako vzdělávání a výchovu, sociální služby a péči o rodinu, zdravotní služby, kulturu, náboženské účely, veřejnou správu, ochranu obyvatelstva a tělovýchovu a sport (s. 55, tabulka s. 103); obchod nezahrnuje, proto se do verdiktu obchod a služby nepočítá. Malobytový dům je bytový dům s nejvýše šesti byty a dvěma až třemi nadzemními podlažími; polyfunkční dům slouží více účelům, z nichž žádný nepřesahuje 50 % hrubé podlažní plochy (s. 101).
- Zbytkovou část ploch PU, DU, TU a WU lze po upřesnění polohy regulačním plánem nebo po realizaci hlavního využití podmíněně využít podle sousední plochy (s. 56 až 62); verdikty smi tuto výjimku nezohledňují.
- U WU plán podmíněně připouští malé vodní elektrárny a zároveň v nepřípustném využití vylučuje stavby a zařízení pro výrobu energie z obnovitelných zdrojů (s. 62); obě položky jsou převzaty tak, jak je plán uvádí.
- Zastavěnost pozemků pro rodinnou rekreaci omezují označení Z% a U%: na pozemku od 400 m² budovy do 40 m², resp. 25 m² zastavěné plochy, na menším pozemku do 10 %, resp. 6 % jeho výměry (s. 65).
- Kód AU.00 v poznámkách Přílohy č. 1 označuje podmínění architektonickou nebo urbanistickou soutěží (s. 68), nejde o typ plochy AU.

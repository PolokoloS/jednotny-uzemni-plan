# Postup práce

Paměť pro přerušení a komprimaci kontextu. Po pokynu „pokračuj“ přečíst tenhle soubor a `git log` a navázat v sekci Rozdělané. Pravidla práce jsou v `CLAUDE.md` (Postup práce).

Zadání (29. 10. 2026, přednáška): Fáze 1 pokrytí (všech 14 krajských měst, všechna sídla ORP, co nejvíc obcí), Fáze 2 zážitek na předvedení. Na konci jeden PR `prace` → `main`, odkaz na náhled, merge až na „nasaď“.

## Zpětná vazba BARTL Group (14. 12. 2026, větev `bartl`)

Zadání: 1. spolehlivost (proč se nenačítají data NGÚP, opakování dotazů a hlášky u všech zdrojů), 2. parcela ve více plochách s podílem v procentech, 3. aktuálnost zdroje v kartě (datum dat, verze plánu, odkaz na dokumentaci, u Jihočeského kraje upozornění), 4. regulativy jen průzkumem (Staré Hodějovice, ukázat výsledek před rozšířením). Smoke testy pro parcelu 308/2 ve Starých Hodějovicích a pro Liberec. Commit po každém kroku, nasazení až na „nasaď“.

Krok 5 (14. 12. 2026, větev `bartl5` nad `bartl`): regulativy v kartě pozemku (Olomouc z atributů, Vysočina z `infotext`, Staré Hodějovice z CSV i se speciálními plochami SP), jinde jen odkaz na textovou část, smoke test na 308/2 a jednu obec na Vysočině, návrh a odhad pro obce leadů bez spuštění. PR #6 (kroky 1 až 4) v době zadání ještě nebyl v `main`, krok 5 na něm staví.

- [x] Krok 1, příčina: mapová služba NGÚP chce od 2. a 3. 11. 2026 token pro celou složku `UPD` (`DUP` „Token Required“, `DUP_HLV` zrušená) a balíčky dat (ZIP) v evidenci nejdou stáhnout, jdou jen PDF. Data jednotného standardu tak veřejně dostupná nejsou. Proxy portálu NGÚP nepoužíváme (obcházela by přihlášení).
- [x] Krok 1, opakování: `jsonp` a `fetchJSON` (a dotazy WMS a WFS) zkusí výpadek sítě nebo přetížení serveru ještě dvakrát, vypršený čas jednou. Dlaždice a obrázky výkresů se při chybě načtou znovu (dva pokusy), teprve pak se hlásí výpadek. Hlášky v kartě a v oznámení říkají, který server neodpověděl ani na opakovaný dotaz, a nabízejí nový pokus.
- [x] Krok 1, NGÚP v kartě: obce s plánem v NGÚP (385, třeba Liberec) karta vysvětlí („mapová služba je od listopadu 2026 přístupná jen po přihlášení“) a ukáže náhradu z dat kraje, jinak dokumenty.
- [x] Krok 1, Liberec: město zveřejnilo 8. úplné znění (po Z22 a Z31, účinné 10. 10. 2026) i jako balíček v jednotném standardu (`docs.liberec.cz`, ZIP 1,67 GB). `scripts/js_obec.py` z něj přes HTTP Range vytáhne jen `Data/PlochyRZV_p.*` (9 MB), převede do Web Mercatoru a zapíše `data/js/563889.json` (5 886 ploch, 7,3 MB). Appka ho načte jako zdroj `jsLocal`: plochy s plným výkladem, režimy, podíly ploch na pozemku a rozluštění specifikace `Ident` (výšková hladina, Kn, Kz). Městská služba Marushka (`mapy.liberec.cz`, téma 21) má jen obrázek výkresu bez dotazu na plochu, proto soubor.
- [x] Krok 1, pokrytí: `pokryti.py --bez-ngup` znovu ověřil 385 obcí, které měly data z NGÚP (seznam `data/ngup_obce.json`): 289 má data kraje, Liberec data města, 95 nic (největší Jablonec n. N., Kadaň, Turnov, Zábřeh). Úvod, legenda pokrytí a nápověda s NGÚP za přihlášením nepočítají (modré čtverečky a seznam obcí s jednotnými daty se schovají).
- [x] Krok 1, další města s plánem dřív jen z NGÚP (průzkum `scratchpad/bartl/mesta.md`): Tábor (T-MAPY výkres + WFS ploch, po změně č. 13, aktuální), Jablonec n. N. (T-MAPY + WFS, po změně č. 8, aktuální), Chrudim (ArcGIS Online ORP, jednotný standard po změně č. 7, aktuální), Opava (služba města, bez změny č. 5 z 26. 10. 2026, poznámka v kartě) a Chomutov (ArcGIS Online města, bez změny č. 6, poznámka). Doplněn Jindřichův Hradec (T-MAPY výkres + WFS, po změnách č. 2 a 4 z 4. 11. 2026, kraj má jen stav po změně č. 3). Ostrava a Nový Jičín jsou aktuální v mozaice MSK, Jihlava a Třebíč v datech Kraje Vysočina, Litoměřice v ÚAP Ústeckého kraje. Nic aktuálního: Česká Lípa (web za ochranou proti robotům, data z roku 2015), Brandýs n. L.-St. Boleslav (chybí změny 7a a 7b), Kadaň (služba za přihlášením, jen PDF úplného znění po 12. změně, kandidát na výkres z PDF). Podíly ploch umí i WFS (T-MAPY, GeoJSON v S-JTSK).
- [x] Krok 2: karta vezme hranici parcely z katastru (RÚIAN, vrstva 5), plochy ze zdroje, který vrací tvary (vektory ArcGIS, dotazy na plochu, jednotná data v mapě), a spočítá podíl parcely v každé ploše (knihovna polygon-clipping z jsDelivr, načte se až při výběru). Vypíše plochy s procenty a m² podle výměry z katastru, přesahy pod 0,5 % vynechá. U výkresů jako obrázek (dlaždice, PDF, mozaiky) a u zdrojů s dotazem jen na bod (WMS, WFS) napíše, že podíl určit nejde. Ověřeno: Louny, parcela 3630/184: 91 % BI návrh, 9,2 % PZ návrh. Oprava: počítá se v S-JTSK (parcela i plochy ze serverů v `outSR=5514`), protože katastr a kraj převádějí do Web Mercatoru každý jinak a na malé parcele to posune hranici o metr až dva (Staré Hodějovice 308/2 vycházela 93 % B a 7 % DS, správně je 100 % B, ověřeno rastrem po 10 cm). Plochy z mapy (soubor obce, NGÚP) se porovnávají s parcelou převedenou stejně jako v appce.
- [x] Krok 3: část „Odkud to víme“ ukazuje verzi plánu (věta záznamu, název z dat nebo verze PDF), datum dat (pole data ve zdroji, jinak „zdroj datum neuvádí“), stav podle evidence NGÚP (plán, účinnost, počet změn, poslední změna) a varuje, když evidence zná novější změnu, než je verze v mapě. U zdrojů Jihočeského kraje upozorní, že krajská data nemusí obsahovat poslední změnu. Tlačítka: platná dokumentace obce v NGÚP, web obce, portál kraje. Ověřeno na parcele 308/2 ve Starých Hodějovicích (ÚAP JčK: ÚP 18. 12. 2020, evidence zná změnu z 4. 10. 2022, karta varuje).
- [x] Krok 4 (jen průzkum, čeká na ukázání): `docs/regulativy/regulativy.md` a `docs/regulativy/stare_hodejovice.csv`. Číselné regulativy jako pole má Olomouc (výška, zastavěnost, zeleň) a nově Liberec (`Ident` výšková hladina-Kn-Kz), jako text Vysočina (`infotext`), ÚAP Ústeckého kraje (`INTENZITA`, jen ORP Chomutov) a Zlín, odkazem Znojmo. Staré Hodějovice: platné úplné znění po změně č. 1 (účinné 4. 10. 2022) z registru ÚPD JčK, hodnoty pro 21 typů ploch a speciální plochy SP 01 až SP 10 se stranami a citacemi. Parcela 308/2 leží celá v BR, Z7, SP 03: zastavitelnost do 35 % a nejvýš 350 m², výška 10,5 m, podmínka kanalizace, stavby v přední polovině pozemku. Rozšíření na další obce až po ukázání výsledku.
- [x] Krok 5: sekce Regulativy v kartě pod „Co se tu typicky smí postavit“: zastavitelnost, výška, zeleň, min. výměra pozemku a další číselné podmínky, u každé strana textové části (odkaz rovnou na stránku PDF), verze plánu, „neurčuje“, co plán nestanoví, a věta, že závazné je znění územního plánu. Zdroje:
  - Staré Hodějovice, `data/regulativy/545074.json` z CSV kroku 4. Typ a zastavitelná plocha z pole `CISLO` v ÚAP JčK (`BR_Z7`), speciální plochy SP podle ploch Z (SP 03 = Z5, Z6, Z7). Stabilizované plochy `CISLO` nemají, typ plánu je v `FV_ARCH` („BR PLOCHY BYDLENÍ…“), karta k nim připíše, že může platit SP 03, 05, 07 nebo 08 (podle hlavního výkresu). Parcela 308/2: BR, Z7, SP 03, do 35 % a nejvýš 350 m², 10,5 m, kanalizace, stavby v přední polovině pozemku.
  - Olomouc, `data/regulativy/500496.json` ze `scripts/regulativy_olomouc.py` (PDF úplného znění po souboru změn X/2A): výklad hodnot z tabulky ploch (výška X/Y, zastavěnost a zeleň jako podíl, kódy SV01 až SV10, PV, Prp, E%), strany oddílu III (s. 63 až 67) a strana Přílohy č. 1 pro každou z 3 646 ploch. Surové hodnoty z dat města se při sekci Regulativy už neopakují.
  - Kraj Vysočina z pole `infotext`: odstavec „Podmínky prostorového uspořádání“ rozdělený na řádky, věty a středníky a zařazený podle slov (zastavitelnost, výška, zeleň, výměra pozemku), bez čísla strany (kraj ho nenese). Verze ze std vrstvy kraje (číslo změny, platnost), jinak stav podle evidence NGÚP.
  - Jinde sekce není, pod „Co se tu typicky smí postavit“ je odkaz na textovou část (PDF ze zdroje, jinak dokumenty obce v NGÚP).
  Smoke test: 308/2 (Z7, SP 03, 35 %, 350 m², 10,5 m, kanalizace, přední polovina pozemku) a Okříšky (koeficient zastavění 0,6, 1-2 nadzemní podlaží). Lokálně 18 z 18.
- [x] Krok 5, obce leadů: návrh a odhad v `docs/regulativy/leady.md`, nic se nevytěžuje. Čeká na rozhodnutí, který Kámen (568821 Havlíčkův Brod, 548103 Pelhřimov, 546453 Děčín) a zda začít.
- [x] Obce leadů (16. 12. 2026, „Ano, začni“, s pauzou kolem 14:40 až 15:40): regulativy 11 obcí v `data/regulativy/<kód>.json`, audit s citacemi v `docs/regulativy/obce/`, výsledky a párování v `docs/regulativy/leady.md`. Zdroj textové části: registry ÚPD krajů (JčK `twist-gp`, Vysočina `gispbox`), stažení a text po stranách `scripts/regulativy_pdf.py`. Vytěžilo pět subagentů, každou hodnotu jsem zkontroloval proti textu PDF (`scratchpad/check_reg.py`: 387 hodnot ve 12 souborech, čísla sedí, čtyři rozdíly vysvětlené). U Brtnice a Štok jsem doplnil strany podmínek konkrétních ploch, u Hodějovic výšku staveb pro podnikání v SB.
  - Karta: `regPlan` páruje i Vysočinu (typ z `KOD`, obce v jednotném standardu z `typ`, číslo plochy z `OZNACENI`, jen Z, P nebo K s číslem) a vrstvu 7 ÚAP JčK (`LABEL`, jinak kód na začátku `NAZEV_JEVU`). `kody` převádí kódy dat na kódy plánu, `plochy` nese podmínky konkrétních ploch, `navrh`/`stabilizovane` podle stavu plochy, `stavZDat: false` (Brtnice, data mají všude STAV_ID 1) ukáže obě skupiny. Typ, který soubor obce nezná, vezme na Vysočině dál text kraje.
  - Kámen = 568821 (okres Havlíčkův Brod, sousedí se Štoky a Bartoušovem v ORP Havlíčkův Brod), 16. 12. 2026 potvrzeno: bod z inzerátu leží v okrese Havlíčkův Brod.
  - Výpadek dat kraje: služba ÚAP Jihočeského kraje (`UAP_ORP`, vrstvy 18 a 19) od 16. 12. 2026 kolem 14:15 nevrací plochy pro 139 z 534 obcí kraje (počet ploch se do 15:40 nezměnil, nejde o průběžné přenahrávání). 56 z nich má vrstva 7 v jednotném standardu, kterou karta čte (Lužnice, Větřní, Litochovice a další). 83 obcí nemá nic, hlavně ORP České Budějovice včetně Starých Hodějovic; prázdná je i služba ORP pro kartu města Budějovic (`UAP_jevyA_CB_DQ_URBAN`, vrstvy 149 a 150). Karta tam píše „Plocha v datech kraje nenalezena“, týká se to i produkce. Smoke test 308/2 kvůli tomu neprojde, dokud kraj data nevrátí. Snímky obsahu služby: `scratchpad/jck_snapshot.py`, `jck_snapshots.json`.
  - Chyby evidence NGÚP: u Brtnice je jako poslední změna přiřazená změna č. 14 ÚP Chotěboř, u Škrdlovic změna č. 10 ÚP Žďáru nad Sázavou.
- [x] Před nasazením (16. 12. 2026, pokyn „Před nasazením ještě dvě drobnosti, pak PR #7 nasaď“):
  - Test 308/2 se přeskočí s hláškou o výpadku zdroje, když ÚAP JčK v bodě nevrátí žádnou plochu (vrstvy 7, 19 a 18). Jinak kontroluje jako dřív, i když zdroj neodpoví vůbec.
  - Karta u obcí s rozpracovanou změnou ukáže nahoře v sekci Regulativy větu „Obec pořizuje změnu č. X územního plánu, podmínky se můžou změnit.“ s odkazem na podklady (`porizuje` v souboru obce): Polná č. 9, Rouchovany č. 1, Brtnice č. 3, Štoky č. 4 a 5, Škrdlovice č. 2, Lužnice č. 4, Kostelní Radouň č. 3 (s poznámkou, že má zavést stavební pozemek nejméně 1 000 m²), Litochovice č. 3. Obce v JčK odkazují na konkrétní dokument, obce na Vysočině na evidenci NGÚP (změny tam jsou jako „Projednávaná dokumentace“; registr kraje `gispbox` 16. 12. odpoledne vracel chybu 500 na všechno, i na PDF textových částí).
- [x] Nasazení: PR #7 (obsahuje i PR #6) sloučený do `main` merge commitem 16. 12. 2026 na pokyn „pak PR #7 nasaď“.

## Ukázka pro investory (30. 11. 2026, větev `demo-investori`)

- Mapová služba NGÚP (`mapy.gov.cz/server/rest/services/UPD/DUP_HLV`) od nasazení nové verze portálu (2. a 3. 11. 2026) neběží („not started“) a služba `UPD/DUP` chce token. Portál NGÚP ji načítá přes vlastní proxy, tu nepoužíváme (obcházela by přihlášení).
- Appka při startu službu jedním dotazem ověří. Když neodpovídá, vynechá ji bez chybových hlášek, obce z NGÚP ukáže z dat krajů (nejsou v nich díry) a karta jinak pošle na dokumenty s poznámkou, že je služba státu mimo provoz.
- Velké blikající tlačítko „Spustit ukázku“ vpravo dole (na telefonu nad kartou) je vidět vždycky, i na odkazech s místem, a spustí prohlídku. Karta při chybě NGÚP nikdy nehlásí chybu (data kraje, jinak stav plánu a dokumenty). Netlify posílá stránku bez cache (`max-age=0, must-revalidate`), nová verze je po nasazení hned vidět.
- Ukázka při první návštěvě je v Lounech (jednotný standard v ÚAP Ústeckého kraje, nová čtvrť na západě města, přes 80 ha nových ploch pro rodinné domy). Velká blikající šipka s bublinou „Klikněte sem“ ukazuje na plochu, tlačítko prohlídky pulzuje. Příklady a prohlídka jsou taky v Lounech, smoke test místo Liberce testuje Louny.

## Hotovo

- [x] Drobnosti v `main` se `[skip netlify]`: PR #1 mergnutý, týdenní kontrola zdrojů zrušená, Postup práce v CLAUDE.md, issue #2 zavřené.
- [x] Větev `prace`, POSTUP.md, screenshoty před (`docs/screenshots/pred`).
- [x] Data: `data/obyvatele_2026.json` (ČSÚ), `scripts/pokryti.py` → `data/pokryti.json` + `docs/pokryti.md`, `scripts/stav_up.py` → `data/stav_up.json` (evidence NGÚP), `scripts/hranice.py` → `data/hranice_obci.json`.
- [x] Appka, nové typy zdrojů: `wms` (obraz nebo dlaždice, `rawCommas`, GetFeatureInfo JSON/XML/GML/HTML, `<Attribute Name>`), `tilesPerObec` (výkres po obcích v S-JTSK i Web Mercatoru), `tilecache` (OpenLayers 2 TileCache, Prostějov), dotaz na plochu přes WFS (`info.kind: "wfs"`), `skip` a `only` (vynechané nebo vyjmenované obce), `versionNote`, odkaz na legendu z `<img src>`.
- [x] Appka, karta: zdroj podle obce z `obce.json`, karta pro obce bez dat (má/nemá platný ÚP podle NGÚP, odkazy), karta při výpadku zdroje (Zkusit znovu), koordinační výkres pojmenovaný.
- [x] KHK: Hradec Králové (ÚP 2026), Jičín, T-MAPY 22 obcí (Trutnov, Dvůr Králové, ORP Trutnov), bezešvá WMS kraje u 297 obcí s aktuální verzí. Ověřeno kliknutím (HK, Jičín, Trutnov, Dvůr Králové, Náchod, Albrechtice).
- [x] Pardubický kraj: Pardubice (nový ÚP od 1. 8. 2026), Marushka ORP Svitavy a Polička (47), GObec ORP Vysoké Mýto a Žamberk (61, Žamberk jen koordinační výkresy), ORP Chrudim vektory s typem plochy (56), krajská bezešvá mapa (259, verze neznámá, poznámka v kartě). Ověřeno kliknutím (8 míst).
- [x] JMK: T-MAPY Hodonín, Kyjov, Mikulov, Veselí (69), GObec (65), ArcGIS Online Hustopeče (26), ÚAP Pohořelice a Znojmo (68), vše jen obce s ověřeně aktuální verzí.
- [x] Fáze 2 rozpracovaná: mapa pokrytí (`#pokryti=1`), QR kód na mobil, porovnání dnes a podle plánu, prohlídka v 7 krocích, nový úvod s příklady.
- [x] Olomoucký a Zlínský kraj v konfiguraci: Prostějov, Přerov, Jeseník, Mohelnice, T-MAPY ORP Šumperk, Zábřeh, Hranice (s WFS typem plochy), Vsetín, Val. Meziříčí, Uh. Hradiště, Uh. Brod, JÚAP mozaika Zlínského kraje (306 obcí).

- [x] Výkresy z PDF (`scripts/vykresy.py`): 39 měst, 99 MB dlaždic (limit 100 MB). Okresní města Znojmo, Břeclav, Vyškov, Blansko, Rychnov n. K., Semily, sídla ORP a další města z průzkumu děr. Umí ZIP, 1:10 000, GeoPDF, víc listů po k.ú. (Tišnov), nápovědu otočení (Vyškov 47°), robustní zpřesnění, kontrolu pokrytí obce. Ověřeno kliknutím (všech 39) a obraz proti katastru.
- [x] Služby z průzkumu děr: Liberecký kraj (Marushka ORP Liberec, T-MAPY Jilemnice a Jablonec, GEPRO Tanvald, Smržovka, Desná, Pěnčín), Středočeský (GObec, GEPRO), Jihočeský (DMVS_upd: Vodňany, Dačice, Soběslav, Veselí n. L., Nové Hrady), KHK (GObec Týniště), Ústecký (vektory ÚAP pro Louny, Jílové, Benešov n. P. s plným výkladem, GObec Peruc). Ověřeno kliknutím (29 míst), Jablonné a Chrastava porovnané s PDF úplného znění.
- [x] Pokrytí 30. 10.: v mapě 4 600 obcí z 6 258 (89 % obyvatel), NGÚP 385, PDF 39, bez dat 1 658. Sídla ORP 203 z 206, okresní města všechna kromě Teplic.
- [x] Opravy z revize subagentem: přelety (skok místo dlouhé animace, víc souběžných dlaždic), odkaz z počítače na telefonu, štítky ve vyhledávání podle obce.json, výběr obce zavře kartu, spodní karta (křížek, tažení), legenda zavřená na nízké obrazovce, předěl porovnání ve viditelné části, prohlídka (legenda u mapy pokrytí, krok s obcí bez plánu, QR v panelu, Esc), nápověda podle vybrané obce, vrstvy krajů jen na jejich území, hlídání zaseknutého serveru, výpadek NGÚP bez nekonečného načítání, legenda radonu, přírody a záplav, texty (syrové názvy, zdroj plochy, vnořené závorky, „Obec X nemá“), čísla pokrytí rovnou ve stránce.

- [x] Screenshoty po (`docs/screenshots/po`), smoke test lokálně 16/16, push, PR #3 `prace` → `main` (https://github.com/PolokoloS/jednotny-uzemni-plan/pull/3).

## Rozdělané


- Čeká se na pokyn „nasaď“: pak merge PR #3 do `main` (nasazení na https://venerable-custard-504746.netlify.app). Náhled: https://deploy-preview-3--venerable-custard-504746.netlify.app (za přihlášením týmu Netlify).

## Další kroky

1. Merge PR #3 až na „nasaď“, pak ověřit produkční web.
2. Případně dál: Jihočeský kraj po obcích přes registr DMVS_upd, ORP Děčín (T-MAPY, asi 30 obcí), další města z PDF nad rámec limitu 100 MB.

## Rozhodnutí

- Smoke test jen s místy, která projdou z GitHubu (STČ a MSK z ciziny neodpovídají).
- Pokrytí se ověřuje u každé obce zvlášť dotazem na bod hlavní části obce. Obec, kterou mozaika nemá, dostane kartu se stavem plánu.
- Stav plánu bere appka z předpočítaného `obce.json` (API NGÚP nemá CORS). NGÚP se u některých měst zpožďuje (Ústí n. O., Hranice, Val. Meziříčí), karta proto uvádí datum evidence.
- Bezešvá WMS KHK: portál kraje je oficiálně v odstávce (503), mapové služby odpovídají bez přihlášení. Jen obce s aktuální verzí, dlaždicově v JPEG (PNG 5× pomalejší).
- Krajské mozaiky s neznámou verzí (Pardubický kraj, JÚAP Zlínský kraj) zapojené s poznámkou v kartě; ověřeně zastaralé obce vynechané. U ORP služeb jen obce s ověřeně aktuální verzí.
- Koordinační výkresy (Žamberk, Kyjov, Hranice ORP) jen tam, kde hlavní výkres není; karta to říká.
- Vynechané: Olomoucký kraj (WMTS za zveřejněným heslem, interní proxy portálu), Židlochovice (vrstvy po obcích nejasné), Břeclav, Kuřim, Čebín (zastaralé), Litomyšl ORP (verze neznámá, místo ní krajská mozaika), Malá Vrbka a Nová Lhota (potřebují více vrstev změn).

- Limit 100 MB dlaždic beru jako strop: Klášterec n. O. (vlícovaný, 3,1 MB) vyřazený, protože by součet přetáhl na 102 MB. Pořadí: okresní města, sídla ORP, pak ostatní města podle počtu obyvatel.
- Výkres z PDF jen z úplného znění (nebo změny řešící celé území, Rychnov n. K. s poznámkou v kartě). Teplice a Ostrov úplné znění nemají, Železný Brod nesedí na katastr (7,4 m), Zlaté Hory mají na webu jen výkres z roku 2013 bez dvou změn.
- Přijetí výkresu: odchylka ≤ 5 m v ≥ 4 oknech, ≤ 20 % vyřazených oken a výkres pokrývá ≥ 97 % území obce (IoU masky je jen hrubá kontrola, bledé barvy ji podhodnocují).
- Žacléř vyřazený: evidence má jen změnu č. 2 starého ÚPM z roku 2013 a nový plán se pořizuje, plán před rokem 2007 bez úpravy skončil koncem roku 2022.
- Šlapanice s poznámkou v kartě (rozsudky o zrušení části plánu a stavební uzávěra).
- Hořice: NGÚP má jen hranici řešeného území bez ploch, karta proto bere výkres z PDF.

## Co beze mě nejde

- Deploy Preview na Netlify je za přihlášením týmu („This site is private“). Náhled proto ověřím lokálně a v CI, odkaz pošlu.

## Zjištění

- Pokrytí 29. 10. večer: NGÚP 381, města 12, kraj s typem 1 104, výkres 3 033, PDF 1, nic 1 727 (z 6 258). V mapě 4 531 obcí.
- Hradec Králové: nový ÚP od 13. 3. 2026 (`thematic_up/hv2026`). Pardubice: nový ÚP od 1. 8. 2026 (Marushka téma 554), NGÚP ho zatím vede jako projednávaný.

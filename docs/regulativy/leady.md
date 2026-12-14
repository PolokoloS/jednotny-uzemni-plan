# Regulativy pro obce leadů: návrh a odhad

Stav k 14. 12. 2026. Jde jen o návrh, nic se zatím nevytěžuje. Podklady jsem ověřil dotazy na data Kraje Vysočina (`UPD_Hlavni_vykres_vse`, vrstva 7, pole `infotext`), na registr ÚPD Jihočeského kraje a na evidenci NGÚP (snímek z 29. 10. 2026 v `dist/obce.json`).

## Co karta ukáže už teď

Vysočina: od kroku 5 karta čte podmínky prostorového uspořádání z textu podmínek plochy v datech kraje. Čísla stran ani obecná pravidla obce v nich nejsou.

Jižní Čechy: data kraje (ÚAP) regulativy nenesou, karta ukáže jen odkaz na textovou část.

| Obec (kód, okres) | Plán podle evidence NGÚP | Plochy bydlení v textu kraje | Karta dnes |
|---|---|---|---|
| Polná (587711, Jihlava) | ÚP 2. 10. 2014, 8 změn, poslední 15. 5. 2026 | BH, BI, SC, SM, SV: zastavitelnost nových pozemků, výška (BH a SM 15 m, BI 2 NP + podkroví) | regulativy bez stran |
| Rouchovany (591629, Třebíč) | ÚP 29. 12. 2018, bez změn | SV: 1 až 2 NP + podkroví, koeficient zastavění, vsakování; BH: 1 až 3 NP + podkroví | regulativy bez stran |
| Brtnice (586943, Jihlava) | ÚP 9. 11. 2010, 3 změny, poslední 7. 7. 2025 | BR, BD, SC, SV: jen výška (SV 2 NP + podkroví). Zastavitelné plochy BR2, BR3 a další mají v textu max. 2 NP + podkroví, v datech ale nemají číslo, takže je k pozemku nepřiřadím | obecná výška |
| Štoky (569593, Havlíčkův Brod) | ÚP 6. 1. 2015, 4 změny, poslední 8. 7. 2026 | BH, BI, BV, SM, SV: výška podle okolní zástavby s horní mezí (např. do 3 NP + podkroví) | výška. Data kraje jsou platná od 16. 10. 2025, změna z 8. 7. 2026 v nich nejspíš chybí |
| Kámen (568821, Havlíčkův Brod) | ÚP 27. 6. 2008, 3 změny, poslední 8. 4. 2024 | SV: nová zástavba na okraji obce jednopodlažní, BH nic | skoro nic |
| Škrdlovice (596876, Žďár nad Sázavou) | ÚP 5. 8. 2020, 2 změny, poslední 25. 11. 2025 | SC, SV bez číselných podmínek | jen odkaz |
| Bartoušov (548260, Havlíčkův Brod) | ÚP 23. 11. 2012, 2 změny, poslední 16. 6. 2020 | podmínky prostorového uspořádání v textu nejsou | jen odkaz |
| Kámen (548103, Pelhřimov) | ÚP 6. 10. 2015, 1 změna, 7. 6. 2024 | podmínky prostorového uspořádání v textu nejsou | jen odkaz |
| Lužnice (508501, Jindřichův Hradec) | ÚP 19. 11. 2011, 3 změny, poslední 31. 10. 2023 | data kraje regulativy nenesou | jen odkaz |
| Kostelní Radouň (509108, Jindřichův Hradec) | ÚP 28. 10. 2010, 2 změny, poslední 29. 12. 2021 | nenesou | jen odkaz |
| Větřní (545830, Český Krumlov) | ÚP 21. 10. 2009, 3 změny, poslední 30. 3. 2023. Registr kraje má úplné znění po změně č. 4, účinné 3. 4. 2024 | nenesou | jen odkaz |
| Litochovice (551341, Strakonice) | ÚP 24. 11. 2010, 2 změny, poslední 7. 12. 2024 | nenesou | jen odkaz |

Obce Kámen jsou v Česku tři: 568821 v okrese Havlíčkův Brod (sousedí se Štoky a Bartoušovem), 548103 v okrese Pelhřimov a 546453 v okrese Děčín. Nevím, o kterou jde.

## Návrh postupu

Stejně jako u Starých Hodějovic. Z PDF úplného znění textové části se pro každý typ plochy vytáhne zastavitelnost, výška, zeleň, minimální výměra a další číselné podmínky se stranou. K tomu podmínky jednotlivých zastavitelných ploch a obecná pravidla obce. Všechno se zapíše do `data/regulativy/<kód>.json`. Karta pak ukáže hodnoty se stranami a verzí. Text kraje zůstane jen tam, kde soubor není.

1. **Zdroj a verze.**
   - Jižní Čechy: registr ÚPD kraje má úplná znění. Lužnice po změně č. 3 (1,4 MB), Kostelní Radouň po změnách č. 1 a 2 (0,4 MB), Větřní po změně č. 4 (0,5 MB), Litochovice po změně č. 2 (0,2 MB). U Lužnice, Kostelní Radouně a Litochovic registr navíc eviduje další změnu (č. 4, 3 a 3) bez data účinnosti. Je potřeba ověřit, jestli už platí a co mění.
   - Vysočina: úplná znění na portálu kraje (`pupo.kr-vysocina.cz`) nebo v NGÚP.
   - U Štok ověřit změnu z 8. 7. 2026.
2. **Pomocný skript `scripts/regulativy_pdf.py`**, napíše se jednou. Stáhne PDF a vypíše text po stranách s tištěnými čísly stran. Najde nadpisy typů ploch a zastavitelných ploch a navrhne hodnoty do JSON (zastavitelnost, KZP, výška, NP, výměra, zeleň). U Vysočiny navíc najde v PDF věty z `infotext` a doplní k nim stranu.
3. **Ruční kontrola** každé hodnoty proti PDF, s citacemi jako u Hodějovic.
4. **Párování s mapou.**
   - Jižní Čechy přes `CISLO` (`BR_Z7`) a `FV_ARCH`, to už karta umí.
   - Vysočina přes kód typu (`KOD`, ve std vrstvě `typ`). Číslo zastavitelné plochy (`OZNACENI`) mají data jen u některých obcí, třeba ve Škrdlovicích. Kde chybí (Brtnice), karta vypíše podmínky zastavitelných ploch jako seznam „v plochách BR2, BR3 platí…“. Úprava karty je v odhadu.
5. **Smoke test** na jednu parcelu v obci, kde to jde, a zápis do POSTUP.md.

## Odhad

| Část | Obce | Čas |
|---|---|---|
| Pomocný skript (PDF na návrh JSON, strany k textu kraje) a úprava karty pro Vysočinu | jednou | 3 až 4 h |
| Jižní Čechy, data kraje nic nenesou | Lužnice, Kostelní Radouň, Větřní, Litochovice | 1 až 1,5 h na obec, 4 až 6 h |
| Vysočina, v textu kraje skoro nic | Škrdlovice, Bartoušov, Kámen | 1 až 1,5 h na obec, 3 až 4,5 h |
| Vysočina s textem kraje: strany, zastavitelné plochy, obecná pravidla | Polná, Rouchovany, Brtnice, Štoky | 0,5 až 1 h na obec, 2 až 4 h |
| Testy a dokumentace | | 1 h |
| **Celkem** | 11 obcí | **13 až 19,5 h**, zhruba 2 až 2,5 pracovního dne |

Doporučené pořadí: nejdřív sedm obcí, kde karta dnes nic neukáže (čtyři jihočeské, Škrdlovice, Bartoušov, Kámen). To je asi 10 až 14 h včetně skriptu. Strany a podrobnosti pro Polnou, Rouchovany, Brtnici a Štoky pak dalších 3 až 5 h.

Rizika, která můžou odhad zvednout:
- PDF je sken místo textu. Podle velikosti souborů (0,2 až 1,4 MB) jde spíš o text.
- Změna, která ještě nemá úplné znění. Pak je potřeba skládat text změny s původním plánem, asi +1 h na obec.
- Plán bez číselných podmínek. Karta pak poctivě napíše „neurčuje“.

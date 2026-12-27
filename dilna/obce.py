P = 'https://www.mestonachod.cz/urad/vystavba/up-obci/prilohy/'
W = 'https://www.mestonachod.cz/mesto-urad/urad/vystavba/uzemni-planovani/uzemni-plany-obce/detail/?id='
# kod, nazev, pdf hlavniho vykresu, verze, id stranky
SEZNAM = [
    (573884, 'Bezděkov nad Metují', '5_1481982747.pdf', 'Územní plán Bezděkov nad Metují, účinný od 23. 2. 2019', 5),
    (573931, 'Brzice', '7_7891983254.pdf', 'Územní plán Brzice, účinný od 17. 8. 2023', 7),
    (573973, 'Česká Čermná', '11_8521410117.pdf', 'Územní plán Česká Čermná, účinný od 12. 7. 2024', 11),
    (573981, 'Česká Metuje', '12_38514104619.pdf', 'Územní plán Česká Metuje, účinný od 26. 11. 2011', 12),
    (574066, 'Horní Radechová', '15_896105140.pdf', 'Územní plán Horní Radechová, úplné znění po změnách č. 1 a 2 (účinné od 16. 7. 2020)', 15),
    (573388, 'Litoboř', '19_15810172227.pdf', 'Územní plán Litoboř, úplné znění po změně č. 1 (účinné od 17. 8. 2023)', 19),
    (574210, 'Machov', '21_946189450.pdf', 'Územní plán Machov, úplné znění po změnách č. 1 až 3 (účinné od 9. 7. 2024)', 21),
    (574236, 'Mezilečí', '22_33610133149.pdf', 'Územní plán Mezilečí, účinný od 1. 7. 2023', 22),
    (574422, 'Slatina nad Úpou', '26_4410161018.pdf', 'Územní plán Slatina nad Úpou, účinný od 1. 6. 2020', 26),
    (574465, 'Stárkov', '27_3864154332.pdf', 'Územní plán Stárkov, účinný od 31. 3. 2020', 27),
    (574481, 'Studnice', '28_99410161532.pdf', 'Územní plán Studnice, účinný od 4. 1. 2016', 28),
    (574562, 'Velká Jesenice', '30_6422153718.pdf', 'Územní plán Velká Jesenice, úplné znění po změně č. 1 (účinné od 23. 11. 2023)', 30),
    (574635, 'Vysoká Srbská', '34_56322163047.pdf', 'Územní plán Vysoká Srbská, úplné znění po změně č. 1 (účinné od 1. 4. 2022)', 34),
    (574651, 'Zábrodí', '36_23622164525.pdf', 'Územní plán Zábrodí, právní stav po změně č. 1 (účinné od 6. 7. 2022)', 36),
]
ZDROJE = [{'obec': k, 'nazev': n, 'pdf': P + f, 'verze': v, 'web': W + str(i), 'zoom': 17} for k, n, f, v, i in SEZNAM]

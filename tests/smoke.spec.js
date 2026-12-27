// Kontrola, že se aplikace načte bez chyb a karta místa funguje u každého typu zdroje.
// Hodnoty jsou z živých dat. Když se plán obce změní, upravte očekávaný text.
const { test, expect } = require('@playwright/test');
const fs = require('fs'), path = require('path');

// ÚAP Jihočeského kraje: vrstvy, ze kterých karta bere plochu (jednotný standard, návrh, stav), a záložní vrstva ploch změn
const JCK = 'https://gis.kraj-jihocesky.cz/gis/rest/services/UP/UAP_ORP/MapServer';
const JCK_ZMENY = 'https://gis.kraj-jihocesky.cz/gis/rest/services/UP/UAP_01_urban/MapServer/6';
const UK = 'https://ags.kr-ustecky.cz/arcgis/rest/services/UAP/uap_projekt/MapServer/4';

const PLACES = [
  // NGÚP od listopadu 2026 bez přihlášení neodpovídá, ukázka jednotného standardu je proto z dat kraje
  // server Ústeckého kraje z GitHubu občas neodpovídá (26. 12. 2026): karta pak má ukázat uložený výsledek (zaloha: true)
  { name: 'Louny, jednotný standard v datech kraje', hash: 'mapa=16.30/50.35320/13.78455&bod=50.353199,13.784554', title: /Rodinné domy/,
    zdroj: { nazev: 'ÚAP Ústeckého kraje', vrstvy: [UK], zaloha: true },
    text: [/Parcela zasahuje do 2 ploch/, /Park PZ, návrh/] },
  { name: 'Jihlava, data Kraje Vysočina', hash: 'mapa=15.40/49.39610/15.59110&bod=49.396100,15.591100', title: /Centrum města/ },
  // regulativy z textu podmínek plochy v datech Kraje Vysočina (bez čísla strany)
  { name: 'Okříšky, krajský jednotný standard', hash: 'mapa=15.30/49.24530/15.76970&bod=49.245300,15.769700', title: /Venkovské bydlení/,
    text: [/Regulativy/, /koeficient zastavění/, /maximálně 0,6/, /1-2 nadzemní podlaží/, /stranu textové části kraj neuvádí/] },
  // regulativy obce leadu z textové části (data/regulativy/587711.json), typ z jednotného standardu kraje, podmínky ploch Z jen u návrhové plochy,
  // věta o rozpracované změně č. 9 s odkazem na evidenci NGÚP, co se smí a využití plochy podle textové části
  { name: 'Polná, regulativy se stranami', hash: 'mapa=17.00/49.49426/15.71741&bod=49.494264,15.717412', title: /Rodinné domy/,
    text: [/Regulativy/, /Plocha BI/, /nejvýš 30 % u nových pozemků/, /nejvýš 2 nadzemní podlaží a podkroví/, /Z\.4-hr/, /po změně č\. 7/,
      /Obec pořizuje změnu č\. 9 územního plánu, podmínky se můžou změnit/, /Podklady v evidenci NGÚP/,
      /Co se tu smí podle územního plánu/, /Využití plochy BI/, /bytové domy jen v kompaktním městském území/] },
  // jednotný standard v ÚAP Jihočeského kraje (vrstva 7), typ jen v názvu plochy („BV - bydlení venkovské“), regulativy z data/regulativy/508501.json
  { name: 'Lužnice, regulativy z vrstvy 7 Jihočeského kraje', hash: 'mapa=17.00/49.06354/14.75130&bod=49.063543,14.751298', title: /Venkovské bydlení/,
    text: [/Regulativy/, /Plocha BV/, /v zastavitelných plochách Z\.1 až Z\.11 nejvýš 35 %/, /nejméně 1 000 m²/, /Z\.5 a Z\.7 jen pro jeden rodinný dům/,
      /Obec pořizuje změnu č\. 4/, /Zpráva o uplatňování se zadáním změny/,
      /Co se tu smí podle územního plánu/, /Využití plochy BV/, /obchod a služby do 250 m² hrubé podlažní plochy/] },
  // tamtéž, kód plánu v LABEL „s-PLOCHY_SV_n“ převádí `kody` v data/regulativy/551341.json; návrhová plocha ukáže i podmínku zastavitelných ploch
  { name: 'Litochovice, regulativy návrhové plochy', hash: 'mapa=17.00/49.16085/13.93995&bod=49.160850,13.939950', title: /Vesnická zástavba/,
    text: [/Regulativy/, /Plocha SV/, /v zastavitelných plochách nejvýš 40 %/, /veřejné prostranství nejméně 1 000 m²/, /po změně č\. 2/, /Obec pořizuje změnu č\. 3/,
      /Co se tu smí podle územního plánu/, /drobná nerušící výroba/] },
  // stejný typ v hlavičce i v Plochách na pozemku: Brtnice BR „Bydlení v rodinných domech“ (dřív v plochách BX), Škrdlovice SV podle legendy
  // plánu („Plochy smíšené obytné – venkovské“, data kraje mají v názvu jen „PLOCHY SMÍŠENÉ OBYTNÉ“)
  { name: 'Brtnice, rodinné domy v hlavičce i v plochách', hash: 'mapa=17.00/49.30810/15.66715&bod=49.308099,15.667152', title: /Rodinné domy/,
    text: [/Parcela 1744\/128/, /Celá parcela leží v jedné ploše/, /Rodinné domy BR\s*100\s%/] },
  { name: 'Škrdlovice, typ podle legendy plánu', hash: 'mapa=17.00/49.63147/15.92703&bod=49.631470,15.927030', title: /Vesnická zástavba/,
    text: [/Celá parcela leží v jedné ploše/, /Vesnická zástavba SV, návrh\s*100\s%/] },
  // bod z inzerátu 17 cm od hranice silniční parcely: server kraje vrátí sousední plochu BR, karta zjistí plochu znovu uvnitř parcely (sjednotPlochu)
  { name: 'Brtnice, bod na hranici parcely', hash: 'mapa=17.00/49.34548/15.69767&bod=49.345480,15.697670', title: /Veřejné prostranství/,
    text: [/Parcela 607\/56/, /Celá parcela leží v jedné ploše/, /Veřejné prostranství PD\s*100\s%/] },
  // bod u hranice: server kraje ho převede do ulice (PU), katastr do budovy st. 143/2. Karta ukáže plochu parcely v hlavičce i v plochách.
  { name: 'Písek, ÚAP Jihočeského kraje', hash: 'mapa=15.40/49.30900/14.14700&bod=49.309000,14.147000', title: /Občanské vybavení/,
    text: [/Parcela st\. 143\/2/, /Celá parcela leží v jedné ploše/, /Občanské vybavení OU\s*100\s%/] },
  { name: 'Plzeň, data města', hash: 'mapa=15.20/49.74750/13.37760&bod=49.747500,13.377600', title: /Městská obytná/ },
  // využití plochy podle typu z předpony kódu plochy (PU.xx), data/regulativy/500496.json
  { name: 'Olomouc, data města', hash: 'mapa=15.20/49.59380/17.25090&bod=49.593800,17.250900', title: /Veřejné prostranství/,
    text: [/Co se tu smí podle územního plánu/, /Využití plochy PU/, /jen pozemky tržišť/] },
  { name: 'Zlín, vektory města', hash: 'mapa=15.20/49.22650/17.66670&bod=49.226500,17.666700', title: /Veřejné prostranství/ },
  { name: 'Brno, výkres města', hash: 'mapa=15.00/49.19510/16.60800&bod=49.195100,16.608000', title: /Výkres územního plánu/ },
  { name: 'Praha, Metropolitní plán', hash: 'mapa=15.00/50.08750/14.42050&bod=50.087500,14.420500', title: /Výkres územního plánu/ },
  { name: 'Hradec Králové, nový plán města', hash: 'mapa=16.20/50.20918/15.83272&bod=50.209180,15.832720', title: /Výkres územního plánu/ },
  { name: 'Slatiňany, plochy ORP Chrudim', hash: 'mapa=17.00/49.92130/15.81370&bod=49.921300,15.813700', title: /Městská zástavba/ },
  { name: 'Ústí nad Orlicí, výkres z PDF', hash: 'mapa=17.00/49.97390/16.39360&bod=49.973900,16.393600', title: /Výkres územního plánu z PDF/ },
  { name: 'Vyškov, výkres z PDF na otočeném listu', hash: 'mapa=17.00/49.27750/16.99900&bod=49.277500,16.999000', title: /Výkres územního plánu z PDF/ },
  // obec bez vytěžených regulativů: typ plochy a podíly z výkresu v PDF (data/js/574546.json), co se tu smí podle obecného výkladu typu
  { name: 'Kramolna, plochy z výkresu v PDF', hash: 'mapa=17.00/50.42102/16.13633&bod=50.421023,16.136334', title: /Rodinné domy/,
    text: [/Parcela 13\/1/, /Celá parcela leží v jedné ploše/, /Rodinné domy BI\s*100\s%/, /Co se tu typicky smí postavit/, /přečetli z hlavního výkresu/,
      /úplné znění po změnách č\. 1 a 2 \(účinné od 11\. 6\. 2026\)/] },
  { name: 'Blatec, obec bez plánu v mapě', hash: 'mapa=16.00/49.52834/17.23857&bod=49.528340,17.238570', title: /jen v dokumentech/ },
  // parcela celá v ploše bydlení (silnice zasahuje jen 0,08 %, pod hranicí půl procenta), data Jihočeského kraje bez poslední změny plánu.
  // Při výpadku vrstev 18 a 19 (od 16. 12. 2026) přijde plocha z vrstvy ploch změn (UAP_01_urban/6, „plochy bydlení- rodinné domy“).
  // Když kraj v bodě nevrátí žádnou plochu, test se přeskočí. Uložený výsledek karty kontroluje test níž.
  // typ z popisu plochy (FV_ARCH nebo POZN_OST „plochy bydlení- rodinné domy“, kód B je jen bydlení všeobecné), v hlavičce i v plochách
  { name: 'Staré Hodějovice, parcela 308/2', hash: 'mapa=17.00/48.95294/14.52042&bod=48.952940,14.520420', title: /Rodinné domy/,
    zdroj: { nazev: 'ÚAP Jihočeského kraje', vrstvy: [JCK + '/7', JCK + '/19', JCK + '/18', JCK_ZMENY] },
    text: [/Parcela 308\/2/, /Celá parcela leží v jedné ploše/, /Rodinné domy B, návrh\s*100\s%/,
      // platná verze z registru územních plánů kraje (data/upd_jck.json), data kraje jsou ke starší verzi
      /Platný plán/, /Územní plán Staré Hodějovice, úplné znění po změně č\. 1, účinné od 4\. 10\. 2022/, /Podle registru kraje platí změna účinná od 4\. 10\. 2022/,
      // co se tu smí podle podmínek využití plochy BR v textové části (data/regulativy/545074.json, vyuziti a smi)
      /Co se tu smí podle územního plánu/, /Rodinný dům\s*Ano\s*hlavní využití: rodinné domy individuální a dvojdomy/, /Bytový dům\s*Ne/, /Chata\s*Ne/,
      /Obchod, služby\s*Za podmínek/, /Dílna, výroba\s*Za podmínek/, /Využití plochy BR/, /Nepřípustné/, /bytové domy a řadové rodinné domy/,
      // regulativy z textové části úplného znění: plocha Z7 ve speciální ploše SP 03
      /Regulativy/, /zastavitelná plocha Z7/, /speciální plocha SP 03/, /do 35 %, nejvýš 350 m²/, /nejvýš 10,5 m/, /veřejnou kanalizaci/, /přední polovině pozemku/] },
  // parcela ve třech plochách (ORP České Budějovice), podíly z ploch kraje: při výpadku vrstev 18 a 19 z vrstvy ploch změn
  { name: 'Hosín, parcela ve více plochách', hash: 'mapa=17.00/49.035895/14.473186&bod=49.035895,14.473186', title: /Veřejné prostranství/,
    zdroj: { nazev: 'ÚAP Jihočeského kraje', vrstvy: [JCK + '/7', JCK + '/19', JCK + '/18', JCK_ZMENY] },
    text: [/Parcela 359\/1/, /Parcela zasahuje do [2-9] ploch/] },
  // plán z NGÚP (od 11/2026 za přihlášením) náhradou z dat v jednotném standardu od města (data/js), s podíly ploch a regulativy
  { name: 'Liberec, jednotný standard od města', hash: 'mapa=16.30/50.74900/15.08640&bod=50.749004,15.090024', title: /Bydlení/,
    text: [/Plochy na pozemku/, /Výšková hladina/, /Z22 a Z31/, /Platná dokumentace obce/] }
];

// Kolik ploch zdroj v bodě místa vrátí. null, když neodpoví nebo vrátí chybu: test pak kontroluje jako dřív.
async function plochyVBode(request, p) {
  const [, lat, lon] = /bod=([\d.]+),([\d.]+)/.exec(p.hash);
  let n = 0;
  for (const u of p.zdroj.vrstvy) {
    try {
      const r = await request.get(`${u}/query?geometry=${lon},${lat}&geometryType=esriGeometryPoint&inSR=4326&spatialRel=esriSpatialRelIntersects&returnCountOnly=true&f=json`, { timeout: 30000 });
      const j = r.ok() ? await r.json() : null;
      if (!j || typeof j.count !== 'number') return null;
      n += j.count;
    } catch (e) {
      return null;
    }
  }
  return n;
}

for (const p of PLACES) {
  test(p.name, async ({ page, request }) => {
    const ploch = p.zdroj ? await plochyVBode(request, p) : undefined;     // null = zdroj neodpovídá ani přímo testu
    if (ploch === 0) {
      const msg = `Výpadek zdroje: ${p.zdroj.nazev} v místě testu nevrací žádnou plochu, test se přeskočil.`;
      console.log(`${p.name}: ${msg}`);
      test.skip(true, msg);
    }
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto('/#' + p.hash);
    await expect(page.locator('#card .tb-title')).toHaveText(p.title, { timeout: 90000 });
    for (const t of p.text || []) await expect(page.locator('#card')).toContainText(t, { timeout: 60000 });
    // živá data, ne uložený výsledek karty (data/zaloha_karet.json), který by výpadek zdroje zakryl;
    // u míst se zaloha: true smí být uložený výsledek vidět, jen když zdroj opravdu neodpovídá
    const pruh = page.locator('#card .zaloha-strip');
    if (ploch === null && p.zdroj.zaloha && await pruh.count()) {
      await expect(pruh).toContainText('Zdroj kraje je teď nedostupný');
      console.log(`${p.name}: Výpadek zdroje: ${p.zdroj.nazev} neodpovídá, karta ukázala uložený výsledek.`);
    } else await expect(pruh).toHaveCount(0);
    expect(errors, 'chyby v konzoli').toEqual([]);
  });
}

// Pojistka proti výpadku zdroje kraje (data/zaloha_karet.json): bod z inzerátu na parcele 308/2 s nedostupnou ÚAP Jihočeského kraje
// ukáže uložený výsledek karty z průzkumu 14. 12. 2026. Server kraje se zablokuje v prohlížeči, test na jeho stavu nezávisí.
const PRAZDNA_ODPOVED = route => {
  const u = new URL(route.request().url()), cb = u.searchParams.get('callback');
  if (!u.pathname.endsWith('/query')) return route.abort();       // dlaždice výkresu
  return route.fulfill(cb ? { contentType: 'text/javascript', body: `${cb}({"features":[]});` } : { contentType: 'application/json', body: '{"features":[]}' });
};
for (const [jak, odpoved] of [['neodpovídá', route => route.abort()], ['vrací prázdný výsledek', PRAZDNA_ODPOVED]]) {
  test(`Staré Hodějovice 308/2, zdroj kraje ${jak}: uložený výsledek karty`, async ({ page }) => {
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.route(/^https:\/\/gis\.kraj-jihocesky\.cz\//, odpoved);
    await page.goto('/#mapa=17.00/48.95290/14.52052&bod=48.952904,14.520519');
    const card = page.locator('#card');
    await expect(card.locator('.zaloha-strip')).toContainText('Zdroj kraje je teď nedostupný, údaje jsou ke dni 14. 12. 2026.', { timeout: 90000 });
    await expect(card.locator('.tb-title')).toHaveText(/Rodinné domy/);
    for (const t of [/Parcela 308\/2/, /BR_Z7/, /Celá parcela leží v jedné ploše/, /Rodinné domy B, návrh\s*100\s%/, /Uložený výsledek karty ke dni 14\. 12\. 2026/,
      /účinnost- 18\.12\.2020/, /Údaje ke dni\s*14\. 12\. 2026, uložený výsledek karty/,
      // typ BR, plocha Z7 a speciální plocha SP 03 s regulativy z data/regulativy/545074.json
      /Rodinný dům\s*Ano/, /Obchod, služby\s*Za podmínek/, /Plocha BR/, /zastavitelná plocha Z7/, /speciální plocha SP 03/, /do 35 %, nejvýš 350 m²/, /nejvýš 10,5 m/]) await expect(card).toContainText(t, { timeout: 30000 });
    expect(errors, 'chyby v konzoli').toEqual([]);
  });
}

// Přísné verdikty (docs/regulativy/regulativy.md, Krok 6): „Ano“ jen tam, kde důvod nemá limit ani podmínku. Bez prohlížeče, čte data.
test('verdikty Ano bez limitu a podmínky v důvodu', () => {
  const dir = path.join(__dirname, '..', 'data', 'regulativy'), spatne = [];
  const limit = /\d\s?m²|\bNP\b|\bpodlaž|podmíněn|pokud|\bjen (do|v|ve|při|když|stávající|místní|lokální|slučiteln|podmíněně)/i;
  let ano = 0;
  for (const f of fs.readdirSync(dir)) {
    const D = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
    for (const [k, t] of Object.entries(D.typy || {})) for (const [v, why] of t.smi || []) {
      if (v === 2) ano++;
      if (v === 2 && limit.test(why)) spatne.push(`${f} ${k}: ${why}`);
    }
  }
  expect(spatne).toEqual([]);
  expect(ano).toBeGreaterThan(80);
});

test('mapa pokrytí', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('/#pokryti=1');
  await expect(page.locator('#legendTitle')).toHaveText('Pokrytí obcí', { timeout: 30000 });
  await expect(page.locator('#legendBody')).toContainText('Data kraje', { timeout: 30000 });
  expect(errors, 'chyby v konzoli').toEqual([]);
});

test('úvod a hledání', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('/');
  await expect(page.locator('#covN')).not.toHaveText('', { timeout: 30000 });
  await page.locator('#q').fill('Jihlava');
  await expect(page.locator('#results button').first()).toBeVisible({ timeout: 30000 });
  expect(errors, 'chyby v konzoli').toEqual([]);
});

// První návštěva, příklady a prohlídka jsou v Náchodě a ukazují jen místa, kde mapa zná typ plochy. Dřív byly v Lounech a prohlídka
// vedla i na výkres bez typu plochy a do obce bez plánu v mapě.
test('první návštěva a prohlídka: Náchod, jen místa s plánem', async ({ page }) => {
  test.setTimeout(240000);
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('/');
  const card = page.locator('#card'), titul = card.locator('.tb-title'), text = page.locator('#tourText');
  const bezPlanu = /jen v dokumentech|Výkres územního plánu|v mapě zatím|zatím nemá|jednotná data/i;
  await expect(page.locator('#demoPoint')).toContainText('v Náchodě');
  await page.locator('#demoGo').click();
  await expect(titul).toHaveText(/Rodinné domy/, { timeout: 90000 });
  for (const t of [/Ukázka z Náchoda/, /Parcela 1064, k\. ú\. Náchod/, /Celá parcela leží v jedné ploše/, /Rodinné domy BI, návrh\s*100\s%/,
    /Co se tu smí podle územního plánu/, /Rodinný dům\s*Ano\s*hlavní využití: bydlení v rodinných domech/]) await expect(card).toContainText(t, { timeout: 60000 });
  await expect(page.locator('#hint')).toHaveText('Klikněte na plochu a uvidíte, co se tu smí postavit.');

  await page.locator('#demoBtn').click({ force: true });         // tlačítko bliká a mění velikost, na ustálení by se čekalo marně
  const kroky = Number((await page.locator('#tourN').textContent()).split('/')[1]);
  expect(kroky).toBe(8);
  await expect(page.locator('#examples')).toContainText('Osm kroků');
  const nadpisy = [];
  for (let i = 1; i <= kroky; i++) {
    await expect(page.locator('#tourN')).toHaveText(`${i} / ${kroky}`);
    const nadpis = await page.locator('#tourTitle').textContent();
    nadpisy.push(nadpis);
    await expect(text).not.toHaveText(bezPlanu);
    if (/Klik na pozemek/.test(nadpis)) {
      await expect(card).toContainText(/Parcela 1064/, { timeout: 60000 });
      // odpověď, co se na pozemku smí, je v panelu vidět bez posouvání rukou
      await expect(card.locator('.can.plan li').first()).toBeInViewport({ timeout: 60000 });
    }
    if (/okolí Náchoda/.test(nadpis)) await expect(titul).toHaveText(/Městská zástavba/, { timeout: 60000 });
    if (/rodinný dům/.test(nadpis)) await expect(page.locator('#intents [data-intent="0"]')).toHaveAttribute('aria-checked', 'true');
    await expect(page.locator('#planToggle')).toHaveAttribute('aria-pressed', String(/chystá/.test(nadpis)));
    await expect(page.locator('#swipe')).toBeVisible({ visible: /Dnes a podle plánu/.test(nadpis) });
    if (/z celé republiky/.test(nadpis)) await expect(text).toContainText(/má [\d\s]+ obcí z [\d\s]+, žije v nich \d+ % obyvatel/);
    if (await card.isVisible()) await expect(card).not.toContainText(bezPlanu);
    if (i === kroky) await expect(page.locator('#tourQr svg')).toBeVisible({ timeout: 30000 });
    await page.keyboard.press('ArrowRight');
  }
  expect(nadpisy.filter(n => /Náchod/.test(n)).length).toBeGreaterThanOrEqual(2);
  await expect(page.locator('#tour')).toBeHidden();
  await expect(page.locator('#hint')).toHaveText('Klikněte na plochu a uvidíte, co se tu smí postavit.');
  expect(errors, 'chyby v konzoli').toEqual([]);
});

// Obce s plochami ze souboru (data/js) mají na webu i svou hranici (data/js_hranice.json). Když ČÚZK neodpovídá, mapa je proto nakreslí
// a karta ukáže plochu i podmínky plánu, chybí jen údaje o pozemku. Dřív karta tvrdila, že obec plán v mapě nemá.
test('Náchod, ČÚZK neodpovídá: plocha a podmínky plánu', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.route(/^https:\/\/[a-z.]*cuzk\.(gov\.)?cz\//, route => route.abort());
  await page.goto('/#mapa=16.30/50.40700/16.16840&bod=50.407000,16.168400');
  const card = page.locator('#card');
  await expect(card.locator('.tb-title')).toHaveText(/Rodinné domy/, { timeout: 60000 });
  for (const t of [/Náchod, okres Náchod/, /Co se tu smí podle územního plánu/, /Regulativy/, /Katastr ČÚZK neodpověděl/]) await expect(card).toContainText(t, { timeout: 30000 });
  // nápověda se řídí nakreslenými plochami, bez hranice obce by mapa zůstala prázdná
  await expect(page.locator('#hint')).toHaveText('Klikněte na plochu a uvidíte, co se tu smí postavit.', { timeout: 30000 });
  expect(errors, 'chyby v konzoli').toEqual([]);
});

// Služba adres vrací k Dobrošovu napřed Dobrošovice, k Babí samé Babice a ke Kladské ulici jiná města. Enter bere první výsledek.
test('hledání: celé slovo a okolí mapy napřed', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('/#mapa=14.00/50.41700/16.16300');
  const q = page.locator('#q'), prvni = page.locator('#results button').first();
  for (const [text, vysledek] of [['Babí', 'Babí u Náchoda (Náchod)'], ['Skalice', 'Česká Skalice (Náchod)'], ['Kladská', 'Kladská, Náchod'], ['Dobrošov', 'Dobrošov (Náchod)']]) {
    await q.fill(text);
    await expect(prvni).toContainText(vysledek, { timeout: 30000 });
  }
  await q.press('Enter');
  await expect(page).toHaveURL(/#mapa=1\d(\.\d+)?\/50\.40\d*\/16\.(19|20)\d*/, { timeout: 30000 });
  expect(errors, 'chyby v konzoli').toEqual([]);
});

// Záložní výkres obce (Jihočeský kraj, služby obcí DMVS_upd): ÚAP kraje neodpovídá nebo v bodě nic nevrátí, karta i mapa ukážou
// hlavní výkres územního plánu obce podle registru kraje (data/upd_jck.json, scripts/dmvs_jck.py). Srubec: platí úplné znění po změně č. 4,
// účinné od 3. 1. 2026 (změna č. 5 nabyla účinnosti dřív). Server ÚAP se zablokuje v prohlížeči, služby obcí ne.
for (const [jak, odpoved, veta] of [['neodpovídá', route => route.abort(), /Server s daty kraje \(ÚAP\) neodpověděl/],
  ['vrací prázdný výsledek', PRAZDNA_ODPOVED, /Data kraje \(ÚAP\) tu teď plochu nemají/]]) {
  test(`Srubec, ÚAP kraje ${jak}: výkres územního plánu obce`, async ({ page }) => {
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.route(/^https:\/\/gis\.kraj-jihocesky\.cz\/gis\//, odpoved);
    const vykres = page.waitForRequest(/\/DMVS_upd\/UP_Srubec\/MapServer\/export/, { timeout: 90000 });
    await page.goto('/#mapa=17.00/48.94740/14.54050&bod=48.947400,14.540500');
    const card = page.locator('#card');
    await expect(card.locator('.tb-title')).toHaveText(/Výkres územního plánu obce/, { timeout: 90000 });
    for (const t of [veta, /Změna č\. 4 ÚP Srubec, hlavní výkres – úplné znění po změně č\. 4/, /typ plochy ani podíly z něj karta neurčí/,
      /Platný plán/, /Územní plán Srubec, po změně č\. 4, účinné od 3\. 1\. 2026/, /Výkres v mapě/]) await expect(card).toContainText(t, { timeout: 30000 });
    // výkres obce se kreslí i v mapě (vrstva 261 = hlavní výkres v úplném znění po změně č. 4)
    expect((await vykres).url()).toMatch(/show(%3A|:)261/);
    expect(errors, 'chyby v konzoli').toEqual([]);
  });
}

// Náchod a pět měst kolem něj: plochy s typem přečetl z hlavního výkresu v PDF scripts/plochy_vykres.py (data/js/<kód obce>.json). Karta
// typ pozná sama, spočítá podíly ploch na pozemku a ukáže „co se tu smí“, využití a regulativy z textové části (data/regulativy). Plochy
// jsou na našem webu, karta potřebuje jen katastr. Náchod: parcela 335/12 v Bražci z inzerátu, navržená plocha BI.
const MESTA_S_PLOCHAMI = [
  { obec: 'Náchod', hash: 'mapa=17.00/50.398207/16.150555&bod=50.398207,16.150555', title: /Rodinné domy/, typ: 'BI', podil: /Rodinné domy BI, návrh\s*100\s%/,
    text: [/Parcela 335\/12/, /navržená/, /úplné znění po změně č\. 4 \(účinné od 15\. 5\. 2024\)/, /hlavní využití: bydlení v rodinných domech/, /Obec pořizuje změnu č\. 5/] },
  // zastavitelnost a výška se liší podle lokality ze schématu, karta na něj odkáže (schema)
  { obec: 'Hronov', hash: 'mapa=17.00/50.480518/16.184102&bod=50.480518,16.184102', title: /Městská zástavba/, typ: 'SM', podil: /Městská zástavba SM\s*100\s%/,
    text: [/Parcela 1061/, /nový plán účinný od 2\. 10\. 2026/, /Schéma S1 \(PDF\)/] },
  { obec: 'Červený Kostelec', hash: 'mapa=17.00/50.476004/16.091934&bod=50.476004,16.091934', title: /Centrum města/, typ: 'SC', podil: /Centrum města SC, návrh\s*100\s%/,
    text: [/Parcela 129/, /úplné znění po změně č\. 1 \(účinné od 30\. 12\. 2024\)/] },
  // web města PDF v prohlížeči neotevře, jen stáhne (pdfStahne): strany jsou bez odkazů
  { obec: 'Nové Město nad Metují', hash: 'mapa=17.00/50.344257/16.153967&bod=50.344257,16.153967', title: /Venkovské bydlení/, typ: 'BV', podil: /Venkovské bydlení BV\s*100\s%/, bezOdkazu: true,
    text: [/Parcela 153\/2/, /úplné znění po změně č\. 6 \(účinné od 12\. 8\. 2024\)/, /Obec pořizuje změnu č\. 8/, /najdete podle čísel stran/] },
  { obec: 'Česká Skalice', hash: 'mapa=17.00/50.395776/16.041170&bod=50.395776,16.041170', title: /Centrum města/, typ: 'SC', podil: /Centrum města SC\s*100\s%/,
    text: [/Parcela 170/, /úplné znění po změnách č\. 1 a 3 \(účinné od 17\. 2\. 2025\)/, /Obec pořizuje změnu č\. 2/] },
  { obec: 'Police nad Metují', hash: 'mapa=17.00/50.536288/16.235340&bod=50.536288,16.235340', title: /Centrum města/, typ: 'SC', podil: /Centrum města SC\s*100\s%/,
    text: [/Parcela st\. 22/, /úplné znění po změnách č\. 1 až 5 \(účinné od 16\. 10\. 2025\)/, /Obec pořizuje změny č\. 7 a 8/] }
];
for (const m of MESTA_S_PLOCHAMI) {
  test(`${m.obec}: typ plochy z výkresu v PDF, podíly a co se tu smí`, async ({ page }) => {
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto('/#' + m.hash);
    const card = page.locator('#card');
    await expect(card.locator('.tb-title')).toHaveText(m.title, { timeout: 90000 });
    for (const t of [m.podil, /Celá parcela leží v jedné ploše/, /Co se tu smí podle územního plánu/, new RegExp(`Využití plochy ${m.typ}`), /Nepřípustné/, /Regulativy/, new RegExp(`Plocha ${m.typ}`),
      /přečetli z hlavního výkresu/, ...m.text]) await expect(card).toContainText(t, { timeout: 60000 });
    await expect(card.locator('select[data-act="regpick"]')).toHaveCount(0);       // typ už nevybírá uživatel
    expect(await card.locator('a.pg').count() > 0, 'odkazy na strany textové části').toBe(!m.bezOdkazu);
    expect(errors, 'chyby v konzoli').toEqual([]);
  });
}

// Část plánu zrušená soudem (Nové Město nad Metují, Krčín): výkres tam plochu nemá a karta řekne proč.
test('Nové Město nad Metují, plocha zrušená soudem', async ({ page }) => {
  await page.goto('/#mapa=16.00/50.346615/16.131136&bod=50.346615,16.131136');
  await expect(page.locator('#card .tb-title')).toHaveText(/Plochu tu zrušil soud/, { timeout: 90000 });
  await expect(page.locator('#card')).toContainText(/Soud tu zrušil zastavitelné plochy Z\.K6 a Z\.K8/, { timeout: 30000 });
});

// Režimy přebarví mapu Náchoda jako mapu Liberce. Barvy se čtou z plátna vrstvy ploch: v běžné legendě jsou sytě oranžové plochy BI,
// v režimu Rodinný dům je nahradí zelená (ano) a šrafa (za podmínek), v režimu Co se tu chystá zešedne všechno kromě navržených ploch.
test('Náchod: Chci postavit a Co se tu chystá přebarví mapu', async ({ page }) => {
  // podíl bodů vrstvy ploch, které jsou oranžové, zelené a šedé
  const podil = barva => page.evaluate(b => {
    const n = { oranzova: 0, zelena: 0, seda: 0 }; let vse = 0;
    document.querySelectorAll('#map .up-reg-std canvas').forEach(c => {
      const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
      for (let i = 0; i < d.length; i += 40) {
        const [R, G, B, A] = [d[i], d[i + 1], d[i + 2], d[i + 3]];
        if (A < 20) continue;
        vse++;
        if (R > 225 && G > 80 && G < 170 && B < 110) n.oranzova++;
        else if (G > R + 25 && G > B + 8 && R < 140) n.zelena++;
        if (Math.max(R, G, B) - Math.min(R, G, B) < 22) n.seda++;
      }
    });
    return vse ? n[b] / vse : 0;
  }, barva);
  await page.goto('/#mapa=15.40/50.41150/16.17100');
  await expect.poll(() => podil('oranzova'), { timeout: 90000 }).toBeGreaterThan(0.08);
  expect(await podil('seda')).toBeLessThan(0.4);
  await page.locator('#intents [data-intent="0"]').click();
  await expect.poll(() => podil('oranzova'), { timeout: 15000 }).toBeLessThan(0.02);
  expect(await podil('zelena')).toBeGreaterThan(0.15);
  await expect(page.locator('#legendBody')).toContainText('barva odpovídá jeho podmínkám');
  await page.locator('#planToggle').click();
  await expect(page.locator('#legendTitle')).toHaveText('Co se tu chystá');
  await expect.poll(() => podil('seda'), { timeout: 15000 }).toBeGreaterThan(0.6);
});

// Oddálený pohled: plochy sousedních obcí na sebe navazují. Ořez vrstvy hranicí obce byl dřív posunutý o osminu mapy a u hranic
// plochy chyběly (z Kramolny a Dolní Radechové zbyl kousek).
test('Náchodsko: plochy sousedních obcí navazují', async ({ page }) => {
  await page.goto('/#mapa=13.60/50.42900/16.14300');
  const plno = () => page.evaluate(() => {
    let n = 0, m = 0;
    const cs = [...document.querySelectorAll('#map .up-reg-std canvas')], r = document.querySelector('#map').getBoundingClientRect();
    // svislý pás uprostřed mapy přes Dolní Radechovou a Kramolnu
    for (let y = 0.3; y < 0.6; y += 0.01) for (let x = 0.47; x < 0.56; x += 0.01) {
      m++;
      n += cs.some(c => { const b = c.getBoundingClientRect(), px = (r.left + r.width * x - b.left) / b.width * c.width, py = (r.top + r.height * y - b.top) / b.height * c.height; return c.getContext('2d').getImageData(px, py, 1, 1).data[3] > 60; });
    }
    return n / m;
  });
  await expect.poll(plno, { timeout: 90000 }).toBeGreaterThan(0.95);
});

// Posun mapy nad městem jen přesune hotové obrazy obcí. Dřív se po každém posunu překreslily plochy všech obcí ve výřezu
// (přes 8 tisíc výplní) a mapa se na chvíli zasekla.
test('Náchodsko: posun mapy plochy nepřekresluje', async ({ page }) => {
  await page.addInitScript(() => {
    window.__vyplni = 0;
    const p = CanvasRenderingContext2D.prototype, f = p.fill;
    p.fill = function (...a) { window.__vyplni++; return f.apply(this, a); };
  });
  const vyplni = () => page.evaluate(() => window.__vyplni);
  const tah = async dx => {
    const r = await page.locator('#map').boundingBox(), x = r.x + r.width * 0.6, y = r.y + r.height * 0.5;
    await page.mouse.move(x, y); await page.mouse.down();
    await page.mouse.move(x + dx, y, { steps: 8 });
    await page.waitForTimeout(200); await page.mouse.up();
  };
  await page.goto('/#mapa=13.60/50.41700/16.16300');
  await expect.poll(vyplni, { timeout: 90000 }).toBeGreaterThan(5000);
  for (const dx of [-200, 200]) { await tah(dx); await page.waitForTimeout(4000); }      // ať se načtou i sousední obce a podklad
  const pred = await vyplni();
  for (const dx of [-200, 200, -200, 200]) { await tah(dx); await page.waitForTimeout(700); }
  expect(await vyplni() - pred).toBeLessThan(2000);
});

// Výkres z PDF má dlaždice jen na území obce, vedle něj web vrátí 404. Malé Svatoňovice zasahují do výřezu jen kouskem a většina jejich
// dlaždic chybí: je to prázdné místo, ne výpadek serveru, a mapa o výpadku nemá psát. (Obce s plochami z výkresu dlaždice zblízka nestahují.)
test('výkres z PDF: dlaždice mimo obec nejsou výpadek serveru', async ({ page }) => {
  let chybi = 0;
  page.on('response', r => { if (/\/vykresy\/\d+\//.test(r.url()) && r.status() === 404) chybi++; });
  await page.goto('/#mapa=17.00/50.524480/16.062450');
  await expect.poll(() => chybi, { timeout: 90000 }).toBeGreaterThan(5);
  for (let i = 0; i < 8; i++) {
    await expect(page.locator('#toast')).not.toContainText('Server s výkresem města');
    await page.waitForTimeout(1000);
  }
});

// Výkres kraje se stahuje jen tam, kde z něj mapa něco kreslí. Náchod má vlastní plochy z výkresu v PDF, výpadek serveru kraje se ho nesmí týkat.
// Třebechovice pod Orebem mají v datech kraje starší verzi plánu (karta říká, že plán v mapě není), Nahořany mají verzi platnou.
test('výkres kraje: stahuje se jen tam, kde ho mapa kreslí', async ({ page }) => {
  let kraj = 0;
  page.on('request', r => { if (r.url().startsWith('https://up.khk.cz/')) kraj++; });
  const tvar = page.waitForResponse(r => /RUIAN\/MapServer\/17\/query/.test(r.url()), { timeout: 60000 });
  const plochy = page.waitForResponse(r => /\/js\/573868\.json/.test(r.url()) && r.status() === 200, { timeout: 60000 });
  await page.goto('/#mapa=17.00/50.416705/16.162888');
  await Promise.all([tvar, plochy]);
  const legenda = page.locator('#legendBody');
  await expect(legenda).toContainText('Výkres z PDF: Náchod', { timeout: 30000 });
  await page.waitForTimeout(8000);
  expect(kraj).toBe(0);
  await expect(legenda).not.toContainText('Královéhradeckého kraje');
  await page.evaluate(() => { location.hash = '#mapa=16.00/50.2007/15.9925'; });
  await expect(page.locator('#hint')).toContainText('Tady jednotná data zatím nejsou', { timeout: 30000 });
  await page.waitForTimeout(5000);
  expect(kraj).toBe(0);
  await page.evaluate(() => { location.hash = '#mapa=16.00/50.3478/16.0956'; });
  await expect(legenda).toContainText('Královéhradeckého kraje', { timeout: 30000 });
  await expect.poll(() => kraj, { timeout: 30000 }).toBeGreaterThan(0);
});

// Každý přijatý výkres z PDF má v buildu dlaždice až do nejvyšší úrovně a verzi, kterou uvádí seznam zdrojů.
test('výkresy z PDF: dlaždice a verze', () => {
  const cti = f => JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', f), 'utf8'));
  const zdroje = new Map(cti('vykresy_zdroje.json').map(z => [z.obec, z])), spatne = [];
  for (const v of cti('vykresy.json').filter(x => x.prijato)) {
    const z = zdroje.get(v.obec), [od, po] = v.zoom || [12, 16];
    if (!z || z.verze !== v.verze) spatne.push(`${v.nazev}: jiná verze než ve zdrojích`);
    for (let i = od; i <= po; i++) if (!fs.existsSync(path.join(__dirname, '..', 'dist', 'vykresy', String(v.obec), String(i)))) spatne.push(`${v.nazev}: chybí dlaždice z${i}`);
  }
  expect(spatne).toEqual([]);
});

// Plochy přečtené z výkresů (data/js, scripts/plochy_vykres.py): stejná verze plánu jako výkres v mapě, typy z jednotného standardu
// a u měst s vytěženou textovou částí má každý kód plochy své podmínky, karta tak u žádné plochy nespadne na obecný výklad.
test('plochy z výkresů PDF: verze, typy a podmínky ke každému kódu', () => {
  const cti = f => JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', f), 'utf8'));
  const typy = new Set(cti('standard_ploch.json').map(x => x.c)), vykresy = new Map(cti('vykresy.json').map(v => [v.obec, v])), spatne = [];
  const hranice = cti('js_hranice.json').o;
  let obci = 0;
  for (const f of fs.readdirSync(path.join(__dirname, '..', 'data', 'js'))) {
    const d = cti(path.join('js', f)), v = vykresy.get(d.obec);
    if (!v) continue;                                             // Liberec: jednotný standard od města
    obci++;
    if (v.verze !== d.verze) spatne.push(`${v.nazev}: plochy jsou z jiné verze než výkres (${d.verze}), pusťte scripts/plochy_vykres.py`);
    if (!hranice[d.obec] || hranice[d.obec].n !== v.nazev || !hranice[d.obec].g.length) spatne.push(`${v.nazev}: chybí hranice v data/js_hranice.json, pusťte scripts/js_hranice.py`);
    if (d.f.length !== d.pocet || d.f.length < 100) spatne.push(`${v.nazev}: ${d.f.length} ploch`);
    const reg = path.join(__dirname, '..', 'data', 'regulativy', f), D = fs.existsSync(reg) ? JSON.parse(fs.readFileSync(reg, 'utf8')) : null;
    for (const k of new Set(d.f.map(x => `${x.t}|${x.r || x.t}|${x.c}`))) {
      const [t, r, c] = k.split('|');
      if (!typy.has(t) || !/^[12]$/.test(c)) spatne.push(`${v.nazev}: ${k}`);
      if (D && !D.typy[r] && !D.typy[(D.kody || {})[r]]) spatne.push(`${v.nazev}: kód ${r} nemá podmínky v data/regulativy`);
    }
  }
  expect(spatne).toEqual([]);
  expect(obci).toBeGreaterThanOrEqual(22);
});

// České Budějovice: plochy z ÚAP kraje, výkres města ze stavu 2022. Když ÚAP neodpoví, karta i mapa ukážou výkres ze služby kraje
// po změně č. 120 (vrstva 1782) a podíly ploch neurčuje (netvrdí, že plán pod parcelou žádnou plochu nevymezuje).
test('České Budějovice, ÚAP kraje neodpovídá: výkres územního plánu po změně č. 120', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.route(/^https:\/\/gis\.kraj-jihocesky\.cz\/gis\//, route => route.abort());
  const vykres = page.waitForRequest(/\/DMVS_upd\/UP_Ceske_Budejovice\/MapServer\/export/, { timeout: 90000 });
  await page.goto('/#mapa=17.00/49.010747/14.487894&bod=49.010747,14.487894');
  const card = page.locator('#card');
  await expect(card.locator('.tb-title')).toHaveText(/Výkres územního plánu obce/, { timeout: 90000 });
  for (const t of [/Server s daty kraje \(ÚAP\) neodpověděl/, /Změna č\. 120 ÚPnM České Budějovice/, /úplné znění po změně č\. 120, účinné od 20\. 11\. 2025/,
    /kolik pozemku leží v které ploše, z něj určit nejde/]) await expect(card).toContainText(t, { timeout: 30000 });
  await expect(card).not.toContainText(/žádnou plochu nevymezuje|žádnou plochu nemají/);
  expect((await vykres).url()).toMatch(/show(%3A|:)1782/);
  expect(errors, 'chyby v konzoli').toEqual([]);
});

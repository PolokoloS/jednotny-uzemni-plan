// Pojistka proti výpadkům krajů: uloží poslední funkční výsledek karty pro parcely v data/zaloha_karet.json
// (leady, ukázky v mapě). Karta ho ukáže, když zdroj kraje pro parcelu nic nevrátí.
//
// Spuštění: python build.py, pak node scripts/zaloha_karet.js [--jen <část názvu>], pak znovu python build.py.
// Skript pustí appku z dist/ na vlastním serveru, otevře kartu v bodě každého záznamu a přečte window.JUP_ZALOHA().
// Záznam přepíše, jen když karta má plochu ze zdroje kraje a podíly ploch na parcele. Jinak nechá uložený výsledek
// (třeba ruční záznam z průzkumu) a vypíše proč. Místo bez uloženého výsledku dostane `neulozeno` s důvodem (třeba Náchod:
// jen výkres bez ploch s typem). Nové místo: záznam s `nazev`, `proc` a `bod` [šířka, délka] uvnitř parcely.
// Lokálně běží v nainstalovaném Edge, s proměnnou CI v Chromiu z Playwrightu.
'use strict';
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('@playwright/test');

const ROOT = path.join(__dirname, '..'), DIST = path.join(ROOT, 'dist'), DATA = path.join(ROOT, 'data', 'zaloha_karet.json');
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const KEYS = ['nazev', 'proc', 'bod', 'parcela', 'misto', 'neulozeno', 'datum', 'puvod', 'verze', 'hit', 'doc', 'zones'];

function server() {
  return new Promise(resolve => {
    const s = http.createServer((req, res) => {
      const u = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
      const f = path.join(DIST, u === '/' ? 'index.html' : u);
      if (!f.startsWith(DIST + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
      res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(res);
    }).listen(0, '127.0.0.1', () => resolve(s));
  });
}

// záznam na víc řádků, hodnoty kompaktně: soubor se dá číst i porovnávat v gitu
function format(data) {
  const ent = e => '    {\n' + KEYS.filter(k => e[k] !== undefined).map(k => `      ${JSON.stringify(k)}: ${JSON.stringify(e[k])}`).join(',\n') + '\n    }';
  return `{\n  "popis": ${JSON.stringify(data.popis)},\n  "parcely": [\n${data.parcely.map(ent).join(',\n')}\n  ]\n}\n`;
}

const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };

async function karta(browser, base, [lat, lon]) {
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 }, locale: 'cs-CZ' });
  try {
    await page.goto(`${base}#mapa=17.00/${lat}/${lon}&bod=${lat.toFixed(6)},${lon.toFixed(6)}`);
    const t0 = Date.now();
    let r = { stav: 'appka se nenačetla' };
    while (Date.now() - t0 < 120000) {
      r = await page.evaluate(() => (window.JUP_ZALOHA ? window.JUP_ZALOHA() : { stav: 'appka se načítá' })).catch(() => ({ stav: 'appka se načítá' }));
      if (!/načítá/.test(r.stav)) break;
      await page.waitForTimeout(1000);
    }
    return r;
  } catch (e) {
    return { stav: 'chyba: ' + e.message };
  } finally {
    await page.close();
  }
}

(async () => {
  const i = process.argv.indexOf('--jen'), jen = i > 0 ? process.argv[i + 1] : null;
  const data = JSON.parse(fs.readFileSync(DATA, 'utf8'));
  const srv = await server(), base = `http://127.0.0.1:${srv.address().port}/`;
  const browser = await chromium.launch(process.env.CI ? {} : { channel: 'msedge' });
  let nove = 0;
  try {
    for (const e of data.parcely) {
      if (jen && !`${e.nazev} ${e.misto || ''}`.includes(jen)) continue;
      const r = await karta(browser, base, e.bod);
      if (r.stav !== 'ok') {
        const proc = r.stav + (r.proc ? `: ${r.proc}` : '');
        if (!e.hit) { if (r.misto) e.misto = r.misto; e.neulozeno = `${proc} (${today()})`; }
        console.log(`nechávám  ${e.nazev}${r.misto ? ` (${r.misto})` : ''}: ${proc}${e.hit ? `, platí uložený výsledek ke dni ${e.datum}` : ', bez uloženého výsledku'}`);
        continue;
      }
      if (e.parcela && e.parcela !== r.parcela) console.log(`pozor     ${e.nazev}: v bodě je jiná parcela než minule (${e.parcela} -> ${r.parcela})`);
      Object.assign(e, { parcela: r.parcela, misto: r.misto, datum: today(), puvod: `karta, ${r.zdroj}`, verze: r.verze || undefined, hit: r.hit, doc: r.doc, zones: r.zones || undefined });
      delete e.neulozeno;
      nove++;
      // hlavička karty a Plochy na pozemku mají ukázat stejný typ (typPlochy, sjednotPlochu v src/app.js)
      if (r.zones && !r.zones.rows.some(x => x.typ === r.hit.typ)) console.log(`pozor     ${e.nazev}: v hlavičce ${r.hit.typ}, v plochách ${r.zones.rows.map(x => x.typ).join(', ')}`);
      const z = r.zones ? r.zones.rows.map(x => `${x.code || x.typ} ${Math.round(x.share * 100)} %`).join(', ') : 'podíly ploch zdroj neumí';
      console.log(`uloženo   ${e.nazev}: ${r.misto}, ${r.hit.typ} ${r.hit.ident || r.hit.raw || ''}, ${z}`);
    }
  } finally {
    await browser.close();
    srv.close();
  }
  fs.writeFileSync(DATA, format(data));
  console.log(`\nUloženo ${nove} výsledků, záznamů celkem ${data.parcely.length}, s uloženým výsledkem ${data.parcely.filter(e => e.hit).length}.`);
})();

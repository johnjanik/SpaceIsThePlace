#!/usr/bin/env node
/* S2 integration suite (work plan: Chromium/WebKit).
   Usage: node test/integration.mjs [--browser=chromium|webkit] [--url=http://host:port]
   Without --url it serves the built dist/ itself on port 8099.
   WebKit: run `npx playwright install webkit` once, then --browser=webkit
   (intended for the macOS/iPad acceptance pass). */
import { readdirSync, statSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { serve } from './harness.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '..');
const args = Object.fromEntries(process.argv.slice(2).map((a) => {
  const m = a.match(/^--([^=]+)=(.*)$/);
  return m ? [m[1], m[2]] : [a.replace(/^--/, ''), true];
}));
const browserName = args.browser || process.env.BROWSER || 'chromium';
let url = args.url;

let passes = 0, fails = 0;
const ok = (cond, name, detail = '') => {
  if (cond) { passes++; console.log('ok - ' + name); }
  else { fails++; console.log('not ok - ' + name + (detail ? ' :: ' + detail : '')); }
};

// bundle budget guard (eager entry chunk)
const assets = join(root, 'dist', 'assets');
if (!existsSync(assets)) {
  console.error('dist/ missing: run `npm run build` first');
  process.exit(2);
}
const indexChunk = readdirSync(assets).filter((f) => f.startsWith('index-') && f.endsWith('.js'))
  .map((f) => ({ f, size: statSync(join(assets, f)).size }))
  .sort((a, b) => b.size - a.size)[0];
ok(indexChunk && indexChunk.size < 8_000_000, 'bundle budget: eager index chunk under 8 MB',
  indexChunk ? indexChunk.f + ' = ' + indexChunk.size : 'missing');

let stop = () => {};
if (!url) ({ url, stop } = await serve(8099));

const pw = await import('playwright');
let browser;
try {
  browser = await pw[browserName].launch();
} catch (err) {
  /* Version-skewed environments (a project-local playwright without its own
     browser build) can point at a system Chromium via PW_EXECUTABLE or the
     conventional /opt/pw-browsers path. */
  const fallback = process.env.PW_EXECUTABLE || '/opt/pw-browsers/chromium';
  if (browserName !== 'chromium') throw err;
  browser = await pw.chromium.launch({ executablePath: fallback, args: ['--no-sandbox'] });
}
const ctx = await browser.newContext({ ignoreHTTPSErrors: true, viewport: { width: 1600, height: 950 } });
const page = await ctx.newPage();
const pageErrors = [];
page.on('pageerror', (e) => pageErrors.push(e.message));
let loaded = false;
for (const u of [url, url.replace('http://', 'https://')]) {
  try { await page.goto(u, { timeout: 12000 }); loaded = true; break; } catch (e) { /* try next */ }
}
ok(loaded, 'page loads');
await page.waitForFunction(() => window.ATLAS_APP && window.ATLAS_APP.ready, null, { timeout: 30000 });
const counts = await page.evaluate(() => ATLAS_APP.validation);
ok(counts.records === 44 && counts.charts === 10 && counts.routeSteps === 9, 'frozen validation counts', JSON.stringify(counts));

// scaffold
const floors = await page.evaluate(() => ATLAS_APP.floors());
ok(JSON.stringify(floors) === JSON.stringify([-4, 0, 0.6309, 1, 2, 4, 7, 8, 14, 21]), 'kind-default floors', JSON.stringify(floors));
await page.evaluate(() => ATLAS_APP.setLane('haus'));
await page.waitForTimeout(500);
ok((await page.evaluate(() => ATLAS_APP.parked())).length === 25, 'Hausdorff lane parks 25');
await page.evaluate(() => ATLAS_APP.setLane('kinddef'));

// a real click must land on what is drawn, at top and bottom of the stage
await page.waitForTimeout(700);
const boxes = await page.evaluate(() => ['#app', '#app canvas'].map((q) => {
  const r = document.querySelector(q).getBoundingClientRect();
  return [r.x, r.y, r.width, r.height].map(Math.round).join(',');
}));
ok(boxes[0] === boxes[1], 'canvas fills the stage exactly', boxes.join(' vs '));
const clicked = {};
for (const id of ['H02', 'E01', 'M01']) {
  const [x, y] = await page.evaluate((i) => ATLAS_APP.screenPos(i), id);
  await page.mouse.click(x, y);
  clicked[id] = await page.evaluate(() => ATLAS_APP.state().sel);
}
ok(Object.entries(clicked).every(([want, got]) => want === got), 'pointer selects the tile under it', JSON.stringify(clicked));

// R04: provisional coordinates must remain visibly qualified in the inspector.
const readings = await page.evaluate(() => {
  const out = {};
  for (const id of ['F02', 'H01', 'M04', 'R04', 'A05', 'E01']) {
    ATLAS_APP.select(id);
    out[id] = document.querySelector('#insp').textContent;
  }
  ATLAS_APP.select(null);
  return out;
});
ok(readings.F02.includes('D = 0') && readings.F02.includes('summability'), 'finite spectral model');
ok(['M04', 'H01'].every(id => readings[id].includes('demo only (0)') &&
  readings[id].includes('provisional')), 'unbound classifier zero is visibly provisional');
ok(readings.R04.includes('subgroup only (2)') && readings.A05.includes('subgroup only (1)') &&
  readings.E01.includes('demo only (3)'), 'subgroup and breadth qualifications');

const primeCards = await page.evaluate(() => {
  const rows = {};
  for (const id of ['A02', 'A03', 'A04', 'A05', 'A07', 'A08', 'A09', 'A10']) {
    ATLAS_APP.select(id);
    rows[id] = Array.from(document.querySelectorAll('#insp .chip5'), el => el.textContent);
  }
  ATLAS_APP.select(null);
  return rows;
});
ok(Object.values(primeCards).every(rows => rows.length === 5), 'five principles on each adèle route card');
ok(primeCards.A05.some(t => t.includes('stabilizer is trivial') && t.includes('parked')) &&
   primeCards.A07.some(t => t.includes('p^ℤ')), 'finite unit quotient changes the stabilizer');
ok(primeCards.A09.some(t => t.includes('no dimension floor')) &&
   primeCards.A10.some(t => t.includes('−1') && t.includes('+1')), 'duration and coefficient return stay separate');

const comparisons = await page.evaluate(() => {
  const rows = {};
  for (const id of ['M03','M04','M05','M06','M07','M08','M09','E02','E03','E04','E05','E06','h1E','fE','LEs']) {
    ATLAS_APP.select(id);
    rows[id] = Array.from(document.querySelectorAll('#insp .chip5'), el => el.textContent);
  }
  ATLAS_APP.select(null);
  return rows;
});
ok(Object.values(comparisons).every(row => row.length === 5), 'sign and elliptic comparisons have five principles');
ok(comparisons.M06[4].includes('zero') && comparisons.M07[4].includes('2 to +1') &&
   comparisons.M09[2].includes('0 at 2'), 'Dirichlet extension, local value and inertia at 2');
ok(comparisons.E06[1].includes('non-CM') && comparisons.fE[3].includes('−2 and +2') &&
   comparisons.LEs[3].includes('different coefficients at 5'), 'CM boundary and fifth coefficients');

const scoped = await page.evaluate(() => {
  const rows = {};
  for (const id of ['B01', 'H02', 'Z20', 'DG11']) {
    ATLAS_APP.select(id);
    rows[id] = Array.from(document.querySelectorAll('#insp .chip5'), el => el.textContent);
  }
  ATLAS_APP.select(null);
  return rows;
});
ok(scoped.B01[2].includes('parked') && scoped.B01[2].includes('even degree') &&
   scoped.H02[3].includes('parked') && scoped.H02[3].includes('isotopic'), 'CW and metric moduli scopes');
ok(scoped.Z20[2].includes('C-fiber') && scoped.Z20[4].includes('colength 0 and 1') &&
   scoped.DG11[2].includes('Prime chains') && scoped.DG11[4].includes('ℤ[t]'),
   'untilt fiber, order and monoid base change');

const proposals = await page.evaluate(() => {
  const rows = {};
  for (const id of ['A12', 'MA10']) {
    ATLAS_APP.select(id);
    const inspector = document.querySelector('#insp');
    rows[id] = {
      parked: [...inspector.querySelectorAll('.chip5 .st')].filter(e => e.textContent === 'parked').length,
      review: inspector.querySelector('.chiprev')?.textContent,
      text: inspector.textContent,
      gutter: ATLAS_APP.parked().includes(id),
      tile: Boolean(ATLAS_APP.tilePos(id)),
    };
  }
  ATLAS_APP.select(null);
  return rows;
});
ok(Object.values(proposals).every(r => r.parked === 5 && r.review.includes('6 blocked') &&
   !r.review.includes('proposed')), 'ten parked principles and two existing blockers', JSON.stringify(proposals));
ok(!proposals.A12.tile && proposals.MA10.tile && proposals.MA10.gutter,
   'A12 stays off the scaffold and MA10 stays in the gutter', JSON.stringify(proposals));
ok(proposals.A12.text.includes('coefficient E_M') && proposals.MA10.text.includes('one base'),
   'global coefficient and common base are distinct proposals');

// Wave 1: inspect the actual selected cards and the source-floor convention.
const wave = await page.evaluate(() => {
  const result = {};
  for (const id of ['M01','M02','M03','B01','B02','H03','H04','M06','M09','E05']) {
    ATLAS_APP.select(id);
    const inspector = document.querySelector('#insp');
    result[id] = {
      name: inspector.querySelector('.iname')?.textContent,
      chips: [...inspector.querySelectorAll('.chip5 .st')].map(el => el.textContent),
      parked: ATLAS_APP.parked().includes(id),
      tile: Boolean(ATLAS_APP.tilePos(id)),
    };
  }
  for (const floor of [0, 8, 21]) {
    ATLAS_APP.select('floor:' + floor);
    result[floor] = document.querySelector('#insp').textContent;
  }
  ATLAS_APP.select(null);
  return result;
});
for (const [id, floor] of Object.entries({M01:0, M02:0, M03:0, H04:8, H03:21})) {
  const card = wave[id];
  ok(card.tile && !card.parked && card.chips.length === 5 && wave[floor].includes(id),
     id + ' five-principle card on floor ' + floor, JSON.stringify(card));
}
ok(['theorem','parked','derived'].every(chip => wave.H03.chips.includes(chip)),
   'H03 separates theorem, parked and derived readings', JSON.stringify(wave.H03));
for (const id of ['B01','B02']) {
  const card = wave[id];
  ok(card.tile && card.parked && card.chips.length === 5 && card.chips[2] === 'parked',
     id + ' family dimension parked', JSON.stringify(card));
}
for (const id of ['E05','M06','M09']) {
  const card = wave[id];
  ok(!card.tile && card.chips.length === 5 && card.name?.startsWith(id + ' · ') &&
     card.name !== id + ' · ' + id, id + ' named manifestation without a floor', JSON.stringify(card));
}

// search
await page.fill('#search', 'cantor');
await page.waitForTimeout(250);
const results = await page.evaluate(() => document.querySelectorAll('#results button').length);
ok(results === 2, 'search finds the Cantor pair', String(results));

// worlds
await page.evaluate(() => ATLAS_APP.setView('worlds'));
await page.waitForTimeout(400);
const w1 = await page.evaluate(() => ATLAS_APP.worlds());
ok(w1.worlds === 5 && w1.dots.length === 5, 'global chart: 5 worlds, M04 constellation of 5', JSON.stringify(w1));
await page.evaluate(() => ATLAS_APP.setChart('absolute'));
await page.waitForTimeout(300);
const w2 = await page.evaluate(() => ATLAS_APP.worlds());
ok(w2.worlds === 5 && w2.dots.length === 0, 'absolute chart: ghosts, no constellation');
await page.evaluate(() => ATLAS_APP.setChart('global'));

// route
await page.evaluate(() => { ATLAS_APP.setView('route'); ATLAS_APP.routeStep(8); });
await page.waitForTimeout(400);
const title = await page.evaluate(() => ATLAS_APP.stepTitle());
ok(title.includes('Z20'), 'route step 9 is the Z20 comparison', title);
const chips = await page.evaluate(() => document.querySelectorAll('#insp .chip5').length);
ok(chips === 5, 'traversal diff carries five principle chips', String(chips));
/* The prime route with its own buttons, there and back. */
await page.evaluate(() => ATLAS_APP.routeStep(0));
const stepNow = () => page.evaluate(() => [document.querySelector('#routePos').textContent, ATLAS_APP.stepTitle(), document.querySelector('#insp').textContent]);
const there = [await stepNow()];
while (!(await page.isDisabled('#routeNext'))) { await page.click('#routeNext'); there.push(await stepNow()); }
const back = [await stepNow()];
while (!(await page.isDisabled('#routePrev'))) { await page.click('#routePrev'); back.push(await stepNow()); }
ok(there.length === 9 && new Set(there.map((s) => s[2])).size === 9, 'the prime route has nine different steps', there.map((s) => s[1]));
ok(JSON.stringify(back.reverse()) === JSON.stringify(there), 'walked backwards, every step of the prime route says the same', back.map((s) => s[0]));

// setTheta invalidates the wheel. Read the HUD after the render loop
// has had a frame to recompute parked entries, even on a software GPU.
const afterWheelFrame = () => page.evaluate(() => new Promise(resolve =>
  requestAnimationFrame(() => requestAnimationFrame(() => resolve()))));
await page.evaluate(() => { ATLAS_APP.setView('wheel'); ATLAS_APP.setTheta(0); });
await afterWheelFrame();
const h0 = await page.evaluate(() => ATLAS_APP.wheel());
ok(h0.parked.length === 7 && Math.abs(h0.legibility - 1) < 1e-9, 'wheel detent 0: parked 7, legibility 100');
await page.evaluate(() => ATLAS_APP.setTheta(3));
await afterWheelFrame();
const h3 = await page.evaluate(() => ATLAS_APP.wheel());
ok(h3.parked.length === 4, 'wheel detent 3: parked 4');
await page.evaluate(() => ATLAS_APP.setTheta(0.5));
await afterWheelFrame();
const hh = await page.evaluate(() => ATLAS_APP.wheel());
ok(Math.abs(hh.legibility - 0.647) < 0.01, 'half-click legibility near 64.7%', String(hh.legibility));

// review layer (0.1.1): derived review view + chart-edge support (lower bounds, monotone under review progress)
const rt = await page.evaluate(() => ATLAS_APP.reviewTotals());
ok(rt && rt.claims >= 250 && rt.proposed + rt.blocked + rt.accepted === rt.claims, 'derived review totals loaded', JSON.stringify(rt));
const h03 = await page.evaluate(() => ATLAS_APP.review('H03'));
ok(h03 && h03.accepted + h03.proposed + h03.blocked >= 5, 'H03 carries direct record claims', JSON.stringify(h03));
const sup = await page.evaluate(() => ATLAS_APP.edgeSupport('global'));
ok(sup && sup.total === 9 && sup.supported === 9, 'global chart edge support surfaced', JSON.stringify(sup));

await page.evaluate(() => ATLAS_APP.setView('worlds'));
for (const [name, total, minimum] of [['abelian',6,6], ['funcfield',5,5], ['localarith',5,5], ['localgeom',2,2], ['globalgeom',2,2], ['physical',3,3], ['analytic',1,1], ['quantum',2,2]]) {
  await page.evaluate(key => ATLAS_APP.setChart(key), name);
  await page.waitForFunction(key => ATLAS_APP.worlds()?.chart === key, name);
  if (name === 'quantum') {
    const state = await page.evaluate(() => ATLAS_APP.worlds());
    ok(state.worlds === 4, 'quantum has separate global and W worlds', JSON.stringify(state));
  }
  const result = await page.evaluate(key => ATLAS_APP.edgeSupport(key), name);
  ok(result?.total === total && result.supported >= minimum &&
     result.supported + result.navigation + result.unreviewed === total,
     name + ' evidence in worlds panel', JSON.stringify(result));
}
await page.evaluate(() => ATLAS_APP.setChart('global'));

ok(pageErrors.length === 0, 'zero page errors', pageErrors.join(' | '));

await browser.close();
stop();
console.log(`# ${browserName}: ${passes} passed, ${fails} failed`);
process.exit(fails ? 1 : 0);

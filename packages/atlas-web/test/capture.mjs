#!/usr/bin/env node
/* Reproducible viewer captures for the visualization workstream (VI00a).
   Usage: node test/capture.mjs [--set=baseline] [--out=captures] [--port=8094]
   Serves the built dist/, walks a fixed list of states and writes one PNG per
   state plus state.json with the numbers behind each picture. Pictures depend
   on the GPU and stay out of git; state.json is comparable across machines. */
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { serve } from './harness.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const args = Object.fromEntries(process.argv.slice(2).map((a) => {
  const m = a.match(/^--([^=]+)=(.*)$/);
  return m ? [m[1], m[2]] : [a.replace(/^--/, ''), true];
}));
const port = args.port || '8094';
const out = resolve(root, args.out || 'captures');
mkdirSync(out, { recursive: true });
const git = (...a) => execFileSync('git', a, { cwd: root, encoding: 'utf8' }).trim();
const VIEWPORT = { width: 1400, height: 820 };
const scaffoldView = JSON.parse(readFileSync(join(root, '../../data/views/scaffold.json'), 'utf8'));
const TILES = [...scaffoldView.placed, ...scaffoldView.gutter];

const SETS = {
  baseline: [
    ['e01-kinddef', () => { ATLAS_APP.setView('scaffold'); ATLAS_APP.setLane('kinddef'); ATLAS_APP.select('E01'); }],
    ['e02-kinddef', () => ATLAS_APP.select('E02')],
    ['e02-complex', () => ATLAS_APP.setLane('complex')],
    ['e02-real', () => ATLAS_APP.setLane('real')],
    ['global-h1e', () => {
      ATLAS_APP.setLane('kinddef'); ATLAS_APP.select('E01'); ATLAS_APP.setView('worlds'); ATLAS_APP.setChart('global');
      document.querySelector('input[name=ident][value=h1e]').click();
    }],
    ...[0, 1, 2, 3, 4].map((k) => ['wheel-detent-' + k,
      new Function(`ATLAS_APP.setView('wheel'); ATLAS_APP.select('E01'); ATLAS_APP.setTheta(${k});`)]),
    ['route-prime-step-1', () => { ATLAS_APP.setView('route'); ATLAS_APP.routeStep(0); }],
    ['route-prime-step-9', () => ATLAS_APP.routeStep(8)],
  ],
  walkthrough: [
    ['1-e01-selected', () => { ATLAS_APP.setView('scaffold'); ATLAS_APP.setLane('kinddef'); ATLAS_APP.select('E01'); }],
    ['2-followed-to-e02', () => document.querySelector('[data-act="follow:analytify"]').click()],
    ['3-complex-floor-1', () => document.querySelector('[data-act="lane:complex"]').click()],
    ['4-real-floor-2', () => document.querySelector('[data-act="lane:real"]').click()],
    ['5-returned-to-e01', () => document.querySelector('[data-act="return"]').click()],
  ],
  branches: [
    ['e01-offers', () => { ATLAS_APP.setView('scaffold'); ATLAS_APP.setLane('kinddef'); ATLAS_APP.select('E01'); }],
    ['e03-integral-model', () => document.querySelector('[data-act="follow:intmodel"]').click()],
    ['e05-de-rham', () => { ATLAS_APP.select('E01'); ATLAS_APP.follow('derham'); }],
    ['e05-without-embedding', () => document.querySelector('[data-act="choice:embedding"]').click()],
    ['e06-etale', () => { document.querySelector('[data-act="choice:embedding"]').click(); ATLAS_APP.select('E01'); ATLAS_APP.follow('ladic'); }],
    ['e06-complex-lens', () => ATLAS_APP.setLane('complex')],
    ['wheel-e01', () => { ATLAS_APP.setLane('kinddef'); ATLAS_APP.select('E01'); ATLAS_APP.setView('wheel'); ATLAS_APP.setTheta(1); }],
  ],
  twist: [
    ['q-iso', () => { ATLAS_APP.select('E01'); ATLAS_APP.compare('twist'); }],
    ...['j', 'sqrt2', 'trace-3', 'trace-5', 'trace-2'].map((o) => [o, new Function(`document.querySelector('[data-act="observe:${o}"]').click();`)]),
    ...['q-iso', 'j', 'sqrt2', 'trace-3', 'trace-5', 'trace-2'].map((o) => ['route-' + o, new Function(`if (ATLAS_APP.view() !== 'route') ATLAS_APP.setView('route'); document.querySelector('[data-act="observe:${o}"]').click();`)]),
  ],
  inclusions: [
    ['member', () => { ATLAS_APP.select('E01'); ATLAS_APP.compare('inclusions'); }],
    ...['forget', 'keep', 'move', 'genus', 'proper', 'scheme', 'cases', 'open', 'order'].map((o) => [o, new Function(`document.querySelector('[data-act="observe:${o}"]').click();`)]),
  ],
  square: [
    ['scaffold', () => ATLAS_APP.select('E04')],
    ['tether', () => ATLAS_APP.compare('classifier')],
    ...['universal', 'classify', 'restrict', 'identify', 'square', 'origin', 'coarse', 'example', 'extend', 'reversed', 'other-origin', 'same-j', 'no-comparison', 'doubling'].map((o) => [o, new Function(`document.querySelector('[data-act="observe:${o}"]').click();`)]),
    ...['square', 'example', 'reversed', 'no-comparison'].map((o) => ['route-' + o, new Function(`if (ATLAS_APP.view() !== 'route') ATLAS_APP.setView('route'); document.querySelector('[data-act="observe:${o}"]').click();`)]),
  ],
  circuit: [
    ['motive', () => { ATLAS_APP.select('E01'); ATLAS_APP.compare('langlands'); }],
    ...['etale', 'modularity', 'explicit', 'hasseweil', 'factor-3', 'factor-5', 'theorem', 'empty'].map((o) => [o, new Function(`document.querySelector('[data-act="observe:${o}"]').click();`)]),
    ...['motive', 'etale', 'hasseweil', 'factor-5', 'empty'].map((o) => ['route-' + o, new Function(`if (ATLAS_APP.view() !== 'route') ATLAS_APP.setView('route'); document.querySelector('[data-act="observe:${o}"]').click();`)]),
  ],
};

const { url, stop } = await serve(port);
const pw = await import('playwright');
let browser;
try { browser = await pw.chromium.launch(); }
catch {
  browser = await pw.chromium.launch({
    executablePath: process.env.PW_EXECUTABLE || '/opt/pw-browsers/chromium', args: ['--no-sandbox'],
  });
}
const page = await (await browser.newContext({ viewport: VIEWPORT, deviceScaleFactor: 2 })).newPage();
await page.goto(url);
await page.waitForFunction(() => window.ATLAS_APP?.ready, null, { timeout: 30000 });

const states = {};
for (const [name, act] of SETS[args.set || 'baseline']) {
  await page.evaluate(act);
  /* settled: every tile still for ten frames, to a tenth of a millimetre. The
     loop lives in the page: waitForFunction accepts a pending promise as true. */
  await page.evaluate(async (ids) => {
    const read = () => JSON.stringify(ids.map((i) => ATLAS_APP.tilePos(i)?.map((x) => +x.toFixed(4))));
    let last = read();
    for (let still = 0, n = 0; still < 10; n++) {
      if (n > 600) throw new Error('tiles never settled');
      await new Promise((r) => requestAnimationFrame(r));
      const now = read();
      still = now === last && ![ATLAS_APP.circuit(), ATLAS_APP.classes(), ATLAS_APP.square(), ATLAS_APP.graph()].some((l) => l?.moving) ? still + 1 : 0;
      last = now;
    }
  }, TILES);
  states[name] = await page.evaluate(() => {
    const e = ATLAS_APP.tilePos('E01');
    const f = ATLAS_APP.tilePos('E02');
    return {
      view: ATLAS_APP.view(), state: ATLAS_APP.state(), floors: ATLAS_APP.floors(),
      parked: ATLAS_APP.parked(),
      e02MinusE01: e && f ? e.map((x, i) => +(f[i] - x).toFixed(3)) : null,
      worlds: ATLAS_APP.view() === 'worlds' ? ATLAS_APP.worlds() : undefined,
      wheel: ATLAS_APP.view() === 'wheel' ? { parked: ATLAS_APP.wheel().parked.map((p) => p.id), legibility: ATLAS_APP.wheel().legibility } : undefined,
      step: ATLAS_APP.view() === 'route' ? ATLAS_APP.stepTitle() : undefined,
    };
  });
  await page.screenshot({ path: join(out, name + '.png') });
  console.log('captured', name);
}
writeFileSync(join(out, 'state.json'), JSON.stringify({
  set: args.set || 'baseline', viewport: VIEWPORT, deviceScaleFactor: 2, input: 'ATLAS_APP hooks',
  browser: 'chromium ' + browser.version(), revision: git('rev-parse', 'HEAD'),
  viewerModified: git('status', '--porcelain', '--', 'src', 'index.html', '../atlas-core/src', '../../data') !== '',
  states,
}, null, 1) + '\n');
await browser.close();
stop();

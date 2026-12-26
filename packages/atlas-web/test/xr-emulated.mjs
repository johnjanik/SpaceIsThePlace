#!/usr/bin/env node
/* S4 XR suite: drives the app's XR adapter end to end under IWER's emulated
   Meta Quest 3 (work plan: emulator acceptance before real-device acceptance).
   The page is opened with #xrtest, which makes main.ts install the emulated
   runtime (window.XRTEST.device) before its capability check runs; this
   script then enters a session and operates the controllers programmatically:
   trigger select, squeeze-drag reposition, right-stick lens wheel, exit.
   Usage: node test/xr-emulated.mjs [--url=http://host:port]
   Without --url it serves the built dist/ itself on port 8098. */
import { existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { serve } from './harness.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '..');
const args = Object.fromEntries(process.argv.slice(2).map((a) => {
  const m = a.match(/^--([^=]+)=(.*)$/);
  return m ? [m[1], m[2]] : [a.replace(/^--/, ''), true];
}));
let url = args.url;

let passes = 0, fails = 0;
const ok = (cond, name, detail = '') => {
  if (cond) { passes++; console.log('ok - ' + name); }
  else { fails++; console.log('not ok - ' + name + (detail ? ' :: ' + detail : '')); }
};

if (!existsSync(join(root, 'dist', 'assets'))) {
  console.error('dist/ missing: run `npm run build` first');
  process.exit(2);
}

let stop = () => {};
if (!url) ({ url, stop } = await serve(8098));

const pw = await import('playwright');
let browser;
try {
  browser = await pw.chromium.launch();
} catch {
  const fallback = process.env.PW_EXECUTABLE || '/opt/pw-browsers/chromium';
  browser = await pw.chromium.launch({ executablePath: fallback, args: ['--no-sandbox'] });
}
const ctx = await browser.newContext({ viewport: { width: 1600, height: 950 } });
const page = await ctx.newPage();
const pageErrors = [];
page.on('pageerror', (e) => pageErrors.push(e.message));

await page.goto(url + '#xrtest', { timeout: 15000 });
await page.waitForFunction(() => window.ATLAS_APP && window.ATLAS_APP.ready, null, { timeout: 30000 });

ok(await page.evaluate(() => !!(window.XRTEST && window.XRTEST.device)), 'IWER device installed under #xrtest');
const mode = await page.evaluate(() => ATLAS_APP.xrMode);
ok(mode === 'immersive-ar', 'capability selection picks passthrough on a Quest 3 profile', mode);

// enter the session programmatically (world.launchXR routes through IWSDK)
await page.evaluate(() => ATLAS_APP.launchXR());
await page.waitForFunction(() => ATLAS_APP.xrPresenting(), null, { timeout: 15000 });
ok(true, 'immersive session presents');

// let the XR frame loop settle so controller poses propagate
await page.waitForTimeout(600);

// trigger select: park the right controller just in front of a known tile,
// aiming straight down -Z (the emulated controller's default orientation)
const selected = await page.evaluate(async () => {
  const dev = window.XRTEST.device;
  const ctl = dev.controllers.right;
  const t = ATLAS_APP.tilePos('A05');
  if (!t) return 'tile missing';
  ctl.position.set(t[0], t[1], t[2] + 0.18);
  ctl.quaternion.set(0, 0, 0, 1);
  await new Promise((r) => setTimeout(r, 300));
  ctl.updateButtonValue('trigger', 1);
  await new Promise((r) => setTimeout(r, 200));
  ctl.updateButtonValue('trigger', 0);
  await new Promise((r) => setTimeout(r, 300));
  return ATLAS_APP.state().sel;
});
ok(selected === 'A05', 'controller trigger selects the aimed record', String(selected));

// squeeze-drag: grab with the right grip, move 0.3 m in +x, release;
// the model group (and so every tile's world position) must follow
const moved = await page.evaluate(async () => {
  const dev = window.XRTEST.device;
  const ctl = dev.controllers.right;
  const before = ATLAS_APP.tilePos('A05');
  ctl.updateButtonValue('squeeze', 1);
  await new Promise((r) => setTimeout(r, 200));
  const x0 = ctl.position.x;
  for (let i = 1; i <= 6; i++) {
    ctl.position.x = x0 + (0.3 * i) / 6;
    await new Promise((r) => setTimeout(r, 60));
  }
  await new Promise((r) => setTimeout(r, 200));
  ctl.updateButtonValue('squeeze', 0);
  const after = ATLAS_APP.tilePos('A05');
  return after[0] - before[0];
});
ok(Math.abs(moved - 0.3) < 0.03, 'squeeze-drag moves the model 0.3 m in x', moved.toFixed(4));

// right-stick lens wheel: in the wheel view the x axis nudges theta
const dTheta = await page.evaluate(async () => {
  ATLAS_APP.setView('wheel');
  ATLAS_APP.setTheta(0);
  await new Promise((r) => setTimeout(r, 300));
  const t0 = ATLAS_APP.wheel().theta;
  const ctl = window.XRTEST.device.controllers.right;
  ctl.updateAxes('thumbstick', 0.9, 0);
  await new Promise((r) => setTimeout(r, 500));
  ctl.updateAxes('thumbstick', 0, 0);
  return ATLAS_APP.wheel().theta - t0;
});
ok(dTheta > 0.05, 'right stick advances the lens wheel', dTheta.toFixed(4));

// the E01 walkthrough by controller alone: select, follow the arc, change lens, return
const walk = await page.evaluate(async () => {
  const ctl = window.XRTEST.device.controllers.right;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const press = async (id) => { ctl.updateButtonValue(id, 1); await wait(150); ctl.updateButtonValue(id, 0); await wait(200); };
  const push = async (x) => { ctl.updateAxes('thumbstick', x, 0); await wait(200); ctl.updateAxes('thumbstick', 0, 0); await wait(900); };
  const aim = async (at) => { ctl.position.set(at[0], at[1], at[2] + 0.12); ctl.quaternion.set(0, 0, 0, 1); await wait(250); await press('trigger'); };
  const out = {};
  ATLAS_APP.setView('scaffold');
  ATLAS_APP.setLane('kinddef');
  await wait(900);
  await aim(ATLAS_APP.tilePos('E01'));
  out.selected = ATLAS_APP.state().sel;
  await aim(ATLAS_APP.arcPos('analytify'));
  await wait(300);
  out.followed = [ATLAS_APP.state().sel, ATLAS_APP.state().crossing, ATLAS_APP.onFloor('E02')];
  await push(1); // kind defaults -> real
  await push(1); // real -> complex
  out.complex = [ATLAS_APP.state().lane, ATLAS_APP.onFloor('E02')];
  out.panel = ATLAS_APP.xrPanelText();
  await push(-1);
  out.real = [ATLAS_APP.state().lane, ATLAS_APP.onFloor('E02')];
  await press('b-button');
  await wait(900);
  out.back = [ATLAS_APP.state().sel, ATLAS_APP.state().lane, ATLAS_APP.state().crossing, ATLAS_APP.onFloor('E01')];
  return out;
});
ok(walk.selected === 'E01' && walk.followed.join() === 'E02,analytify,2', 'trigger selects E01 and follows its arc to E02', JSON.stringify(walk));
ok(walk.complex.join() === 'complex,1' && walk.real.join() === 'real,2', 'right stick steps the lens and E02 changes floors', JSON.stringify(walk));
ok(/E02 · floor 1 · complex dimension/.test(walk.panel) && /Way back:/.test(walk.panel), 'the spatial panel explains the move', walk.panel);
ok(walk.back.join() === 'E01,kinddef,,1', 'B returns to E01 in the original lens', JSON.stringify(walk.back));

// a branch without a tile: point at its plate; then step the twist comparison
const more = await page.evaluate(async () => {
  const ctl = window.XRTEST.device.controllers.right;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const press = async (id) => { ctl.updateButtonValue(id, 1); await wait(150); ctl.updateButtonValue(id, 0); await wait(200); };
  const push = async (x) => { ctl.updateAxes('thumbstick', x, 0); await wait(200); ctl.updateAxes('thumbstick', 0, 0); await wait(900); };
  const out = {};
  const at = ATLAS_APP.platePos('E05');
  ctl.position.set(at[0], at[1], at[2] + 0.12);
  ctl.quaternion.set(0, 0, 0, 1);
  await wait(250);
  await press('trigger');
  out.plate = [ATLAS_APP.state().sel, ATLAS_APP.state().crossing];
  out.platePanel = ATLAS_APP.xrPanelText();
  await press('b-button');
  await wait(600);
  ATLAS_APP.compare('twist', 'trace-3');
  await wait(600);
  await push(1);
  out.stepped = [ATLAS_APP.state().compare, ATLAS_APP.state().observe];
  out.twistPanel = ATLAS_APP.xrPanelText();
  ATLAS_APP.setView('route');
  await wait(300);
  await push(1);
  await push(1);
  out.end = [ATLAS_APP.view(), ATLAS_APP.state().observe, ATLAS_APP.path().stops.length];
  const stop = ATLAS_APP.chipPos('sqrt2');
  ctl.position.set(stop[0], stop[1], stop[2] + 0.12);
  await wait(250);
  await press('trigger');
  out.walked = ATLAS_APP.state().observe;
  out.pathPanel = ATLAS_APP.xrPanelText();
  await press('b-button');
  await wait(600);
  out.back = [ATLAS_APP.state().sel, ATLAS_APP.state().compare, ATLAS_APP.view()];
  return out;
});
ok(more.plate.join() === 'E05,derham' && /E05 · 2, dimension over ℚ, no floor/.test(more.platePanel), 'trigger follows a plate to E05', JSON.stringify(more));
ok(more.stepped.join() === 'twist,trace-5' && /Point count at 5: different values/.test(more.twistPanel), 'right stick steps the observation', JSON.stringify(more));
ok(more.end.join() === 'route,trace-2,6' && more.walked === 'sqrt2' && /isomorphic/.test(more.pathPanel) && /Way back:/.test(more.pathPanel), 'in Route the stick stops at the last step and the trigger picks a stop', JSON.stringify(more));
ok(more.back.join() === 'E01,,scaffold', 'B leaves the comparison for E01', JSON.stringify(more.back));

// the circuit through the global chart: the stick steps it, the trigger reaches the empty position
const tour = await page.evaluate(async () => {
  const ctl = window.XRTEST.device.controllers.right;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const press = async (id) => { ctl.updateButtonValue(id, 1); await wait(150); ctl.updateButtonValue(id, 0); await wait(200); };
  const push = async (x) => { ctl.updateAxes('thumbstick', x, 0); await wait(200); ctl.updateAxes('thumbstick', 0, 0); await wait(900); };
  const aim = async (id) => { const at = ATLAS_APP.chipPos(id); ctl.position.set(at[0], at[1], at[2] + 0.12); ctl.quaternion.set(0, 0, 0, 1); await wait(250); await press('trigger'); };
  const out = {};
  ATLAS_APP.compare('langlands', 'factor-3');
  await wait(900);
  await push(1);
  out.stepped = [ATLAS_APP.view(), ATLAS_APP.state().observe, ATLAS_APP.worlds().chart, ATLAS_APP.worlds().ident];
  out.factor = ATLAS_APP.xrPanelText();
  await aim('empty');
  out.empty = ATLAS_APP.state().observe;
  out.emptyPanel = ATLAS_APP.xrPanelText();
  ATLAS_APP.setView('route');
  await wait(300);
  await aim('modularity');
  out.card = [ATLAS_APP.view(), ATLAS_APP.state().observe, ATLAS_APP.circuit().links.length];
  await press('b-button');
  await wait(600);
  out.back = [ATLAS_APP.state().sel, ATLAS_APP.state().compare, ATLAS_APP.view()];
  return out;
});
ok(tour.stepped.join() === 'worlds,factor-5,global,h1e' && /1 \+ 2T \+ 5T²/.test(tour.factor), 'right stick steps the circuit on its chart', JSON.stringify(tour));
ok(tour.empty === 'empty' && /nothing is compared/.test(tour.emptyPanel), 'trigger on the empty position explains it', JSON.stringify(tour));
ok(tour.card.join() === 'route,modularity,4' && tour.back.join() === 'E01,,scaffold', 'the route is picked by card and B returns to E01', JSON.stringify(tour));

// the classes of E01 in place of the scaffold: the stick steps them, the trigger reaches a dot and a chip
const kinds = await page.evaluate(async () => {
  const ctl = window.XRTEST.device.controllers.right;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const press = async (id) => { ctl.updateButtonValue(id, 1); await wait(150); ctl.updateButtonValue(id, 0); await wait(200); };
  const push = async (x) => { ctl.updateAxes('thumbstick', x, 0); await wait(200); ctl.updateAxes('thumbstick', 0, 0); await wait(900); };
  const aim = async (id) => { const at = ATLAS_APP.chipPos(id); ctl.position.set(at[0], at[1], at[2] + 0.12); ctl.quaternion.set(0, 0, 0, 1); await wait(250); await press('trigger'); };
  const out = {};
  ATLAS_APP.compare('inclusions', 'member');
  await wait(900);
  await push(1);
  out.stepped = [ATLAS_APP.view(), ATLAS_APP.state().observe, ATLAS_APP.classes().picture, ATLAS_APP.classes().origin];
  out.panel = ATLAS_APP.xrPanelText();
  await aim('open');
  await wait(900);
  out.open = [ATLAS_APP.state().observe, ATLAS_APP.classes().open];
  out.openPanel = ATLAS_APP.xrPanelText();
  await press('b-button');
  await wait(600);
  out.back = [ATLAS_APP.state().sel, ATLAS_APP.state().compare, ATLAS_APP.view()];
  return out;
});
ok(kinds.stepped.join() === 'scaffold,forget,regions,false' && /O is forgotten/.test(kinds.panel) && /the object changes/.test(kinds.panel), 'right stick forgets the origin, and the panel names the arrow', JSON.stringify(kinds));
ok(kinds.open.join() === 'open,true' && /nobody knows/.test(kinds.openPanel) && kinds.back.join() === 'E01,,scaffold', 'trigger opens the undecided overlap and B returns to E01', JSON.stringify(kinds));

// the square over E04: its line opens it, the stick steps it, the trigger reaches a corner and a station
const quad = await page.evaluate(async () => {
  const ctl = window.XRTEST.device.controllers.right;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const press = async (id) => { ctl.updateButtonValue(id, 1); await wait(150); ctl.updateButtonValue(id, 0); await wait(200); };
  const push = async (x) => { ctl.updateAxes('thumbstick', x, 0); await wait(200); ctl.updateAxes('thumbstick', 0, 0); await wait(1100); };
  const point = async (at) => { ctl.position.set(at[0], at[1], at[2] + 0.12); ctl.quaternion.set(0, 0, 0, 1); await wait(250); await press('trigger'); };
  const out = {};
  ATLAS_APP.select('E04');
  await wait(900);
  out.hint = ATLAS_APP.xrPanelText();
  await point(ATLAS_APP.arcPos('classif'));
  await wait(1900);
  out.opened = [ATLAS_APP.view(), ATLAS_APP.state().observe, ATLAS_APP.square()?.tether];
  await push(1);
  out.stepped = [ATLAS_APP.state().observe, ATLAS_APP.square().nodes.U];
  out.panel = ATLAS_APP.xrPanelText();
  await point(ATLAS_APP.chipPos('doubling'));
  await wait(1500);
  out.broken = [ATLAS_APP.state().observe, ATLAS_APP.square().cell];
  out.brokenPanel = ATLAS_APP.xrPanelText();
  ATLAS_APP.setView('route');
  await wait(1200);
  await point(ATLAS_APP.chipPos('square'));
  await wait(1200);
  out.route = [ATLAS_APP.view(), ATLAS_APP.state().observe, ATLAS_APP.graph().stations.length];
  await press('b-button');
  await wait(600);
  out.back = [ATLAS_APP.state().sel, ATLAS_APP.state().compare, ATLAS_APP.view()];
  return out;
});
ok(/light red line/.test(quad.hint) && quad.opened.join() === 'scaffold,tether,true' && quad.stepped.join() === 'universal,ok' && /This step needs E04 and curves with an origin\. It gives U\./.test(quad.panel), 'the light line opens the square, and the right stick builds its first step', JSON.stringify(quad));
ok(quad.broken.join() === 'doubling,commutes' && /So the step Comparison fails\./.test(quad.brokenPanel) && quad.route.join() === 'route,square,5' && quad.back.join() === 'E04,,scaffold', 'trigger breaks a step, the route is picked by chip, and B returns to E04', JSON.stringify(quad));

// two laps through all fifteen steps by the stick: the pictures it leaves are given back
const laps = await page.evaluate(async () => {
  const ctl = window.XRTEST.device.controllers.right;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  ATLAS_APP.compare('classifier');
  await wait(1900);
  const out = [];
  for (let lap = 0; lap < 2; lap++) {
    for (let i = 0; i < 15; i++) { ctl.updateAxes('thumbstick', 1, 0); await wait(80); ctl.updateAxes('thumbstick', 0, 0); await wait(80); }
    await wait(1200);
    const { geometries, textures } = ATLAS_APP.renderInfo();
    out.push([ATLAS_APP.state().observe, geometries, textures]);
  }
  return out;
});
ok(laps[0][0] === 'tether' && laps[0].join() === laps[1].join(), 'two laps by the right stick leave no geometry or texture behind', JSON.stringify(laps));

// exit and recover
await page.evaluate(() => ATLAS_APP.exitXR());
await page.waitForFunction(() => !ATLAS_APP.xrPresenting(), null, { timeout: 10000 });
ok(true, 'session ends cleanly');
const floors = await page.evaluate(() => ATLAS_APP.floors());
ok(Array.isArray(floors) && floors.length === 10, 'app state intact after exit');

ok(pageErrors.length === 0, 'zero page errors', pageErrors.join(' | '));

await browser.close();
stop();
console.log(`# xr-emulated: ${passes} passed, ${fails} failed`);
process.exit(fails ? 1 : 0);

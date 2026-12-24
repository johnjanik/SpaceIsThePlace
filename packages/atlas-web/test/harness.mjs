/* Shared pieces for the browser tests: serve dist/, launch a browser, count results. */
import { spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const root = join(dirname(fileURLToPath(import.meta.url)), '..');

export function cliArgs() {
  return Object.fromEntries(process.argv.slice(2).map((a) => {
    const m = a.match(/^--([^=]+)=(.*)$/);
    return m ? [m[1], m[2]] : [a.replace(/^--/, ''), true];
  }));
}

/** Serve dist/ of this checkout. A server that already answers on the port may belong to another one, so it is refused. */
export async function serve(port) {
  if (!existsSync(join(root, 'dist', 'assets'))) {
    console.error('dist/ missing: run `npm run build` first');
    process.exit(2);
  }
  const url = `http://localhost:${port}/`;
  const answers = () => fetch(url).then(() => true, () => false);
  if (await answers()) throw new Error(`port ${port} is taken: stop the server there, it may serve another build`);
  // Started without npx, because a signal to npx leaves the server behind.
  const server = spawn(process.execPath, [join(root, 'node_modules/vite/bin/vite.js'), 'preview', '--port', String(port), '--strictPort'], { cwd: root, stdio: 'ignore' });
  const stop = () => server.kill();
  process.on('exit', stop);
  for (let i = 0; i < 100; i++) {
    if (await answers()) return { url, stop };
    await new Promise((r) => setTimeout(r, 100));
  }
  stop();
  throw new Error('preview server did not start on ' + port);
}

export async function launch(name = 'chromium') {
  const pw = await import('playwright');
  try { return await pw[name].launch(); }
  catch (err) {
    if (name !== 'chromium') throw err;
    return pw.chromium.launch({ executablePath: process.env.PW_EXECUTABLE || '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
  }
}

export function counter() {
  let passes = 0, fails = 0;
  return {
    ok(cond, name, detail = '') {
      if (cond) { passes++; console.log('ok - ' + name); }
      else { fails++; console.log('not ok - ' + name + (detail === '' ? '' : ' :: ' + (typeof detail === 'string' ? detail : JSON.stringify(detail)))); }
    },
    done(label) { console.log(`# ${label}: ${passes} passed, ${fails} failed`); return fails ? 1 : 0; },
  };
}

/** Wait until the listed tiles have stopped moving. waitForFunction would accept a pending promise as true. */
export const settle = (page, ids = ['E01', 'E02', 'C01', 'A05', 'H02']) => page.evaluate(async (list) => {
  const read = () => JSON.stringify(list.map((i) => ATLAS_APP.tilePos(i)?.map((x) => +x.toFixed(4))));
  let last = read();
  for (let still = 0, n = 0; still < 10; n++) {
    if (n > 600) throw new Error('tiles never settled');
    await new Promise((r) => requestAnimationFrame(r));
    const now = read();
    still = now === last ? still + 1 : 0;
    last = now;
  }
}, ids);

/** Open the app at a link and wait until it is at rest; page errors collect in one list.
    The claims in the built app are read as if nobody had signed them, or with `signed` as if somebody had
    signed every one that is not blocked. So a real signature changes no expectation here. */
export function opener(ctx, url, signed = false) {
  const errors = [];
  const [from, to] = signed ? ['reviewer-ready', 'accepted'] : ['accepted', 'reviewer-ready'];
  const status = ctx.route('**/assets/index-*.js', async (route) => {
    const response = await route.fetch();
    await route.fulfill({ response, body: (await response.text()).replaceAll(`"editStatus":"${from}"`, `"editStatus":"${to}"`) });
  });
  const open = async (hash = '') => {
    await status;
    const p = await ctx.newPage();
    p.on('pageerror', (e) => errors.push(e.message));
    await p.goto(url + hash);
    await p.waitForFunction(() => window.ATLAS_APP?.ready, null, { timeout: 30000 });
    await p.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
    await settle(p);
    return p;
  };
  return { open, errors };
}
export const read = (p) => p.evaluate(() => ({
  ...ATLAS_APP.state(), pose: ATLAS_APP.pose(), ruler: ATLAS_APP.ruler(), floors: ATLAS_APP.floors(), parked: ATLAS_APP.parked().length,
  e01: ATLAS_APP.onFloor('E01'), e02: ATLAS_APP.onFloor('E02'), text: document.querySelector('#insp').textContent, live: document.querySelector('#live').textContent,
}));
export const act = async (p, what) => { await p.click(`[data-act="${what}"]`); await settle(p); };
export const clickAt = async (p, id) => { const [x, y] = await p.evaluate((i) => ATLAS_APP.screenPos(i), id); await p.mouse.click(x, y); };
const near = (a, b) => a.length === b.length && a.every((v, i) => Math.abs(v - b[i]) < 1e-9);
export const same = (a, b) => near(a.p, b.p) && near(a.r, b.r) && Math.abs(a.s - b.s) < 1e-9;
/** What the renderer holds, read after two drawn frames. */
export const renderInfo = (p) => p.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r(ATLAS_APP.renderInfo())))));

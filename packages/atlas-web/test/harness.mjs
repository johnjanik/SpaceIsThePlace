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

export async function serve(port) {
  if (!existsSync(join(root, 'dist', 'assets'))) {
    console.error('dist/ missing: run `npm run build` first');
    process.exit(2);
  }
  const server = spawn('npx', ['vite', 'preview', '--port', String(port), '--strictPort'], { cwd: root, stdio: 'ignore' });
  const url = `http://localhost:${port}/`;
  for (let i = 0; i < 100; i++) {
    try { if ((await fetch(url)).ok) return { url, stop: () => server.kill() }; } catch { /* not up yet */ }
    await new Promise((r) => setTimeout(r, 100));
  }
  server.kill();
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

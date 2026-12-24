#!/usr/bin/env node
/* The atlas after a first release: every claim that is not blocked is read as
   signed, and only signed claims count. All demonstrations must stay open.
   Usage: node test/signed.mjs [--browser=chromium|webkit] [--port=8096] */
import { act, clickAt, cliArgs, counter, launch, opener, read, serve, settle } from './harness.mjs';

const args = cliArgs();
const name = args.browser || 'chromium';
const { ok, done } = counter();
const { url, stop } = await serve(args.port || 8096);
const browser = await launch(name);
const ctx = await browser.newContext({ viewport: { width: 1000, height: 640 }, reducedMotion: 'reduce' });
const { open, errors } = opener(ctx, url, true);
const all = (text) => { const m = text.match(/(\d+) of (\d+) (?:cited )?claims accepted/); return !!m && +m[1] > 0 && m[1] === m[2]; };
const strict = async (hash) => { const p = await open(hash); await p.check('#acceptedOnly'); await settle(p); return p; };

async function branches() {
  const p = await strict();
  await clickAt(p, 'E01');
  await settle(p);
  for (const [way, to] of [['analytify', 'E02'], ['intmodel', 'E03'], ['derham', 'E05'], ['ladic', 'E06']]) {
    await act(p, 'follow:' + way);
    const s = await read(p);
    ok(s.sel === to && all(s.text) && !/not accepted yet/.test(s.text), `${way} leads to ${to}, and all its claims are accepted`, s.text.match(/\d+ of \d+ claims accepted/)?.[0]);
    await act(p, 'return');
    await p.waitForFunction(() => ATLAS_APP.state().crossing === null);
    await settle(p);
  }
  await p.close();
}

async function twist() {
  const p = await strict('#view=route&anchor=E01&compare=twist&observe=trace-5');
  await p.waitForFunction(() => ATLAS_APP.path() && !ATLAS_APP.path().moving, null, { timeout: 8000 });
  const { path, text } = await p.evaluate(() => ({ path: ATLAS_APP.path(), text: document.querySelector('#insp').textContent }));
  ok(all(text) && path.stops.filter((s) => s.id !== 'trace-2').every((s) => s.reach.every((x) => x === 1)), 'twist: every line with a value reaches its card', path.stops.map((s) => [s.id, s.reach]));
  await p.close();
}

async function circuit() {
  const p = await strict('#anchor=E01&compare=langlands&observe=theorem');
  const now = async () => { await p.waitForFunction(() => !ATLAS_APP.circuit()?.moving, null, { timeout: 8000 }); return p.evaluate(() => ({ ...ATLAS_APP.circuit(), text: document.querySelector('#insp').textContent })); };
  const s = await now();
  ok(all(s.text) && s.links.length === 4 && s.links.every((l) => l.reach === 1), 'circuit: four links reach their ends', s.links);
  ok(s.empty === 'empty: no comparison for E', 'circuit: a signature fills no empty position', s.empty);
  await p.click('[data-act="observe:factor-5"]');
  const f = await now();
  ok(/1 \+ 2T/.test(f.text) && !/not accepted yet/.test(f.text), 'circuit: the factor at 5 is shown');
  await p.close();
}

async function classes() {
  const p = await strict('#anchor=E01&compare=inclusions&observe=forget');
  const now = async () => { await p.waitForFunction(() => !ATLAS_APP.classes()?.moving, null, { timeout: 8000 }); return p.evaluate(() => ({ ...ATLAS_APP.classes(), text: document.querySelector('#insp').textContent })); };
  const s = await now();
  ok(all(s.text) && s.arrows.every((a) => a.ok) && s.regions.every((r) => r.solid), 'inclusions: every arrow and every boundary is drawn', s.arrows);
  await p.click('[data-act="observe:open"]');
  const o = await now();
  ok(o.open && o.notes.includes('?') && /nobody knows/.test(o.text) && !/not accepted yet/.test(o.text), 'inclusions: a signature decides no open question', o.notes);
  await p.close();
}

async function square() {
  const p = await strict('#anchor=E04&compare=classifier&observe=square');
  const now = async () => { await p.waitForFunction(() => !(ATLAS_APP.square() ?? ATLAS_APP.graph())?.moving, null, { timeout: 8000 }); return p.evaluate(() => ({ ...ATLAS_APP.square(), graph: ATLAS_APP.graph(), text: document.querySelector('#insp').textContent })); };
  const s = await now();
  ok(all(s.text) && s.cell === 'cartesian' && s.arrows.every((a) => a.look === 'whole' || a.look === 'none'), 'square: every arrow arrives and the square closes', s.arrows);
  await p.click('[data-act="observe:doubling"]');
  const d = await now();
  ok(d.cell === 'commutes' && /The step “Comparison” fails: x ↦ 2x sends 4 rational points to O/.test(d.text) && !/not accepted yet/.test(d.text), 'square: a signature repairs no broken step', d.cell);
  await p.click('[data-act="view:route"]');
  await p.waitForFunction(() => ATLAS_APP.graph());
  ok((await now()).graph.stations.map((x) => x.state).join() === 'ok,ok,ok,broken,waiting', 'square: nor on the route', (await now()).graph.stations);
  await p.close();
}

await Promise.all([branches().then(square), twist(), circuit().then(classes)]);
ok(errors.length === 0, 'zero page errors', errors.join(' | '));
await browser.close();
stop();
process.exit(done(name + ' signed'));

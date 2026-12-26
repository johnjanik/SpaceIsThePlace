/* The inspector's reading of VI02: the five steps with what goes into each and
   what comes out, which of them a change breaks, and every arrow of the picture
   as a sentence. So nothing is told by color, place or movement alone. */
import type { AtlasData, SquareView, StepState } from '@atlas/core';
import { esc } from './cards';
import { act, cites, evidenceHTML, low as say, stopHTML, unavailable } from './crossing-card';

const minus = (n: number) => String(n).replace('-', '−');
const pointText = (p: [number, number]) => `(${p.map(minus).join(', ')})`;

const STATE: Record<StepState, [string, string]> = {
  ahead: ['changed', 'still ahead'],
  ok: ['kept', 'holds'],
  broken: ['lost', 'fails'],
  waiting: ['changed', 'waits'],
  omitted: ['lost', 'left out'],
  unavailable: ['lost', 'unavailable'],
};

/** What a step takes and what it makes. No arrow, because an arrow is a map here. */
const flow = (s: SquareView['steps'][number]) => `needs ${s.inputs.map((t) => t.label).join(', ')} · gives ${s.output.label}`;

/** What the stop comes to, in a few words. */
function outcome(v: SquareView): { text: string; tone: 'yes' | 'no' | 'none' } {
  const { stop: s, step, set } = v;
  const w = set.worked.numbers;
  const alpha = set.terms.alpha.label;
  const [failed, missing] = (['broken', 'unavailable'] as const).map((x) => v.steps.find((y) => y.state === x));
  if (!v.verdict.ok) return { text: 'unavailable', tone: 'none' };
  if (failed) return { text: `The step “${failed.label}” fails: ${failed.verdict.reason}.`, tone: 'no' };
  if (missing) return { text: `The step “${missing.label}” is not available: ${missing.verdict.reason}.`, tone: 'none' };
  if (step) return { text: flow(step), tone: 'yes' };
  if (s.picture === 'origin') return { text: ['E01', 'P', 'U'].map((n) => set.nodes[n].mark).join(' ↦ ') + ` over ${set.members[0].label}`, tone: 'yes' };
  if (s.picture === 'line') return { text: `${set.members[0].label} and ${set.members[1].label}: two points of ${set.nodes.E04.label} over ℚ, one number`, tone: 'none' };
  if (s.picture === 'chart') return { text: `${alpha} is ${w.map}`, tone: 'yes' };
  if (s.picture === 'field') return { text: `both orders give ${pointText(w.orders[0])}`, tone: 'yes' };
  return { text: 'a line for the reader, no map', tone: 'none' };
}

/** The five steps. Each names its inputs, so a missing one can be seen. */
function stepsHTML(v: SquareView): string {
  const now = v.stop.step ?? v.stop.breaks;
  return '<h3>The five steps</h3><ol class="steps nest">' + v.steps.map((s) => {
    const [tone, word] = STATE[s.state];
    return '<li' + (s.id === now ? ' aria-current="step"' : '') + '><b>' + esc(s.label) + '</b> <span class="st ' + tone + '">' + word + '</span><br><span class="io">' + say(flow(s)) + '</span>' +
      (s.verdict.ok || s.state === 'ahead' ? '' : '<br>' + say(s.verdict.reason)) + '<span class="ref">type ' + esc(s.type) + ' · ' + cites(s.witness) + '</span></li>';
  }).join('') + '</ol>';
}

const table = (head: string[], rows: string[][]) => '<table><thead><tr>' + head.map((h) => '<th>' + say(h) + '</th>').join('') + '</tr></thead><tbody>' + rows.map((r) => '<tr>' + r.map((c, i) => '<td' + (i ? '' : ' class="p"') + '>' + say(c) + '</td>').join('') + '</tr>').join('') + '</tbody></table>';

/** The numbers of the example, as far as this step uses them. */
function numbersHTML(v: SquareView): string {
  const { set, stop: s } = v;
  const w = set.worked.numbers;
  const alpha = set.terms.alpha.label;
  const change = s.change?.kind;
  /* The curve of a point that is no lift of f_E is not P. */
  const [e, other] = [set.nodes.E01.label, change === 'lift' ? set.members.find((m) => m.id === v.over)!.label : set.nodes.P.label];
  const curves = table(['', `point of ${set.nodes.W.label}`, 'equation', 'discriminant', 'j'], [[e, w.source] as const, [other, v.lift] as const].map(([name, c]) => [name, pointText(c.at), c.equation, minus(c.discriminant), c.j]));
  /* On P the point at infinity has a name of its own, as on the stage. */
  const sends = (to: string) => table([`x on ${set.nodes.E01.label}`, to], v.sends.map(([p, q]) => [p, change !== 'map' && q === 'O' ? set.nodes.P.mark! : q]));
  if (change === 'map') return sends('2x');
  if (change === 'origin') return sends(`${alpha}(x) on ${set.nodes.P.label}`) + table(['marked point', ''], [[`on ${set.nodes.E01.label}`, pointText((s.change as { point: [number, number] }).point)], [`on ${set.nodes.P.label}`, `${set.nodes.P.mark}, the point at infinity`]]);
  if (change === 'omit') return table(['Both keep the origins', ''], [['one', w.map], ['the other', w.second]]);
  if (change === 'lift') return curves + table([`An isomorphism from ${e} to ${other} that keeps the origins`, ''], [['over ℚ', `needs ${w.twist.needs}, so there is none`], ['over ' + w.field, w.twist.map]]);
  if (s.picture === 'field') return table(['Order', `point of ${set.nodes.W.label}`], [['scale, then extend', pointText(w.orders[0])], ['extend, then scale', pointText(w.orders[1])]]);
  return curves + table([alpha, ''], [[`from ${set.nodes.E01.label} to ${set.nodes.P.label}`, w.map], ['back', w.inverse]]) + sends(`${alpha}(x) on ${set.nodes.P.label}`);
}

/** The origin in its three places. */
function marksHTML(v: SquareView): string {
  const { E01, P, U } = v.set.nodes;
  return table(['where', 'mark'], [E01, P, U].map((n) => [`${n.label}, ${n.text}`, n.mark!]));
}

/** Family, classifier and coarse line side by side, and the two curves with one number. */
function threeHTML(v: SquareView): string {
  const { nodes, members, arrows } = v.set;
  return table(['', 'its points'], ['U', 'E04', 'line'].map((n) => [nodes[n].label, nodes[n].text])) +
    table(['curve', 'equation', arrows.find((a) => a.to === 'line')!.label], members.slice(0, 2).map((m) => [m.label, m.equation, m.j]));
}

/** The signs of the picture that belong to no single arrow. */
function signs(v: SquareView): string[] {
  const nodes = v.corners;
  const [a, b] = v.set.entries;
  return [
    `The boxes ${a} and ${b} are two entries of this atlas.` + (v.stop.picture === 'tether' ? ' The dashed line joins them. It helps to find the way and stands for no map.' : ''),
    'Each curve is drawn by its real points. The plane is bent so that the point at infinity stands at the top.',
    ...(v.angles.length ? [`A right angle at ${v.angles.map((n) => nodes[n].label).join(' and at ')} marks a pullback.`] : []),
    ...(v.joins ? [`The double arrow joins the two ways from ${nodes[v.joins].label} to ${nodes[a].label}.` + (v.angles.includes(v.joins) && v.angles.length === 1 ? ' It stands for φ.' : ' They agree.')] : []),
  ];
}

/** Every arrow of the step as a sentence, with where it starts and ends. */
function arrowsHTML(v: SquareView): string {
  const nodes = v.corners;
  return '<details data-key="arrows"><summary>The square in words</summary>' + signs(v).map((t) => '<div class="tnote">' + say(t) + '</div>').join('') + '<ul class="steps nest">' + v.arrows.filter((a) => a.drawn).map((a) =>
    '<li><b>' + say(nodes[a.from].label) + ' &rarr; ' + say(nodes[a.to].label) + '</b> ' + (a.label ? '<span class="io">' + say(a.label) + '</span> ' : '') + '<br>' + say(a.text) + (a.verdict.ok || a.state === 'ahead' ? '' : ' <span class="xoff">' + say(a.verdict.reason) + '</span>') +
    '<span class="ref">' + (a.step ? esc(v.steps.find((s) => s.id === a.step)!.label) + ', ' + STATE[a.state][1] : cites(a.claims!)) + '</span></li>').join('') + '</ul>' +
    Object.values(v.terms).map((t) => '<div class="tnote"><b>' + say(t.label) + '</b> ' + say(t.text) + '</div>').join('') + '</details>';
}

export function squareCardHTML(data: AtlasData, v: SquareView, route: boolean, from: string): string {
  const { set, stop: s } = v;
  const n = set.stops.indexOf(s) + 1;
  const out = outcome(v);
  const groups = [...new Set(set.stops.map((x) => x.group))];
  const settled = s.claims.every((c) => data.evidence!.claims[c]?.mathStatus === 'established');
  const ok = v.verdict.ok;
  return '<div class="trail"><span>The square over <b>' + esc(set.anchor) + '</b></span>' + act('return', '&larr; Return to ' + esc(from)) + '</div>' +
    '<div class="obs groups">' + groups.map((g) => '<div role="group" aria-label="' + esc(g) + '"><span>' + esc(g) + '</span>' + set.stops.filter((x) => x.group === g).map((x) => act('observe:' + x.id, say(x.short), ' aria-pressed="' + (x.id === s.id) + '"')).join('') + '</div>').join('') + '</div>' +
    '<div class="far upright">Turn the phone sideways to see the picture.</div>' +
    '<div class="kind">' + (route ? 'route step ' : 'picture ') + n + ' of ' + set.stops.length + ' · ' + esc(s.group) + '</div><div class="iname">' + esc(s.label) + '</div>' +
    (n === 1 ? '<h3>' + say(set.label) + '</h3><div>' + say(ok ? set.text : `The steps build a square from the curve ${set.nodes.E01.label}, the base ${set.nodes.SpecQ.label} and the stack ${set.nodes.E04.label}.`) + '</div>' : '') +
    '<div class="outcome ' + out.tone + '"><b>' + say(out.text) + '</b></div>' + unavailable(v.verdict) +
    (ok ? '<div class="why">' + say(s.says) + ' <span class="ref">' + esc(cites([...s.claims, ...(s.cites ?? [])])) + '</span></div><div class="far">' + say(s.limit) + '</div>' : '') +
    (ok ? (s.picture === 'chart' || s.picture === 'field' || (s.change && s.change.kind !== 'reverse') ? numbersHTML(v) : s.picture === 'origin' ? marksHTML(v) : s.picture === 'line' ? threeHTML(v) : '') : '') +
    stepsHTML(v) +
    '<div class="scope"><b>Scope.</b> ' + esc(set.scope.text) + '</div>' +
    (ok && s.path ? stopHTML(data, s.path) : '') +
    '<div class="row">' + (route ? act('view:scaffold', 'Show it as a square') : act('view:route', 'Walk it as a route')) + '</div>' + arrowsHTML(v) +
    '<div class="xstatus"><span class="st ' + (settled ? 'kept">mathematics established' : 'changed">mathematics open') + '</span><span class="st gained">' + v.accepted + ' of ' + v.claims.length + ' cited claims accepted</span>' +
    (v.preview ? '<span class="st changed">preview · signatures unreviewed</span>' : '') + '</div>' +
    evidenceHTML(data, v.claims, 'signatures: ' + set.signature + ', calculation: ' + set.fixture);
}

/** The same step as plain text, for the headset panel and the live region: first what happens, then what the step takes and makes. */
export function squareText(v: SquareView): { title: string; body: string } {
  const { stop: s, step } = v;
  const list = (xs: string[]) => (xs.length < 2 ? xs.join() : xs.slice(0, -1).join(', ') + ' and ' + xs[xs.length - 1]);
  const after = s.step && step ? ` This step needs ${list(step.inputs.map((t) => t.label))}. It gives ${step.output.label}.` : step?.state === 'broken' ? ` So the step ${step.label} fails.` : '';
  /* Nothing is lowered here, and nobody should hear “underscore”. */
  return { title: s.label, body: (v.verdict.ok ? `${s.says}${after} ${s.limit}` : `Unavailable: ${v.verdict.reason}.`).replace(/_(?=\p{L})/gu, ' ') };
}

/* The inspector's reading of VI02: the five steps with what goes into each and
   what comes out, which of them a change breaks, and every arrow of the picture
   as a sentence. So nothing is told by color, place or movement alone. */
import type { AtlasData, SquareView, StepState } from '@atlas/core';
import { esc } from './cards';
import { act, cites, evidenceHTML, stopHTML, unavailable } from './crossing-card';

/** f_E with a lowered letter, as on the stage. */
const say = (s: string) => esc(s).replace(/_(\p{L})/gu, '<sub>$1</sub>');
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

/** What the stop comes to, in a few words. */
function outcome(v: SquareView): { text: string; tone: 'yes' | 'no' | 'none' } {
  const { stop: s, step, set } = v;
  const w = set.worked.numbers;
  const alpha = set.terms.alpha.label;
  const [failed, missing] = (['broken', 'unavailable'] as const).map((x) => v.steps.find((y) => y.state === x));
  if (!v.verdict.ok) return { text: 'unavailable', tone: 'none' };
  if (failed) return { text: `The step “${failed.label}” fails: ${failed.verdict.reason}.`, tone: 'no' };
  if (missing) return { text: `The step “${missing.label}” is not available: ${missing.verdict.reason}.`, tone: 'none' };
  if (step) return { text: `${step.inputs.map((t) => t.label).join(', ')} → ${step.output.label}`, tone: 'yes' };
  if (s.picture === 'origin') return { text: ['E01', 'P', 'U'].map((n) => set.nodes[n].mark).join(' ↦ '), tone: 'yes' };
  if (s.picture === 'line') return { text: `${set.members[0].label} and ${set.members[1].label}: two points of ${set.nodes.E04.label}, one number`, tone: 'none' };
  if (s.picture === 'chart') return { text: `${alpha} is ${w.map}`, tone: 'yes' };
  if (s.picture === 'field') return { text: `both orders give ${pointText(w.orders[0])}`, tone: 'yes' };
  return { text: 'a line for the reader, no map', tone: 'none' };
}

/** The five steps. Each names its inputs, so a missing one can be seen. */
function stepsHTML(v: SquareView): string {
  const now = v.stop.step ?? v.stop.breaks;
  return '<h3>The five steps</h3><ol class="steps nest">' + v.steps.map((s) => {
    const [tone, word] = STATE[s.state];
    return '<li' + (s.id === now ? ' aria-current="step"' : '') + '><b>' + esc(s.label) + '</b> <span class="st ' + tone + '">' + word + '</span><br><span class="io">' + s.inputs.map((t) => say(t.label)).join(', ') + ' &rarr; ' + say(s.output.label) + '</span>' +
      (s.verdict.ok || s.state === 'ahead' ? '' : '<br>' + say(s.verdict.reason)) + '<span class="ref">' + esc(s.type) + ' · ' + cites(s.witness) + '</span></li>';
  }).join('') + '</ol>';
}

const table = (head: string[], rows: string[][]) => '<table><thead><tr>' + head.map((h) => '<th>' + say(h) + '</th>').join('') + '</tr></thead><tbody>' + rows.map((r) => '<tr>' + r.map((c, i) => '<td' + (i ? '' : ' class="p"') + '>' + say(c) + '</td>').join('') + '</tr>').join('') + '</tbody></table>';

/** The numbers of the example, as far as this step uses them. */
function numbersHTML(v: SquareView): string {
  const { set, stop: s } = v;
  const w = set.worked.numbers;
  const alpha = set.terms.alpha.label;
  const change = s.change?.kind;
  const curves = table(['', `point of ${set.nodes.W.label}`, 'equation', 'discriminant', 'j'], [[set.nodes.E01.label, w.source] as const, [set.nodes.P.label, v.lift] as const].map(([name, c]) => [name, pointText(c.at), c.equation, minus(c.discriminant), c.j]));
  const sends = (to: string) => table([`x on ${set.nodes.E01.label}`, to], v.sends);
  if (change === 'map') return sends('2x');
  if (change === 'origin') return sends(`${alpha}(x) on ${set.nodes.P.label}`) + table(['marked point', ''], [[`on ${set.nodes.E01.label}`, pointText((s.change as { point: [number, number] }).point)], [`on ${set.nodes.P.label}`, 'O']]);
  if (change === 'omit') return table(['Both keep the origins', ''], [['one', w.map], ['the other', w.second]]);
  if (change === 'lift') return curves + table(['An isomorphism from E to P that keeps O', ''], [['over ℚ', `needs ${w.twist.needs}, so there is none`], ['over ' + w.field, w.twist.map]]);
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

/** Every arrow as a sentence, with where it starts and ends. */
function arrowsHTML(v: SquareView): string {
  const { nodes } = v.set;
  return '<details data-key="arrows"><summary>The picture in words</summary><ul class="steps nest">' + v.arrows.map((a) =>
    '<li><b>' + say(nodes[a.from].label) + ' &rarr; ' + say(nodes[a.to].label) + '</b> ' + (a.label ? '<span class="io">' + say(a.label) + '</span> ' : '') + '<br>' + say(a.text) + (a.verdict.ok || a.state === 'ahead' ? '' : ' <span class="xoff">' + say(a.verdict.reason) + '</span>') +
    '<span class="ref">' + (a.step ? esc(v.steps.find((s) => s.id === a.step)!.label) + ', ' + STATE[a.state][1] : cites(a.claims!)) + '</span></li>').join('') + '</ul>' +
    Object.values(v.set.terms).map((t) => '<div class="tnote"><b>' + say(t.label) + '</b> ' + say(t.text) + '</div>').join('') + '</details>';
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
    '<div class="kind">' + (route ? 'route step ' : 'step ') + n + ' of ' + set.stops.length + ' · ' + esc(s.group) + '</div><div class="iname">' + esc(s.label) + '</div>' +
    (n === 1 ? '<div>' + say(set.text) + '</div>' : '') +
    '<div class="outcome ' + out.tone + '"><b>' + say(out.text) + '</b></div>' + unavailable(v.verdict) +
    (ok ? '<div class="why">' + say(s.says) + ' <span class="ref">' + esc(cites([...s.claims, ...(s.cites ?? [])])) + '</span></div>' : '') +
    (ok ? (s.picture === 'chart' || s.picture === 'field' || (s.change && s.change.kind !== 'reverse') ? numbersHTML(v) : s.picture === 'origin' ? marksHTML(v) : s.picture === 'line' ? threeHTML(v) : '') : '') +
    stepsHTML(v) +
    '<div class="scope"><b>Scope.</b> ' + esc(set.scope.text) + '</div>' +
    (ok ? '<div class="far">' + say(s.limit) + '</div>' + (s.path ? stopHTML(data, s.path) : '') : '') +
    '<div class="row">' + (route ? act('view:scaffold', 'Show it as a square') : act('view:route', 'Walk it as a route')) + '</div>' + arrowsHTML(v) +
    '<div class="xstatus"><span class="st ' + (settled ? 'kept">mathematics established' : 'changed">mathematics open') + '</span><span class="st gained">' + v.accepted + ' of ' + v.claims.length + ' cited claims accepted</span>' +
    (v.preview ? '<span class="st changed">preview · signatures unreviewed</span>' : '') + '</div>' +
    evidenceHTML(data, v.claims, 'signatures: ' + set.signature + ', calculation: ' + set.fixture);
}

/** The same step as plain text, for the headset panel and the live region. */
export function squareText(v: SquareView): { title: string; body: string } {
  const { stop: s, step } = v;
  const reach = s.step && step ? `${step.inputs.map((t) => t.label).join(', ')} give ${step.output.label}. ` : step?.state === 'broken' ? `The step ${step.label} fails: ${step.verdict.reason}. ` : '';
  return { title: s.label, body: v.verdict.ok ? `${reach}${s.says} ${s.limit}` : `Unavailable: ${v.verdict.reason}.` };
}

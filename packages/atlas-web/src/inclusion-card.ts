/* The inspector's reading of VI01: what kind of object the curve is, and what
   forgetting its origin does. The path in words names every arrow by its kind,
   so nothing in the picture is told by color or line pattern alone. */
import { className, liesIn, type AtlasData, type InclusionView } from '@atlas/core';
import { esc } from './cards';
import { act, cites, evidenceHTML, num, stopHTML, unavailable } from './crossing-card';

const FACT: Record<string, [string, string]> = {
  'faithful-on': ['Different maps stay different', 'faithful'],
  'full-on': ['Every map of curves comes from a map of pairs', 'full'],
  'essentially-injective-on': ['Pairs whose curves are isomorphic are isomorphic', 'essentially injective'],
  'essentially-surjective-on': ['Every curve of genus one is reached', 'essentially surjective'],
};
const bold = (v: InclusionView, id: string) => '<b>' + esc(className(v.set, id)) + '</b>';
const example = (v: InclusionView, id: string | null) => v.set.examples.find((e) => e.id === id);
const label = (v: InclusionView, id: string | null) => example(v, id)?.label ?? '?';

/** What the stop comes to, in a few words. */
function outcome(v: InclusionView): { text: string; tone: 'yes' | 'no' | 'none' } {
  const { stop: s, link: l, overlap: o, set } = v;
  if (!v.verdict.ok) return { text: 'unavailable', tone: 'none' };
  if (l?.arrow === 'member') return { text: `${set.anchor} is one object of its class`, tone: 'yes' };
  if (l?.arrow === 'forget') return { text: 'the object changes: its origin is gone', tone: 'no' };
  if (l) return { text: `the object stays, and ${label(v, l.outside!)} shows that the class is larger`, tone: 'yes' };
  if (o) return o.open ? { text: 'open: nobody knows whether they overlap', tone: 'none' } : { text: 'they overlap, and neither implies the other', tone: 'yes' };
  if (s.picture === 'curve') return s.origin === 'kept' ? { text: `${set.worked.counts.kept} maps over ℚ keep O`, tone: 'yes' } : { text: `${set.worked.counts.free} maps over ℚ, once O may move`, tone: 'no' };
  return { text: `${v.order.nodes.length} classes, ${v.order.lines.length} lines, none of them repeated`, tone: 'yes' };
}

/** The whole path from E to a scheme. Each step says which kind of arrow it is. */
function pathHTML(v: InclusionView): string {
  const fun = v.links.find((l) => l.arrow === 'forget')!;
  const row = (l: InclusionView['links'][number]) => {
    const now = !!v.stop.links?.includes(l.over);
    const text = l.arrow === 'member' && l.from === v.set.anchor ? '<b>' + esc(l.from) + '</b> is one of the ' + bold(v, l.to)
      : l.arrow === 'member' ? '<b>' + esc(l.from) + '</b> has the property ' + bold(v, l.to)
      : l.arrow === 'forget' ? 'There is a functor from ' + bold(v, l.from) + ' to the curves of ' + bold(v, l.to) + ': ' + esc(l.label)
      : l.arrow === 'value' ? 'It sends <b>' + esc(l.from) + '</b> to its curve <b>' + esc(l.to) + '</b>. In the picture this is ' + esc(label(v, v.set.worked.example))
      : bold(v, l.from) + ' is a special case of ' + bold(v, l.to);
    const kind = { member: 'membership, the object stays', forget: 'functor', value: '<span class="st changed">value of ' + esc(fun.slots.functor) + ', the object changes</span>', inside: 'inclusion, the object stays' }[l.arrow];
    return '<li' + (now ? ' aria-current="step"' : '') + '>' + text + '<span class="ref">' + kind + ' · ' + cites(l.witness) +
      (l.outside && l.verdict.ok ? ' · ' + esc(label(v, l.outside)) + ' lies only in the larger class' : '') + '</span>' + unavailable(l.verdict) + '</li>';
  };
  return '<h3>The path in words</h3><ol class="steps nest">' + v.links.map(row).join('') + '</ol>';
}

function factsHTML(v: InclusionView): string {
  return '<h3>What forgetting the origin does</h3><table><tbody>' + v.facts.map((f) =>
    '<tr><td>' + FACT[f.predicate][0] + '<br><span class="ref">' + FACT[f.predicate][1] + ' · claim ' + num(f.claim) + '</span></td><td>' +
    (f.verdict.ok ? '<b>' + (f.yes ? 'yes' : 'no') + '</b>' : '<span class="xoff" title="' + esc(f.verdict.reason) + '">unavailable</span>') + '</td></tr>').join('') + '</tbody></table>';
}

/** Four cases of two properties. The open one is a question mark, never an empty cell. */
function casesHTML(v: InclusionView): string {
  const o = v.overlap!;
  const cell = (id: string | null, open = false) => '<td>' + (!v.verdict.ok ? '<span class="xoff">unavailable</span>'
    : open ? '<b>?</b><br><span class="ref">nobody knows</span>' : '<b>' + esc(label(v, id)) + '</b><br><span class="ref">' + esc(example(v, id)!.text) + '</span>') + '</td>';
  return '<table class="cases"><thead><tr><th></th><th>' + esc(className(v.set, o.second)) + '</th><th>not</th></tr></thead><tbody><tr><th>' + esc(className(v.set, o.first)) + '</th>' + cell(o.both, o.open) + cell(o.firstOnly) +
    '</tr><tr><th>not</th>' + cell(o.secondOnly) + cell(o.neither) + '</tr></tbody></table>';
}

function mapsHTML(v: InclusionView): string {
  const w = v.set.worked;
  const row = (what: string, n: number, claim: string, on: boolean) => '<tr' + (on ? ' class="on"' : '') + '><td>' + what + '</td><td><b>' + (v.verdict.ok ? n : '&ndash;') + '</b></td><td><span class="ref">claim ' + num(claim) + '</span></td></tr>';
  const kept = v.stop.origin === 'kept';
  return '<table><thead><tr><th>Automorphisms of ' + esc(example(v, w.example)!.text) + ' over ℚ</th><th></th><th></th></tr></thead><tbody>' + row('that keep O', w.counts.kept, w.kept, kept) + row('with no condition on O', w.counts.free, w.free, !kept) + '</tbody></table>' +
    (kept || !v.verdict.ok ? '' : '<table><thead><tr><th>Adding ' + esc(w.shift) + '</th><th>leads to</th></tr></thead><tbody>' + w.points.map((p, i) => '<tr><td>' + esc(p) + '</td><td>' + esc(w.points[w.moves[i]]) + '</td></tr>').join('') +
      '</tbody></table><div class="far">These are all rational points of the curve (claim ' + num(w.pointsClaim) + ').</div>');
}

/** The order as sentences, from the smallest class up. */
function orderHTML(v: InclusionView): string {
  return '<ul class="steps nest">' + [...v.order.lines].map((l) => '<li>' + bold(v, l.from) + ' lies in ' + bold(v, l.to) + (l.verdict.ok ? (l.outside ? '<span class="ref">' + esc(label(v, l.outside)) + ' lies only in the larger class</span>' : '') : '<span class="ref">not verified</span>') + '</li>').join('') + '</ul>';
}

/** Which example lies in which class. An example outside of a class lies outside of every smaller one. A dot marks a pair the page says nothing about. */
function tableHTML(v: InclusionView): string {
  const cols = Object.keys(v.set.classes).filter((k) => v.set.classes[k].kind !== 'groupoid');
  return '<details data-key="classes"><summary>All examples and classes</summary><table class="wide counts"><thead><tr><th></th>' + cols.map((k) => '<th>' + esc(className(v.set, k)) + '</th>').join('') + '</tr></thead><tbody>' +
    v.set.examples.map((e) => '<tr><td class="p">' + esc(e.label) + '</td>' + cols.map((k) => '<td>' + ({ true: 'yes', false: 'no', null: '·' })[String(liesIn(v.set, e.id, k)) as 'true'] + '</td>').join('') + '</tr>').join('') + '</tbody></table>' +
    '<div class="far">A dot: no claim is made here.</div>' +
    Object.entries(v.set.classes).map(([k, c]) => '<div class="tnote">' + bold(v, k) + ' ' + esc(c.text) + '</div>').join('') +
    v.set.examples.map((e) => '<div class="tnote"><b>' + esc(e.label) + '</b> ' + esc(e.text) + '</div>').join('') + '</details>';
}

export function inclusionCardHTML(data: AtlasData, v: InclusionView, from: string): string {
  const { set, stop: s } = v;
  const n = set.stops.indexOf(s) + 1;
  const out = outcome(v);
  const kept = s.origin === 'kept';
  const groups = [...new Set(set.stops.map((x) => x.group))];
  const settled = s.claims.every((c) => data.evidence!.claims[c]?.mathStatus === 'established');
  return '<div class="trail"><span><b>' + esc(set.anchor) + '</b> and its classes</span>' + act('return', '&larr; Return to ' + esc(from)) + '</div>' +
    '<div class="seg origin" role="group" aria-label="The origin O">' + act('origin:' + (kept ? s.id : s.toggle), 'O is marked', ' aria-pressed="' + kept + '"') + act('origin:' + (kept ? s.toggle : s.id), 'O is forgotten', ' aria-pressed="' + !kept + '"') + '</div>' +
    '<div class="obs groups">' + groups.map((g) => '<div role="group" aria-label="' + esc(g) + '"><span>' + esc(g) + '</span>' + set.stops.filter((x) => x.group === g).map((x) => act('observe:' + x.id, esc(x.short), ' aria-pressed="' + (x.id === s.id) + '"')).join('') + '</div>').join('') + '</div>' +
    '<div class="kind">step ' + n + ' of ' + set.stops.length + ' · ' + esc(s.group) + '</div><div class="iname">' + esc(s.label) + '</div>' +
    (n === 1 ? '<div>' + esc(set.text) + '</div>' : '') +
    '<div class="outcome ' + out.tone + '"><b>' + esc(out.text) + '</b></div>' + unavailable(v.verdict) +
    (v.verdict.ok ? '<div class="why">' + esc(s.says) + ' <span class="ref">' + esc(cites([...s.claims, ...(s.cites ?? [])])) + '</span></div>' : '') +
    (v.overlap ? casesHTML(v) : s.picture === 'curve' ? mapsHTML(v) : s.picture === 'order' ? orderHTML(v) : v.link?.arrow === 'forget' ? factsHTML(v) : '') +
    (v.link ? '<div class="scope"><b>Scope.</b> ' + esc(v.link.scope.text) + '</div>' : '') +
    '<div class="far">' + esc(s.limit) + '</div>' + (s.path && v.verdict.ok ? stopHTML(data, s.path) : '') + pathHTML(v) + tableHTML(v) +
    '<div class="xstatus"><span class="st ' + (settled ? 'kept">mathematics established' : 'changed">mathematics open') + '</span><span class="st gained">' + v.accepted + ' of ' + v.claims.length + ' cited claims accepted</span>' +
    (v.preview ? '<span class="st changed">preview · signatures unreviewed</span>' : '') + '</div>' +
    evidenceHTML(data, v.claims, 'signatures and proofs: ' + set.signature);
}

/** The same step as plain text, for the headset panel and the live region. */
export function inclusionText(v: InclusionView): { title: string; body: string } {
  const { stop: s, link: l } = v;
  const arrow = l ? { member: 'Arrow: membership. ', forget: 'Arrow: functor, the object changes. ', value: '', inside: 'Arrow: inclusion, the object stays. ' }[l.arrow] : '';
  return {
    title: s.label,
    body: `${s.origin === 'kept' ? 'O is marked.' : 'O is forgotten.'} ${arrow}${v.verdict.ok ? s.says : 'Unavailable: ' + v.verdict.reason + '.'} ${s.limit}`,
  };
}

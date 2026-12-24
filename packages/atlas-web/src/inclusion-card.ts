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
  if (l?.arrow === 'forget') return { text: 'the object changes: O is no longer marked', tone: 'no' };
  if (l) return { text: `the object stays, and ${label(v, l.outside!)} shows that the class is larger`, tone: 'yes' };
  if (o) return o.open ? { text: 'open: nobody knows whether they overlap', tone: 'none' } : { text: 'they overlap, and neither implies the other', tone: 'yes' };
  if (s.picture === 'curve') return s.origin === 'kept' ? { text: `${set.worked.counts.kept} automorphisms over ℚ keep O`, tone: 'yes' } : { text: `${set.worked.counts.free} automorphisms over ℚ, and ${set.worked.counts.free - set.worked.counts.kept} of them move O`, tone: 'no' };
  return { text: `${label(v, set.worked.example)} lies in all ${v.order.nodes.length} classes`, tone: 'yes' };
}

/** Class names are adjectives and phrases, so a sentence calls them classes. */
const inClass = (v: InclusionView, l: { from: string; to: string }) => 'The class ' + bold(v, l.from) + ' lies inside the class ' + bold(v, l.to);

/** The whole path from E to a scheme. Each step says which kind of arrow it is. */
function pathHTML(v: InclusionView): string {
  const row = (l: InclusionView['links'][number]) => {
    const now = !!v.stop.links?.includes(l.over);
    const text = l.arrow === 'member' && l.from === v.set.anchor ? '<b>' + esc(l.from) + '</b> is one of the ' + bold(v, l.to)
      : l.arrow === 'member' ? '<b>' + esc(l.from) + '</b> has the property ' + bold(v, l.to)
      : l.arrow === 'forget' ? 'There is a functor from ' + bold(v, l.from) + ' to the curves of ' + bold(v, l.to) + ': ' + esc(l.label)
      : l.arrow === 'value' ? 'It sends <b>' + esc(l.from) + '</b> to its curve <b>' + esc(l.to) + '</b>. In the picture this is ' + esc(label(v, v.set.worked.example))
      : inClass(v, l);
    const kind = { member: 'membership, the object stays', forget: 'functor', value: '<span class="st changed">value of the functor, the object changes</span>', inside: 'inclusion, the object stays' }[l.arrow];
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
  const row = (what: string, n: number, claim: string, on: boolean, verdict: { ok: boolean; reason: string }) => '<tr' + (on ? ' class="on"' : '') + '><td>' + what + '</td><td>' + (verdict.ok ? '<b>' + n + '</b>' : '<span class="xoff" title="' + esc(verdict.reason) + '">unavailable</span>') + '</td><td><span class="ref">claim ' + num(claim) + '</span></td></tr>';
  const kept = v.stop.origin === 'kept';
  return '<table><thead><tr><th>Automorphisms of ' + esc(example(v, w.example)!.text) + ' over ℚ</th><th></th><th></th></tr></thead><tbody>' + row('that keep O', w.counts.kept, w.kept, kept, v.counts.kept) + row('with no condition on O', w.counts.free, w.free, !kept, v.counts.free) + '</tbody></table>' +
    (kept || !v.verdict.ok ? '' : '<table><thead><tr><th>Adding ' + esc(w.shift) + '</th><th>leads to</th></tr></thead><tbody>' + w.points.map((p, i) => '<tr><td>' + esc(p) + '</td><td>' + esc(w.points[w.moves[i]]) + '</td></tr>').join('') +
      '</tbody></table><div class="far">These are all rational points of the curve (claim ' + num(w.pointsClaim) + ').</div>');
}

/** The order as sentences, from the smallest class up. */
function orderHTML(v: InclusionView): string {
  return '<ul class="steps nest">' + [...v.order.lines].map((l) => '<li>' + inClass(v, l) + (l.verdict.ok ? (l.outside ? '<span class="ref">' + esc(label(v, l.outside)) + ' lies only in the larger class</span>' : '') : '<span class="ref">not verified</span>') + '</li>').join('') + '</ul>';
}

/** Which example lies in which class. A dash stands where the example lies outside of the class whose members the property speaks about, a dot where the page says nothing. */
function tableHTML(v: InclusionView): string {
  const { classes, examples } = v.set;
  /* Everything here is a scheme, so the universe needs no column. */
  const cols = Object.keys(classes).filter((k) => classes[k].kind === 'predicate');
  const beyond = (e: string, k: string) => !!classes[k].on && liesIn(v.set, e, classes[k].on!) === false;
  const cell = (e: string, k: string) => (beyond(e, k) ? '&ndash;' : { true: 'yes', false: 'no', null: '·' }[String(liesIn(v.set, e, k)) as 'true']);
  const asked = [...new Set(cols.filter((k) => examples.some((e) => beyond(e.id, k))).map((k) => className(v.set, classes[k].on!)))];
  return '<details data-key="classes"><summary>All examples and classes</summary>' + (v.table.ok
    ? '<table class="wide counts"><thead><tr><th></th>' + cols.map((k) => '<th>' + esc(className(v.set, k)) + '</th>').join('') + '</tr></thead><tbody>' +
      examples.map((e) => '<tr><td class="p">' + esc(e.label) + '</td>' + cols.map((k) => '<td>' + cell(e.id, k) + '</td>').join('') + '</tr>').join('') + '</tbody></table>' +
      '<div class="far">A dash: the property is asked only of ' + esc(asked.join(' and ')) + '. A dot: no claim is made here.</div>'
    : unavailable(v.table)) +
    Object.entries(v.set.classes).map(([k, c]) => '<div class="tnote">' + bold(v, k) + ' ' + esc(c.text) + '</div>').join('') +
    v.set.examples.map((e) => '<div class="tnote"><b>' + esc(e.label) + '</b> ' + esc(e.text) + '</div>').join('') + '</details>';
}

/** What the marks of the regions mean, and what the class of this step is. */
function readingHTML(v: InclusionView): string {
  const named = v.overlap ? [v.overlap.first, v.overlap.second] : v.link ? [v.link.to] : [];
  return named.map((k) => '<div class="scope">' + bold(v, k) + ': ' + esc(v.set.classes[k].text) + '</div>').join('') +
    (v.stop.picture === 'regions' ? '<div class="far">White frame: the class of this step. Dotted line: is one of. Double arrow: forgets the origin. Hooked arrow: lies inside.</div>' : '');
}

export function inclusionCardHTML(data: AtlasData, v: InclusionView, from: string): string {
  const { set, stop: s } = v;
  const n = set.stops.indexOf(s) + 1;
  const out = outcome(v);
  const kept = s.origin === 'kept';
  const groups = [...new Set(set.stops.map((x) => x.group))];
  const settled = s.claims.every((c) => data.evidence!.claims[c]?.mathStatus === 'established');
  return '<div class="trail"><span><b>' + esc(set.anchor) + '</b> and its classes</span>' + act('return', '&larr; Return to ' + esc(from)) + '</div>' +
    '<div class="seg origin" role="group" aria-label="The origin O">' + act('origin:kept', 'O is marked', ' aria-pressed="' + kept + '"') + act('origin:gone', 'O is forgotten', ' aria-pressed="' + !kept + '"') + '</div>' +
    '<div class="obs groups">' + groups.map((g) => '<div role="group" aria-label="' + esc(g) + '"><span>' + esc(g) + '</span>' + set.stops.filter((x) => x.group === g).map((x) => act('observe:' + x.id, esc(x.short), ' aria-pressed="' + (x.id === s.id) + '"')).join('') + '</div>').join('') + '</div>' +
    '<div class="far upright">Turn the phone sideways to see the picture.</div>' +
    '<div class="kind">step ' + n + ' of ' + set.stops.length + ' · ' + esc(s.group) + '</div><div class="iname">' + esc(s.label) + '</div>' +
    (n === 1 ? '<div>' + esc(set.text) + '</div>' : '') +
    '<div class="outcome ' + out.tone + '"><b>' + esc(out.text) + '</b></div>' + unavailable(v.verdict) +
    (v.verdict.ok ? '<div class="why">' + esc(s.says) + ' <span class="ref">' + esc(cites([...s.claims, ...(s.cites ?? [])])) + '</span></div>' + readingHTML(v) : '') +
    (v.overlap ? casesHTML(v) : s.picture === 'curve' ? mapsHTML(v) : s.picture === 'order' ? orderHTML(v) : v.link?.arrow === 'forget' ? factsHTML(v) : '') +
    (v.link ? '<div class="scope"><b>Scope.</b> ' + esc(v.link.scope.text) + '</div>' : '') +
    /* A limit can rest on the same claims, so it goes with them. */
    (v.verdict.ok ? '<div class="far">' + esc(s.limit) + '</div>' + /* Naming the class of the pair forgets nothing, so the three questions begin at the next step. */
    (s.path && v.link?.arrow !== 'member' ? stopHTML(data, s.path) : '') : '') + (v.link ? pathHTML(v) : '') + tableHTML(v) +
    '<div class="xstatus"><span class="st ' + (settled ? 'kept">mathematics established' : 'changed">mathematics open') + '</span><span class="st gained">' + v.accepted + ' of ' + v.claims.length + ' cited claims accepted</span>' +
    (v.preview ? '<span class="st changed">preview · signatures unreviewed</span>' : '') + '</div>' +
    evidenceHTML(data, v.claims, 'signatures and proofs: ' + set.signature);
}

/** The same step as plain text, for the headset panel and the live region. */
export function inclusionText(v: InclusionView): { title: string; body: string } {
  const { stop: s, link: l } = v;
  const arrow = l ? { member: 'Dotted line: one object of a class. ', forget: 'Double arrow: a functor, and the object changes. ', value: '', inside: 'Hooked arrow: an inclusion, and the object stays. ' }[l.arrow] : '';
  return {
    title: s.label,
    body: `${s.origin === 'kept' ? 'O is marked.' : 'O is forgotten.'} ${arrow}${v.verdict.ok ? s.says + ' ' + s.limit : 'Unavailable: ' + v.verdict.reason + '.'}`,
  };
}

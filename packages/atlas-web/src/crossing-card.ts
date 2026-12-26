/* The inspector's reading of an open crossing: the same content on the desktop
   panel, a phone sheet and, as plain text, the headset panel. Everything comes
   from @atlas/core queries; this file only arranges it. */
import {
  circuitsAt,
  circuitSet,
  choicesAt,
  coefficientsOf,
  crossing,
  crossingsAt,
  dimensionReading,
  dimensionTable,
  explainMove,
  inclusionsAt,
  observationSetsAt,
  principleAnswers,
  readingsOf,
  squaresAt,
  stopAt,
  type AtlasData,
  type CircuitView,
  type CrossingView,
  type EvidenceFilter,
  type Observed,
  type Principle,
  type Reading,
  type Stop,
  type Verdict,
} from '@atlas/core';
import { outcome } from './comparison-board';
import { esc } from './cards';

export interface CardState {
  lane: string;
  anchor: string | null;
  focus: string | null;
  crossing: string | null;
  filter: EvidenceFilter;
  withheld: string[];
  /** The reading before the last step, for the sentence that explains a move. */
  before: Reading | null;
}

const QUESTION = {
  kept: 'What stayed the same?',
  changed: 'What changed?',
  lost: 'What was lost?',
  back: 'What would lead back?',
} as const;

export const num = (id: string) => id.replace('CLM-', '');
export const cites = (claims: string[], source?: string) =>
  claims.length
    ? (claims.length > 1 ? 'claims ' : 'claim ') + claims.map(num).join(', ')
    : source ? 'review note, ' + source.split('/').pop()!.replace(/\.md.*/, '') : '';
const short = (r: Reading) => r.laneName.replace(' dimension', '');

/** The record whose floor the card is about: the focus, or the far end while a floor is selected. */
function subject(x: CrossingView, focus: string | null): string {
  return focus && !focus.startsWith('floor:') ? focus : x.to;
}

export function whySentence(data: AtlasData, s: CardState, x: CrossingView): string {
  const now = dimensionReading(data, subject(x, s.focus), s.lane, s.filter);
  const moved = s.before ? explainMove(s.before, now) : '';
  if (moved) return moved;
  const co = coefficientsOf(data, now.subject);
  if (co) return co.park;
  return now.value === undefined
    ? `${now.subject} has no floor in this lens. ${now.park!.reason}`
    : `${now.subject} is on floor ${now.value} because this lens reads ${now.laneName}.`;
}

function status(data: AtlasData, x: { claims: string[]; accepted: number; preview: boolean }): string {
  const settled = x.claims.every((c) => data.evidence!.claims[c]?.mathStatus === 'established');
  return (
    '<div class="xstatus"><span class="st ' + (settled ? 'kept">mathematics established' : 'changed">mathematics open') + '</span>' +
    '<span class="st gained">' + x.accepted + ' of ' + x.claims.length + ' claims accepted</span>' +
    (x.preview ? '<span class="st changed">preview · signature unreviewed</span>' : '') + '</div>'
  );
}

export const unavailable = (v: Verdict) => (v.ok ? '' : '<div class="xoff">Unavailable: ' + esc(v.reason) + '</div>');

export const act = (what: string, label: string, more = '') => '<button type="button" data-act="' + esc(what) + '"' + more + '>' + label + '</button>';

/** Where a record leads: its branches, the choices they need and any comparison. */
export function offersHTML(data: AtlasData, recordId: string, s: { filter: EvidenceFilter; withheld: string[] }): string {
  const offers = crossingsAt(data, recordId, s.filter, s.withheld);
  /* What the object is comes before what can be done with it. */
  let h = inclusionsAt(data, recordId).map((c) => '<div class="xoffer">' + act('compare:' + c.id, esc(c.label) + ' &rarr;') + '</div>').join('');
  h += offers
    .map((o) =>
      o.reading === 'construction'
        ? '<div class="xoffer">' + act('follow:' + o.id, 'Follow ' + esc(lower(o.label)) + ' to ' + esc(o.target) + ' &rarr;', o.verdict.ok ? '' : ' disabled') + unavailable(o.verdict) + '</div>'
        : '<div class="xoffer">' + act('select:' + o.target, 'Go to ' + esc(o.target) + ', where ' + esc(lower(o.label)) + ' starts') + '<span>navigation only, no inverse construction</span></div>',
    )
    .join('');
  for (const c of [...observationSetsAt(data, recordId), ...squaresAt(data, recordId)]) h += '<div class="xoffer">' + act('compare:' + c.id, esc(c.label) + ' &rarr;') + '</div>';
  h += circuitOffersHTML(data, recordId);
  if (offers.some((o) => o.reading === 'construction')) h += '<div class="xmeta">Proposed paths, open to review.</div>' + choicesHTML(choicesAt(data, recordId), s.withheld);
  return h;
}
/** Ways into a chart circuit from a record it passes through, opening at the stop that reaches it. */
export function circuitOffersHTML(data: AtlasData, recordId: string, stop?: string): string {
  return circuitsAt(data, recordId).map((c) => {
    const world = Object.entries(data.charts.get(c.binding.chart)!.identities[c.binding.identity].dots).find(([, d]) => d?.ref === recordId)?.[0];
    return '<div class="xoffer">' + act('compare:' + c.id + ':' + (stop ?? (world ? stopAt(c, world) : c.stops[0].id)), esc(c.label) + ' &rarr;') + '</div>';
  }).join('');
}
const lower = (label: string) => label[0].toLowerCase() + label.slice(1);

/** Choices a reader supplies. Setting one aside shows what depended on it. */
function choicesHTML(choices: { id: string; label: string; text: string; usedBy?: string[] }[], withheld: string[]): string {
  if (!choices.length) return '';
  return '<div class="choices" role="group" aria-label="Choices you supply"><b>Choices you supply</b>' + choices.map((c) => {
    const held = !withheld.includes(c.id);
    return '<div>' + act('choice:' + c.id, (held ? '&#10003; ' : '&#8856; ') + esc(c.label), ' aria-pressed="' + held + '"') +
      '<span>' + (held ? esc(c.text) : 'Set aside.' + (c.usedBy ? ' Used by ' + esc(c.usedBy.map(lower).join(' and ')) + '.' : '')) + '</span></div>';
  }).join('') + '</div>';
}

/** The full table of numbers near an anchor, closed until asked for. */
export function dimensionTableHTML(data: AtlasData, recordId: string, filter: EvidenceFilter): string {
  const t = dimensionTable(data, recordId, filter);
  if (!t) return '';
  const rows = (floor: boolean) => t.rows.filter((r) => !!r.floor === floor).map((r) =>
    '<tr' + (r.subject === recordId ? ' class="on"' : '') + '><td class="p">' + esc(r.subject) + '</td><td>' + esc(r.measures) + '</td><td><b>' + (r.verdict.ok ? r.value : '&ndash;') + '</b></td><td>' + esc(r.unit) +
    (r.verdict.ok ? '' : ' <span class="xoff" title="' + esc(r.verdict.reason) + '">unavailable</span>') + '</td><td>' + esc(r.base) + '</td><td>' + num(r.claim) + '</td></tr>').join('');
  return '<details data-key="table"><summary>' + esc(t.label) + '</summary><table class="wide"><thead><tr><th></th><th>What is measured</th><th></th><th>Unit</th><th>Over</th><th>Claim</th></tr></thead>' +
    '<tbody><tr><th colspan="6">These are floors</th></tr>' + rows(true) + '<tr><th colspan="6">These move no tile</th></tr>' + rows(false) + '</tbody></table>' +
    t.notes.map((n) => '<div class="tnote">' + esc(n.text) + ' <span class="ref">' + esc(cites(n.claims, n.source)) + '</span></div>').join('') + '</details>';
}

/** In the wheel: the questions the visible axes ask, answered for the focus. */
export function questionsHTML(data: AtlasData, recordId: string, axes: (Principle | null)[], filter: EvidenceFilter): string {
  if (!data.principles.some((p) => principleAnswers(data, recordId, p.id, filter).length)) return '';
  const between = axes.some((p) => !p);
  return '<div class="ask"><b>The wheel now asks ' + esc(recordId) + ' about</b>' + (between
    ? '<div class="far">Between reading positions. Snap (s) or turn to a detent to read.</div>'
    : axes.map((p) => '<div class="askrow"><span style="color:' + p!.color + '">' + esc(p!.name) + '</span><span>' + principleAnswers(data, recordId, p!.id, filter).map((a) =>
        '<div>' + (a.verdict.ok ? esc(a.value) : '<span class="xoff">open: ' + esc(a.verdict.reason) + '</span>') + ' <span class="ref">claim ' + num(a.claim) + '</span></div>').join('') + '</span></div>').join('') +
      '<div class="far">Turning changes the question. No answer changes.</div>') + '</div>';
}

export function crossingCardHTML(data: AtlasData, s: CardState): string {
  const x = crossing(data, s.crossing!, s.filter, s.withheld)!;
  const id = subject(x, s.focus);
  const rec = data.records.get(id)!;
  const now = dimensionReading(data, id, s.lane, s.filter);
  const other = id === x.from ? x.to : x.from;
  const far = dimensionReading(data, other, s.lane, s.filter);

  let h =
    '<div class="trail"><span>Started at <b>' + esc(x.from) + '</b>, looking at <b>' + esc(id) + '</b></span>' +
    '<button type="button" data-act="return">&larr; Return to ' + esc(x.from) + '</button></div>' +
    '<div class="kind">' + esc(rec.kind) + ' · ' + rec.status + '</div>' +
    '<div class="iname">' + esc(rec.label ?? rec.id) + ' · ' + esc(rec.name === rec.id ? coefficientsOf(data, id)?.symbol ?? rec.name : rec.name) + '</div>';

  const co = coefficientsOf(data, id);
  h += co
    ? '<div class="reading"><span class="num hollow">' + co.value + '</span><span><b>' + esc(co.unit) + '</b>, no floor<br>' + esc(co.symbol) + ' · claim ' + num(co.claim) + '</span></div>' + structureHTML(co)
    : '<div class="reading"><span class="num">' + (now.value ?? '&ndash;') + '</span><span><b>' +
      (now.value === undefined ? 'parked in ' + esc(now.laneName) : esc(now.laneName)) + '</b><br>' +
      esc(now.lane ?? '') + (now.base ? ' · over ' + esc(now.base) : '') + (now.claim ? ' · claim ' + num(now.claim) : '') + '</span></div>';
  if (x.split && x.split.subject === id && now.value !== undefined)
    h += '<div class="split"><b>' + now.value + ' = ' + x.split.parts.map((p) => p.value).join(' + ') + '.</b> ' + esc(x.split.text) + ' <span class="ref">' + esc(cites([x.split.total, ...x.split.parts.flatMap((p) => p.claim ?? [])])) + '</span></div>';

  if (id !== x.from) h += circuitOffersHTML(data, id);
  const choices = readingsOf(data, id, s.filter);
  if (choices.length > 1)
    h += '<div class="seg" role="group" aria-label="Read ' + esc(id) + ' as">' +
      choices.map((r) =>
        '<button type="button" data-act="lane:' + r.uiLane + '" aria-pressed="' + (r.lane === now.lane) + '">' + esc(short(r)) + ' ' + r.value + '</button>').join('') +
      '</div>';
  h += '<div class="why">' + esc(whySentence(data, s, x)) + '</div>';
  h += '<div class="far"><b>' + esc(other) + ' in this lens:</b> ' +
    (far.value === undefined ? 'parked. ' + esc(far.park!.reason) : 'floor ' + far.value + ', ' + esc(far.laneName) + '.') + '</div>';

  h += '<h3>' + esc(x.label) + ' · ' + esc(x.from) + ' &rarr; ' + esc(x.to) + '</h3>' + unavailable(x.verdict) +
    '<div>' + esc(x.statement) + '</div>' + status(data, x) + '<div class="scope"><b>Scope.</b> ' + esc(x.scope) + '</div>';
  h += choicesHTML(x.choices, s.withheld);
  h += '<ol class="steps">' + x.steps.map((st) =>
    '<li><b>' + esc(st.label) + '</b> <span class="io">' + esc(st.inputs[0].label) + ' &rarr; ' + esc(st.output.label) +
    (st.output.local ? ' <i>local term</i>' : '') + '</span><br>' + esc(st.text) + unavailable(st.verdict) +
    '<span class="ref">type ' + esc(st.type) + (st.variance ? ' · ' + esc(st.variance) : '') + ' · ' + cites(st.witness) + '</span></li>').join('') + '</ol>';
  for (const c of x.comparisons)
    h += '<div class="natural' + (c.removed ? ' gone' : '') + '"><b>' + esc(c.label) + '</b><br>' +
      (c.removed ? 'Gone. It needs ' + esc(c.removed) + ', which you set aside.' : esc(c.text) + unavailable(c.verdict) + ' <span class="ref">' + cites(c.claims) + '</span>') + '</div>';

  h += '<div class="qa">' + x.answers.map((a) =>
    '<div class="q">' + QUESTION[a.kind] + '</div>' + a.items.map((i) =>
      '<div class="a">' + esc(i.text) + ' <span class="ref">' + esc(cites(i.claims, i.source)) + '</span>' + unavailable(i.verdict) + '</div>').join('')).join('') +
    '<div class="a">Return only takes you back to ' + esc(x.from) + ' with the lens and view you left. It constructs nothing.</div></div>';

  const app = data.evidence!.applications[x.id];
  const row = (r: Reading, on: boolean) =>
    '<tr' + (on ? ' class="on"' : '') + '><td class="p">' + esc(r.subject) + '</td><td>' + esc(short(r)) + '</td><td>' + r.value + '</td><td>' +
    esc(r.base ?? '') + '</td><td>' + (r.claim ? num(r.claim) : '') + (r.verdict.ok ? '' : ' <span class="xoff" title="' + esc(r.verdict.reason) + '">unavailable</span>') + '</td></tr>';
  if (readingsOf(data, x.to, s.filter).length) h += '<h3>Readings side by side</h3><table><thead><tr><th>Object</th><th>Dimension</th><th>Value</th><th>Over</th><th>Claim</th></tr></thead><tbody>' +
    [x.from, x.to].flatMap((rid) => readingsOf(data, rid, s.filter).map((r) => row(r, rid === id && r.lane === now.lane))).join('') + '</tbody></table>';
  if (app.contrast.length) h += '<div class="contrast"><b>Numbers that move no tile</b>' + app.contrast.map((c) =>
    '<div>' + esc(c.label) + ': ' + esc((data.evidence!.claims[c.claim]?.value ?? 'claim missing').replace(/\.$/, '')) + '. ' + esc(c.why) +
    ' <span class="ref">claim ' + num(c.claim) + '</span></div>').join('') + '</div>';

  return h + dimensionTableHTML(data, id, s.filter) + evidenceHTML(data, x.claims, 'signature: ' + app.signature);
}

/** Field, filtration and action: where E05 and E06 differ although both read 2. */
function structureHTML(co: NonNullable<ReturnType<typeof coefficientsOf>>): string {
  const row = (k: string, v: string) => '<tr><td class="p">' + k + '</td><td>' + v + '</td></tr>';
  return '<table class="made">' + row('field', '<b>' + esc(co.field) + '</b>') +
    row('inside', co.cells.length ? co.cells.map((c) => '<b>' + esc(c.label) + '</b>, ' + esc(c.text)).join('<br>') : 'nothing marked') +
    row('acting', co.action ? '<b>' + esc(co.action.label) + '</b> <span class="ref">claim ' + num(co.action.claim) + '</span>' : 'nothing recorded') + '</table>';
}

export function evidenceHTML(data: AtlasData, claims: string[], foot: string): string {
  return '<details data-key="evidence"><summary>Evidence: ' + claims.length + ' claims</summary>' + claims.map((cid) => {
    const c = data.evidence!.claims[cid];
    return '<div class="claim"><b>' + esc(cid) + '</b> ' + esc(c.predicate) + ' of ' + esc(String(c.subject.ref)) + (c.domain ? ', ' + esc(Object.entries(c.domain).map(([k, v]) => (k === 'example' || k === 'pair' ? v : `${k} ${v}`)).join(', ')) : '') + ': ' + esc(c.value) +
      '<br><i>' + esc(c.hypotheses) + '</i><br><span class="ref">' + esc(c.source) + ' · ' + esc(c.mathStatus) + ' · ' + esc(c.editStatus) +
      (c.dependsOn?.length ? ' · rests on ' + c.dependsOn.map(num).join(', ') : '') + '</span></div>';
  }).join('') + '<div class="ref">' + esc(foot) + '</div></details>';
}

const NOTION = {
  SN12: 'Equal here means one shared value (SN12). It does not make the curves equal.',
  SN02: 'Equal here means an isomorphism over the stated field (SN02).',
} as const;

/** f_E with a lowered letter, as on the stage. */
export const low = (t: string) => esc(t).replace(/_(\p{L})/gu, '<sub>$1</sub>');

/** The three traversal answers and five principle chips of one stop, as on every route card. */
/** Where nothing is compared, nothing was kept or forgotten either: one question is left. */
export function stopHTML(data: AtlasData, s: Stop, absent = false): string {
  return (absent ? '<div class="qa"><div class="q">What would fill it?</div><div class="a">' + low(s.back) + '</div></div><div class="chips">' : '<div class="qa"><div class="q">What stayed the same?</div><div class="a">' + low(s.same) + '</div>' +
    '<div class="q">What was forgotten?</div><div class="a">' + low(s.forgot) + '</div>' +
    '<div class="q">What extra choice would let me go back?</div><div class="a">' + low(s.back) + '</div></div><div class="chips">') +
    s.chips.map(([p, kind, note]) => {
      const pr = data.principles.find((q) => q.id === p)!;
      return '<div class="chip5"><span style="color:' + pr.color + '">' + esc(pr.name) + '</span><span class="st ' + kind + '">' + (absent ? 'none' : kind) + '</span><span>' + low(note) + '</span></div>';
    }).join('') + '</div>';
}

/** One card for both hosts. In Route it is a stop of a path and carries the traversal answers. */
export function comparisonCardHTML(data: AtlasData, o: Observed, route: boolean, from: string): string {
  const { set, observation: ob } = o;
  const step = set.observations.indexOf(ob) + 1;
  const counts = o.rows.some((r) => r.output.counts);
  /* The same prime, seen from the global chart. */
  const further = circuitsAt(data, set.anchor).flatMap((c) => c.examples === set.id && ob.prime ? c.stops.filter((x) => x.kind === 'factor' && x.prime === ob.prime).map((x) => act('compare:' + c.id + ':' + x.id, 'Follow the trace at ' + ob.prime + ' into the Langlands chart &rarr;')) : []);
  const claims = [...new Set([...ob.results, ...ob.claims, ...set.observations.flatMap((x) => [...x.results, ...x.claims]), ...set.notes.flatMap((n) => n.claims)])];
  const accepted = claims.filter((c) => data.evidence!.claims[c]?.editStatus === 'accepted').length;
  return '<div class="trail"><span>Two examples of <b>' + esc(set.anchor) + '</b></span>' + act('return', '&larr; Return to ' + esc(from)) + '</div>' +
    '<div class="kind">' + (route ? 'route step ' + step + ' of ' + set.observations.length : 'comparison') + '</div><div class="iname">' + esc(route ? ob.label : set.label) + '</div>' + (route && step > 1 ? '' : '<div>' + esc(set.text) + '</div>') +
    '<div class="obs" role="group" aria-label="Observation">' + set.observations.map((x) => act('observe:' + x.id, esc(x.short), ' aria-pressed="' + (x.id === ob.id) + '"')).join('') + '</div>' +
    '<div class="outcome ' + (o.same === null ? 'none' : o.same ? 'yes' : 'no') + '">' + esc(ob.label) + ': <b>' + outcome(o) + '</b></div>' + unavailable(o.verdict) +
    '<table><thead><tr><th>Curve</th><th>Value</th></tr></thead><tbody>' + o.rows.map((r) =>
      '<tr><td class="p"><b>' + esc(r.example.name) + '</b><br>' + esc(r.example.equation) + '</td><td>' + esc(r.output.text) + '<br><span class="ref">' + (r.formula ? esc(r.formula) + ' · ' : '') + 'claim ' + num(r.output.claim!) + '</span>' + '</td></tr>').join('') + '</tbody></table>' +
    (counts ? '<table class="counts"><thead><tr><th>Points over 𝔽' + '₀₁₂₃₄₅₆₇₈₉'[ob.prime!] + '</th>' + o.rows[0].output.counts!.map((_, x) => '<th>x=' + x + '</th>').join('') + '<th>∞</th><th>all</th></tr></thead><tbody>' +
      o.rows.map((r) => '<tr><td class="p">' + esc(r.example.name) + '</td>' + r.output.counts!.map((n) => '<td>' + n + '</td>').join('') + '<td>1</td><td><b>' + r.output.counts!.reduce((a, n) => a + n, 1) + '</b></td></tr>').join('') + '</tbody></table>' : '') +
    (o.verdict.ok ? '<div class="why">' + esc(ob.says) + '</div>' : '') +
    (route && o.verdict.ok ? stopHTML(data, ob.path) : '') +
    '<div class="far">' + esc(ob.limit) + '</div><div class="far">' + NOTION[ob.notion] + '</div>' +
    '<div class="row">' + (route ? act('view:worlds', 'Show it on the board') : act('view:route', 'Walk it as a route')) + further.join('') + '</div>' +
    '<div class="xstatus"><span class="st kept">' + 'calculated twice, stated by ' + (ob.results.length > 1 ? ob.results.length + ' claims' : 'one claim') + '</span>' +
    '<span class="st gained">' + accepted + ' of ' + claims.length + ' cited claims accepted</span>' + (o.preview ? '<span class="st changed">preview · comparison unreviewed</span>' : '') + '</div>' +
    '<div class="contrast">' + set.notes.map((n) => '<div>' + esc(n.text) + ' <span class="ref">' + esc(cites(n.claims, n.source)) + '</span></div>').join('') + '</div>' +
    evidenceHTML(data, claims, 'calculation: ' + set.source.split('#')[0] + ', checked twice');
}

const recordName = (v: CircuitView, world: string) => {
  const r = v.dots.find((d) => d.world === world)!.record;
  return r ? r.label ?? r.id : 'empty';
};
const small = (n: number) => String(n).replace(/\d/g, (d) => '₀₁₂₃₄₅₆₇₈₉'[+d]);
const minus = (n: number) => String(n).replace('-', '−');
/** What the stop comes to, in a few words. */
function circuitOutcome(v: CircuitView): { text: string; tone: 'yes' | 'no' | 'none' } {
  const s = v.stop;
  if (s.kind === 'empty') return { text: 'nothing is compared', tone: 'none' };
  if (!v.verdict.ok) return { text: 'unavailable', tone: 'none' };
  if (s.kind === 'binding') return { text: `${v.set.anchor} enters as ${recordName(v, v.set.binding.enters)}`, tone: 'yes' };
  if (s.kind === 'theorem') return { text: 'both routes give one series', tone: 'yes' };
  if (s.kind === 'factor') return v.factors.every((f) => f.factor.text === v.factors[0].factor.text) ? { text: 'the same factor', tone: 'yes' } : { text: 'different factors', tone: 'no' };
  const l = v.links.find((x) => x.over === s.link)!;
  return { text: `${recordName(v, l.from)} → ${recordName(v, l.to)}`, tone: 'yes' };
}

/** The circuit's card, the same on the chart and as a route. Its list of routes is the diagram in words. */
export function circuitCardHTML(data: AtlasData, v: CircuitView, route: boolean, from: string): string {
  const { set, stop: s } = v;
  const n = set.stops.indexOf(s) + 1;
  const chart = data.charts.get(set.binding.chart)!;
  const out = circuitOutcome(v);
  const link = v.links.find((l) => l.over === s.link);
  const usable = v.verdict.ok || s.kind === 'empty';
  const intake = (w: string) => (v.dots.find((d) => d.world === w)!.record?.status === 'intake' ? ' <span class="st changed">intake</span>' : '');
  const spot = (w: string) => '<b>' + esc(recordName(v, w)) + '</b>' + intake(w);
  let h =
    '<div class="trail"><span><b>' + esc(set.anchor) + '</b> on the chart ' + esc(chart.name) + '</span>' + act('return', '&larr; Return to ' + esc(from)) + '</div>' +
    '<div class="kind">' + (route ? 'route step ' : 'step ') + n + ' of ' + set.stops.length + '</div><div class="iname">' + esc(s.label) + '</div>' +
    (n === 1 ? '<div>' + esc(set.text) + '</div>' : '') +
    '<div class="obs" role="group" aria-label="Step">' + set.stops.map((x) => act('observe:' + x.id, esc(x.short), ' aria-pressed="' + (x.id === s.id) + '"')).join('') + '</div>' +
    '<div class="outcome ' + out.tone + '"><b>' + esc(out.text) + '</b></div>' + (s.kind === 'empty' ? '' : unavailable(v.verdict));

  if (v.factors.length) {
    const ap = 'a' + small(s.prime!) + ' = ';
    h += '<table class="factors"><thead><tr><th>Curve</th><th>Direct: count</th><th>Long: newform</th><th>Polynomial, T = ' + s.prime + '⁻ˢ</th></tr></thead><tbody>' + v.factors.map((f, i) =>
      '<tr><td class="p"><b>' + esc(f.example.name) + '</b><br>' + esc(f.example.equation) + '</td>' + (f.verdict.ok && v.verdict.ok
        ? '<td><b>' + ap + minus(f.factor.trace) + '</b><br>' + f.factor.points + ' points<br><span class="ref">claim ' + num(f.factor.claim) + '</span></td>' +
          (f.form.ok ? '<td><b>' + ap + minus(f.factor.coefficient) + '</b><br>level ' + v.newforms[i].newform.level + '<br><span class="ref">claim ' + num(f.factor.form) + '</span></td>' : '<td class="xoff">unavailable: ' + esc(f.form.reason) + '</td>') +
          '<td><b>' + esc(f.factor.text) + '</b></td>'
        : '<td colspan="3" class="xoff">unavailable</td>') + '</tr>').join('') + '</tbody></table>';
  }
  if (usable) h += '<div class="why">' + esc(s.says) + ' <span class="ref">' + esc(cites(s.claims, s.source)) + '</span></div>';
  if (s.kind === 'factor' && usable)
    h += '<div class="far">The L-function has the reciprocal of this polynomial as its factor at ' + s.prime + '.</div><div class="far"><b>By the direct route</b> you count points modulo ' + s.prime + '. ' + (v.factors.every((f) => f.form.ok) ?
      '<b>By the long route</b> you read the coefficient of q' + String(s.prime).replace(/\d/g, (d) => '⁰¹²³⁴⁵⁶⁷⁸⁹'[+d]) + ' in the newform, whose level is the conductor of the curve. Neither calculation uses the other. That they agree at every good prime p ≠ ℓ is claim 0079.' : 'The newform of a curve is unavailable, so nothing is compared with the count there.') + '</div>' +
      '<div class="far"><b>Convention.</b> Geometric Frobenius on E06, read with ℓ = ' + s.ell + '. Any ℓ other than ' + s.prime + ' gives the same factor. Arithmetic Frobenius on E06 would give ' + v.factors.map((f) => esc(f.factor.arithmetic) + ' for ' + esc(f.example.name)).join(' and ') + '.</div>';
  if (link && v.newforms.length)
    h += '<table class="factors"><thead><tr><th>Worked curve</th><th>Level</th><th>Its newform</th></tr></thead><tbody>' + v.newforms.map((f) =>
      '<tr><td class="p"><b>' + esc(f.example.name) + '</b><br>' + esc(f.example.equation) + '</td>' + (f.verdict.ok && usable
        ? '<td>' + f.newform.level + '<br><span class="ref">claim ' + num(f.newform.conductor) + '</span></td><td><b>' + esc(f.newform.text) + '</b><br>' + esc(f.newform.series) + '<br><span class="ref">claim ' + num(f.newform.claim) + '</span></td>'
        : '<td colspan="2" class="xoff">unavailable' + (f.verdict.ok ? '' : ': ' + esc(f.verdict.reason)) + '</td>') + '</tr>').join('') + '</tbody></table><div class="far">Each level has exactly one newform, so the conductor alone picks it out.</div>';
  if (link)
    h += '<div class="scope"><b>Scope.</b> ' + esc(link.scope.text) + '</div>' +
      link.elsewhere.map((e) => '<div class="far">Claim ' + num(e.claim) + ' stands on the same arrow. It is about ' + esc(who(data, set.id, e.identity)) + ' and does not count here.</div>').join('');
  if (s.kind === 'empty')
    h += '<table><thead><tr><th>Arrow into this world</th><th>What the chart has</th></tr></thead><tbody>' + set.empty.elsewhere.map((e) =>
      '<tr><td class="p">' + esc(chart.edges.find((x) => x.id === e.over)!.label) + '</td><td>' + (e.blocked ? 'a proposal, blocked: ' + esc(e.reason) : e.claims + ' claims, all about ' + esc(e.identities.map((i) => who(data, set.id, i)).join(', '))) + '</td></tr>').join('') + '</tbody></table>';
  h += '<div class="far">' + esc(s.limit) + '</div>';
  if (usable) h += stopHTML(data, s.path, s.kind === 'empty') + (s.kind === 'empty' ? '' : '<div class="far">Going back a step is navigation. It proves nothing in that direction.</div>');

  h += '<div class="row">' + (route ? act('view:worlds', 'Show it on the chart') : act('view:route', 'Walk it as a route')) +
    (s.kind === 'factor' ? act('compare:' + set.examples + ':trace-' + s.prime, 'See both counts at ' + s.prime) : '') +
    (from === set.anchor ? '' : act('view:scaffold', 'Go to ' + esc(set.anchor) + ' on the scaffold')) + '</div>';

  h += '<h3>The two routes in words</h3><ol class="steps">' + v.paths.map((p) =>
    '<li><b>' + esc(p.label[0].toUpperCase() + p.label.slice(1)) + '.</b> ' + p.links.map((o, i) => {
      const l = v.links.find((x) => x.over === o)!;
      return (i ? '' : spot(l.from)) + ' &rarr; ' + spot(l.to) + ' <span class="ref">' + esc(l.label) + ', ' + (l.verdict.ok ? cites(l.witness) : '<span class="xoff">unavailable: ' + esc(l.verdict.reason) + '</span>') + '</span>';
    }).join('') + '</li>').join('') + '</ol><div class="far">' + esc(v.dots.find((d) => !d.record)!.name) + ': empty.</div>';

  const settled = v.claims.filter((c) => v.stop.claims.includes(c)).every((c) => data.evidence!.claims[c]?.mathStatus === 'established');
  return h + '<div class="xstatus">' + (s.kind === 'empty' ? '' : '<span class="st ' + (settled ? 'kept">mathematics established' : 'changed">mathematics open') + '</span>') +
    '<span class="st gained">' + v.accepted + ' of ' + v.claims.length + ' cited claims accepted</span>' + (v.preview ? '<span class="st changed">preview · circuit unreviewed</span>' : '') + '</div>' +
    evidenceHTML(data, v.claims, 'signatures and audit: ' + set.signature);
}
/** The object an identity key stands for. */
function who(data: AtlasData, id: string, identity: string | null): string {
  const c = circuitSet(data, id)!;
  return identity === null ? 'something else' : data.charts.get(c.binding.chart)!.identities[identity]?.name.split(' · ')[0] ?? identity;
}

export function circuitText(v: CircuitView): { title: string; body: string } {
  const s = v.stop;
  const usable = v.verdict.ok || s.kind === 'empty';
  return {
    title: `${s.label}: ${circuitOutcome(v).text}`,
    body: (v.verdict.ok ? v.factors.map((f) => `${f.example.name}: ${f.form.ok ? `count ${minus(f.factor.trace)}, newform ${minus(f.factor.coefficient)}, ` : ''}polynomial ${f.factor.text}.`).join(' ') + (v.factors.length ? ' ' : '') : '') +
      `${usable ? s.says : v.verdict.reason + '.'} ${s.limit}` + (usable && s.kind !== 'empty' ? ` Kept: ${s.path.same} Lost: ${s.path.forgot} Way back: ${s.path.back}` : ''),
  };
}

/** One plain sentence or two for the live region and the headset. */
export function comparisonText(o: Observed, route = false): { title: string; body: string } {
  const s = o.observation.path;
  return {
    title: `${o.observation.label}: ${outcome(o)}`,
    body: `${o.rows.map((r) => `${r.example.name}: ${r.output.text}.`).join(' ')} ${o.verdict.ok ? o.observation.says : o.verdict.reason} ${o.observation.limit}` +
      (route && o.verdict.ok ? ` Kept: ${s.same} Lost: ${s.forgot} Way back: ${s.back}` : ''),
  };
}

/** The same reading as short plain text, for the headset panel and the live region. */
export function crossingText(data: AtlasData, s: CardState): { title: string; body: string } {
  const x = crossing(data, s.crossing!, s.filter, s.withheld)!;
  const id = subject(x, s.focus);
  const co = coefficientsOf(data, id);
  const now = dimensionReading(data, id, s.lane, s.filter);
  const answer = (k: string) => x.answers.find((a) => a.kind === k)!.items[0].text;
  return {
    title: `${id} · ${co ? `${co.value}, ${co.unit}, no floor` : now.value === undefined ? 'parked' : `floor ${now.value} · ${now.laneName}`}`,
    body:
      `${whySentence(data, s, x)} B returns to ${x.from}, the right stick changes the lens. ` +
      `${x.label}, preview: ${x.steps.map((st) => `${st.inputs[0].label} → ${st.output.label}`).join(', ')}. ${x.accepted} of ${x.claims.length} claims accepted. ` +
      `Kept: ${answer('kept')} Lost: ${answer('lost')} Way back: ${answer('back')}`,
  };
}

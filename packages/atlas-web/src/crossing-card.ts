/* The inspector's reading of an open crossing: the same content on the desktop
   panel, a phone sheet and, as plain text, the headset panel. Everything comes
   from @atlas/core queries; this file only arranges it. */
import {
  crossing,
  crossingsAt,
  dimensionReading,
  explainMove,
  readingsOf,
  type AtlasData,
  type CrossingView,
  type EvidenceFilter,
  type Reading,
  type Verdict,
} from '@atlas/core';
import { esc } from './cards';

export interface CardState {
  lane: string;
  anchor: string | null;
  focus: string | null;
  crossing: string | null;
  filter: EvidenceFilter;
  /** The reading before the last step, for the sentence that explains a move. */
  before: Reading | null;
}

const QUESTION = {
  kept: 'What stayed the same?',
  changed: 'What changed?',
  lost: 'What was lost?',
  back: 'What would lead back?',
} as const;

const num = (id: string) => id.replace('CLM-', '');
const cites = (claims: string[], source?: string) =>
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
  return now.value === undefined
    ? `${now.subject} has no floor in this lens. ${now.park!.reason}`
    : `${now.subject} is on floor ${now.value} because this lens reads ${now.laneName}.`;
}

function status(data: AtlasData, x: CrossingView): string {
  const settled = x.claims.every((c) => data.evidence!.claims[c]?.mathStatus === 'established');
  return (
    '<div class="xstatus"><span class="st ' + (settled ? 'kept">mathematics established' : 'changed">mathematics open') + '</span>' +
    '<span class="st gained">' + x.accepted + ' of ' + x.claims.length + ' claims accepted</span>' +
    (x.preview ? '<span class="st changed">preview · signature unreviewed</span>' : '') + '</div>'
  );
}

const unavailable = (v: Verdict) => (v.ok ? '' : '<div class="xoff">Unavailable: ' + esc(v.reason) + '</div>');

/** Offers shown on an ordinary record card. */
export function offersHTML(data: AtlasData, recordId: string, filter: EvidenceFilter): string {
  return crossingsAt(data, recordId, filter)
    .map((o) =>
      o.reading === 'construction'
        ? '<div class="xoffer"><button type="button" data-act="follow:' + esc(o.id) + '"' + (o.verdict.ok ? '' : ' disabled') + '>Follow ' +
          esc(o.label.toLowerCase()) + ' to ' + esc(o.target) + ' &rarr;</button>' +
          (o.verdict.ok ? '<span>proposed crossing, open to review</span>' : unavailable(o.verdict)) + '</div>'
        : '<div class="xoffer"><button type="button" data-act="select:' + esc(o.target) + '">Go to ' + esc(o.target) + ', where ' +
          esc(o.label.toLowerCase()) + ' starts</button><span>navigation only, no inverse construction</span></div>',
    )
    .join('');
}

export function crossingCardHTML(data: AtlasData, s: CardState): string {
  const x = crossing(data, s.crossing!, s.filter)!;
  const id = subject(x, s.focus);
  const rec = data.records.get(id)!;
  const now = dimensionReading(data, id, s.lane, s.filter);
  const other = id === x.from ? x.to : x.from;
  const far = dimensionReading(data, other, s.lane, s.filter);

  let h =
    '<div class="trail"><span>Started at <b>' + esc(x.from) + '</b>, looking at <b>' + esc(id) + '</b></span>' +
    '<button type="button" data-act="return">&larr; Return to ' + esc(x.from) + '</button></div>' +
    '<div class="kind">' + esc(rec.kind) + ' · ' + rec.status + '</div>' +
    '<div class="iname">' + esc(rec.label ?? rec.id) + ' · ' + esc(rec.name) + '</div>';

  h += '<div class="reading"><span class="num">' + (now.value ?? '&ndash;') + '</span><span><b>' +
    (now.value === undefined ? 'parked in ' + esc(now.laneName) : esc(now.laneName)) + '</b><br>' +
    esc(now.lane ?? '') + (now.base ? ' · over ' + esc(now.base) : '') + (now.claim ? ' · claim ' + num(now.claim) : '') + '</span></div>';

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
  h += '<ol class="steps">' + x.steps.map((st) =>
    '<li><b>' + esc(st.label) + '</b> <span class="io">' + esc(st.inputs[0].label) + ' &rarr; ' + esc(st.output.label) +
    (st.output.local ? ' <i>local term</i>' : '') + '</span><br>' + esc(st.text) + unavailable(st.verdict) +
    '<span class="ref">' + esc(st.type) + ' · ' + cites(st.witness) + '</span></li>').join('') + '</ol>';

  h += '<div class="qa">' + x.answers.map((a) =>
    '<div class="q">' + QUESTION[a.kind] + '</div>' + a.items.map((i) =>
      '<div class="a">' + esc(i.text) + ' <span class="ref">' + esc(cites(i.claims, i.source)) + '</span>' + unavailable(i.verdict) + '</div>').join('')).join('') +
    '<div class="a">Return only takes you back to ' + esc(x.from) + ' with the lens and view you left. It constructs nothing.</div></div>';

  const app = data.evidence!.applications[x.id];
  const row = (r: Reading, on: boolean) =>
    '<tr' + (on ? ' class="on"' : '') + '><td class="p">' + esc(r.subject) + '</td><td>' + esc(short(r)) + '</td><td>' + r.value + '</td><td>' +
    esc(r.base ?? '') + '</td><td>' + (r.claim ? num(r.claim) : '') + (r.verdict.ok ? '' : ' <span class="xoff" title="' + esc(r.verdict.reason) + '">unavailable</span>') + '</td></tr>';
  h += '<h3>Readings side by side</h3><table><thead><tr><th>Object</th><th>Dimension</th><th>Value</th><th>Over</th><th>Claim</th></tr></thead><tbody>' +
    [x.from, x.to].flatMap((rid) => readingsOf(data, rid, s.filter).map((r) => row(r, rid === id && r.lane === now.lane))).join('') + '</tbody></table>';
  h += '<div class="contrast"><b>Numbers that move no tile</b>' + app.contrast.map((c) =>
    '<div>' + esc(c.label) + ': ' + esc((data.evidence!.claims[c.claim]?.value ?? 'claim missing').replace(/\.$/, '')) + '. ' + esc(c.why) +
    ' <span class="ref">claim ' + num(c.claim) + '</span></div>').join('') + '</div>';

  h += '<details><summary>Evidence: ' + x.claims.length + ' claims</summary>' + x.claims.map((cid) => {
    const c = data.evidence!.claims[cid];
    return '<div class="claim"><b>' + esc(cid) + '</b> ' + esc(c.predicate) + ' of ' + esc(String(c.subject.ref)) + ': ' + esc(c.value) +
      '<br><i>' + esc(c.hypotheses) + '</i><br><span class="ref">' + esc(c.source) + ' · ' + esc(c.mathStatus) + ' · ' + esc(c.editStatus) +
      (c.dependsOn?.length ? ' · rests on ' + c.dependsOn.map(num).join(', ') : '') + '</span></div>';
  }).join('') + '<div class="ref">signature: ' + esc(app.signature) + '</div></details>';
  return h;
}

/** The same reading as short plain text, for the headset panel and the live region. */
export function crossingText(data: AtlasData, s: CardState): { title: string; body: string } {
  const x = crossing(data, s.crossing!, s.filter)!;
  const id = subject(x, s.focus);
  const now = dimensionReading(data, id, s.lane, s.filter);
  const answer = (k: string) => x.answers.find((a) => a.kind === k)!.items[0].text;
  return {
    title: `${id} · ${now.value === undefined ? 'parked' : `floor ${now.value} · ${now.laneName}`}`,
    body:
      `${whySentence(data, s, x)} B returns to ${x.from}, the right stick changes the lens. ` +
      `${x.label}, preview: ${x.steps.map((st) => `${st.inputs[0].label} → ${st.output.label}`).join(', ')}. ${x.accepted} of ${x.claims.length} claims accepted. ` +
      `Kept: ${answer('kept')} Lost: ${answer('lost')} Way back: ${answer('back')}`,
  };
}

/* Queries over the evidence projection (data/views/evidence.json).
   A step is licensed only by its witnesses, their whole prerequisite closure
   and the steps it consumes. Reading a link backwards is navigation: nothing
   here ever returns an inverse construction. */
import type { AtlasData, RecordEntry } from './types.js';

export type EvidenceFilter = 'reviewed' | 'accepted';
export type ParkState = 'undefined' | 'na' | 'infinite' | 'unreviewed';

export interface ClaimView {
  subject: { type: string; ref: string | number; lane?: string; chart?: string };
  predicate: string;
  value: string;
  hypotheses: string;
  source: string;
  mathStatus: string;
  editStatus: string;
  reason?: string;
  domain?: Record<string, string | number>;
  reviewer?: { name: string; date?: string };
  dependsOn?: string[];
}

export interface Participant {
  kind: string;
  record?: string;
  label?: string;
  base?: string;
  source?: string;
  target?: string;
  text?: string;
}

export interface ApplicationStep {
  id: string;
  type: string;
  label: string;
  short: string;
  roles: Record<string, string | string[]>;
  out: string;
  variance?: string;
  witness: string[];
  text: string;
}

export interface Answer {
  text: string;
  claims: string[];
  source?: string;
}

export interface Application {
  id: string;
  edge: string;
  display: [string, string];
  label: string;
  status: string;
  signature: string;
  reviewer: { name: string; date?: string } | null;
  scope: { key: string; text: string };
  participants: Record<string, Participant>;
  steps: ApplicationStep[];
  answers: { kept: Answer[]; changed: Answer[]; lost: Answer[]; back: Answer[] };
  contrast: { claim: string; label: string; why: string }[];
}

export interface Measurement {
  subject: string;
  lane: string;
  value?: number;
  base?: string;
  claim?: string;
  state?: ParkState;
  reason?: string;
  source?: string;
}

export interface EvidenceView {
  schemaVersion: string;
  projection: number;
  status: string;
  signatures: Record<string, { roles: Record<string, string | string[]>; out: string; base: 'same' | 'extend'; at?: string }>;
  lanes: Record<string, { name: string; rank: string; domain: string }>;
  applications: Record<string, Application>;
  measurements: Measurement[];
  claims: Record<string, ClaimView>;
}

/* ---------------- claims ---------------- */

export interface Verdict {
  ok: boolean;
  reason: string;
}

const POSITIVE = new Set(['reviewer-ready', 'accepted']);

/** Whether a claim may support a result, checking everything it depends on. */
export function claimVerdict(view: EvidenceView, id: string, filter: EvidenceFilter = 'reviewed'): Verdict {
  const seen = new Set<string>();
  const visit = (cid: string): string | null => {
    if (seen.has(cid)) return null;
    seen.add(cid);
    const c = view.claims[cid];
    if (!c) return `${cid} is missing`;
    if (c.editStatus === 'blocked') return `${cid} is blocked${c.reason ? ': ' + c.reason : ''}`;
    if (c.mathStatus !== 'established') return `${cid} is ${c.mathStatus}, not established`;
    if (!POSITIVE.has(c.editStatus)) return `${cid} is ${c.editStatus}`;
    if (filter === 'accepted' && c.editStatus !== 'accepted') return `${cid} is not accepted yet`;
    for (const d of c.dependsOn ?? []) {
      const why = visit(d);
      if (why) return cid === id ? `needs ${why}` : why;
    }
    return null;
  };
  const why = visit(id);
  return { ok: why === null, reason: why ?? '' };
}

/** A claim followed by everything it rests on, each listed once. */
export function claimClosure(view: EvidenceView, ids: string[]): string[] {
  const out: string[] = [];
  const visit = (id: string) => {
    if (out.includes(id)) return;
    out.push(id);
    for (const d of view.claims[id]?.dependsOn ?? []) visit(d);
  };
  ids.forEach(visit);
  return out;
}

/* ---------------- projection integrity ---------------- */

/** Structural twin of scripts/build_evidence_view.py, for data that arrives by other routes. */
export function validateEvidence(data: AtlasData): string[] {
  const view = data.evidence;
  if (!view) return ['no evidence projection in this build'];
  const fails: string[] = [];
  const fail = (m: string) => fails.push(m);
  if (view.projection !== 1) return [`unsupported evidence projection ${view.projection}`];
  for (const [id, app] of Object.entries(view.applications)) {
    const edge = data.edges.find((e) => e.id === app.edge);
    if (!edge) fail(`${id}: relation ${app.edge} unresolved`);
    else if (app.display[0] !== edge.a || app.display[1] !== edge.b) fail(`${id}: display differs from relation ${app.edge}`);
    for (const [t, p] of Object.entries(app.participants))
      if (p.record && !data.records.has(p.record)) fail(`${id}: participant ${t} unresolved`);
    const ready = new Set(
      Object.entries(app.participants)
        .filter(([t, p]) => t !== app.display[1] && (p.record || p.kind === 'base-map'))
        .map(([t]) => t),
    );
    for (const st of app.steps) {
      const at = `${id}/${st.id}`;
      const sig = view.signatures[st.type];
      if (!sig) {
        fail(`${at}: no signature for ${st.type}`);
        continue;
      }
      if (Object.keys(st.roles).sort().join() !== Object.keys(sig.roles).sort().join()) fail(`${at}: roles differ from the signature`);
      const used: Participant[] = [];
      for (const [role, want] of Object.entries(sig.roles)) {
        const wants = Array.isArray(want) ? want : [want];
        const raw = st.roles[role];
        const got = Array.isArray(raw) ? raw : [raw];
        if (Array.isArray(raw) !== Array.isArray(want) || got.length !== wants.length) fail(`${at}: role ${role} has the wrong shape`);
        got.forEach((term, i) => {
          const p = term === undefined ? undefined : app.participants[term];
          if (!p) fail(`${at}: unresolved participant ${term}`);
          else {
            if (p.kind !== wants[i]) fail(`${at}: ${term} is a ${p.kind} where ${role} needs a ${wants[i]}`);
            if (!ready.has(term)) fail(`${at}: ${term} is used before it is constructed`);
            used.push(p);
          }
        });
      }
      const out = app.participants[st.out];
      if (!out || out.kind !== sig.out) fail(`${at}: output ${st.out} is not a ${sig.out}`);
      else if (sig.base === 'extend') {
        if (used[0]?.base !== used[1]?.source || out.base !== used[1]?.target) fail(`${at}: bases do not match`);
      } else if (used[0]?.base !== sig.at || out.base !== sig.at) fail(`${at}: needs an input over ${sig.at}`);
      if (!st.witness.length) fail(`${at}: no witness`);
      ready.add(st.out);
    }
    if (app.steps[app.steps.length - 1]?.out !== app.display[1]) fail(`${id}: last output is not ${app.display[1]}`);
  }
  for (const [id, c] of Object.entries(view.claims)) {
    const open = new Set<string>();
    const cyclic = (cid: string): boolean => {
      if (open.has(cid)) return true;
      open.add(cid);
      const hit = (view.claims[cid]?.dependsOn ?? []).some(cyclic);
      open.delete(cid);
      return hit;
    };
    if (cyclic(id)) fail(`dependency cycle through ${id}`);
    for (const d of c.dependsOn ?? []) if (!view.claims[d]) fail(`${id}: dependsOn ${d} unresolved`);
  }
  return fails;
}

/* ---------------- crossings ---------------- */

export interface StepView extends ApplicationStep {
  inputs: { term: string; label: string; record?: string; local: boolean }[];
  output: { term: string; label: string; record?: string; local: boolean; text?: string };
  verdict: Verdict;
}

export interface CrossingView {
  id: string;
  edge: string;
  label: string;
  from: string;
  to: string;
  /** Preview until a named reviewer signs the application. */
  preview: boolean;
  scope: string;
  statement: string;
  steps: StepView[];
  answers: { kind: 'kept' | 'changed' | 'lost' | 'back'; items: (Answer & { verdict: Verdict })[] }[];
  verdict: Verdict;
  accepted: number;
  claims: string[];
}

function port(app: Application, term: string) {
  const p = app.participants[term];
  const out: { term: string; label: string; record?: string; local: boolean; text?: string } = {
    term,
    label: p?.label ?? p?.record ?? term,
    local: !p?.record,
  };
  if (p?.record) out.record = p.record;
  if (p?.text) out.text = p.text;
  return out;
}

export function crossing(data: AtlasData, id: string, filter: EvidenceFilter = 'reviewed'): CrossingView | null {
  const view = data.evidence;
  const app = view?.applications[id];
  if (!view || !app) return null;
  const broken = new Map<string, string>(); // constructed term -> why it is unavailable
  const steps: StepView[] = app.steps.map((st) => {
    const terms = Object.values(st.roles).flat();
    let reason = '';
    for (const w of st.witness) {
      const v = claimVerdict(view, w, filter);
      if (!v.ok) reason ||= v.reason;
    }
    const upstream = terms.find((t) => broken.has(t));
    if (!reason && upstream) reason = `${port(app, upstream).label} is unavailable: ${broken.get(upstream)}`;
    if (reason) broken.set(st.out, reason);
    return { ...st, inputs: terms.map((t) => port(app, t)), output: port(app, st.out), verdict: { ok: !reason, reason } };
  });
  const failed = steps.find((s) => !s.verdict.ok);
  const answers = (['kept', 'changed', 'lost', 'back'] as const).map((kind) => ({
    kind,
    items: app.answers[kind].map((a) => {
      const bad = a.claims.map((c) => claimVerdict(view, c, filter)).find((v) => !v.ok);
      const verdict: Verdict = bad ?? (a.claims.length || filter === 'reviewed' ? { ok: true, reason: '' } : { ok: false, reason: 'review note without an accepted claim' });
      return { ...a, verdict };
    }),
  }));
  const witnesses = [...new Set(app.steps.flatMap((s) => s.witness))];
  const claims = claimClosure(view, [...witnesses, ...Object.values(app.answers).flat().flatMap((a) => a.claims)]);
  return {
    id,
    edge: app.edge,
    label: app.label,
    from: app.display[0],
    to: app.display[1],
    preview: !app.reviewer,
    scope: app.scope.text,
    statement: witnesses.map((w) => view.claims[w]?.value ?? '').filter(Boolean).join(' '),
    steps,
    answers,
    verdict: failed ? failed.verdict : { ok: true, reason: '' },
    accepted: claims.filter((c) => view.claims[c]?.editStatus === 'accepted').length,
    claims,
  };
}

export interface CrossingOffer {
  id: string;
  label: string;
  /** 'construction' follows the steps; 'navigation' only goes back to where they started. */
  reading: 'construction' | 'navigation';
  target: string;
  verdict: Verdict;
}

export function crossingsAt(data: AtlasData, recordId: string, filter: EvidenceFilter = 'reviewed'): CrossingOffer[] {
  const out: CrossingOffer[] = [];
  for (const id of Object.keys(data.evidence?.applications ?? {}).sort()) {
    const x = crossing(data, id, filter)!;
    if (x.from === recordId) out.push({ id, label: x.label, reading: 'construction', target: x.to, verdict: x.verdict });
    else if (x.to === recordId) out.push({ id, label: x.label, reading: 'navigation', target: x.from, verdict: { ok: true, reason: '' } });
  }
  return out;
}

/* ---------------- dimension readings ---------------- */

export interface Reading {
  subject: string;
  /** LANES.md id the value was read in; for the kind-default lens, the record's own lane. */
  lane: string | null;
  laneName: string;
  value?: number;
  base?: string;
  park?: { state: ParkState; reason: string; source?: string };
  claim?: string;
  verdict: Verdict;
}

const PLAIN: Record<string, string> = {
  'LN-D01': 'real dimension',
  'LN-D02': 'complex dimension',
  'LN-D03': 'Krull dimension',
  'LN-D04': 'relative dimension',
  'LN-D05': 'stack dimension',
  'LN-D07': 'Hausdorff dimension',
  'LN-D08': 'spectral dimension',
};
export const laneTitle = (ln: string | null): string => (ln && PLAIN[ln]) || (ln ?? 'kind default');

/** What a record reads in a scaffold lens: a value with its evidence, or a park with its reason. */
export function dimensionReading(data: AtlasData, recordId: string, uiLaneId: string, filter: EvidenceFilter = 'reviewed'): Reading {
  const lane = data.lanes.find((l) => l.id === uiLaneId);
  if (!lane) throw new Error(`unknown ui lane ${uiLaneId}`);
  const rec: RecordEntry | undefined = data.records.get(recordId);
  const ln = lane.ln ?? rec?.defaultDimLane ?? null;
  const head = { subject: recordId, lane: ln, laneName: laneTitle(ln) };
  const stored = ln ? rec?.measurements?.[ln] : undefined;
  const m = data.evidence?.measurements.find((x) => x.subject === recordId && x.lane === ln);
  if (stored !== undefined) {
    const verdict: Verdict = m?.claim && data.evidence ? claimVerdict(data.evidence, m.claim, filter) : { ok: false, reason: 'no claim in this projection' };
    const out: Reading = { ...head, value: stored, verdict };
    if (m?.base) out.base = m.base;
    if (m?.claim) out.claim = m.claim;
    return out;
  }
  const park: NonNullable<Reading['park']> =
    m?.state && m.reason
      ? { state: m.state, reason: m.reason }
      : rec?.dimPark
        ? { state: 'undefined', reason: rec.dimPark }
        : { state: 'unreviewed', reason: 'No value or reason has been recorded in this lane yet.' };
  if (m?.source) park.source = m.source;
  return { ...head, park, verdict: { ok: false, reason: park.reason } };
}

/** Every selectable dimension lens that gives this record a value, in lens order. */
export function readingsOf(data: AtlasData, recordId: string, filter: EvidenceFilter = 'reviewed'): (Reading & { uiLane: string })[] {
  return data.lanes
    .filter((l) => l.ln !== null)
    .map((l) => ({ ...dimensionReading(data, recordId, l.id, filter), uiLane: l.id }))
    .filter((r) => r.value !== undefined);
}

const place = (r: Reading) => (r.value !== undefined ? `${r.laneName} ${r.value}` : 'no floor');

/** One sentence for why the highlighted floor changed. Two objects are never described as one that moved. */
export function explainMove(from: Reading, to: Reading): string {
  if (from.subject !== to.subject)
    return `The focus went from ${from.subject} (${place(from)}) to ${to.subject} (${place(to)}). Those are readings of two different objects.`;
  if (from.lane === to.lane) return '';
  if (to.value === undefined) return `${to.subject} left the floors: ${to.park!.reason}`;
  if (from.value === undefined) return `${to.subject} is on floor ${to.value} because this lens reads ${to.laneName}.`;
  if (from.value === to.value) return `${to.subject} stays on floor ${to.value}. The number agrees, and the lens now reads ${to.laneName} instead of ${from.laneName}.`;
  return `${to.subject} moved from floor ${from.value} to floor ${to.value} because the lens now reads ${to.laneName} instead of ${from.laneName}. The object is the same.`;
}

/* Validation of AtlasData against schema 0.1.0: the TypeScript twin of
   scripts/check_data.py. Deterministic; failures are plain strings. */
import type { AtlasData } from './types.js';
import { resolveLane } from './queries.js';

export interface ValidationResult {
  ok: boolean;
  failures: string[];
  counts: {
    records: number;
    principles: number;
    lanes: number;
    sameness: number;
    charts: number;
    chartEdges: number;
    relations: number;
    routeSteps: number;
    wheelRecords: number;
    scaffoldPlaced: number;
    scaffoldGutter: number;
  };
}

const STATUSES = new Set(['registered', 'intake', 'ghost']);
const CHIP_KINDS = new Set(['kept', 'changed', 'lost', 'gained']);

export function validateAtlas(data: AtlasData): ValidationResult {
  const fails: string[] = [];
  const fail = (m: string) => fails.push(m);

  for (const [rid, r] of data.records) {
    for (const f of ['name', 'kind', 'status', 'text', 'src'] as const)
      if (!r[f]) fail(`record ${rid}: missing ${f}`);
    if (!STATUSES.has(r.status)) fail(`record ${rid}: bad status ${r.status}`);
  }

  const orders = data.principles.map((p) => p.cycleOrder).sort((a, b) => a - b);
  for (let i = 0; i < orders.length; i++)
    if (orders[i] !== i + 1) {
      fail(`principles: cycleOrder not 1..n: ${orders.join(',')}`);
      break;
    }
  const pids = new Set(data.principles.map((p) => p.id));

  for (const e of data.edges)
    for (const end of [e.a, e.b])
      if (!data.records.has(end)) fail(`relations edge ${e.id}: endpoint ${end} unresolved`);

  let chartEdges = 0;
  for (const [cid, ch] of data.charts) {
    const eids = new Set<string>();
    chartEdges += ch.edges.length;
    for (const e of ch.edges) {
      eids.add(e.id);
      if (!ch.worlds[e.from] || !ch.worlds[e.to]) fail(`chart ${cid} edge ${e.id}: endpoint missing`);
    }
    for (const [k, ident] of Object.entries(ch.identities)) {
      for (const [wid, dot] of Object.entries(ident.dots)) {
        if (!ch.worlds[wid]) fail(`chart ${cid} identity ${k}: world ${wid} missing`);
        if (dot !== null && !data.records.has(dot.ref))
          fail(`chart ${cid} identity ${k}: ref ${dot.ref} unresolved`);
      }
      for (const oe of ident.edges) {
        if (!eids.has(oe.over)) fail(`chart ${cid} identity ${k}: over ${oe.over} missing`);
        for (const end of [oe.a, oe.b])
          if (!ident.dots[end]) fail(`chart ${cid} identity ${k}: object edge endpoint ${end} has no dot`);
      }
    }
  }

  const nodes = data.route.nodes;
  for (const [nid, n] of Object.entries(nodes))
    if (n.ref && !data.records.has(n.ref)) fail(`route node ${nid}: ref ${n.ref} unresolved`);
  for (const lk of data.route.links)
    if (!nodes[lk.a] || !nodes[lk.b]) fail('route link endpoint missing');
  data.route.steps.forEach((s, i) => {
    if (s.chips.length !== data.principles.length)
      fail(`route step ${i}: ${s.chips.length} chips, want ${data.principles.length}`);
    for (const ch of s.chips) {
      if (!pids.has(ch[0])) fail(`route step ${i}: chip principle ${ch[0]} unknown`);
      if (!CHIP_KINDS.has(ch[1])) fail(`route step ${i}: chip kind ${ch[1]} unknown`);
    }
    for (const nid of s.nodes) if (!nodes[nid]) fail(`route step ${i}: node ${nid} missing`);
    if (s.link !== undefined && (s.link < 0 || s.link >= data.route.links.length))
      fail(`route step ${i}: link index out of range`);
  });

  for (const rid of data.wheelView.records) {
    const r = data.records.get(rid);
    if (!r) {
      fail(`wheel: record ${rid} unresolved`);
      continue;
    }
    for (const p of data.principles) {
      const laneSel = data.wheelView.principleLanes[p.id];
      const ln = laneSel ? resolveLane(r, laneSel) : undefined;
      const v = ln ? r.measurements?.[ln] : undefined;
      const parkedD = p.id === 'D' ? r.dimPark : undefined;
      const parked = r.principleParks?.[p.id] ?? parkedD;
      if (v === undefined && !parked) fail(`wheel: ${rid} principle ${p.id} has neither value nor park reason`);
      if (v !== undefined && Math.abs(v) > p.displayDivisor + 1e-9)
        fail(`wheel: ${rid} ${p.id} value ${v} exceeds divisor ${p.displayDivisor}`);
    }
  }

  for (const rid of [...data.scaffoldView.placed, ...data.scaffoldView.gutter])
    if (!data.records.has(rid)) fail(`scaffold: record ${rid} unresolved`);
  for (const rid of data.scaffoldView.placed) {
    const r = data.records.get(rid);
    if (r && (!r.defaultDimLane || r.measurements?.[r.defaultDimLane] === undefined))
      fail(`scaffold: placed record ${rid} lacks default-lane measurement`);
  }
  const knownLn = new Set(data.lanes.map((l) => l.ln).filter((x): x is string => x !== null));
  for (const [rid, r] of data.records)
    for (const k of Object.keys(r.measurements ?? {}))
      if (k.startsWith('LN-D') && !knownLn.has(k))
        fail(`record ${rid}: dimension lane ${k} not in lanes.json`);

  return {
    ok: fails.length === 0,
    failures: fails,
    counts: {
      records: data.records.size,
      principles: data.principles.length,
      lanes: data.lanes.length,
      sameness: data.sameness.length,
      charts: data.charts.size,
      chartEdges,
      relations: data.edges.length,
      routeSteps: data.route.steps.length,
      wheelRecords: data.wheelView.records.length,
      scaffoldPlaced: data.scaffoldView.placed.length,
      scaffoldGutter: data.scaffoldView.gutter.length,
    },
  };
}

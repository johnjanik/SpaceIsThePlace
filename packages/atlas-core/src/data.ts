/* Assemble AtlasData from parsed JSON objects. Core takes plain objects only;
   reading files or fetching belongs to the host (see node.ts for Node hosts). */
import type {
  AtlasData,
  Chart,
  Principle,
  RawDataFiles,
  RecordEntry,
  RelationEdge,
  Route,
  SamenessNotion,
  ScaffoldView,
  UiLane,
  WheelView,
} from './types.js';
import type { EvidenceView } from './evidence.js';

function take<T>(raw: RawDataFiles, path: string): T {
  const v = raw[path];
  if (v === undefined) throw new Error(`atlas-core: missing data file ${path}`);
  return v as T;
}

export const SCHEMA_VERSION = '0.1.1';
/* Additive amendments inside 0.1.x keep every older file valid, so core
   accepts the whole minor family; a 0.2 bump is breaking by protocol. */
const SCHEMA_FAMILY = /^0\.1\./;

export function assembleAtlas(raw: RawDataFiles): AtlasData {
  const recordsFile = take<{ schemaVersion: string; records: RecordEntry[] }>(raw, 'entities/records.json');
  const principlesFile = take<{ principles: Principle[] }>(raw, 'entities/principles.json');
  const lanesFile = take<{ lanes: UiLane[] }>(raw, 'entities/lanes.json');
  const samenessFile = take<{ notions: SamenessNotion[] }>(raw, 'entities/sameness.json');
  const edgesFile = take<{ edges: RelationEdge[] }>(raw, 'relations/edges.json');
  const chartIndex = take<{ order: string[] }>(raw, 'charts/index.json');
  const route = take<Route>(raw, 'routes/prime-to-adele.json');
  const wheelView = take<WheelView>(raw, 'views/wheel.json');
  const scaffoldView = take<ScaffoldView>(raw, 'views/scaffold.json');

  if (!SCHEMA_FAMILY.test(recordsFile.schemaVersion))
    throw new Error(`atlas-core: schema ${recordsFile.schemaVersion} outside the 0.1.x family`);

  const records = new Map<string, RecordEntry>();
  for (const r of recordsFile.records) records.set(r.id, r);

  const charts = new Map<string, Chart>();
  for (const cid of chartIndex.order) charts.set(cid, take<Chart>(raw, `charts/${cid}.json`));

  const principles = [...principlesFile.principles].sort((a, b) => a.cycleOrder - b.cycleOrder);

  const evidence = raw['views/evidence.json'] as EvidenceView | undefined;

  return {
    ...(evidence ? { evidence } : {}),
    records,
    principles,
    lanes: lanesFile.lanes,
    sameness: samenessFile.notions,
    edges: edgesFile.edges,
    chartOrder: chartIndex.order,
    charts,
    route,
    wheelView,
    scaffoldView,
  };
}

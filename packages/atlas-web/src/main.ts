/* S2 web MVP: the dimension scaffold in true 3D.
   All mathematics comes from @atlas/core over data/ (bundled at build by Vite
   glob imports); this file only draws and routes the four semantic commands.
   The model group moves and scales; the camera and the data never do. */
import { SessionMode, World } from '@iwsdk/core';
import {
  AmbientLight,
  Box3,
  BoxGeometry,
  LinearFilter,
  Matrix4,
  Object3D,
  PlaneGeometry,
  BufferGeometry,
  CanvasTexture,
  Color,
  DirectionalLight,
  EdgesGeometry,
  Group,
  Line,
  LineBasicMaterial,
  LineSegments,
  Mesh,
  MeshStandardMaterial,
  QuadraticBezierCurve3,
  Raycaster,
  RingGeometry,
  Sprite,
  SpriteMaterial,
  Vector2,
  Vector3,
} from 'three';
import {
  HOME,
  assembleAtlas,
  circuit,
  circuitSet,
  compareAt,
  comparisonStops,
  crossing,
  crossingsAt,
  decodeNav,
  dimensionReading,
  encodeNav,
  explainMove,
  follow,
  hold,
  inclusionSet,
  inclusions,
  laneTitle,
  observe,
  observeAll,
  origin,
  pick,
  readingsOf,
  reviveNav,
  scaffold,
  square,
  squareSet,
  squaresAt,
  stepObservation,
  validateEvidence,
  visit,
  type AtlasData,
  type NavState,
  type ObservationSet,
  type RawDataFiles,
  type Reading,
  type RecordEntry,
  type ScaffoldResult,
  type ViewName,
  validateAtlas,
} from '@atlas/core';
import { esc, labelSprite } from './cards';
import { circuitCardHTML, circuitOffersHTML, circuitText, comparisonCardHTML, comparisonText, crossingCardHTML, crossingText, dimensionTableHTML, offersHTML, questionsHTML, whySentence, type CardState } from './crossing-card';
import { createPlates, type Plates } from './cohomology-plates';
import { createComparisonBoard, type ComparisonBoard } from './comparison-board';
import { createComparisonPath, type ComparisonPath } from './comparison-path';
import { createCircuitLayer, routePlaces, type CircuitLayer } from './circuit-layer';
import { createInclusionLayer, type InclusionLayer } from './inclusion-layer';
import { inclusionCardHTML, inclusionText } from './inclusion-card';
import { createSquareLayer, type SquareLayer } from './square-layer';
import { createSquarePath, type SquarePath } from './square-path';
import { squareCardHTML, squareText } from './square-card';
import { createCrossingLayer, setTileStrength } from './crossing-layer';
import { createWorldsView, type WorldsView } from './views/worlds';
import { createRouteView, type RouteView } from './views/route';
import { createWheelView, type WheelView, type WheelMode } from './views/wheel';

declare const __ATLAS_BUILD__: string;
/* The stamp renders even when everything after it fails: it proves which code ran. */
console.log('[atlas-web] build', __ATLAS_BUILD__);
{
  const sub = document.querySelector('header .sub');
  if (sub) sub.textContent += ' · build ' + __ATLAS_BUILD__;
}

/* ---------- failures are shown, never silent ---------- */
let booted = false;
function reportFatal(context: string, err: unknown): void {
  const msg = context + ': ' + (err instanceof Error ? err.message : String(err));
  const el = document.getElementById('insp');
  if (el)
    el.innerHTML =
      '<div class="kind">' + (booted ? 'error in this step' : 'boot failure') + '</div><div class="iname">' +
      msg.replace(/</g, '&lt;') +
      '</div><div class="src">' +
      (booted ? 'This step could not be shown. Opening the page in a new tab starts fresh; details are in the browser console.' : 'see the browser console; the app renders nothing on failure') +
      '</div>';
  console.error('[atlas-web]', context, err);
}
window.addEventListener('error', (e) => reportFatal('runtime error', (e as ErrorEvent).error ?? (e as ErrorEvent).message));
window.addEventListener('unhandledrejection', (e) => reportFatal('unhandled rejection', (e as PromiseRejectionEvent).reason));

/* ---------- data: single source, bundled from the repository data/ ---------- */
const rawModules = import.meta.glob('../../../data/**/*.json', { eager: true, import: 'default' });
const raw: RawDataFiles = {};
for (const [path, mod] of Object.entries(rawModules)) {
  raw[path.replace('../../../data/', '')] = mod;
}
/* 0.1.1 derived review view: generated from the claim stream by
   scripts/build_review_view.py; the stream stays authoritative. */
type ReviewRow = { accepted: number; proposed: number; blocked: number };
const reviewView = (raw['views/review.json'] as unknown as
  { totals?: ReviewRow & { claims: number }; records?: Record<string, ReviewRow> } | undefined) ?? {};
const reviewRows: Record<string, ReviewRow> = reviewView.records ?? {};
let dataTmp: AtlasData;
try {
  dataTmp = assembleAtlas(raw);
} catch (err) {
  reportFatal('data assembly', err);
  throw err;
}
const data: AtlasData = dataTmp;
const validation = validateAtlas(data);
if (!validation.ok) {
  // Render nothing on invalid data; honesty before pixels.
  document.getElementById('insp')!.textContent = 'Data invalid: ' + validation.failures.join(' · ');
  throw new Error('atlas data failed validation');
}
/* A damaged projection switches the preview off; the viewer itself goes on. */
const evidenceProblems = (() => {
  try {
    return validateEvidence(data);
  } catch (e) {
    return ['the projection is damaged: ' + (e as Error).message];
  }
})();
if (evidenceProblems.length) {
  console.warn('[atlas-web] evidence preview off:', evidenceProblems.join(' · '));
  delete data.evidence;
}

/* ---------- HUD ---------- */
const PANEL_X: Record<string, number> = { cls: -0.36, base: 0, obs: 0.36 };
const PANEL_COLOR: Record<string, number> = { cls: 0xcdb45e, base: 0x6fbf85, obs: 0x9b8fd4 };
const laneSel = document.getElementById('lane') as HTMLSelectElement;
const laneNote = document.getElementById('laneNote') as HTMLDivElement;
const inspEl = document.getElementById('insp') as HTMLDivElement;
inspEl.tabIndex = -1; // may take the focus, and is no stop of the Tab key
const searchEl = document.getElementById('search') as HTMLInputElement;
const resultsEl = document.getElementById('results') as HTMLDivElement;
for (const l of data.lanes) {
  const o = document.createElement('option');
  o.value = l.id;
  o.textContent = l.name;
  laneSel.appendChild(o);
}

/* One selection for every view. anchor is where the reader started, sel is the
   focus they are looking at; they differ only while a crossing is open. */
let viewId: ViewId = 'scaffold';
const state = {
  lane: HOME.lane,
  sel: null as string | null,
  anchor: null as string | null,
  crossing: null as string | null,
  filter: HOME.filter,
  withheld: [] as string[],
  compare: null as string | null,
  observe: null as string | null,
  preview: true,
  before: null as Reading | null,
};
/** Shown once above the inspector, for links and steps that could not be honoured. */
let notice = '';
const nav = (): NavState => ({
  view: viewId, lane: state.lane, anchor: state.anchor, focus: state.sel, crossing: state.crossing, filter: state.filter,
  withheld: state.withheld, compare: state.compare, observe: state.observe,
});
const cardState = (): CardState => ({
  lane: state.lane, anchor: state.anchor, focus: state.sel, crossing: state.crossing, filter: state.filter, withheld: state.withheld, before: state.before,
});
const openCrossing = () => (state.crossing && state.preview ? crossing(data, state.crossing, state.filter, state.withheld) : null);
const observed = () => (state.compare && state.observe ? observe(data, state.compare, state.observe, state.filter) : null);
const touring = () => (state.compare && state.observe ? circuit(data, state.compare, state.observe, state.filter) : null);
const nesting = () => (state.compare && state.observe ? inclusions(data, state.compare, state.observe, state.filter) : null);
const squared = () => (state.compare && state.observe ? square(data, state.compare, state.observe, state.filter) : null);
/** The open comparison as a card, in plain words, and what one push of the stick leads to. */
function reading(): { html: () => string; text: { title: string; body: string }; next: string } | null {
  const route = viewId === 'route';
  const [seen, tour, kinds, sq] = [observed(), touring(), nesting(), squared()];
  if (seen) return { html: () => comparisonCardHTML(data, seen, route, backTo()), text: comparisonText(seen, route), next: 'observation' };
  if (tour) return { html: () => circuitCardHTML(data, tour, route, backTo()), text: circuitText(tour), next: 'step' };
  if (kinds) return { html: () => inclusionCardHTML(data, kinds, backTo()), text: inclusionText(kinds), next: 'step' };
  return sq && { html: () => squareCardHTML(data, sq, route, backTo()), text: squareText(sq), next: 'step' };
}
/** What Return leads back to: the record or the comparison an open comparison was entered from. */
let cameFrom: string | null = null;
const backTo = () => cameFrom ?? (state.sel ? data.records.get(state.sel)?.label ?? state.sel : 'the atlas');
/** Paths that may be followed from the selection right now. */
const offersNow = () =>
  state.preview && state.sel && !state.crossing
    ? crossingsAt(data, state.sel, state.filter, state.withheld).filter((o) => o.reading === 'construction' && o.verdict.ok)
    : [];

function renderInspector(): void {
  /* Rebuilding the card must not drop a keyboard reader back to the page top. */
  const held = document.activeElement as HTMLElement | null;
  const act = held?.dataset?.act;
  const fold = held?.matches('summary') ? held.closest('details')?.dataset.key : undefined;
  const openKeys = [...inspEl.querySelectorAll<HTMLDetailsElement>('details[open]')].map((d) => d.dataset.key);
  renderCard();
  if (notice) inspEl.insertAdjacentHTML('afterbegin', '<div class="xnotice" role="alert">' + esc(notice) + '</div>');
  for (const k of openKeys) inspEl.querySelector('details[data-key="' + k + '"]')?.setAttribute('open', '');
  if (viewId === 'wheel' && wheelView && state.preview && state.sel) {
    const axes = wheelView.hud().axes.map((i) => (i === null ? null : data.principles[i]));
    inspEl.insertAdjacentHTML('afterbegin', questionsHTML(data, state.sel, axes, state.filter));
  }
  /* A control that is gone leaves the reader at the new card. */
  const again = act ? '[data-act="' + act + '"]' : fold ? 'details[data-key="' + fold + '"] summary' : '';
  if (again) (inspEl.querySelector<HTMLElement>(again) ?? inspEl).focus({ preventScroll: true });
}
function renderCard(): void {
  const open = reading();
  if (open) {
    inspEl.innerHTML = open.html();
    return;
  }
  if (viewId === 'route' && routeView && atStep) {
    inspEl.innerHTML = routeView.stepHTML();
    return;
  }
  if (openCrossing() && !state.sel?.startsWith('floor:')) {
    inspEl.innerHTML = crossingCardHTML(data, cardState());
    return;
  }
  if (!state.sel) {
    inspEl.textContent = 'Click a record tile or a floor.';
    return;
  }
  if (state.sel.startsWith('floor:')) {
    const v = Number(state.sel.slice(6));
    const here = layout.placed.filter((p) => p.value === v).map((p) => p.id);
    const x = openCrossing();
    inspEl.innerHTML =
      (x ? '<div class="trail"><span>Started at <b>' + x.from + '</b></span><button type="button" data-act="return">&larr; Return to ' + x.from + '</button></div>' : '') +
      '<div class="kind">floor</div><div class="iname">dim ' + v + '</div>' +
      '<div>Records at this floor: ' + esc(here.join(', ') || 'none') + '</div>' +
      '<div class="src">spacing is rank-based; the label carries the value</div>';
    return;
  }
  const r = data.records.get(state.sel);
  if (!r) return;
  let h =
    '<div class="kind">' + esc(r.kind) + ' · ' + r.status + '</div>' +
    '<div class="iname">' + esc(r.label ?? r.id) + ' · ' + esc(r.name) + '</div>' +
    '<div>' + esc(r.text) + '</div>' +
    (state.preview ? offersHTML(data, r.id, state) : '');
  if (r.measurements) {
    const rows = Object.entries(r.measurements)
      .map(([k, v]) => {
        const axis = Object.keys(data.wheelView.principleLanes).find(
          id => data.wheelView.principleLanes[id] === k
        );
        const rank = axis && r.principles?.[axis]?.rank;
        const label = rank === 'provisional' ? 'demo only' : rank === 'subgroup' ? 'subgroup only' : '';
        const value = axis && r.principleParks?.[axis] ? 'parked' : label ? label + ' (' + v + ')' : v;
        return '<tr><td class="p">' + esc(k) + '</td><td>' + value + '</td></tr>';
      })
      .join('');
    h += '<table>' + rows + '</table>';
  }
  h += matrixWallHTML(r);
  if (state.preview) h += dimensionTableHTML(data, r.id, state.filter);
  h += '<div class="src">' + esc(r.src) + '</div>';
  inspEl.innerHTML = h;
}

function rankClass(rank: string): string {
  const r = rank.toLowerCase();
  if (r.startsWith('theorem') || r.startsWith('rule')) return 'kept';
  if (r.startsWith('derived')) return 'gained';
  if (r.startsWith('state')) return 'lost';
  return 'changed';
}
/** The matrix wall: the record's five-principle card with rank chips. */
function matrixWallHTML(r: RecordEntry): string {
  if (!r.principles) return '';
  let h = '<div class="chips">';
  for (const p of data.principles) {
    const row = r.principles[p.id];
    if (!row) continue;
    const park = r.principleParks?.[p.id];
    const chip = park ? 'lost' : rankClass(row.rank || 'draft');
    const word = park ? 'parked' : (row.rank || 'draft').split(',')[0].split(' ')[0];
    h +=
      '<div class="chip5"><span style="color:' + p.color + '">' + esc(p.name) + '</span>' +
      '<span class="st ' + chip + '">' + esc(word) + '</span><span>' + esc(row.text) + '</span></div>';
  }
  const rv = reviewRows[r.id];
  h += '<div class="chiprev"><span>review</span>';
  if (rv) {
    if (rv.accepted) h += '<span class="st kept">' + rv.accepted + ' accepted</span>';
    if (rv.proposed) h += '<span class="st gained">' + rv.proposed + ' proposed</span>';
    if (rv.blocked) h += '<span class="st lost">' + rv.blocked + ' blocked</span>';
    h += '<span>claim stream · human acceptance pending where not accepted</span>';
  } else {
    h += '<span class="st changed">no claims yet</span><span>nothing in the review stream cites this record directly</span>';
  }
  h += '</div>';
  return h + '</div>';
}

function renderResults(q: string): void {
  resultsEl.innerHTML = '';
  if (!q) return;
  const needle = q.toLowerCase();
  const hits = [...data.records.values()]
    .filter((r) => r.id.toLowerCase().includes(needle) || r.name.toLowerCase().includes(needle))
    .slice(0, 8);
  for (const r of hits) {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = r.id + ' · ' + r.name;
    b.addEventListener('click', () => selectRecord(r.id));
    resultsEl.appendChild(b);
  }
}

/* ---------- scene ---------- */
const container = document.getElementById('app') as HTMLDivElement;
const model = new Group();
const tiles = new Map<string, Mesh>();
const tileTargets = new Map<string, Vector3>();
const floorMeshes = new Map<number, Mesh>();
let layout: ScaffoldResult = scaffold(data, state.lane);
let worldRef: Awaited<ReturnType<typeof World.create>> | null = null;
let selRing: Mesh | null = null;

const floorY = (value: number): number => 0.12 + ruler.indexOf(value) * 0.13;
/* Following a crossing holds the floors the reader left from. Otherwise a lens
   change replaces the ruler, and a tile cannot be seen to move against it. */
let ruler: number[] = layout.floors;
let heldFloors: number[] | null = null;
const crossingLayer = createCrossingLayer();
const plates: Plates = createPlates(
  Object.values(data.evidence?.applications ?? {}).sort((a, b) => a.order - b.order).flatMap((a) => a.coefficients ?? []),
);
/** Where a record is drawn on the scaffold: its tile, or its plate beside the ruler. */
const spotOf = (id: string): Vector3 => tiles.get(id)?.position ?? plates.position(id) ?? new Vector3();

function buildStatic(): void {
  const recordIds = [...new Set([...data.scaffoldView.placed, ...data.scaffoldView.gutter])];
  for (const id of recordIds) {
    const r = data.records.get(id)!;
    const color = PANEL_COLOR[r.panel ?? 'base'];
    const tile = new Mesh(
      new BoxGeometry(0.075, 0.03, 0.05),
      new MeshStandardMaterial({ color: 0xe8b25a, emissive: new Color(color).multiplyScalar(0.12) }),
    );
    tile.userData.recordId = id;
    const sp = labelSprite(id, 44, '#f3d9a0', 0.035);
    sp.position.set(0, 0.045, 0);
    tile.add(sp);
    tiles.set(id, tile);
    model.add(tile);
  }
  model.add(crossingLayer.group, plates.group);
  applyLayout(true);
  /* interdimensional edges between tiles present in the scaffold */
  for (const e of data.edges) {
    const A = tiles.get(e.a);
    const B = tiles.get(e.b);
    if (!A || !B) continue;
    const line = new Line(
      new BufferGeometry(),
      new LineBasicMaterial({ color: 0xb8503f, transparent: true, opacity: 0.85 }),
    );
    line.userData.edge = e.id;
    line.userData.endpoints = [e.a, e.b];
    model.add(line);
    edgeLines.push(line);
  }
}
const edgeLines: Line[] = [];

function rebuildFloors(): void {
  for (const m of floorMeshes.values()) m.visible = false;
  for (const v of ruler) {
    let plane = floorMeshes.get(v);
    if (!plane) {
      plane = new Mesh(
        new BoxGeometry(1.05, 0.006, 0.42),
        new MeshStandardMaterial({ color: 0x2a3140, transparent: true, opacity: 0.8 }),
      );
      plane.userData.floorValue = v;
      const sp = labelSprite('dim ' + (Number.isInteger(v) ? v : v.toFixed(3)), 44, '#f3d9a0', 0.0425);
      sp.position.set(-0.62, 0.02, 0);
      /* The ruler's numbers stay whole; neighbouring slabs used to cut them. */
      sp.material.depthTest = false;
      sp.renderOrder = 5;
      plane.add(sp);
      model.add(plane);
      floorMeshes.set(v, plane);
    }
    plane.visible = true;
    plane.position.set(0, floorY(v) - 0.03, 0);
    const used = layout.floors.includes(v);
    (plane.material as MeshStandardMaterial).opacity = used ? 0.8 : 0.22;
    (plane.children[0] as Sprite).material.opacity = used ? 1 : 0.4;
  }
}

function applyLayout(immediate = false): void {
  layout = scaffold(data, state.lane);
  ruler = heldFloors ? [...new Set([...heldFloors, ...layout.floors])].sort((a, b) => a - b) : layout.floors;
  rebuildFloors();
  const perCell = new Map<string, number>();
  for (const p of layout.placed) {
    const key = p.value + '|' + p.panel;
    const idx = perCell.get(key) ?? 0;
    perCell.set(key, idx + 1);
    const t = new Vector3(
      PANEL_X[p.panel] + (idx % 3) * 0.1 - 0.1,
      floorY(p.value),
      Math.floor(idx / 3) * 0.08 - 0.04,
    );
    tileTargets.set(p.id, t);
  }
  layout.parked.forEach((g, i) => {
    tileTargets.set(g.id, new Vector3(0.72, 0.12 + i * 0.055, 0));
  });
  /* An end of the open crossing that loses its floor steps off beside it, so
     the reader keeps it in sight instead of searching the gutter. */
  const x = openCrossing();
  if (x)
    for (const id of [x.from, x.to, ...x.comparisons.flatMap((c) => c.with ?? [])]) {
      const home = readingsOf(data, id).find((r) => ruler.includes(r.value!));
      if (home && layout.parked.some((g) => g.id === id)) tileTargets.set(id, new Vector3(0.6, floorY(home.value!), 0.02));
    }
  if (immediate || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    for (const [id, t] of tileTargets) tiles.get(id)?.position.copy(t);
    if (!immediate) updateEdges();
  }
  dressCrossing();
}

/** Quiet everything the open crossing is not about, and describe the path itself. */
function dressCrossing(): void {
  const x = openCrossing();
  const partners = x ? x.comparisons.flatMap((c) => (c.with && !c.removed ? [c.with] : [])) : [];
  for (const [id, tile] of tiles) setTileStrength(tile, !x || id === x.from || id === x.to ? 1 : partners.includes(id) ? 0.7 : 0.16);
  const offers = offersNow();
  const offered = new Map(offers.map((o) => [crossing(data, o.id)!.edge, o.id]));
  /* A line for the reader leads to the square that says what it stands for. */
  const squares = state.preview && state.sel && !x && !state.compare ? squaresAt(data, state.sel) : [];
  for (const line of edgeLines) {
    const m = line.material as LineBasicMaterial;
    const mine = offered.has(line.userData.edge as string);
    line.visible = !(x && x.edge === line.userData.edge);
    line.userData.follow = mine ? offered.get(line.userData.edge as string) : null;
    line.userData.compare = squares.find((s) => s.relation === line.userData.edge)?.id ?? null;
    m.color.set(mine ? 0x7aa2ff : line.userData.compare ? 0xf0a392 : 0xb8503f);
    m.opacity = x ? 0.12 : mine || line.userData.compare ? 1 : 0.85;
  }
  /* Plates stand to the right of the ruler, unless a tall gutter needs the room. */
  const roomy = 0.12 + layout.parked.length * 0.055 < (tileTargets.get(state.anchor ?? '')?.y ?? 0) + 0.06;
  for (const id of plates.ids()) {
    const offer = offers.find((o) => o.target === id && roomy)?.id ?? null;
    const open = !!x && x.to === id;
    const c = open ? x.comparisons[0] : undefined;
    plates.set(id, state.preview && (offer || open)
      ? { offer, open, selected: state.sel === id, comparison: c ? { symbol: c.symbol, to: c.with ?? null, removed: c.removed } : null }
      : null);
  }
  if (!x) {
    if (crossingLayer.active()) crossingLayer.hide();
    placeOverlays();
    return;
  }
  const now = dimensionReading(data, x.to, state.lane, state.filter);
  const alt = readingsOf(data, x.to, state.filter).find((r) => r.lane !== now.lane && ruler.includes(r.value!));
  const start = dimensionReading(data, x.from, state.lane, state.filter);
  const plate = !tiles.has(x.to);
  crossingLayer.show({
    arcs: x.arcs.map((a, i) => ({ ...a, side: i > 0 || (plate && start.value === undefined) ? -1 : 1 })),
    other: alt && now.value !== undefined ? { id: x.to, beside: x.from, y: floorY(alt.value!), label: `${x.to} if ${alt.laneName.replace(' dimension', '')}: ${alt.value}` } : null,
    parked: start.value === undefined ? { id: x.from, text: `${x.from}: no ${laneTitle(start.lane)}` } : null,
    split: x.split && now.value !== undefined ? { id: x.split.subject, text: `${now.value} = ` + x.split.parts.map((p) => `${p.value} ${p.label}`).join(' + ') } : null,
  });
  placeOverlays();
}
/** Plates hang off the start of their branch; arcs then run to wherever both ends are. */
function placeOverlays(): void {
  const from = openCrossing()?.from ?? state.anchor ?? 'E01';
  plates.update(spotOf, from);
  /* From the gutter an arc rises to the plate's left edge, clear of the text below it. */
  const steep = spotOf(from).x > 0.4;
  if (crossingLayer.active()) crossingLayer.update((id) => (steep && !tiles.has(id) ? spotOf(id).clone().add(new Vector3(-0.09, -0.01, 0)) : spotOf(id)));
}

function updateEdges(): void {
  for (const line of edgeLines) {
    const [a, b] = line.userData.endpoints as [string, string];
    const A = tiles.get(a)!.position;
    const B = tiles.get(b)!.position;
    const mid = A.clone().add(B).multiplyScalar(0.5).add(new Vector3(0.12, 0.06, 0.1));
    const curve = new QuadraticBezierCurve3(A, mid, B);
    line.geometry.setFromPoints(curve.getPoints(24));
    line.geometry.computeBoundingSphere(); // picking caches it, and the ends move
  }
  placeOverlays();
}

type ViewId = ViewName;
let worldsView: WorldsView | null = null;
let routeView: RouteView | null = null;
let wheelView: WheelView | null = null;
let board: ComparisonBoard | null = null;
let path: ComparisonPath | null = null;
/** A circuit lies over its chart in Worlds, and has cards of its own in Route. Both are drawn when first needed. */
let overlay: CircuitLayer | null = null;
let tourPath: CircuitLayer | null = null;
const tourGroup = new Group();
/** The classes of an object, in place of its scaffold. Drawn when first needed. */
let nest: InclusionLayer | null = null;
const nestGroup = new Group();
/** The pullback square over the classifier, and its five steps as a graph in Route. Drawn when first needed. */
let quad: SquareLayer | null = null;
const quadGroup = new Group();
let graph: SquarePath | null = null;
const graphGroup = new Group();
/** In Route the inspector shows the step, until the reader picks a record. */
let atStep = true;
/** What fills the stage: one of the four views, or a comparison inside Scaffold, Worlds or Route. */
type Stage = ViewId | 'board' | 'path' | 'tour' | 'nest' | 'square' | 'graph';
const stage = (): Stage =>
  !state.compare ? viewId
  : inclusionSet(data, state.compare) ? 'nest'
  : squareSet(data, state.compare) ? (viewId === 'route' ? 'graph' : 'square')
  : circuitSet(data, state.compare) ? (viewId === 'route' ? 'tour' : viewId)
  : !board ? viewId : viewId === 'route' ? 'path' : 'board';
let ctrlPhys = false;
addEventListener('keydown', (e) => { if (e.key === 'Control') ctrlPhys = true; });
addEventListener('keyup', (e) => { if (e.key === 'Control') ctrlPhys = false; });
addEventListener('blur', () => { ctrlPhys = false; });
function currentGroup(): Group {
  if (stage() === 'board') return board!.group;
  if (stage() === 'path') return path!.group;
  if (stage() === 'tour') return tourGroup;
  if (stage() === 'nest') return nestGroup;
  if (stage() === 'square') return quadGroup;
  if (stage() === 'graph') return graphGroup;
  if (viewId === 'worlds' && worldsView) return worldsView.group;
  if (viewId === 'route' && routeView) return routeView.group;
  if (viewId === 'wheel' && wheelView) return wheelView.group;
  return model;
}
function resetView(): void {
  const g = currentGroup();
  g.rotation.set(0, 0, 0);
  g.scale.setScalar(1);
  if (viewId === 'wheel' && wheelView) {
    wheelView.resetOrientation();
    updateWheelHud();
  }
  requestAnimationFrame(() => frameModel());
}
function setInspectorHTML(h: string): void {
  inspEl.innerHTML = h;
}
/* ---------- places: the desk model's pose per view, history and links ---------- */
interface Pose { p: number[]; r: number[]; s: number; stage: string; xr: boolean }
interface Place { nav: NavState; floors: number[] | null; poses: Partial<Record<Stage, Pose>>; step: number; atStep: boolean; from?: string | null }
interface Entry { atlas: 1; depth: number; place: Place }
const poses: Partial<Record<Stage, Pose>> = {};
let depth = 0;
const stageKey = () => container.clientWidth + 'x' + container.clientHeight;
const inXr = () => !!worldRef?.renderer.xr.isPresenting;
function readPose(): Pose {
  const g = currentGroup();
  return { p: g.position.toArray(), r: [g.rotation.x, g.rotation.y, g.rotation.z], s: g.scale.x, stage: stageKey(), xr: inXr() };
}
/** Put the model back exactly, unless the window or headset state it was saved in is gone. */
function applyPose(c: Pose | undefined): boolean {
  if (!c) return false;
  const g = currentGroup();
  g.rotation.set(c.r[0], c.r[1], c.r[2]);
  g.scale.setScalar(c.s);
  if (c.stage !== stageKey() || c.xr !== inXr()) return false;
  g.position.fromArray(c.p);
  return true;
}
function place(): Place {
  poses[stage()] = readPose();
  return { nav: nav(), floors: heldFloors, poses: { ...poses }, step: routeView?.step() ?? 0, atStep, from: cameFrom };
}
let saveTimer = 0;
function savePlace(mode: 'replace' | 'push'): void {
  clearTimeout(saveTimer);
  const entry: Entry = { atlas: 1, depth, place: place() };
  /* Other hash tokens, such as #xrtest, belong to someone else. */
  const foreign = location.hash.replace(/^#/, '').split('&').filter((t) => t && !t.includes('='));
  const hash = [...foreign, encodeNav(entry.place.nav)].filter(Boolean).join('&');
  const url = location.pathname + location.search + (hash ? '#' + hash : '');
  try {
    history[mode === 'push' ? 'pushState' : 'replaceState'](entry, '', url);
  } catch (err) {
    console.warn('[atlas-web] link not updated:', err); // Safari limits how often a page may do this
  }
}
/** Browsers ration history writes, and a drag or a scroll would send dozens. */
function saveSoon(): void {
  clearTimeout(saveTimer);
  saveTimer = window.setTimeout(() => savePlace('replace'), 250);
}
/** A step is saved at once, so that Back right after it loses nothing. Steps in quick succession wait for a pause as well. */
let lastStep = -Infinity;
function saveStep(): void {
  const t = performance.now();
  if (t - lastStep > 250) savePlace('replace');
  else saveSoon();
  lastStep = t;
}
/** Enter a navigation state. Poses are the caller's business. */
function enter(next: NavState): void {
  if (!state.preview && (next.crossing || next.compare)) {
    next = { ...next, focus: next.anchor, crossing: null, compare: null, observe: null };
    notice = 'Proposed paths are switched off.';
  }
  const was = stage();
  const pose = readPose();
  const left = was === 'scaffold' && !state.crossing ? standing() : undefined;
  state.lane = next.lane;
  state.anchor = next.anchor;
  state.sel = next.focus;
  state.crossing = next.crossing;
  state.filter = next.filter;
  state.withheld = next.withheld;
  state.compare = next.compare;
  state.observe = next.observe;
  laneSel.value = next.lane;
  laneNote.textContent = data.lanes.find((l) => l.id === next.lane)!.note;
  (document.getElementById('acceptedOnly') as HTMLInputElement).checked = next.filter === 'accepted';
  if (!next.crossing) heldFloors = null;
  if (stage() !== was || next.view !== viewId) {
    poses[was] = pose;
    showView(next.view);
  }
  const seen = observed();
  if (seen) {
    if (stage() === 'path') path!.show(observeAll(data, state.compare!, state.filter), state.observe!);
    else board?.show(seen);
  }
  dressTour();
  dressNest();
  dressSquare(left);
  if (viewId === 'route') noteStep();
  applyLayout();
  drawRings();
  renderInspector();
  announce();
}
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
/** Lay an open circuit over its own chart, or give the reader's chart back. */
function dressTour(): void {
  const v = touring();
  const onChart = !!v && viewId === 'worlds';
  if (worldsView) {
    if (onChart) {
      const w = worldsView;
      w.bind(v.set.binding.chart, v.set.binding.identity);
      w.quiet(v.stop.kind === 'empty' ? v.set.empty.elsewhere.map((e) => e.over) : [], v.links.map((l) => l.over));
      if (!overlay) {
        const above = (v0: Vector3, x: number, y: number) => v0.clone().add(new Vector3(x, y, 0.02));
        overlay = createCircuitLayer({
          spot: (k) => w.spot(k), rail: (o) => w.rail(o), cards: false,
          label: (o) => CHART_LABEL[o] ?? { t: 0.5, off: new Vector3(0, 0.05, 0.02), align: 0 },
          name: (k) => CHART_NAME[k] ?? { off: new Vector3(0, -0.038, 0.01), align: 0 },
          note: above(w.spot('lfun'), 0, 0.19), title: above(w.spot('lfun'), 0, 0.25),
        }, calm);
        w.group.add(overlay.group);
      }
      overlay.show(v);
    } else {
      worldsView.quiet(null);
      worldsView.release();
    }
    if (overlay) overlay.group.visible = onChart;
  }
  if (v && viewId === 'route') {
    if (!tourPath) {
      tourPath = createCircuitLayer(routePlaces(v.set.layout, { binding: [v.set.anchor, v.set.binding.enters], ...Object.fromEntries(v.set.links.map((l) => [l.over, [l.from, l.to] as [string, string]])) }), calm);
      tourGroup.add(tourPath.group);
    }
    tourPath.show(v);
  }
  document.getElementById('secWorlds')!.style.display = viewId === 'worlds' && !state.compare ? '' : 'none';
}
function dressNest(): void {
  const v = nesting();
  if (!v) return;
  if (!nest) {
    nest = createInclusionLayer(v.set, calm);
    nestGroup.add(nest.group);
  }
  nest.show(v);
}
/** Where the records of the scaffold stand in the world right now. */
const standing = () => Object.fromEntries([...tiles].map(([id, t]) => [id, t.getWorldPosition(new Vector3())]));
/** Coming from the scaffold, the two ends of the line move into the corners of the square. */
function dressSquare(left?: Record<string, Vector3>): void {
  const v = squared();
  if (!v) return;
  if (viewId === 'route') {
    if (!graph) {
      graph = createSquarePath(v.set, calm);
      graphGroup.add(graph.group);
    }
    graph.show(v);
    return;
  }
  if (!quad) {
    quad = createSquareLayer(v.set, calm);
    quadGroup.add(quad.group);
  }
  quad.show(v, v.set.entries.every((id) => left?.[id]) ? left : undefined);
}
/** Texts of the circuit on the global chart, clear of its lines and of the worlds' names. */
const CHART_LABEL: Record<string, { t: number; off: Vector3; align: number }> = {
  etale: { t: 0.27, off: new Vector3(-0.03, 0.012, 0.02), align: -1 },
  modularity: { t: 0.6, off: new Vector3(-0.02, -0.02, 0.02), align: -1 },
  explicit: { t: 0.5, off: new Vector3(-0.025, 0.01, 0.02), align: -1 },
  hasseweil: { t: 0.5, off: new Vector3(0.025, 0.01, 0.02), align: 1 },
};
const CHART_NAME: Record<string, { off: Vector3; align: number }> = {
  mot: { off: new Vector3(0.034, 0.004, 0.01), align: 1 },
  auto: { off: new Vector3(-0.034, 0.004, 0.01), align: -1 },
};
const openTour = () => (!touring() ? null : viewId === 'route' ? tourPath : overlay);
/** The open comparison, whichever kind it is. */
const openLayer = () => ({ nest, square: quad, graph } as Partial<Record<Stage, InclusionLayer | SquareLayer | SquarePath | null>>)[stage()] ?? openTour() ?? (stage() === 'path' ? path : board);
function restore(entry: Entry): void {
  clearTimeout(saveTimer);
  depth = entry.depth;
  heldFloors = entry.place.floors;
  atStep = entry.place.atStep ?? true; // an entry from an older build has neither
  cameFrom = entry.place.from ?? null;
  const { nav: next, problems } = reviveNav(data, entry.place.nav);
  if (routeView && routeView.step() !== (entry.place.step ?? 0)) routeView.setStep(entry.place.step ?? 0);
  state.before = null;
  notice = problems.join(' ');
  Object.assign(poses, entry.place.poses);
  enter(next);
  const own = entry.place.atStep ?? true;
  if (atStep !== own) {
    atStep = own; // a change of view shows the step first
    renderInspector();
  }
  if (!applyPose(entry.place.poses[stage()])) requestAnimationFrame(() => frameModel());
}
/** Open whatever the address bar says, naming the parts that make no sense. */
function openLink(): void {
  const { nav: next, problems } = decodeNav(data, location.hash);
  notice = problems.join(' ');
  cameFrom = null;
  if (next.crossing) heldFloors = scaffold(data, HOME.lane).floors;
  state.before = null;
  enter(next);
  if (state.sel?.startsWith('floor:') === false) wheelView?.setSelected(state.sel);
}
addEventListener('popstate', (e) => {
  const entry = e.state as Entry | null;
  clearTimeout(saveTimer);
  leaving = 0;
  if (entry?.atlas === 1) restore(entry);
  else {
    depth = 0;
    openLink();
    requestAnimationFrame(() => frameModel());
  }
});

function followCrossing(id: string): void {
  const step = follow(data, nav(), id);
  notice = step.problem;
  if (step.problem) {
    renderInspector();
    return;
  }
  savePlace('replace');
  opened = performance.now();
  const before = dimensionReading(data, state.sel!, state.lane, state.filter);
  /* Both ends' readings stay on the ruler, whichever lens the reader left from. */
  const ends = [state.sel!, step.nav.focus!].flatMap((r) => readingsOf(data, r).map((m) => m.value!));
  heldFloors = [...new Set([...ruler, ...ends])].sort((a, b) => a - b);
  depth++;
  state.before = before;
  enter(step.nav);
  savePlace('push');
}
/** The route menu may be used from anywhere, so there the anchor is selected first. */
function openComparison(id: string, obs?: string, from: NavState = nav()): void {
  const step = compareAt(data, from, id, obs);
  notice = step.problem;
  if (step.problem) {
    renderInspector();
    return;
  }
  savePlace('replace');
  cameFrom = state.compare ? comparisonStops(data, state.compare)!.label : state.sel ? data.records.get(state.sel)?.label ?? state.sel : 'where you were';
  depth++;
  state.before = null;
  enter(step.nav);
  savePlace('push');
  opened = performance.now();
}
/** When a line last opened something. The second click of a double click would land in the new picture. */
let opened = -Infinity;
/** Change only what is observed; both curves and the view stay where they are. */
function setObservation(next: NavState): void {
  notice = '';
  enter(next);
  saveStep();
}
function setChoice(id: string): void {
  notice = '';
  state.before = null;
  enter(hold(nav(), id, state.withheld.includes(id)));
  saveStep();
}
/** One Back at a time: a second click before the browser has moved would lead one entry too far. */
let leaving = 0;
function returnToStart(): void {
  if ((!state.crossing && !state.compare) || performance.now() < leaving) return;
  /* The entry behind this one holds the departure exactly as it was left. */
  if (depth > 0) {
    savePlace('replace'); // so that Forward finds the last lens or observation
    leaving = performance.now() + 1000;
    history.back();
  } else {
    state.before = null;
    enter(origin(nav()));
    requestAnimationFrame(() => frameModel());
    saveSoon();
  }
}
function setLens(id: string): void {
  if (id === state.lane) return;
  const x = openCrossing();
  const who = state.sel && !state.sel.startsWith('floor:') ? state.sel : x?.to;
  state.before = x && who ? dimensionReading(data, who, state.lane, state.filter) : null;
  notice = '';
  enter({ ...nav(), lane: id });
  saveSoon();
}
/** Tell a screen reader and the headset what the picture just did. */
function announce(): void {
  const x = openCrossing();
  const live = document.getElementById('live');
  if (live) {
    const t = reading()?.text;
    live.textContent = t ? t.title + '. ' + t.body : x ? whySentence(data, cardState(), x) : state.sel ? 'Selected ' + state.sel : '';
  }
  if (inXr()) mirrorToXr();
}
function mirrorToXr(): void {
  const open = reading();
  if (open) updateXrPanel(open.text.title, `${open.text.body} Right stick: next ${open.next}. B returns.`);
  else if (openCrossing()) {
    const t = crossingText(data, cardState());
    updateXrPanel(t.title, t.body);
  } else {
    const offers = viewId === 'scaffold' ? offersNow() : [];
    const line = viewId === 'scaffold' && edgeLines.some((l) => l.userData.compare);
    updateXrPanel(state.sel ?? 'Atlas', (offers.length ? `Point at a blue arc and pull the trigger to follow it to ${offers.map((o) => o.target).join(', ')}. ` : '') + (line ? 'The light red line opens what it stands for. ' : '') + (inspEl.textContent ?? '').slice(0, 640));
  }
}

/** The reader asks for a view. A comparison comes along where the view can show it and closes elsewhere. */
function setView(v: ViewId): void {
  const next = visit(data, nav(), v);
  if (state.compare) {
    enter(next);
    saveSoon();
    return;
  }
  if (v !== viewId) poses[stage()] = readPose();
  showView(v);
}
function showView(v: ViewId): void {
  if (v !== viewId) atStep = true;
  viewId = v;
  model.visible = stage() === 'scaffold';
  if (worldsView) worldsView.group.visible = stage() === 'worlds';
  if (board) board.group.visible = stage() === 'board';
  if (path) path.group.visible = stage() === 'path';
  tourGroup.visible = stage() === 'tour';
  nestGroup.visible = stage() === 'nest';
  quadGroup.visible = stage() === 'square';
  graphGroup.visible = stage() === 'graph';
  if (routeView) routeView.group.visible = stage() === 'route';
  if (wheelView) wheelView.group.visible = v === 'wheel';
  (
    [
      ['viewScaffold', 'scaffold'],
      ['viewWorlds', 'worlds'],
      ['viewRoute', 'route'],
      ['viewWheel', 'wheel'],
    ] as const
  ).forEach(([id, vv]) => document.getElementById(id)?.classList.toggle('on', vv === v));
  const sec = (id: string, show: boolean) => {
    const el = document.getElementById(id);
    if (el) el.style.display = show ? '' : 'none';
  };
  sec('secScaffold', v === 'scaffold' && !state.compare);
  sec('secWorlds', v === 'worlds' && !state.compare);
  /* The legend is that of the scaffold. The inclusions and the square name their own marks. */
  sec('secLegend', !['nest', 'square', 'graph'].includes(stage()));
  sec('secRoute', v === 'route');
  sec('secWheel', v === 'wheel');
  if (v === 'route') noteStep();
  renderInspector();
  if (!applyPose(poses[stage()])) requestAnimationFrame(() => frameModel());
}

/** Bounds of what is drawn. Box3.setFromObject also counts hidden floors and overlays. */
function visibleBounds(root: Object3D): Box3 {
  root.updateWorldMatrix(true, true);
  const box = new Box3();
  root.traverseVisible((o) => {
    const geo = (o as Mesh).geometry as BufferGeometry | undefined;
    if (!geo?.attributes.position || o.userData.passing) return; // what is on its way does not count
    if (!geo.boundingBox) geo.computeBoundingBox();
    box.union(geo.boundingBox!.clone().applyMatrix4(o.matrixWorld));
  });
  return box;
}
function frameModel(): void {
  if (!worldRef) return;
  const cam = worldRef.camera;
  cam.updateMatrixWorld();
  const fwd = new Vector3();
  cam.getWorldDirection(fwd);
  const camPos = new Vector3();
  cam.getWorldPosition(camPos);
  const right = new Vector3().crossVectors(fwd, new Vector3(0, 1, 0)).normalize();
  const rect = container.getBoundingClientRect();
  const side = document.getElementById('side');
  /* In a headset no side panel covers the picture. */
  const sideW = side && !inXr() ? side.getBoundingClientRect().width : 0;
  const g = currentGroup();
  const box = visibleBounds(g);
  /* Desk distance, or as far back as a narrow stage needs to show the whole width. */
  const spread = 2 * Math.tan((cam.fov * Math.PI) / 360) * cam.aspect;
  const free = Math.max(0.2, 1 - sideW / Math.max(1, rect.width));
  const near = state.compare ? 1.15 : 1.7;
  const dist = inXr() ? 1.7 : Math.min(6, Math.max(near, ((box.max.x - box.min.x) * 1.08) / (spread * free)));
  const viewW = dist * spread;
  const offsetX = -((sideW / 2) / Math.max(1, rect.width)) * viewW;
  const target = camPos.clone().add(fwd.multiplyScalar(dist)).add(right.multiplyScalar(offsetX));
  const center = box.getCenter(new Vector3());
  g.position.add(target.sub(center));
}

let anchorRing: Mesh | null = null;
function drawRings(): void {
  for (const r of [selRing, anchorRing]) {
    r?.parent?.remove(r);
    r?.traverse((o) => {
      (o as Mesh).geometry.dispose();
      ((o as Mesh).material as MeshStandardMaterial).dispose();
    });
  }
  selRing = anchorRing = null;
  const ring = (id: string, color: number, inner: number): Mesh | null => {
    const tile = tiles.get(id);
    if (!tile) return null;
    const m = new Mesh(new RingGeometry(inner, 0.065, 32), new MeshStandardMaterial({ color, emissive: color, emissiveIntensity: 0.5 }));
    m.rotation.x = -Math.PI / 2;
    m.position.y = 0.02;
    m.userData.keep = true;
    /* The ring is edge-on at eye level, so the tile carries an outline as well. */
    const outline = new LineSegments(new EdgesGeometry(new BoxGeometry(0.081, 0.036, 0.056)), new LineBasicMaterial({ color }));
    outline.rotation.x = Math.PI / 2;
    outline.position.z = -0.02;
    outline.userData.keep = true;
    m.add(outline);
    tile.add(m);
    return m;
  };
  if (state.sel) selRing = ring(state.sel, 0xffffff, 0.055);
  if (state.anchor && state.anchor !== state.sel) anchorRing = ring(state.anchor, 0x7aa2ff, 0.06);
}
/** Move the shared selection. Rendering a different card afterwards is up to the caller. */
function selectRecord(id: string | null): void {
  const next = pick(data, nav(), id);
  const ended = state.crossing !== null && next.crossing === null;
  notice = '';
  state.before = null;
  atStep = id === null;
  if (ended || state.crossing || next.compare !== state.compare) enter(next);
  else {
    state.anchor = next.anchor;
    state.sel = next.focus;
    drawRings();
    dressCrossing();
    renderInspector();
    announce();
  }
  if (id && !id.startsWith('floor:')) wheelView?.setSelected(id);
  saveSoon();
}
/** The selection as it is if the comparison can start there, or its anchor. */
function fromAnchor(id: string): NavState {
  const set = comparisonStops(data, id);
  return !set || set.entries.includes(state.sel ?? '') ? nav() : pick(data, nav(), set.anchor);
}
/** The origin switch leads to another step. Used again right there, it leads back. */
let switched: { from: string; to: string } | null = null;
function switchOrigin(want?: string): void {
  const s = nesting()?.stop;
  if (!s || s.origin === want) return;
  const to = switched?.to === s.id ? switched.from : s.toggle;
  setObservation({ ...nav(), observe: to });
  switched = { from: s.id, to };
}
function act(what: string): void {
  const [verb, arg] = what.split(/:(.*)/);
  if (verb === 'follow') followCrossing(arg);
  else if (verb === 'return') returnToStart();
  else if (verb === 'lane') setLens(arg);
  else if (verb === 'choice') setChoice(arg);
  else if (verb === 'compare') {
    const [id, stop] = arg.split(':');
    openComparison(id, stop, fromAnchor(id));
  }
  else if (verb === 'origin') switchOrigin(arg);
  else if (verb === 'observe') setObservation({ ...nav(), observe: arg });
  else if (verb === 'select') selectRecord(arg);
  else if (verb === 'view') {
    setView(arg as ViewId);
    (inspEl.querySelector('[data-act^="view:"]') as HTMLElement | null)?.focus({ preventScroll: true });
  }
}
/* The card is built anew under the pointer. The second click of a double click counts only for the control of the first one. */
let pressed = '';
inspEl.addEventListener('click', (e) => {
  const b = (e.target as HTMLElement).closest<HTMLElement>('[data-act]');
  if (!b || (e.detail > 1 && b.dataset.act !== pressed)) return;
  pressed = b.dataset.act!;
  act(pressed);
});

/* ---------- S4: XR spatial inspector panel ---------- */
let xrPanelCtx: { c: HTMLCanvasElement; tex: CanvasTexture } | null = null;
function createXrPanel(): Mesh {
  const c = document.createElement('canvas');
  c.width = 1024;
  c.height = 640;
  const tex = new CanvasTexture(c);
  tex.generateMipmaps = false;
  tex.minFilter = LinearFilter;
  tex.magFilter = LinearFilter;
  xrPanelCtx = { c, tex };
  const mesh = new Mesh(new PlaneGeometry(0.55, 0.344), new MeshStandardMaterial({ map: tex, transparent: true }));
  mesh.position.set(-0.95, 1.45, -1.1);
  mesh.renderOrder = 20; // after the labels that ignore depth, or they show through
  return mesh;
}
let xrPanelText = '';
function updateXrPanel(title: string, body: string): void {
  xrPanelText = title + '\n' + body;
  if (!xrPanelCtx) return;
  const g = xrPanelCtx.c.getContext('2d')!;
  g.clearRect(0, 0, 1024, 640);
  g.fillStyle = 'rgba(22,27,35,0.92)';
  g.strokeStyle = '#2a3140';
  g.lineWidth = 4;
  g.beginPath();
  g.roundRect(4, 4, 1016, 632, 28);
  g.fill();
  g.stroke();
  g.fillStyle = '#e8b25a';
  g.font = '600 44px system-ui, sans-serif';
  g.fillText(title.slice(0, 42), 36, 72);
  g.fillStyle = '#e8eaf0';
  g.font = '30px system-ui, sans-serif';
  const words = body.replace(/\s+/g, ' ').trim().split(' ');
  let line = '';
  let y = 134;
  for (const wd of words) {
    if ((line + ' ' + wd).trim().length > 58) {
      g.fillText(line, 36, y);
      y += 42;
      line = wd;
      if (y > 600) {
        g.fillText('\u2026', 36, y);
        line = '';
        break;
      }
    } else line = (line + ' ' + wd).trim();
  }
  if (line && y <= 600) g.fillText(line, 36, y);
  xrPanelCtx.tex.needsUpdate = true;
}

/* ---------- boot ---------- */
(async () => {
  /* S4 test harness: #xrtest installs IWER's emulated Quest 3 before the
     capability check below, so CI can drive XR input through window.XRTEST.
     forceInstall overrides the stub navigator.xr that headless Chromium
     exposes with no device behind it. Lazy import: the chunk never loads in
     ordinary use. */
  if (location.hash.includes('xrtest')) {
    const { XRDevice, metaQuest3 } = await import('iwer');
    const device = new XRDevice(metaQuest3);
    device.installRuntime({ forceInstall: true });
    (window as unknown as { XRTEST: object }).XRTEST = { device };
    console.info('[atlas-web] IWER emulated Quest 3 installed (#xrtest)');
  }
  /* Passthrough where the headset offers it (Quest 3 class), VR otherwise.
     The probe must settle before World.create so the offered session mode
     matches the device. */
  let arSupported = false;
  try {
    arSupported = (await navigator.xr?.isSessionSupported('immersive-ar')) ?? false;
  } catch {
    arSupported = false;
  }
  const xrMode = arSupported ? SessionMode.ImmersiveAR : SessionMode.ImmersiveVR;
  const world = await World.create(container, {
    xr: { sessionMode: xrMode },
    features: { grabbing: false, locomotion: false },
  });
  worldRef = world;
  world.scene.add(new AmbientLight(0xffffff, 0.55));
  const sun = new DirectionalLight(0xffffff, 1.3);
  sun.position.set(1.5, 3, 1.5);
  world.scene.add(sun);

  model.position.set(0, 0.75, -1.35);
  world.scene.add(model);
  buildStatic();
  updateEdges();
  worldsView = createWorldsView(data);
  worldsView.group.position.set(0, 1.15, -1.35);
  worldsView.group.visible = false;
  world.scene.add(worldsView.group);
  routeView = createRouteView(data);
  routeView.group.position.set(0, 1.15, -1.35);
  routeView.group.visible = false;
  world.scene.add(routeView.group);
  wheelView = createWheelView(data);
  wheelView.group.position.set(0, 1.15, -1.35);
  wheelView.group.visible = false;
  world.scene.add(wheelView.group);
  const pair = Object.values(data.evidence?.comparisons ?? {}).find((c): c is ObservationSet => c.kind === 'observation');
  if (pair) {
    board = createComparisonBoard(pair, calm);
    board.group.position.set(0, 1.15, -1.35);
    board.group.visible = false;
    world.scene.add(board.group);
    path = createComparisonPath();
    path.group.position.set(0, 1.15, -1.35);
    path.group.visible = false;
    world.scene.add(path.group);
  }
  tourGroup.position.set(0, 1.15, -1.35);
  tourGroup.visible = false;
  world.scene.add(tourGroup);
  nestGroup.position.set(0, 1.15, -1.35);
  nestGroup.visible = false;
  world.scene.add(nestGroup);
  for (const g of [quadGroup, graphGroup]) {
    g.position.set(0, 1.15, -1.35);
    g.visible = false;
    world.scene.add(g);
  }
  buildWorldsHud();
  buildWheelHud();
  /* IWSDK sizes the canvas to the window; the stage starts below the header.
     Registered after IWSDK's own resize handler, so the stage size wins. */
  const fitStage = () => {
    if (world.renderer.xr.isPresenting) return;
    const w = Math.max(1, container.clientWidth);
    const h = Math.max(1, container.clientHeight);
    world.renderer.setSize(w, h);
    world.camera.aspect = w / h;
    world.camera.updateProjectionMatrix();
  };
  fitStage();
  requestAnimationFrame(() => {
    frameModel();
    const entry = history.state as Entry | null;
    if (entry?.atlas === 1) restore(entry);
    else if (/=/.test(location.hash)) {
      openLink();
      savePlace('replace');
    }
  });
  addEventListener('resize', () => {
    fitStage();
    frameModel();
  });
  document.getElementById('recenter')?.addEventListener('click', () => frameModel());
  document.getElementById('resetView')?.addEventListener('click', () => resetView());

  /* ---------- S4: XR session, controllers, and the shared frame loop ---------- */
  const renderer = world.renderer;
  const xrPanel = createXrPanel();
  xrPanel.visible = false;
  world.scene.add(xrPanel);
  const squeezing = new Set<Object3D>();
  const grabState = { c: null as Object3D | null, start: new Vector3(), gStart: new Vector3(), two: null as { d0: number; s0: number } | null };
  const tempMat = new Matrix4();
  const controllers = [0, 1].map((i) => {
    const c = renderer.xr.getController(i);
    const rayLine = new Line(
      new BufferGeometry().setFromPoints([new Vector3(0, 0, 0), new Vector3(0, 0, -1)]),
      new LineBasicMaterial({ color: 0x7aa2ff, transparent: true, opacity: 0.6 }),
    );
    rayLine.scale.z = 2;
    c.add(rayLine);
    c.visible = false;
    world.scene.add(c);
    c.addEventListener('select', () => {
      tempMat.identity().extractRotation(c.matrixWorld);
      ray.ray.origin.setFromMatrixPosition(c.matrixWorld);
      ray.ray.direction.set(0, 0, -1).applyMatrix4(tempMat);
      dispatchPick();
    });
    c.addEventListener('squeezestart', () => {
      squeezing.add(c);
      const g = currentGroup();
      if (squeezing.size === 2) {
        const [a, b] = [...squeezing];
        grabState.two = { d0: a.position.distanceTo(b.position), s0: g.scale.x };
      } else {
        grabState.c = c;
        grabState.start.copy(c.position);
        grabState.gStart.copy(g.position);
      }
    });
    c.addEventListener('squeezeend', () => {
      squeezing.delete(c);
      grabState.two = null;
      grabState.c = squeezing.size === 1 ? [...squeezing][0] : null;
      if (grabState.c) {
        grabState.start.copy(grabState.c.position);
        grabState.gStart.copy(currentGroup().position);
      }
    });
    return c;
  });
  renderer.xr.addEventListener('sessionstart', () => {
    controllers.forEach((c) => (c.visible = true));
    xrPanel.visible = true;
    if (state.sel) mirrorToXr();
    else updateXrPanel('Atlas', 'Select: trigger. Move: squeeze and drag. Scale: both grips. Right stick: lens. A: recenter. B: return from a crossing.');
  });
  renderer.xr.addEventListener('sessionend', () => {
    controllers.forEach((c) => (c.visible = false));
    xrPanel.visible = false;
    requestAnimationFrame(() => {
      fitStage();
      frameModel();
    });
  });

  let hudCounter = 0;
  let aWas = false;
  let bWas = false;
  let stickWas = 0;
  const frameTick = () => {
    if (wheelView && viewId === 'wheel') {
      wheelView.tick();
      if (++hudCounter % 6 === 0) updateWheelHud();
    }
    if (state.compare) {
      board?.tick();
      openTour()?.tick();
      nest?.tick();
      quad?.tick();
      graph?.tick();
    }
    let moved = false;
    for (const [id, t] of tileTargets) {
      const tile = tiles.get(id);
      if (!tile) continue;
      if (tile.position.distanceToSquared(t) > 1e-8) {
        tile.position.lerp(t, 0.15);
        moved = true;
      } else if (!tile.position.equals(t)) {
        tile.position.copy(t); // land, so that the same floor is always the same height
        moved = true;
      }
    }
    if (moved) updateEdges();
    if (renderer.xr.isPresenting) {
      const g = currentGroup();
      if (grabState.two && squeezing.size === 2) {
        const [a, b] = [...squeezing];
        const d = a.position.distanceTo(b.position);
        const sc = Math.max(0.35, Math.min(3, (grabState.two.s0 * d) / Math.max(1e-6, grabState.two.d0)));
        g.scale.setScalar(sc);
      } else if (grabState.c && squeezing.size === 1) {
        g.position.copy(grabState.gStart).add(grabState.c.position.clone().sub(grabState.start));
        g.position.y = Math.max(0.3, Math.min(2.5, g.position.y));
        g.position.x = Math.max(-3, Math.min(3, g.position.x));
        g.position.z = Math.max(-3, Math.min(3, g.position.z));
      }
      const session = renderer.xr.getSession();
      if (session) {
        for (const src of session.inputSources) {
          const gp = src.gamepad;
          if (!gp) continue;
          if (src.handedness === 'right') {
            const x = gp.axes[2] ?? 0;
            if (viewId === 'wheel' && wheelView && Math.abs(x) > 0.25) wheelView.nudge(x * 0.03);
            /* On the scaffold the lens is a list, so one push is one lane. */
            const push = Math.abs(x) > 0.6 ? Math.sign(x) : Math.abs(x) < 0.3 ? 0 : stickWas;
            /* This runs inside a frame that still has the old picture on its list. A step frees that picture, so it waits for the end of the frame. */
            if (push !== 0 && push !== stickWas) queueMicrotask(() => {
              if (state.compare) setObservation(stepObservation(data, nav(), push));
              else if (viewId === 'scaffold') stepLens(push);
            });
            stickWas = push;
            const aPressed = !!gp.buttons[4]?.pressed;
            if (aPressed && !aWas) frameModel();
            aWas = aPressed;
            const bPressed = !!gp.buttons[5]?.pressed;
            if (bPressed && !bWas) queueMicrotask(returnToStart);
            bWas = bPressed;
          }
        }
      }
      xrPanel.lookAt(world.camera.getWorldPosition(new Vector3()));
    }
  };
  const ticker = new Mesh(
    new BoxGeometry(0.001, 0.001, 0.001),
    new MeshStandardMaterial({ transparent: true, opacity: 0 }),
  );
  ticker.frustumCulled = false;
  ticker.onBeforeRender = frameTick;
  world.scene.add(ticker);

  /* ---------- semantic commands ---------- */
  const ray = new Raycaster();
  let drag: { x: number; y: number; moved: number } | null = null;
  container.addEventListener('pointerdown', (e) => {
    drag = { x: e.clientX, y: e.clientY, moved: 0 };
  });
  container.addEventListener('pointermove', (e) => {
    if (!drag) return;
    const dx = e.clientX - drag.x;
    const dy = e.clientY - drag.y;
    drag.moved += Math.hypot(dx, dy);
    if (viewId === 'wheel' && wheelView && !e.shiftKey) {
      wheelView.dragRotate(dx, dy);
    } else {
      const g = currentGroup();
      g.rotation.y += dx * 0.006;
      g.rotation.x = Math.max(-0.7, Math.min(0.7, g.rotation.x + dy * 0.004));
    }
    drag.x = e.clientX;
    drag.y = e.clientY;
  });
  container.addEventListener('pointerup', (e) => {
    if (drag && drag.moved < 6 && worldRef && performance.now() - opened > 500) {
      const rect = container.getBoundingClientRect();
      const ndc = new Vector2(
        ((e.clientX - rect.left) / rect.width) * 2 - 1,
        -((e.clientY - rect.top) / rect.height) * 2 + 1,
      );
      ray.setFromCamera(ndc, worldRef.camera);
      dispatchPick();
    }
    if (drag && drag.moved >= 6) saveSoon();
    drag = null;
  });
  /** From a dot, or from the empty position, into the circuit bound to this very chart and identity. */
  function worldsOffer(ref: string | undefined, u: { kind: string; world?: string }): string {
    if (ref) return circuitOffersHTML(data, ref);
    if (u.kind !== 'empty') return '';
    return Object.values(data.evidence?.comparisons ?? {}).map((c) =>
      c.kind === 'circuit' && c.binding.chart === worldsView!.chartId() && c.binding.identity === worldsView!.identKey() && c.empty.world === u.world
        ? circuitOffersHTML(data, c.anchor, c.stops.find((s) => s.kind === 'empty')!.id) : '').join('');
  }
  function dispatchPick(): void {
    // What a change has just drawn has no place in the world until the next frame. A click may come sooner.
    worldRef?.scene.updateMatrixWorld();
    ray.params.Line = { threshold: 0.012 };
    {
      if (state.compare) {
        const hit = ray.intersectObjects(openLayer()!.pickables(), false)[0];
        if (hit?.object.userData.origin) switchOrigin();
        else if (hit) setObservation({ ...nav(), observe: hit.object.userData.observe as string });
      } else if (viewId === 'scaffold') {
        const tileHit = ray.intersectObjects([...tiles.values()], false)[0];
        const plateHit = tileHit ? undefined : ray.intersectObjects(plates.pickables(), false)[0];
        const arcHit = tileHit || plateHit ? undefined : ray.intersectObjects(edgeLines.filter((l) => l.visible && (l.userData.follow || l.userData.compare)), false)[0];
        const path = (plateHit ?? arcHit)?.object.userData as { follow?: string; compare?: string; recordId?: string } | undefined;
        if (tileHit) selectRecord(tileHit.object.userData.recordId as string);
        else if (path?.follow) followCrossing(path.follow);
        else if (path?.compare) openComparison(path.compare);
        else if (path?.recordId) selectRecord(path.recordId);
        else {
          const floorHit = ray.intersectObjects([...floorMeshes.values()].filter((m) => m.visible), false)[0];
          selectRecord(floorHit ? 'floor:' + floorHit.object.userData.floorValue : null);
        }
      } else if (viewId === 'wheel') {
        const hit = wheelView ? ray.intersectObjects(wheelView.pickables(), false)[0] : undefined;
        if (hit && wheelView) {
          selectRecord(wheelView.handlePick(hit.object).ref);
        }
      } else {
        const v = viewId === 'worlds' ? worldsView : routeView;
        const hit = v ? ray.intersectObjects(v.pickables(), false)[0] : undefined;
        if (hit && v) {
          const res = v.handlePick(hit.object);
          let html = res.html;
          if (res.ref) {
            selectRecord(res.ref);
            const rec = data.records.get(res.ref);
            if (rec) html += matrixWallHTML(rec);
          }
          if (state.preview && viewId === 'worlds') html += worldsOffer(res.ref, hit.object.userData as { kind: string; world?: string });
          setInspectorHTML(html);
        }
      }
    }
    if (inXr()) mirrorToXr();
  }
  container.addEventListener(
    'wheel',
    (e) => {
      e.preventDefault();
      if (viewId === 'wheel' && wheelView && ((e.ctrlKey && ctrlPhys) || e.metaKey)) {
        wheelView.nudge(e.deltaY * 0.0012);
        updateWheelHud();
        return;
      }
      const g = currentGroup();
      const s = Math.max(0.35, Math.min(3, g.scale.x * Math.exp(-e.deltaY * 0.0012)));
      g.scale.setScalar(s);
      saveSoon();
    },
    { passive: false },
  );

  /** An observation's button on the board, or its stop on the path. */
  const chipAt = (obs: string): Object3D | undefined => openLayer()?.pickables().find((o) => (obs === 'origin' ? o.userData.origin : o.userData.observe === obs));
  const arcMiddle = (edge: string): Vector3 | null => {
    const line = edgeLines.find((l) => l.userData.edge === edge) ?? (plates.pickables().find((o) => (o as Line).isLine && o.userData.follow === edge) as Line | undefined);
    if (!line?.visible) return null;
    const p = line.geometry.attributes.position;
    return line.localToWorld(new Vector3().fromBufferAttribute(p, Math.floor(p.count / 2)));
  };
  booted = true;
  (window as unknown as { ATLAS_APP: object }).ATLAS_APP = {
    ready: true,
    validation: validation.counts,
    floors: () => layout.floors,
    parked: () => layout.parked.map((p) => p.id),
    select: (id: string) => selectRecord(id),
    state: () => ({ ...nav(), sel: state.sel }),
    follow: (id: string) => followCrossing(id),
    returnToStart: () => returnToStart(),
    board: () => (observed() && board ? board.layout() : null),
    circuit: () => openTour()?.layout() ?? null,
    classes: () => (stage() === 'nest' ? nest!.layout() : null),
    square: () => (stage() === 'square' ? quad!.layout() : null),
    graph: () => (stage() === 'graph' ? graph!.layout() : null),
    /** What the comparison path draws, read back from its cards and lines. */
    path: () => (stage() === 'path' ? path!.layout() : null),
    /** Whether a coefficient space is drawn, and where; it has no tile. */
    platePos: (id: string) => (plates.position(id) ? model.localToWorld(plates.position(id)!.clone()).toArray() : null),
    chipPos: (obs: string) => chipAt(obs)?.getWorldPosition(new Vector3()).toArray() ?? null,
    compare: (id: string, obs?: string) => openComparison(id, obs),
    /** The floors drawn, which a crossing holds still; floors() stays the lens's own. */
    ruler: () => ruler,
    pose: () => readPose(),
    evidenceProblems: () => evidenceProblems,
    recenter: () => frameModel(),
    view: () => viewId,
    setView: (v: ViewId) => setView(v),
    worlds: () =>
      worldsView && {
        chart: worldsView.chartId(),
        ident: worldsView.identKey(),
        worlds: worldsView.worldCount(),
        dots: worldsView.dotRefs(),
      },
    setChart: (id: string) => {
      worldsView?.setChart(id);
      buildIdentRadios();
      noteChart();
    },
    routeStep: (n: number) => {
      if (routeView) stepRoute(n - routeView.step());
    },
    stepTitle: () => (routeView ? data.route.steps[routeView.step()].title : ''),
    wheel: () => (wheelView ? wheelView.hud() : null),
    wheelDrag: (dx: number, dy: number) => {
      wheelView?.dragRotate(dx, dy);
      updateWheelHud();
    },
    resetView: () => resetView(),
    xrPresenting: () => !!worldRef && worldRef.renderer.xr.isPresenting,
    xrMode: xrMode as string,
    launchXR: () => world.launchXR(),
    exitXR: () => worldRef?.renderer.xr.getSession()?.end(),
    review: (id: string) => reviewRows[id] ?? null,
    reviewTotals: () => reviewView.totals ?? null,
    edgeSupport: (chartId: string) => {
      const ch = data.charts.get(chartId);
      if (!ch) return null;
      const out = { total: ch.edges.length, supported: 0, navigation: 0, unreviewed: 0 };
      for (const e of ch.edges)
        if (e.support?.kind === 'claims') out.supported++;
        else if (e.support?.kind === 'navigation') out.navigation++;
        else out.unreviewed++;
      return out;
    },
    tilePos: (id: string) => {
      const t = tiles.get(id);
      return t ? t.getWorldPosition(new Vector3()).toArray() : null;
    },
    /** Middle of a relation's arc in the world, for tests that aim at it. */
    arcPos: (edge: string) => arcMiddle(edge)?.toArray() ?? null,
    /** The floor a tile rests on, measured from the drawn slabs; null when it rests on none. */
    onFloor: (id: string) => {
      const t = tiles.get(id)?.position;
      if (!t) return null;
      for (const [v, m] of floorMeshes)
        if (m.visible && Math.abs(t.y - m.position.y - 0.03) < 0.004 && Math.abs(t.x) < 0.525) return v;
      return null;
    },
    xrPanelText: () => xrPanelText,
    renderInfo: () => ({ calls: world.renderer.info.render.calls, triangles: world.renderer.info.render.triangles, ...world.renderer.info.memory }),
    /** Client pixel where a tile, or an arc as 'arc:<relation>', is drawn. */
    screenPos: (id: string) => {
      const chip = id.startsWith('chip:') ? chipAt(id.slice(5)) : undefined;
      const plate = plates.position(id);
      const dot = !id.startsWith('dot:') ? undefined : stage() === 'nest' ? nest!.layout().points[id.slice(4)] : stage() === 'square' ? quad!.layout().places[id.slice(4)] : undefined;
      const at = id.startsWith('arc:') ? arcMiddle(id.slice(4)) : dot ? currentGroup().localToWorld(new Vector3(...dot)) : chip ? chip.getWorldPosition(new Vector3()) : plate ? model.localToWorld(plate.clone()) : tiles.get(id)?.getWorldPosition(new Vector3());
      if (!at) return null;
      const v = at.project(world.camera);
      const r = world.renderer.domElement.getBoundingClientRect();
      return [r.left + ((v.x + 1) / 2) * r.width, r.top + ((1 - v.y) / 2) * r.height];
    },
    resetOrientation: () => {
      wheelView?.resetOrientation();
      updateWheelHud();
    },
    setTheta: (t: number) => {
      wheelView?.setTheta(t);
      updateWheelHud();
    },
    wheelClick: (d: number) => wheelView?.click(d),
    setWheelMode: (m: WheelMode) => {
      wheelView?.setMode(m);
      updateWheelHud();
    },
    setEvidence: (b: boolean) => {
      wheelView?.setEvidence(b);
      updateWheelHud();
    },
    setLane: (id: string) => setLens(id),
  };
})().catch((err) => reportFatal('boot', err));

/* ---------- HUD wiring ---------- */
function stepLens(d: number): void {
  const ids = data.lanes.map((l) => l.id);
  setLens(ids[(ids.indexOf(state.lane) + d + ids.length) % ids.length]);
}
laneSel.addEventListener('change', () => setLens(laneSel.value));
/** The two evidence switches: hide proposals, or count accepted claims only. */
function bindEvidence(): void {
  const prev = document.getElementById('previewOn') as HTMLInputElement;
  const acc = document.getElementById('acceptedOnly') as HTMLInputElement;
  prev.disabled = acc.disabled = !data.evidence;
  if (!data.evidence) {
    prev.checked = state.preview = false;
    document.getElementById('evidenceNote')!.textContent = 'Preview off: ' + evidenceProblems[0];
  }
  prev.addEventListener('change', () => {
    if (!prev.checked && (state.crossing || state.compare)) enter({ ...nav(), focus: state.anchor, crossing: null, compare: null, observe: null });
    state.preview = prev.checked;
    applyLayout();
    renderInspector();
    buildRouteMenu();
    saveSoon();
  });
  acc.addEventListener('change', () => {
    enter({ ...nav(), filter: acc.checked ? 'accepted' : 'reviewed' });
    saveSoon();
  });
}
bindEvidence();
searchEl.addEventListener('input', () => renderResults(searchEl.value));
searchEl.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') {
    const first = resultsEl.querySelector('button');
    if (first) (first as HTMLButtonElement).click();
  }
});
addEventListener('keydown', (e) => {
  if (e.target === searchEl || (e.target instanceof HTMLSelectElement && e.key.startsWith('Arrow'))) return;
  if (e.key === '/') {
    e.preventDefault();
    searchEl.focus();
  } else if (e.key === 'Escape') selectRecord(null);
  else if (e.key === 'r') frameModel();
  else if (e.key === 'b') returnToStart();
  else if (e.key === '1') setView('scaffold');
  else if (e.key === '2') setView('worlds');
  else if (e.key === '3') setView('route');
  else if (e.key === '4') setView('wheel');
  else if (viewId === 'route' && e.key === 'ArrowRight') stepRoute(1);
  else if (viewId === 'route' && e.key === 'ArrowLeft') stepRoute(-1);
  else if (e.key === '[' || e.key === ']') {
    if (state.compare) setObservation(stepObservation(data, nav(), e.key === ']' ? 1 : -1));
    else if (viewId === 'wheel' && wheelView) {
      wheelView.click(e.key === ']' ? 1 : -1);
    } else if (viewId === 'scaffold') {
      stepLens(e.key === ']' ? 1 : -1);
    }
  } else if (viewId === 'wheel' && e.key === 's') wheelView?.snap();
});
function buildWorldsHud(): void {
  const chartSel = document.getElementById('chart') as HTMLSelectElement | null;
  if (!chartSel || !worldsView) return;
  chartSel.innerHTML = '';
  for (const id of data.chartOrder) {
    const o = document.createElement('option');
    o.value = id;
    o.textContent = data.charts.get(id)!.name;
    chartSel.appendChild(o);
  }
  chartSel.value = worldsView.chartId();
  chartSel.onchange = () => {
    worldsView!.setChart(chartSel.value);
    buildIdentRadios();
    noteChart();
    requestAnimationFrame(() => frameModel());
  };
  buildIdentRadios();
  noteChart();
  buildRouteMenu();
  document.getElementById('routePrev')?.addEventListener('click', () => stepRoute(-1));
  document.getElementById('routeNext')?.addEventListener('click', () => stepRoute(1));
}
function noteChart(): void {
  const el = document.getElementById('chartNote');
  if (el && worldsView) el.textContent = data.charts.get(worldsView.chartId())!.note;
}
function buildIdentRadios(): void {
  const box = document.getElementById('identBox');
  if (!box || !worldsView) return;
  box.innerHTML = '';
  const chart = data.charts.get(worldsView.chartId())!;
  const keys = Object.keys(chart.identities);
  if (!keys.length) {
    const n = document.createElement('div');
    n.className = 'note';
    n.textContent = 'No constellation curated for this chart yet.';
    box.appendChild(n);
  }
  for (const k of keys.concat(['none'])) {
    const lab = document.createElement('label');
    lab.className = 'opt';
    const inp = document.createElement('input');
    inp.type = 'radio';
    inp.name = 'ident';
    inp.value = k;
    inp.checked = k === (worldsView.identKey() ?? 'none');
    inp.addEventListener('change', () => worldsView!.setIdent(k === 'none' ? null : k));
    lab.appendChild(inp);
    const span = document.createElement('span');
    span.textContent = k === 'none' ? 'none' : chart.identities[k].name;
    lab.appendChild(span);
    box.appendChild(lab);
  }
}
/** The open route's next or previous stop, whichever route that is. */
function stepRoute(d: number): void {
  if (!routeView) return;
  if (state.compare) {
    setObservation(stepObservation(data, nav(), d));
    return;
  }
  routeView.setStep(routeView.step() + d);
  atStep = true;
  noteStep();
  renderInspector();
}
function noteStep(): void {
  const all = state.compare ? comparisonStops(data, state.compare)!.stops : null;
  const n = all ? all.indexOf(state.observe!) : routeView?.step() ?? 0;
  const of = all ? all.length : routeView?.stepCount() ?? 0;
  document.getElementById('routePos')!.textContent = `Step ${n + 1} of ${of}`;
  (document.getElementById('routePrev') as HTMLButtonElement).disabled = n === 0;
  (document.getElementById('routeNext') as HTMLButtonElement).disabled = n === of - 1;
  (document.getElementById('routeSel') as HTMLSelectElement).value = state.compare ?? '';
}
/** The curated tour first, then the comparisons, which stay in the preview. */
function buildRouteMenu(): void {
  const sel = document.getElementById('routeSel') as HTMLSelectElement;
  const sets = state.preview ? Object.values(data.evidence?.comparisons ?? {}).filter((c) => c.kind === 'observation' || c.kind === 'circuit' || c.kind === 'square') : [];
  sel.replaceChildren(new Option(data.route.name, ''), ...sets.map((c) => new Option(`${c.label} · ${c.anchor}, preview`, c.id)));
  sel.onchange = () => {
    sel.blur(); // the arrow keys belong to the route again
    if (sel.value) openComparison(sel.value, undefined, fromAnchor(sel.value));
    else {
      enter({ ...nav(), anchor: state.sel, compare: null, observe: null }); // the square had moved the anchor to its own record
      saveSoon();
    }
  };
  noteStep();
}
function buildWheelHud(): void {
  for (const r of document.querySelectorAll<HTMLInputElement>('input[name=gen]'))
    r.addEventListener('change', () => {
      wheelView?.setMode(r.value as WheelMode);
      updateWheelHud();
    });
  document.getElementById('wMinus')?.addEventListener('click', () => wheelView?.click(-1));
  document.getElementById('wPlus')?.addEventListener('click', () => wheelView?.click(1));
  document.getElementById('wSnapBtn')?.addEventListener('click', () => wheelView?.snap());
  (document.getElementById('wConj') as HTMLInputElement | null)?.addEventListener('change', (e) => {
    wheelView?.setEvidence((e.target as HTMLInputElement).checked);
    updateWheelHud();
  });
  updateWheelHud();
}
let lastShelfKey = '';
let lastAxes = '';
function updateWheelHud(): void {
  if (!wheelView) return;
  const h = wheelView.hud();
  const ro = document.getElementById('wReadout');
  if (ro)
    ro.innerHTML =
      'θ = <b>' + h.theta.toFixed(2) + '</b> clicks · nearest detent ' + h.nearest +
      '<br>frame legibility <b>' + (h.legibility * 100).toFixed(1) + '%</b> · parked ' + h.parked.length;
  const asks = h.axes.join();
  if (viewId === 'wheel' && asks !== lastAxes && state.sel) {
    lastAxes = asks;
    renderInspector();
  }
  const shelf = document.getElementById('wShelf');
  const key = h.parked.map((p) => p.id + p.principle).join(',');
  if (shelf && key !== lastShelfKey) {
    lastShelfKey = key;
    shelf.innerHTML = h.parked.length
      ? 'Shelf: ' + h.parked.map((p) => '<b>' + p.id + '</b> (' + p.principle + ': ' + p.reason + ')').join(' · ')
      : 'Shelf empty: every record has values on the visible axes.';
  }
}
document.getElementById('viewScaffold')?.addEventListener('click', () => setView('scaffold'));
document.getElementById('viewWorlds')?.addEventListener('click', () => setView('worlds'));
document.getElementById('viewRoute')?.addEventListener('click', () => setView('route'));
document.getElementById('viewWheel')?.addEventListener('click', () => setView('wheel'));
laneSel.value = state.lane;
laneNote.textContent = data.lanes.find((l) => l.id === state.lane)!.note;

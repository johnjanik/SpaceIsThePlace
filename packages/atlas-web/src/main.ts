/* S2 web MVP: the dimension scaffold in true 3D.
   All mathematics comes from @atlas/core over data/ (bundled at build by Vite
   glob imports); this file only draws and routes the four semantic commands.
   The model group moves and scales; the camera and the data never do. */
import { World } from '@iwsdk/core';
import {
  AmbientLight,
  Box3,
  BoxGeometry,
  BufferGeometry,
  CanvasTexture,
  Color,
  DirectionalLight,
  Group,
  Line,
  LineBasicMaterial,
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
  assembleAtlas,
  scaffold,
  type AtlasData,
  type RawDataFiles,
  type RecordEntry,
  type ScaffoldResult,
  validateAtlas,
} from '@atlas/core';

declare const __ATLAS_BUILD__: string;
/* The stamp renders even when everything after it fails: it proves which code ran. */
console.log('[atlas-web] build', __ATLAS_BUILD__);
{
  const sub = document.querySelector('header .sub');
  if (sub) sub.textContent += ' · build ' + __ATLAS_BUILD__;
}

/* ---------- boot failures are shown, never silent ---------- */
function reportFatal(context: string, err: unknown): void {
  const msg = context + ': ' + (err instanceof Error ? err.message : String(err));
  const el = document.getElementById('insp');
  if (el)
    el.innerHTML =
      '<div class="kind">boot failure</div><div class="iname">' +
      msg.replace(/</g, '&lt;') +
      '</div><div class="src">see the browser console; the app renders nothing on failure</div>';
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

/* ---------- HUD ---------- */
const PANEL_X: Record<string, number> = { cls: -0.36, base: 0, obs: 0.36 };
const PANEL_COLOR: Record<string, number> = { cls: 0xcdb45e, base: 0x6fbf85, obs: 0x9b8fd4 };
const laneSel = document.getElementById('lane') as HTMLSelectElement;
const laneNote = document.getElementById('laneNote') as HTMLDivElement;
const inspEl = document.getElementById('insp') as HTMLDivElement;
const searchEl = document.getElementById('search') as HTMLInputElement;
const resultsEl = document.getElementById('results') as HTMLDivElement;
for (const l of data.lanes) {
  const o = document.createElement('option');
  o.value = l.id;
  o.textContent = l.name;
  laneSel.appendChild(o);
}

const state = { lane: 'kinddef', sel: null as string | null };

function esc(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
}
function renderInspector(): void {
  if (!state.sel) {
    inspEl.textContent = 'Click a record tile or a floor.';
    return;
  }
  if (state.sel.startsWith('floor:')) {
    const v = Number(state.sel.slice(6));
    const here = layout.placed.filter((p) => p.value === v).map((p) => p.id);
    inspEl.innerHTML =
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
    '<div>' + esc(r.text) + '</div>';
  if (r.measurements) {
    const rows = Object.entries(r.measurements)
      .map(([k, v]) => '<tr><td class="p">' + esc(k) + '</td><td>' + v + '</td></tr>')
      .join('');
    h += '<table>' + rows + '</table>';
  }
  if (r.principles) {
    const rows = Object.entries(r.principles)
      .map(([p, row]) => '<tr><td class="p">' + esc(p) + '</td><td>' + esc(row.text) + '</td></tr>')
      .join('');
    h += '<table>' + rows + '</table>';
  }
  h += '<div class="src">' + esc(r.src) + '</div>';
  inspEl.innerHTML = h;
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

function labelSprite(text: string): Sprite {
  const c = document.createElement('canvas');
  c.width = 256;
  c.height = 96;
  const g = c.getContext('2d')!;
  g.font = '600 44px system-ui, sans-serif';
  g.textAlign = 'center';
  g.lineWidth = 10;
  g.strokeStyle = 'rgba(10,13,18,0.9)';
  g.fillStyle = '#f3d9a0';
  g.strokeText(text, 128, 60);
  g.fillText(text, 128, 60);
  const sp = new Sprite(new SpriteMaterial({ map: new CanvasTexture(c), transparent: true, depthWrite: false }));
  sp.scale.set(0.14, 0.0525, 1);
  return sp;
}

function floorY(value: number, floors: number[]): number {
  const i = floors.indexOf(value);
  return 0.12 + i * 0.13;
}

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
    const sp = labelSprite(id);
    sp.position.set(0, 0.045, 0);
    tile.add(sp);
    tiles.set(id, tile);
    model.add(tile);
  }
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
  for (const m of floorMeshes.values()) model.remove(m);
  floorMeshes.clear();
  for (const v of layout.floors) {
    const plane = new Mesh(
      new BoxGeometry(1.05, 0.006, 0.42),
      new MeshStandardMaterial({ color: 0x2a3140, transparent: true, opacity: 0.8 }),
    );
    plane.position.set(0, floorY(v, layout.floors) - 0.03, 0);
    plane.userData.floorValue = v;
    const sp = labelSprite('dim ' + (Number.isInteger(v) ? v : v.toFixed(3)));
    sp.position.set(-0.62, 0.02, 0);
    plane.add(sp);
    model.add(plane);
    floorMeshes.set(v, plane);
  }
}

function applyLayout(immediate = false): void {
  layout = scaffold(data, state.lane);
  rebuildFloors();
  const perCell = new Map<string, number>();
  for (const p of layout.placed) {
    const key = p.value + '|' + p.panel;
    const idx = perCell.get(key) ?? 0;
    perCell.set(key, idx + 1);
    const t = new Vector3(
      PANEL_X[p.panel] + (idx % 3) * 0.1 - 0.1,
      floorY(p.value, layout.floors),
      Math.floor(idx / 3) * 0.08 - 0.04,
    );
    tileTargets.set(p.id, t);
  }
  layout.parked.forEach((g, i) => {
    tileTargets.set(g.id, new Vector3(0.72, 0.12 + i * 0.055, 0));
  });
  if (immediate) for (const [id, t] of tileTargets) tiles.get(id)?.position.copy(t);
}

function updateEdges(): void {
  for (const line of edgeLines) {
    const [a, b] = line.userData.endpoints as [string, string];
    const A = tiles.get(a)!.position;
    const B = tiles.get(b)!.position;
    const mid = A.clone().add(B).multiplyScalar(0.5).add(new Vector3(0.12, 0.06, 0.1));
    const curve = new QuadraticBezierCurve3(A, mid, B);
    line.geometry.setFromPoints(curve.getPoints(24));
  }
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
  const dist = 1.7;
  const rect = container.getBoundingClientRect();
  const side = document.getElementById('side');
  const sideW = side ? side.getBoundingClientRect().width : 0;
  const viewW = 2 * dist * Math.tan((cam.fov * Math.PI) / 360) * cam.aspect;
  const offsetX = -((sideW / 2) / Math.max(1, rect.width)) * viewW;
  const target = camPos.clone().add(fwd.multiplyScalar(dist)).add(right.multiplyScalar(offsetX));
  const box = new Box3().setFromObject(model);
  const center = box.getCenter(new Vector3());
  model.position.add(target.sub(center));
}

function selectRecord(id: string | null): void {
  state.sel = id;
  if (selRing) {
    selRing.parent?.remove(selRing);
    selRing = null;
  }
  if (id && tiles.has(id)) {
    selRing = new Mesh(
      new RingGeometry(0.055, 0.065, 32),
      new MeshStandardMaterial({ color: 0xffffff, emissive: 0x888888 }),
    );
    selRing.rotation.x = -Math.PI / 2;
    selRing.position.y = 0.02;
    tiles.get(id)!.add(selRing);
  }
  renderInspector();
}

/* ---------- boot ---------- */
World.create(container, { features: { grabbing: false, locomotion: false } }).then((world) => {
  worldRef = world;
  world.scene.add(new AmbientLight(0xffffff, 0.55));
  const sun = new DirectionalLight(0xffffff, 1.3);
  sun.position.set(1.5, 3, 1.5);
  world.scene.add(sun);

  model.position.set(0, 0.75, -1.35);
  world.scene.add(model);
  buildStatic();
  updateEdges();
  requestAnimationFrame(() => frameModel());
  addEventListener('resize', () => frameModel());
  document.getElementById('recenter')?.addEventListener('click', () => frameModel());

  /* render-loop niceties without touching the world loop: lerp on rAF */
  const tick = () => {
    let moved = false;
    for (const [id, t] of tileTargets) {
      const tile = tiles.get(id);
      if (!tile) continue;
      if (tile.position.distanceToSquared(t) > 1e-8) {
        tile.position.lerp(t, 0.15);
        moved = true;
      }
    }
    if (moved) updateEdges();
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);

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
    model.rotation.y += dx * 0.006;
    model.rotation.x = Math.max(-0.7, Math.min(0.7, model.rotation.x + dy * 0.004));
    drag.x = e.clientX;
    drag.y = e.clientY;
  });
  container.addEventListener('pointerup', (e) => {
    if (drag && drag.moved < 6 && worldRef) {
      const rect = container.getBoundingClientRect();
      const ndc = new Vector2(
        ((e.clientX - rect.left) / rect.width) * 2 - 1,
        -((e.clientY - rect.top) / rect.height) * 2 + 1,
      );
      ray.setFromCamera(ndc, worldRef.camera);
      const tileHit = ray.intersectObjects([...tiles.values()], false)[0];
      if (tileHit) selectRecord(tileHit.object.userData.recordId as string);
      else {
        const floorHit = ray.intersectObjects([...floorMeshes.values()], false)[0];
        if (floorHit) {
          state.sel = 'floor:' + floorHit.object.userData.floorValue;
          renderInspector();
        } else selectRecord(null);
      }
    }
    drag = null;
  });
  container.addEventListener(
    'wheel',
    (e) => {
      e.preventDefault();
      const s = Math.max(0.35, Math.min(3, model.scale.x * Math.exp(-e.deltaY * 0.0012)));
      model.scale.setScalar(s);
    },
    { passive: false },
  );

  (window as unknown as { ATLAS_APP: object }).ATLAS_APP = {
    ready: true,
    validation: validation.counts,
    floors: () => layout.floors,
    parked: () => layout.parked.map((p) => p.id),
    select: (id: string) => selectRecord(id),
    state: () => ({ ...state }),
    recenter: () => frameModel(),
    setLane: (id: string) => {
      state.lane = id;
      laneSel.value = id;
      syncLane();
    },
  };
});

/* ---------- HUD wiring ---------- */
function syncLane(): void {
  const lane = data.lanes.find((l) => l.id === state.lane)!;
  laneNote.textContent = lane.note;
  applyLayout();
}
laneSel.addEventListener('change', () => {
  state.lane = laneSel.value;
  syncLane();
});
searchEl.addEventListener('input', () => renderResults(searchEl.value));
searchEl.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') {
    const first = resultsEl.querySelector('button');
    if (first) (first as HTMLButtonElement).click();
  }
});
addEventListener('keydown', (e) => {
  if (e.target === searchEl) return;
  if (e.key === '/') {
    e.preventDefault();
    searchEl.focus();
  } else if (e.key === 'Escape') selectRecord(null);
  else if (e.key === 'r') frameModel();
  else if (e.key === '[' || e.key === ']') {
    const ids = data.lanes.map((l) => l.id);
    const i = ids.indexOf(state.lane);
    state.lane = ids[(i + (e.key === ']' ? 1 : ids.length - 1)) % ids.length];
    laneSel.value = state.lane;
    syncLane();
  }
});
state.lane = 'kinddef';
laneSel.value = 'kinddef';
syncLane();

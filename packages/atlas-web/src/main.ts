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
import { labelSprite } from './cards';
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
    const sp = labelSprite(id, 44, '#f3d9a0', 0.035);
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
    const sp = labelSprite('dim ' + (Number.isInteger(v) ? v : v.toFixed(3)), 44, '#f3d9a0', 0.0425);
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

type ViewId = 'scaffold' | 'worlds' | 'route' | 'wheel';
let viewId: ViewId = 'scaffold';
let worldsView: WorldsView | null = null;
let routeView: RouteView | null = null;
let wheelView: WheelView | null = null;
let ctrlPhys = false;
addEventListener('keydown', (e) => { if (e.key === 'Control') ctrlPhys = true; });
addEventListener('keyup', (e) => { if (e.key === 'Control') ctrlPhys = false; });
addEventListener('blur', () => { ctrlPhys = false; });
function currentGroup(): Group {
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
function setView(v: ViewId): void {
  viewId = v;
  model.visible = v === 'scaffold';
  if (worldsView) worldsView.group.visible = v === 'worlds';
  if (routeView) routeView.group.visible = v === 'route';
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
  sec('secScaffold', v === 'scaffold');
  sec('secWorlds', v === 'worlds');
  sec('secRoute', v === 'route');
  sec('secWheel', v === 'wheel');
  if (v === 'route' && routeView) setInspectorHTML(routeView.stepHTML());
  else renderInspector();
  requestAnimationFrame(() => frameModel());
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
  const g = currentGroup();
  const box = new Box3().setFromObject(g);
  const center = box.getCenter(new Vector3());
  g.position.add(target.sub(center));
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
  return mesh;
}
function updateXrPanel(title: string, body: string): void {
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
  requestAnimationFrame(() => frameModel());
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
    updateXrPanel('Atlas', 'Select: trigger. Move: squeeze and drag. Scale: both grips. Right stick: lens wheel. A: recenter.');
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
  const frameTick = () => {
    if (wheelView && viewId === 'wheel') {
      wheelView.tick();
      if (++hudCounter % 6 === 0) updateWheelHud();
    }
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
            const aPressed = !!gp.buttons[4]?.pressed;
            if (aPressed && !aWas) frameModel();
            aWas = aPressed;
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
    if (drag && drag.moved < 6 && worldRef) {
      const rect = container.getBoundingClientRect();
      const ndc = new Vector2(
        ((e.clientX - rect.left) / rect.width) * 2 - 1,
        -((e.clientY - rect.top) / rect.height) * 2 + 1,
      );
      ray.setFromCamera(ndc, worldRef.camera);
      dispatchPick();
    }
    drag = null;
    cv_unused();
  });
  function cv_unused(): void {
    container.style.cursor = 'grab';
  }
  function dispatchPick(): void {
    ray.params.Line = { threshold: 0.012 };
    {
      if (viewId === 'scaffold') {
        const tileHit = ray.intersectObjects([...tiles.values()], false)[0];
        if (tileHit) selectRecord(tileHit.object.userData.recordId as string);
        else {
          const floorHit = ray.intersectObjects([...floorMeshes.values()], false)[0];
          if (floorHit) {
            state.sel = 'floor:' + floorHit.object.userData.floorValue;
            renderInspector();
          } else selectRecord(null);
        }
      } else if (viewId === 'wheel') {
        const hit = wheelView ? ray.intersectObjects(wheelView.pickables(), false)[0] : undefined;
        if (hit && wheelView) {
          const res = wheelView.handlePick(hit.object);
          state.sel = res.ref;
          renderInspector();
        }
      } else {
        const v = viewId === 'worlds' ? worldsView : routeView;
        const hit = v ? ray.intersectObjects(v.pickables(), false)[0] : undefined;
        if (hit && v) {
          const res = v.handlePick(hit.object);
          let html = res.html;
          if (res.ref) {
            state.sel = res.ref;
            const rec = data.records.get(res.ref);
            if (rec) html += matrixWallHTML(rec);
          }
          setInspectorHTML(html);
        }
      }
    }
    if (worldRef && worldRef.renderer.xr.isPresenting)
      updateXrPanel(state.sel ?? 'Atlas', (inspEl.textContent ?? '').slice(0, 700));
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
      if (!routeView) return;
      routeView.setStep(n);
      stepRoute(0);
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
    /** Client pixel where a scaffold tile is drawn, for tests with a real pointer. */
    screenPos: (id: string) => {
      const t = tiles.get(id);
      if (!t) return null;
      const v = t.getWorldPosition(new Vector3()).project(world.camera);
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
    setLane: (id: string) => {
      state.lane = id;
      laneSel.value = id;
      syncLane();
    },
  };
})().catch((err) => reportFatal('boot', err));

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
  else if (e.key === '1') setView('scaffold');
  else if (e.key === '2') setView('worlds');
  else if (e.key === '3') setView('route');
  else if (e.key === '4') setView('wheel');
  else if (viewId === 'route' && e.key === 'ArrowRight') stepRoute(1);
  else if (viewId === 'route' && e.key === 'ArrowLeft') stepRoute(-1);
  else if (e.key === '[' || e.key === ']') {
    if (viewId === 'wheel' && wheelView) {
      wheelView.click(e.key === ']' ? 1 : -1);
    } else if (viewId === 'scaffold') {
      const ids = data.lanes.map((l) => l.id);
      const i = ids.indexOf(state.lane);
      state.lane = ids[(i + (e.key === ']' ? 1 : ids.length - 1)) % ids.length];
      laneSel.value = state.lane;
      syncLane();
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
function stepRoute(d: number): void {
  if (!routeView) return;
  routeView.setStep(routeView.step() + d);
  const pos = document.getElementById('routePos');
  if (pos) pos.textContent = 'Step ' + (routeView.step() + 1) + ' of ' + routeView.stepCount();
  setInspectorHTML(routeView.stepHTML());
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
function updateWheelHud(): void {
  if (!wheelView) return;
  const h = wheelView.hud();
  const ro = document.getElementById('wReadout');
  if (ro)
    ro.innerHTML =
      'θ = <b>' + h.theta.toFixed(2) + '</b> clicks · nearest detent ' + h.nearest +
      '<br>frame legibility <b>' + (h.legibility * 100).toFixed(1) + '%</b> · parked ' + h.parked.length;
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
state.lane = 'kinddef';
laneSel.value = 'kinddef';
syncLane();

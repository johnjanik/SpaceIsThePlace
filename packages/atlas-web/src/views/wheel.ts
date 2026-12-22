/* Wheel view: the SO(n) principle frame in true 3D, on core's frame engine.
   Detents are the reading positions; records ride the frame as points and
   park to the HUD shelf with reasons when a visible axis lacks a value. */
import {
  BufferGeometry,
  Group,
  Line,
  LineBasicMaterial,
  Mesh,
  MeshStandardMaterial,
  Object3D,
  SphereGeometry,
  Sprite,
  Vector3,
} from 'three';
import type { AtlasData, FrameEngine, Mat, WheelEntry } from '@atlas/core';
import { createFrameEngine, legibility, parkedAxis, wheelEntries } from '@atlas/core';
import { labelSprite } from '../cards';

const R = 0.55; // sphere radius in meters
const RM = typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;

export type WheelMode = 'logp' | 'orig' | 'givens';

export interface WheelHud {
  theta: number;
  nearest: number;
  legibility: number;
  mode: WheelMode;
  oriented: boolean;
  parked: { id: string; principle: string; reason: string }[];
  /** Index of the principle on each visible axis; null between reading positions. */
  axes: (number | null)[];
}

export interface WheelView {
  group: Group;
  tick(): void;
  setMode(m: WheelMode): void;
  setTheta(t: number): void;
  nudge(d: number): void;
  click(d: number): void;
  snap(): void;
  setSoft(b: boolean): void;
  setEvidence(b: boolean): void;
  setSelected(id: string | null): void;
  dragRotate(dx: number, dy: number): void;
  resetOrientation(): void;
  hud(): WheelHud;
  pickables(): Object3D[];
  handlePick(obj: Object3D): { ref: string };
}

export function createWheelView(data: AtlasData): WheelView {
  const group = new Group();
  const n = data.principles.length;
  const engine: FrameEngine = createFrameEngine(n);
  const entries: WheelEntry[] = wheelEntries(data);
  let mode: WheelMode = 'logp';
  let theta = 0;
  let soft = true;
  let evidence = false;
  let selected: string | null = null;
  let tween: { from: number; to: number; t0: number; dur: number } | null = null;
  let dirty = true;
  /* Custom window orientation: an SO(3) acting on the visible coordinates.
     The tripod stays fixed; the axes reorient inside the window. */
  let L: number[][] = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
  ];
  const mul3 = (A: number[][], B: number[][]): number[][] =>
    A.map((row, i) => row.map((_, j) => A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j]));
  const rotX3 = (a: number): number[][] => [
    [1, 0, 0],
    [0, Math.cos(a), -Math.sin(a)],
    [0, Math.sin(a), Math.cos(a)],
  ];
  const rotY3 = (a: number): number[][] => [
    [Math.cos(a), 0, Math.sin(a)],
    [0, 1, 0],
    [-Math.sin(a), 0, Math.cos(a)],
  ];
  const isIdentity3 = (): boolean =>
    Math.abs(L[0][0] - 1) + Math.abs(L[1][1] - 1) + Math.abs(L[2][2] - 1) +
      Math.abs(L[0][1]) + Math.abs(L[0][2]) + Math.abs(L[1][0]) +
      Math.abs(L[1][2]) + Math.abs(L[2][0]) + Math.abs(L[2][1]) < 1e-9;
  const dispCol = (i: number): Vector3 =>
    new Vector3(
      L[0][0] * frame[0][i] + L[0][1] * frame[1][i] + L[0][2] * frame[2][i],
      L[1][0] * frame[0][i] + L[1][1] * frame[1][i] + L[1][2] * frame[2][i],
      L[2][0] * frame[0][i] + L[2][1] * frame[1][i] + L[2][2] * frame[2][i],
    );
  const displayLegibility = (): number => {
    let s = 0;
    for (let i = 0; i < n; i++) {
      const d = dispCol(i);
      let m = Math.max(Math.abs(d.x), Math.abs(d.y), Math.abs(d.z));
      for (let r = 3; r < n; r++) m = Math.max(m, Math.abs(frame[r][i]));
      s += m;
    }
    return s / n;
  };

  /* static dressing: wireframe sphere and the viewing-window tripod */
  for (let c = 0; c < 3; c++) {
    const pts: Vector3[] = [];
    for (let k = 0; k <= 48; k++) {
      const a = (k / 48) * 2 * Math.PI;
      const u = Math.cos(a) * R;
      const v = Math.sin(a) * R;
      pts.push(c === 0 ? new Vector3(u, v, 0) : c === 1 ? new Vector3(0, u, v) : new Vector3(v, 0, u));
    }
    const circ = new Line(
      new BufferGeometry().setFromPoints(pts),
      new LineBasicMaterial({ color: 0x8296b9, transparent: true, opacity: 0.16 }),
    );
    group.add(circ);
  }
  const tripodNames = ['x\u2081', 'x\u2082', 'x\u2083'];
  for (let c = 0; c < 3; c++) {
    const tip = new Vector3();
    tip.setComponent(c, R * 1.12);
    const line = new Line(
      new BufferGeometry().setFromPoints([new Vector3(), tip]),
      new LineBasicMaterial({ color: 0xaab9d2, transparent: true, opacity: 0.3 }),
    );
    group.add(line);
    const lab = labelSprite(tripodNames[c], 28, '#aab9d2', 0.03);
    lab.position.copy(tip).multiplyScalar(1.05);
    group.add(lab);
  }

  /* dynamic: axes, tips, labels, record points */
  const axisLines: Line[] = [];
  const axisTips: Mesh[] = [];
  const axisLabels: Sprite[] = [];
  data.principles.forEach((p) => {
    const line = new Line(new BufferGeometry(), new LineBasicMaterial({ color: p.color, transparent: true }));
    group.add(line);
    axisLines.push(line);
    const tip = new Mesh(new SphereGeometry(0.012, 14, 10), new MeshStandardMaterial({ color: p.color }));
    group.add(tip);
    axisTips.push(tip);
    const lab = labelSprite(p.cycleOrder + ' ' + p.name, 34, p.color, 0.04);
    group.add(lab);
    axisLabels.push(lab);
  });
  const pointMeshes = new Map<string, Mesh>();
  const pointLabels = new Map<string, Sprite>();
  const ringMeshes = new Map<string, Mesh>();
  for (const e of entries) {
    const m = new Mesh(
      new SphereGeometry(0.014, 18, 12),
      new MeshStandardMaterial({ color: 0xe8b25a, emissive: 0x442c08 }),
    );
    m.userData = { ref: e.id };
    group.add(m);
    pointMeshes.set(e.id, m);
    const lab = labelSprite(e.id, 30, '#f3d9a0', 0.032);
    group.add(lab);
    pointLabels.set(e.id, lab);
    const ring = new Mesh(
      new SphereGeometry(0.024, 16, 10),
      new MeshStandardMaterial({ color: 0xffffff, wireframe: true, transparent: true, opacity: 0.5 }),
    );
    ring.visible = false;
    group.add(ring);
    ringMeshes.set(e.id, ring);
  }

  let parkedNow: WheelHud['parked'] = [];
  let frame: Mat = engine.frameAt(mode, theta);

  function vecOf(e: WheelEntry): number[] {
    if (evidence && e.alt) {
      const v = e.vector.slice();
      v[e.alt.index] = e.alt.value;
      return v;
    }
    return e.vector;
  }

  function refresh(): void {
    frame = engine.frameAt(mode, theta);
    data.principles.forEach((p, i) => {
      const tip = dispCol(i).multiplyScalar(R);
      const mag = tip.length() / R;
      axisLines[i].geometry.setFromPoints([new Vector3(), tip]);
      (axisLines[i].material as LineBasicMaterial).opacity = 0.3 + 0.7 * mag;
      axisTips[i].position.copy(tip);
      axisTips[i].scale.setScalar(0.5 + mag);
      axisLabels[i].position.copy(tip).multiplyScalar(1.16).add(new Vector3(0, 0.022, 0));
      axisLabels[i].material.opacity = 0.2 + 0.8 * mag;
    });
    parkedNow = [];
    for (const e of entries) {
      const pa = parkedAxis(e, frame);
      const mesh = pointMeshes.get(e.id)!;
      const lab = pointLabels.get(e.id)!;
      const ring = ringMeshes.get(e.id)!;
      if (pa >= 0) {
        mesh.visible = false;
        lab.visible = false;
        ring.visible = false;
        const p = data.principles[pa];
        parkedNow.push({ id: e.id, principle: p.id, reason: e.parks[pa] ?? 'parked' });
        continue;
      }
      const v = vecOf(e);
      const pos = new Vector3();
      for (let a = 0; a < v.length; a++) pos.add(dispCol(a).multiplyScalar(v[a] * R));
      mesh.visible = true;
      mesh.position.copy(pos);
      lab.visible = true;
      const side = entries.indexOf(e) % 2 ? 1 : -1;
      lab.position.copy(pos).add(new Vector3(0.034 * side, -0.03, 0.01));
      ring.position.copy(pos);
      ring.visible = selected === e.id || (evidence && !!e.alt);
      (ring.material as MeshStandardMaterial).opacity = selected === e.id ? 0.7 : 0.35;
    }
    dirty = false;
  }

  function animateTo(target: number): void {
    if (RM) {
      theta = target;
      dirty = true;
      return;
    }
    tween = { from: theta, to: target, t0: performance.now(), dur: 480 };
  }

  refresh();

  return {
    group,
    tick() {
      if (tween) {
        const u = Math.min(1, (performance.now() - tween.t0) / tween.dur);
        const e = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
        theta = tween.from + (tween.to - tween.from) * e;
        if (u >= 1) tween = null;
        dirty = true;
      }
      if (dirty) refresh();
    },
    setMode(m: WheelMode) {
      mode = m;
      dirty = true;
    },
    setTheta(t: number) {
      tween = null;
      theta = Math.max(-360, Math.min(360, t));
      dirty = true;
    },
    nudge(d: number) {
      tween = null;
      theta = Math.max(-360, Math.min(360, theta + d));
      dirty = true;
    },
    click(d: number) {
      animateTo(Math.round(theta) + d);
    },
    snap() {
      animateTo(Math.round(theta));
    },
    setSoft(b: boolean) {
      soft = b;
      void soft;
    },
    setEvidence(b: boolean) {
      evidence = b;
      dirty = true;
    },
    setSelected(id: string | null) {
      selected = id;
      dirty = true;
    },
    hud(): WheelHud {
      return {
        theta,
        nearest: Math.round(theta),
        legibility: isIdentity3() ? legibility(frame) : displayLegibility(),
        mode,
        oriented: !isIdentity3(),
        parked: parkedNow,
        axes: [0, 1, 2].map((r) => {
          const i = frame[r].findIndex((v) => Math.abs(v) > 0.98);
          return i < 0 ? null : i;
        }),
      };
    },
    dragRotate(dx: number, dy: number) {
      L = mul3(rotY3(dx * 0.006), mul3(rotX3(dy * 0.006), L));
      dirty = true;
    },
    resetOrientation() {
      L = [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1],
      ];
      dirty = true;
    },
    pickables: () => [...pointMeshes.values()].filter((m) => m.visible),
    handlePick(obj: Object3D) {
      const ref = (obj.userData as { ref: string }).ref;
      selected = ref;
      dirty = true;
      return { ref };
    },
  };
}

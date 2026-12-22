/* VI05 on the stage: two curves fixed on the left, one observation in the
   middle, their values on the right. Changing the observation moves only the
   values. Solid and dashed lines tell the curves apart without colour. */
import {
  BoxGeometry,
  BufferGeometry,
  EdgesGeometry,
  Group,
  Line,
  LineBasicMaterial,
  LineDashedMaterial,
  LineSegments,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  SphereGeometry,
  TorusGeometry,
  Vector3,
} from 'three';
import type { Observed, ObservationSet } from '@atlas/core';
import { clearGroup, pathLabel } from './crossing-layer';

/** SN02 speaks of an isomorphism over a field, SN12 of one shared value. */
export function outcome(o: Observed): string {
  if (o.same === null) return 'nothing to compare';
  if (o.observation.notion === 'SN02') return o.same ? 'isomorphic' : 'not isomorphic';
  return o.same ? 'the same value' : 'different values';
}

const ROW = [0.13, -0.13];
export const COLOR = [0xe8b25a, 0x5fc9c0];
export const INK = ['#f3d9a0', '#a9ece6'];
const SRC_X = -0.5;
const OUT_X = 0.42;

export interface ComparisonBoard {
  group: Group;
  show(o: Observed): void;
  tick(): void;
  pickables(): Object3D[];
  /** Where sources and value tokens rest, for tests and for the headset check. */
  layout(): { sources: number[][]; outputs: number[][]; moving: boolean };
}

export function createComparisonBoard(set: ObservationSet, reducedMotion: () => boolean): ComparisonBoard {
  const group = new Group();
  const fixed = new Group();
  const middle = new Group();
  const rail = new Group();
  group.add(fixed, middle, rail);
  const chips: Mesh[] = [];
  const sources: Vector3[] = [];

  set.examples.forEach((e, i) => {
    const at = new Vector3(SRC_X, ROW[i], 0);
    sources.push(at);
    const card = new Mesh(new BoxGeometry(0.27, 0.115, 0.012), new MeshStandardMaterial({ color: 0x1c2330 }));
    card.position.copy(at);
    const edges = new EdgesGeometry(new BoxGeometry(0.27, 0.115, 0.014));
    const frame = new LineSegments(edges, i === 0 ? new LineBasicMaterial({ color: COLOR[i] }) : new LineDashedMaterial({ color: COLOR[i], dashSize: 0.016, gapSize: 0.01 }));
    frame.computeLineDistances();
    card.add(frame);
    const name = pathLabel(e.name, 0.05, INK[i]);
    name.position.set(0, 0.024, 0.02);
    const eq = pathLabel(e.equation, 0.036, '#e8eaf0');
    eq.position.set(0, -0.024, 0.02);
    card.add(name, eq);
    fixed.add(card);
  });
  const head = (text: string, x: number) => {
    const sp = pathLabel(text, 0.03, '#98a2b3');
    sp.position.set(x, 0.24, 0);
    fixed.add(sp);
  };
  head('two curves over ℚ', SRC_X);
  head('what it shows', OUT_X + 0.06);

  /* Tokens persist, so a change of observation is seen as movement. */
  const tokens = set.examples.map((_, i) => {
    const mesh = i === 0
      ? new Mesh(new SphereGeometry(0.02, 20, 14), new MeshStandardMaterial({ color: COLOR[i] }))
      : new Mesh(new TorusGeometry(0.032, 0.005, 10, 36), new MeshStandardMaterial({ color: COLOR[i] }));
    const line = new Line(new BufferGeometry(), i === 0 ? new LineBasicMaterial({ color: COLOR[i] }) : new LineDashedMaterial({ color: COLOR[i], dashSize: 0.018, gapSize: 0.012 }));
    mesh.position.set(OUT_X, ROW[i], 0);
    group.add(mesh, line);
    return { mesh, line, target: mesh.position.clone(), missing: false };
  });

  set.observations.forEach((o, i) => {
    const w = 0.19;
    const chip = new Mesh(new BoxGeometry(w - 0.012, 0.05, 0.01), new MeshStandardMaterial({ color: 0x20273a }));
    chip.position.set((i - (set.observations.length - 1) / 2) * w, -0.33, 0);
    chip.userData.observe = o.id;
    const sp = pathLabel(o.short, 0.029, '#e8eaf0');
    sp.position.z = 0.02;
    chip.add(sp);
    rail.add(chip);
    chips.push(chip);
  });

  const drawLine = (i: number) => {
    const t = tokens[i];
    const a = new Vector3(SRC_X + 0.135, ROW[i], 0);
    /* Level through the working area, then to the value. */
    const b = new Vector3(Math.min(0.17, t.mesh.position.x), ROW[i], 0);
    t.line.geometry.setFromPoints([a, b, t.mesh.position]);
    if (i === 1) t.line.computeLineDistances();
  };
  let values: Object3D[] = [];
  let moving = false;

  return {
    group,
    show(o) {
      clearGroup(middle);
      values = [];
      const put = (text: string, h: number, color: string, x: number, y: number) => {
        const sp = pathLabel(text, h, color);
        sp.position.set(x, y, 0.03);
        middle.add(sp);
        return sp;
      };
      put(o.observation.label, 0.055, '#ffffff', -0.02, 0.33);
      put(outcome(o), 0.04, o.same === null ? '#98a2b3' : o.same ? '#8fb3ff' : '#e0c56e', OUT_X + 0.06, -0.235);
      o.rows.forEach((r, i) => {
        const t = tokens[set.examples.findIndex((e) => e.id === r.example.id)];
        const row = tokens.indexOf(t);
        t.missing = r.output.key === null;
        t.target.set(t.missing ? 0.13 : OUT_X, o.same ? 0 : ROW[row], 0);
        const m = t.mesh.material as MeshStandardMaterial;
        m.wireframe = t.missing;
        m.transparent = t.missing;
        m.opacity = t.missing ? 0.45 : 1;
        if (o.same && i > 0) return;
        const text = t.missing ? r.output.text : o.observation.recipe === 'trace' ? `trace ${r.output.text.split('trace ')[1]}` : r.output.text;
        const sp = put(text, 0.04, t.missing ? '#98a2b3' : o.same ? '#ffffff' : INK[row], 0, o.same ? 0 : ROW[row]);
        sp.position.x = (t.missing ? 0.18 : OUT_X + 0.045) + sp.scale.x / 2;
        values.push(sp);
      });
      /* The actual count: a column of dots over each x, and the point at infinity. */
      const p = o.observation.prime;
      if (p && o.rows.some((r) => r.output.counts)) {
        const step = 0.055;
        const x0 = -0.13 - ((p - 5) * step) / 2;
        for (let x = 0; x < p; x++) put(`x=${x}`, 0.022, '#98a2b3', x0 + x * step, 0.012).position.z = 0;
        put('∞', 0.03, '#98a2b3', x0 + p * step, 0.012).position.z = 0;
        o.rows.forEach((r) => {
          const row = set.examples.findIndex((e) => e.id === r.example.id);
          const dot = (x: number, k: number) => {
            const m = new Mesh(new SphereGeometry(0.0085, 12, 8), new MeshBasicMaterial({ color: COLOR[row] }));
            m.position.set(x, ROW[row] + 0.03 + k * 0.024, 0);
            middle.add(m);
          };
          r.output.counts!.forEach((n, x) => {
            for (let k = 0; k < n; k++) dot(x0 + x * step, k);
          });
          dot(x0 + p * step, 0);
        });
      }
      for (const c of chips) {
        const on = c.userData.observe === o.observation.id;
        (c.material as MeshStandardMaterial).color.set(on ? 0x3a62b8 : 0x20273a);
      }
      moving = true;
      if (reducedMotion()) for (const t of tokens) t.mesh.position.copy(t.target);
      this.tick();
    },
    tick() {
      if (!moving) return;
      moving = false;
      tokens.forEach((t, i) => {
        if (t.mesh.position.distanceToSquared(t.target) > 1e-8) {
          t.mesh.position.lerp(t.target, 0.14);
          moving = true;
        } else t.mesh.position.copy(t.target);
        drawLine(i);
      });
    },
    pickables: () => chips,
    layout: () => ({
      sources: sources.map((v) => v.toArray()),
      outputs: tokens.map((t) => t.mesh.position.toArray()),
      moving,
    }),
  };
}

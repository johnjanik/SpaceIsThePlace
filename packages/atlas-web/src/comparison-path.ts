/* VI05 in the Route view: the two curves are rails that never meet, and each
   observation is a stop. At a stop both rails drop to their value between
   them: one card when the values agree, two when they differ, a broken line
   when there is none. Every drop leaves a rail, so no stop feeds the next. */
import {
  BoxGeometry,
  BufferGeometry,
  ConeGeometry,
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
  PlaneGeometry,
  Vector3,
} from 'three';
import type { Observation, Observed } from '@atlas/core';
import { clearGroup, pathLabel } from './crossing-layer';
import { COLOR, INK, outcome } from './comparison-board';

const RAIL = [0.17, -0.17];
const APART = [0.056, -0.056];
const SRC_X = -0.62;
const FIRST = -0.4;
const STEP = 0.185;
const CARD = { w: 0.156, h: 0.06 };
const FAR = 0x55637d;

/** What the way down to the value does to a curve. */
function verb(o: Observation): string {
  if (o.recipe === 'trace') return `mod ${o.prime}`;
  if (o.recipe === 'j') return 'take j';
  return o.field === 'Q' ? 'as given' : 'adjoin √2';
}
/** One short value and what it was read from. */
function face(o: Observed, i: number): { title: string; sub?: string } {
  const text = o.rows[i].output.text;
  if (o.rows[i].output.key === null) return { title: 'no value', sub: text };
  if (o.observation.recipe === 'trace') {
    const [points, trace] = text.split(', ');
    return { title: trace, sub: points };
  }
  if (o.observation.notion === 'SN02' && o.same) return { title: 'isomorphic', sub: text.replace('≅ by ', '') };
  return { title: text };
}

export interface StopLayout {
  id: string;
  /** Heights of the value cards drawn: one if shared, two if apart. */
  values: number[];
  /** How far each curve's line gets from its rail to a card; 1 touches it. */
  reach: number[];
  current: boolean;
}
export interface ComparisonPath {
  group: Group;
  show(stops: Observed[], at: string): void;
  pickables(): Object3D[];
  layout(): { rails: number[]; stops: StopLayout[] };
}

/** For one set of observations; its curves are drawn once. */
export function createComparisonPath(): ComparisonPath {
  const group = new Group();
  const rails = new Group();
  const title = new Group();
  group.add(rails, title);
  /* One group per stop, redrawn only when that stop looks different: every label is a texture. */
  const drawn: { group: Group; look: string; plate: Mesh; layout: StopLayout }[] = [];
  let into = rails;

  const line = (i: number, a: Vector3, b: Vector3, color: number) => {
    a.z = b.z = 0.004;
    const l = new Line(
      new BufferGeometry().setFromPoints([a, b]),
      i === 0 ? new LineBasicMaterial({ color }) : new LineDashedMaterial({ color, dashSize: 0.014, gapSize: 0.009 }),
    );
    if (i === 1) l.computeLineDistances();
    into.add(l);
  };
  const text = (s: string, h: number, color: string, x: number, y: number) => {
    const sp = pathLabel(s, h, color);
    sp.position.set(x, y, 0.02);
    into.add(sp);
    return sp;
  };
  const card = (c: { title: string; sub?: string; ink: string; edge: string; ghost?: boolean }, x: number, y: number, w = CARD.w, h = CARD.h) => {
    const m = new Mesh(new BoxGeometry(w, h, 0.006), new MeshBasicMaterial({ color: c.ghost ? 0x11151c : 0x1c2330 }));
    m.position.set(x, y, 0.008);
    const flat = new PlaneGeometry(w, h);
    const frame = new LineSegments(
      new EdgesGeometry(flat),
      c.ghost ? new LineDashedMaterial({ color: c.edge, dashSize: 0.009, gapSize: 0.007 }) : new LineBasicMaterial({ color: c.edge }),
    );
    flat.dispose();
    frame.position.z = 0.004;
    if (c.ghost) frame.computeLineDistances();
    m.add(frame);
    into.add(m);
    text(c.title, h * 0.56, c.ink, x, y + (c.sub ? h * 0.17 : 0));
    if (c.sub) text(c.sub, h * 0.4, '#b4bccb', x, y - h * 0.24);
  };

  function drawStop(o: Observed, x: number, on: boolean, seen: boolean): { plate: Mesh; layout: StopLayout } {
    const plate = new Mesh(new BoxGeometry(STEP - 0.012, 0.56, 0.004), new MeshStandardMaterial({ color: on ? 0x263556 : 0x141a25 }));
    plate.position.set(x, 0, -0.004);
    plate.userData.observe = o.observation.id;
    into.add(plate);
    text(o.observation.short, on ? 0.036 : 0.03, on ? '#ffffff' : seen ? '#e8eaf0' : '#98a2b3', x, 0.235);
    text(outcome(o), on ? 0.024 : 0.022, !seen || o.same === null ? '#98a2b3' : o.same ? '#8fb3ff' : '#e0c56e', x, -0.235);
    const values: number[] = [];
    const reach = o.set.examples.map((e, i) => {
      const r = o.rows.findIndex((q) => q.example.id === e.id);
      const none = o.rows[r].output.key === null;
      const y = o.same ? 0 : APART[i];
      const edge = y + Math.sign(RAIL[i]) * (CARD.h / 2);
      const stop = none ? RAIL[i] + (edge - RAIL[i]) * 0.4 : edge;
      const color = seen ? COLOR[i] : FAR;
      line(i, new Vector3(x, RAIL[i], 0), new Vector3(x, stop, 0), color);
      if (none) line(0, new Vector3(x - 0.012, stop, 0), new Vector3(x + 0.012, stop, 0), color);
      else {
        const tip = new Mesh(new ConeGeometry(0.006, 0.016, 10), new MeshBasicMaterial({ color }));
        tip.position.set(x, stop + Math.sign(RAIL[i]) * 0.009, 0.004);
        if (i === 0) tip.rotation.z = Math.PI;
        into.add(tip);
      }
      if (on && !none) {
        const v = text(verb(o.observation), 0.02, INK[i], x, (RAIL[i] * 2 + edge) / 3);
        v.position.x = x + 0.008 + v.scale.x / 2;
      }
      if (!values.includes(y)) {
        values.push(y);
        card({ ...face(o, r), ink: none || !seen ? '#98a2b3' : o.same ? '#ffffff' : INK[i], edge: on ? '#ffffff' : seen ? '#8a93a5' : '#55637d', ghost: none }, x, y);
      }
      return +((stop - RAIL[i]) / (edge - RAIL[i])).toFixed(3);
    });
    return { plate, layout: { id: o.observation.id, values, reach, current: on } };
  }

  return {
    group,
    show(all, at) {
      const now = all.findIndex((o) => o.observation.id === at);
      const { set } = all[0];
      const end = FIRST + (all.length - 1) * STEP + CARD.w / 2;
      if (!rails.children.length) {
        into = rails;
        set.examples.forEach((e, i) => {
          line(i, new Vector3(SRC_X, RAIL[i], 0), new Vector3(end, RAIL[i], 0), COLOR[i]);
          card({ title: e.name, sub: e.equation, ink: INK[i], edge: INK[i] }, SRC_X, RAIL[i], 0.19, 0.08);
        });
      }
      all.forEach((o, n) => {
        const look = JSON.stringify([Math.sign(n - now), o.rows.map((r) => [r.example.id, r.output.key, r.output.text])]);
        if (drawn[n]?.look === look) return;
        const g = drawn[n]?.group ?? new Group();
        clearGroup(g);
        group.add(g);
        into = g;
        drawn[n] = { group: g, look, ...drawStop(o, FIRST + n * STEP, n === now, n <= now) };
      });
      clearGroup(title);
      into = title;
      text(`${set.label} · step ${now + 1} / ${all.length}`, 0.045, '#98a2b3', (SRC_X + end) / 2, 0.34);
    },
    pickables: () => drawn.map((d) => d.plate),
    layout: () => ({ rails: [...RAIL], stops: drawn.map((d) => d.layout) }),
  };
}

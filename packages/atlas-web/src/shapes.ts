/* What several pictures share: colors, lines as tubes, arrow heads, points,
   rings, text, the bent plane of a curve, and the rail of steps for hands and
   controllers. */
import {
  BoxGeometry,
  BufferAttribute,
  ConeGeometry,
  Curve,
  Group,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Shape,
  SphereGeometry,
  Sprite,
  TorusGeometry,
  TubeGeometry,
  Vector3,
} from 'three';
import type { PlanePoint } from '@atlas/core';
import { pathLabel } from './crossing-layer';

export const AMBER = 0xe8b25a;
export const TEAL = 0x5fc9c0;
export const BLUE = 0x7aa2ff;
export const OFF = 0x5b6472;

export const flat = (color: number, opacity = 1) => new MeshBasicMaterial({ color, transparent: opacity < 1, opacity });
export const tube = (c: Curve<Vector3>, radius: number, color: number, opacity = 1, parts = 40) => new Mesh(new TubeGeometry(c, parts, radius, 8), flat(color, opacity));
export const ball = (radius: number, color: number) => new Mesh(new SphereGeometry(radius, 20, 14), new MeshStandardMaterial({ color, emissive: color, emissiveIntensity: 0.25 }));
export const ring = (radius: number, thick: number, color: number, opacity = 1) => new Mesh(new TorusGeometry(radius, thick, 10, 40), flat(color, opacity));

/** An arrow head on a curve, at the share t of its length. */
export function tip(c: Curve<Vector3>, t: number, size: number, color: number, opacity = 1): Mesh {
  const m = new Mesh(new ConeGeometry(size, size * 2.6, 16), flat(color, opacity));
  m.position.copy(c.getPointAt(t));
  m.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), c.getTangentAt(t).normalize());
  return m;
}

/** A tube with pieces left out: dashes, or the far end of an arrow that breaks off. */
export function cut(curve: Curve<Vector3>, radius: number, keep: (part: number) => boolean, parts = 60, sides = 8): TubeGeometry {
  const g = new TubeGeometry(curve, parts, radius, sides, false);
  const left = Array.from({ length: parts }, (_, i) => i).filter(keep);
  if (left.length === parts) return g;
  const [all, each] = [g.index!.array, sides * 6];
  const some = new Uint16Array(left.length * each);
  left.forEach((part, i) => some.set(all.subarray(part * each, (part + 1) * each), i * each));
  g.setIndex(new BufferAttribute(some, 1));
  return g;
}

/** Makes a thing once for each key. A geometry that clearGroup has freed is uploaded again when it comes back. */
export function once<T>(): (key: string, make: () => T) => T {
  const made = new Map<string, T>();
  return (key, make) => {
    if (!made.has(key)) made.set(key, make());
    return made.get(key)!;
  };
}

/** The labels of a group. After it is cleared, `write` takes a label with the same text from here. */
export type Labels = Map<string, Sprite>;
export const labelsOf = (g: Group): Labels => new Map(g.children.filter((o) => o.userData.label).map((o) => [o.userData.label, o as Sprite]));

/** Text at p. align says which end of it stands there: 1 its left end, -1 its right end, 0 its middle. */
export function write(g: Group, text: string, h: number, color: string, p: Vector3, align = 0, old?: Labels): Sprite {
  const label = [text, h, color].join('|');
  const sp = old?.get(label) ?? pathLabel(text, h, color);
  old?.delete(label); // one sprite stands in one place
  sp.userData.label = label;
  sp.position.copy(p).setX(p.x + (align * sp.scale.x) / 2);
  g.add(sp);
  return sp;
}

/** The plane of a curve, bent so that O, the point at infinity, comes into view at u = 1. */
export function bent([x, y]: PlanePoint): [number, number] {
  return x === Infinity ? [1, 0] : [x / (Math.abs(x) + 2), y / (1 + Math.abs(y) ** (4 / 3))];
}

/** A rectangle with round corners, in metres. */
export function rounded([x0, y0, x1, y1]: [number, number, number, number], radius: number): Shape {
  const k = Math.min(radius, (x1 - x0) / 2, (y1 - y0) / 2);
  const s = new Shape();
  s.moveTo(x0 + k, y0).lineTo(x1 - k, y0).quadraticCurveTo(x1, y0, x1, y0 + k).lineTo(x1, y1 - k).quadraticCurveTo(x1, y1, x1 - k, y1);
  s.lineTo(x0 + k, y1).quadraticCurveTo(x0, y1, x0, y1 - k).lineTo(x0, y0 + k).quadraticCurveTo(x0, y0, x0 + k, y0);
  return s;
}

export const CHIP = 0x20273a;
const CHIP_ON = 0x3a62b8;

export interface Rail {
  group: Group;
  chips: Mesh[];
  /** Light the chip of the step in view. */
  show(stop: string): void;
}

/** The steps of a picture as chips in rows, the same on every step. A row may start with its name. */
export function createRail(rows: { label?: string; stops: { id: string; short: string }[] }[], o: { top: number; line: number; pitch: number; width: number; text: number; left?: number }): Rail {
  const group = new Group();
  const chips = rows.flatMap(({ label, stops }, r) => {
    const y = o.top - r * o.line;
    const first = o.left ?? (-(stops.length - 1) / 2) * o.pitch;
    if (label) {
      const name = pathLabel(label, o.text, '#98a2b3');
      name.position.set(first - o.width / 2 - 0.012 - name.scale.x / 2, y, 0.007);
      group.add(name);
    }
    return stops.map((s, i) => {
      const chip = new Mesh(new BoxGeometry(o.width, 0.046, 0.01), new MeshStandardMaterial({ color: CHIP }));
      chip.position.set(first + i * o.pitch, y, 0);
      chip.userData.observe = s.id;
      const text = pathLabel(s.short, o.text, '#e8eaf0');
      text.position.z = 0.007;
      chip.add(text);
      group.add(chip);
      return chip;
    });
  });
  return {
    group,
    chips,
    show(stop) {
      for (const c of chips) (c.material as MeshStandardMaterial).color.set(c.userData.observe === stop ? CHIP_ON : CHIP);
    },
  };
}

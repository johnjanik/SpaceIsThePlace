/* E05 and E06 are vector spaces, so they get no tile and no floor. Each is a
   plate beside the ruler that shows its field, its structure and who acts on it. */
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
  QuadraticBezierCurve3,
  TorusGeometry,
  Vector3,
} from 'three';
import type { Coefficients } from '@atlas/core';
import { pathLabel, setTileStrength, type Where } from './crossing-layer';

const W = 0.092;
const H = 0.044;

export interface PlateState {
  /** Application whose arc leads here from the selected record, when it may be followed. */
  offer: string | null;
  open: boolean;
  selected: boolean;
  /** A comparison map to draw towards another record, or the reason it is gone. */
  comparison: { symbol: string; to: string | null; removed: string } | null;
}

interface Plate {
  coeff: Coefficients;
  row: number;
  root: Group;
  body: Mesh;
  outline: LineSegments;
  arc: Line;
  map: Line;
  note: Object3D | null;
  noteKey: string;
  state: PlateState | null;
}

export interface Plates {
  group: Group;
  ids(): string[];
  position(id: string): Vector3 | null;
  set(id: string, state: PlateState | null): void;
  update(at: Where, source: string): void;
  /** Plates and offered arcs; userData.recordId or userData.follow says which. */
  pickables(): Object3D[];
}

export function createPlates(spaces: Coefficients[]): Plates {
  const group = new Group();
  const plates = new Map<string, Plate>();

  spaces.forEach((coeff, i) => {
    const root = new Group();
    /* One body to pick; the cells on top say how the space is divided. */
    const body = new Mesh(new BoxGeometry(2 * W + 0.012, H + 0.012, 0.012), new MeshStandardMaterial({ color: 0x232b3a, transparent: true, opacity: 0.95 }));
    body.userData.recordId = coeff.subject;
    root.add(body);
    const cell = (x: number, w: number, solid: boolean, text: string) => {
      const m = solid
        ? new Mesh(new BoxGeometry(w, H, 0.012), new MeshStandardMaterial({ color: 0xe8b25a }))
        : new LineSegments(new EdgesGeometry(new BoxGeometry(w - 0.004, H - 0.004, 0.012)), new LineBasicMaterial({ color: 0xe8b25a }));
      m.position.set(x, 0, 0.01);
      root.add(m);
      const sp = pathLabel(text, 0.024, solid ? '#ffffff' : '#f3d9a0');
      sp.position.set(x, 0, 0.03);
      root.add(sp);
    };
    if (coeff.cells.length) coeff.cells.forEach((c, k) => cell((k - 0.5) * W, W, k === 0, c.label));
    else cell(0, 2 * W, true, 'undivided');
    const title = pathLabel(`${coeff.subject} · ${coeff.symbol} · ${coeff.field}`, 0.032, '#f3d9a0');
    title.position.set(0, 0.048, 0.02);
    root.add(title);
    if (coeff.action) {
      const ring = new Mesh(new TorusGeometry(0.026, 0.0024, 8, 32, 5.2), new MeshBasicMaterial({ color: 0x7fd49c }));
      ring.position.set(W + 0.045, 0, 0.012);
      const tip = new Mesh(new ConeGeometry(0.008, 0.018, 12), new MeshBasicMaterial({ color: 0x7fd49c }));
      tip.position.set(W + 0.045 + 0.026 * Math.cos(5.2), 0.026 * Math.sin(5.2), 0.012);
      tip.rotation.z = 5.2;
      const lab = pathLabel(coeff.action.label, 0.027, '#a6e3bb');
      lab.position.set(0.01, -0.042, 0.02);
      root.add(ring, tip, lab);
    }
    const outline = new LineSegments(new EdgesGeometry(new BoxGeometry(2 * W + 0.024, H + 0.024, 0.02)), new LineBasicMaterial({ color: 0xffffff }));
    outline.userData.keep = true;
    root.add(outline);
    const arc = new Line(new BufferGeometry(), new LineBasicMaterial({ color: 0x7aa2ff }));
    const map = new Line(new BufferGeometry(), new LineDashedMaterial({ color: 0xc9a7ff, dashSize: 0.014, gapSize: 0.01 }));
    root.visible = arc.visible = map.visible = false;
    group.add(root, arc, map);
    plates.set(coeff.subject, { coeff, row: i, root, body, outline, arc, map, note: null, noteKey: '', state: null });
  });

  /* Two rows beside the start. A start that stepped off the ruler needs the lower one. */
  const spot = (p: Plate, base: Vector3) => new Vector3(0.64, base.y + 0.27 - (base.x > 0.4 ? 0 : p.row * 0.14), 0.15);

  return {
    group,
    ids: () => [...plates.keys()],
    position: (id) => {
      const p = plates.get(id);
      return p?.state ? p.root.position : null;
    },
    set(id, next) {
      const p = plates.get(id)!;
      p.state = next;
      p.root.visible = !!next;
      p.outline.visible = !!next?.selected;
      p.arc.visible = !!next?.offer && !next.open;
      p.arc.userData.follow = p.body.userData.follow = next && !next.open ? next.offer : null;
      setTileStrength(p.root, next && !next.open && !next.selected ? 0.75 : 1);
      const cmp = next?.open ? next.comparison : null;
      p.map.visible = !!cmp && !cmp.removed && !!cmp.to;
      const text = cmp ? (cmp.removed ? `comparison gone: needs ${cmp.removed}` : cmp.symbol) : '';
      if (text === p.noteKey) return;
      p.noteKey = text;
      if (p.note) {
        const old = p.note as ReturnType<typeof pathLabel>;
        p.root.remove(old);
        old.material.map?.dispose();
        old.material.dispose();
        p.note = null;
      }
      if (text) {
        p.note = pathLabel(text, 0.027, cmp!.removed ? '#e08a97' : '#dcc8ff');
        p.note.position.set(0, p.coeff.action ? -0.066 : -0.044, 0.02);
        p.root.add(p.note);
      }
    },
    update(at, source) {
      const from = at(source);
      for (const p of plates.values()) {
        if (!p.state) continue;
        p.root.position.copy(spot(p, from));
        const end = p.root.position.clone().add(new Vector3(-W - 0.01, 0, 0));
        if (p.arc.visible) {
          const mid = from.clone().add(end).multiplyScalar(0.5).add(new Vector3(0, 0.07, 0.04));
          p.arc.geometry.setFromPoints(new QuadraticBezierCurve3(from, mid, end).getPoints(24));
          p.arc.geometry.computeBoundingSphere();
        }
        const to = p.map.visible ? at(p.state.comparison!.to!) : null;
        if (to) {
          const mid = end.clone().add(to).multiplyScalar(0.5).add(new Vector3(0, 0.05, 0.05));
          p.map.geometry.setFromPoints(new QuadraticBezierCurve3(end, mid, to).getPoints(32));
          p.map.computeLineDistances();
        }
      }
    },
    pickables: () => [...plates.values()].filter((p) => p.state).flatMap((p) => (p.arc.visible ? [p.body, p.arc] : [p.body])),
  };
}

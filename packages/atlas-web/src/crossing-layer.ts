/* What an open crossing adds to the scaffold: the two-step path with its local
   intermediate, an outline at the focus's other reading, and a caption where the
   start has no floor. Lives in model space, so the desk and the headset share it. */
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
  Object3D,
  OctahedronGeometry,
  QuadraticBezierCurve3,
  Sprite,
  TubeGeometry,
  Vector3,
} from 'three';
import { labelSprite } from './cards';

const PATH = 0x7aa2ff;
const INK = '#cfdcff';

export interface CrossingScene {
  steps: [string, string];
  local: string;
  /** The focus's other value: which floor height, and how to label it. */
  other: { y: number; label: string } | null;
  parkedCaption: string | null;
}

export interface CrossingLayer {
  group: Group;
  show(scene: CrossingScene): void;
  hide(): void;
  /** Follow the tiles; call whenever either end moved. */
  update(from: Vector3, to: Vector3): void;
  active(): boolean;
}

export function createCrossingLayer(): CrossingLayer {
  const group = new Group();
  group.visible = false;
  const tube = new Mesh(new BufferGeometry(), new MeshBasicMaterial({ color: PATH }));
  const tip = new Mesh(new ConeGeometry(0.009, 0.026, 14), new MeshBasicMaterial({ color: PATH }));
  const local = new LineSegments(new EdgesGeometry(new OctahedronGeometry(0.017)), new LineBasicMaterial({ color: PATH }));
  const ghost = new LineSegments(new EdgesGeometry(new BoxGeometry(0.075, 0.03, 0.05)), new LineBasicMaterial({ color: 0xe8b25a, transparent: true, opacity: 0.75 }));
  const link = new Line(new BufferGeometry(), new LineDashedMaterial({ color: 0xe8b25a, dashSize: 0.012, gapSize: 0.01, transparent: true, opacity: 0.6 }));
  group.add(tube, tip, local, ghost, link);
  const labels: Record<string, Sprite | null> = { one: null, two: null, local: null, ghost: null, parked: null };
  let scene: CrossingScene | null = null;

  const setLabel = (key: string, text: string | null, h: number, color = INK) => {
    const old = labels[key];
    if (old) {
      group.remove(old);
      old.material.map?.dispose();
      old.material.dispose();
    }
    labels[key] = null;
    if (text === null) return;
    const sp = labelSprite(text, 40, color, h);
    /* Floors are translucent slabs; path text must not be cut by them. */
    sp.material.depthTest = false;
    sp.renderOrder = 10;
    group.add(sp);
    labels[key] = sp;
  };
  const right = (key: string, at: Vector3, dx = 0.022, dy = 0) => {
    const sp = labels[key];
    if (sp) sp.position.set(at.x + dx + sp.scale.x / 2, at.y + dy, at.z + 0.01);
  };
  const above = (key: string, at: Vector3, dy: number) => {
    const sp = labels[key];
    if (sp) sp.position.set(at.x, at.y + dy, at.z + 0.01);
  };

  return {
    group,
    active: () => group.visible,
    show(next) {
      scene = next;
      setLabel('one', '1 · ' + next.steps[0], 0.031);
      setLabel('two', '2 · ' + next.steps[1], 0.031);
      setLabel('local', next.local, 0.033);
      setLabel('ghost', next.other?.label ?? null, 0.03, '#f3d9a0');
      setLabel('parked', next.parkedCaption, 0.03, '#f3d9a0');
      ghost.visible = link.visible = next.other !== null;
      group.visible = true;
    },
    hide() {
      scene = null;
      group.visible = false;
      for (const k of Object.keys(labels)) setLabel(k, null, 0);
    },
    update(from, to) {
      if (!scene) return;
      const dx = Math.abs(to.x - from.x);
      const dy = Math.abs(to.y - from.y);
      const flat = dx / (dx + dy + 1e-6); // 0 for a vertical path, 1 for a level one
      const start = from.clone();
      const end = to.clone();
      const mid = start.clone().add(end).multiplyScalar(0.5).add(new Vector3(0.21 * (1 - flat), 0.13 * flat, 0.05));
      const curve = new QuadraticBezierCurve3(start, mid, end);
      tube.geometry.dispose();
      tube.geometry = new TubeGeometry(curve, 28, 0.0024, 6);
      const near = curve.getPoint(0.86);
      tip.position.copy(near);
      tip.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), curve.getTangent(0.86).normalize());
      const half = curve.getPoint(0.5);
      local.position.copy(half);
      const q1 = curve.getPoint(0.24);
      const q3 = curve.getPoint(0.74);
      if (flat < 0.5) {
        const low = start.y < end.y ? q1 : q3;
        const high = start.y < end.y ? q3 : q1;
        const lowKey = start.y < end.y ? 'one' : 'two';
        const highKey = start.y < end.y ? 'two' : 'one';
        right('local', half, 0.026);
        right(lowKey, new Vector3(half.x, low.y, low.z), 0.026, -0.012);
        right(highKey, new Vector3(half.x, high.y, high.z), 0.026, 0.012);
      } else {
        above('local', half, 0.036);
        above('one', q1, 0.034);
        above('two', q3, 0.034);
      }
      const cap = labels.parked;
      if (cap) cap.position.set(from.x + 0.04 - cap.scale.x / 2, from.y - 0.036, from.z + 0.01);
      if (scene.other) {
        /* Never draw the outline over the other end's own tile. */
        const taken = Math.abs(from.y - scene.other.y) < 0.03 && Math.abs(from.x - to.x) < 0.09;
        const x = to.x - (taken ? 0.115 : 0);
        ghost.position.set(x, scene.other.y, to.z);
        const lift = Math.sign(to.y - scene.other.y) * 0.015;
        link.geometry.setFromPoints([new Vector3(to.x - 0.0375, to.y - lift, to.z), new Vector3(x - 0.0375, scene.other.y + lift, to.z)]);
        link.computeLineDistances();
        const sp = labels.ghost;
        if (sp) sp.position.set(x - 0.045 - sp.scale.x / 2, scene.other.y, to.z + 0.01);
      }
    },
  };
}

/** Dim or restore a tile together with its label. */
export function setTileStrength(tile: Object3D, strength: number): void {
  tile.traverse((o) => {
    const m = (o as Mesh | Sprite).material as { transparent: boolean; opacity: number } | undefined;
    if (!m || o.userData.keep) return;
    m.transparent = true;
    m.opacity = strength;
  });
}

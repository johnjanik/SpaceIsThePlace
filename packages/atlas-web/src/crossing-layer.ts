/* What an open crossing adds to the scaffold: its arcs with the local terms they
   pass through, an outline at the focus's other reading, and short captions.
   Lives in model space, so the desk and the headset share it. */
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
const BROKEN = 0x5b6472;
const INK = '#cfdcff';

export interface ArcScene {
  from: string;
  to: string;
  labels: string[];
  via: string | null;
  ok: boolean;
  /** Which way a steep arc bows, and where its labels go: 1 right, -1 left. */
  side: 1 | -1;
}

export interface CrossingScene {
  arcs: ArcScene[];
  /** The focus's other value: which floor height, and how to label it. */
  other: { id: string; beside: string; y: number; label: string } | null;
  parked: { id: string; text: string } | null;
  /** How a total splits, written next to its tile. */
  split: { id: string; text: string } | null;
}

export type Where = (id: string) => Vector3;

export interface CrossingLayer {
  group: Group;
  show(scene: CrossingScene): void;
  hide(): void;
  /** Follow the tiles; call whenever an end moved. */
  update(at: Where): void;
  active(): boolean;
}

/** Labels ignore depth: floors are translucent slabs and must not cut them. */
export function pathLabel(text: string, h: number, color = INK): Sprite {
  const sp = labelSprite(text, 40, color, h);
  sp.material.depthTest = false;
  sp.renderOrder = 10;
  return sp;
}

/** Free everything a group holds, then empty it. */
export function clearGroup(g: Group): void {
  g.traverse((o) => {
    if (o === g) return;
    const m = o as Mesh | Sprite;
    /* All sprites share one geometry, owned by three. */
    if (!(o as Sprite).isSprite) m.geometry?.dispose();
    const mat = m.material as (MeshBasicMaterial & { map?: { dispose(): void } | null }) | undefined;
    mat?.map?.dispose();
    mat?.dispose();
  });
  g.clear();
}

interface ArcParts {
  scene: ArcScene;
  tube: Mesh;
  tip: Mesh;
  local: LineSegments | null;
  localLabel: Sprite | null;
  steps: Sprite[];
}

export function createCrossingLayer(): CrossingLayer {
  const group = new Group();
  group.visible = false;
  let scene: CrossingScene | null = null;
  let arcs: ArcParts[] = [];
  let ghost: LineSegments | null = null;
  let link: Line | null = null;
  let captions: Record<'ghost' | 'parked' | 'split', Sprite | null> = { ghost: null, parked: null, split: null };

  const add = <T extends Object3D>(o: T): T => {
    group.add(o);
    return o;
  };
  const beside = (sp: Sprite, at: Vector3, side: number, dy = 0) => sp.position.set(at.x + side * (0.026 + sp.scale.x / 2), at.y + dy, at.z + 0.01);
  const above = (sp: Sprite, at: Vector3, dy: number) => sp.position.set(at.x, at.y + dy, at.z + 0.01);

  function drawArc(a: ArcParts, at: Where): void {
    const { side, via } = a.scene;
    const start = at(a.scene.from).clone();
    const end = at(a.scene.to).clone();
    const dx = Math.abs(end.x - start.x);
    const dy = Math.abs(end.y - start.y);
    const flat = dx / (dx + dy + 1e-6); // 0 for a vertical arc, 1 for a level one
    const mid = start.clone().add(end).multiplyScalar(0.5).add(new Vector3(side * 0.21 * (1 - flat), 0.13 * flat, 0.05));
    const curve = new QuadraticBezierCurve3(start, mid, end);
    a.tube.geometry.dispose();
    a.tube.geometry = new TubeGeometry(curve, 28, 0.0024, 6);
    a.tip.position.copy(curve.getPoint(0.86));
    a.tip.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), curve.getTangent(0.86).normalize());
    const half = curve.getPoint(0.5);
    a.local?.position.copy(half);
    const steep = flat < 0.5;
    const rising = start.y < end.y;
    if (a.localLabel) {
      if (steep) beside(a.localLabel, half, side);
      else above(a.localLabel, half, 0.036);
    }
    if (a.steps.length === 1) {
      if (steep) beside(a.steps[0], half, side);
      else above(a.steps[0], half, 0.034);
      return;
    }
    const [q1, q3] = [curve.getPoint(0.24), curve.getPoint(0.74)];
    a.steps.forEach((sp, i) => {
      const q = i === 0 ? q1 : q3;
      if (!steep) return above(sp, q, 0.034);
      const low = (i === 0) === rising;
      beside(sp, new Vector3(half.x, q.y, q.z), side, (low ? -1 : 1) * (via ? 0.012 : 0));
    });
  }

  return {
    group,
    active: () => group.visible,
    show(next) {
      clearGroup(group);
      scene = next;
      ghost = link = null;
      arcs = next.arcs.map((s) => {
        const color = s.ok ? PATH : BROKEN;
        const mat = () => new MeshBasicMaterial({ color, transparent: !s.ok, opacity: s.ok ? 1 : 0.6 });
        const ink = s.ok ? INK : '#98a2b3';
        return {
          scene: s,
          tube: add(new Mesh(new BufferGeometry(), mat())),
          tip: add(new Mesh(new ConeGeometry(0.009, 0.026, 14), mat())),
          local: s.via ? add(new LineSegments(new EdgesGeometry(new OctahedronGeometry(0.017)), new LineBasicMaterial({ color }))) : null,
          localLabel: s.via ? add(pathLabel(s.via, 0.033, ink)) : null,
          steps: s.labels.map((t) => add(pathLabel(t, 0.031, ink))),
        };
      });
      const amber = '#f3d9a0';
      captions = {
        ghost: next.other ? add(pathLabel(next.other.label, 0.03, amber)) : null,
        parked: next.parked ? add(pathLabel(next.parked.text, 0.03, amber)) : null,
        split: next.split ? add(pathLabel(next.split.text, 0.03, amber)) : null,
      };
      if (next.other) {
        ghost = add(new LineSegments(new EdgesGeometry(new BoxGeometry(0.075, 0.03, 0.05)), new LineBasicMaterial({ color: 0xe8b25a, transparent: true, opacity: 0.75 })));
        link = add(new Line(new BufferGeometry(), new LineDashedMaterial({ color: 0xe8b25a, dashSize: 0.012, gapSize: 0.01, transparent: true, opacity: 0.6 })));
      }
      group.visible = true;
    },
    hide() {
      scene = null;
      arcs = [];
      ghost = link = null;
      captions = { ghost: null, parked: null, split: null };
      clearGroup(group);
      group.visible = false;
    },
    update(at) {
      if (!scene) return;
      for (const a of arcs) drawArc(a, at);
      if (captions.parked) {
        const p = at(scene.parked!.id);
        captions.parked.position.set(p.x + 0.04 - captions.parked.scale.x / 2, p.y - 0.036, p.z + 0.01);
      }
      if (captions.split) {
        const p = at(scene.split!.id);
        captions.split.position.set(p.x + 0.05 + captions.split.scale.x / 2, p.y + 0.012, p.z + 0.03);
      }
      if (scene.other && ghost && link) {
        const to = at(scene.other.id);
        const from = at(scene.other.beside);
        /* Never draw the outline over the other end's own tile. */
        const taken = Math.abs(from.y - scene.other.y) < 0.03 && Math.abs(from.x - to.x) < 0.09;
        const x = to.x - (taken ? 0.115 : 0);
        ghost.position.set(x, scene.other.y, to.z);
        const lift = Math.sign(to.y - scene.other.y) * 0.015;
        link.geometry.setFromPoints([new Vector3(to.x - 0.0375, to.y - lift, to.z), new Vector3(x - 0.0375, scene.other.y + lift, to.z)]);
        link.computeLineDistances();
        captions.ghost!.position.set(x - 0.045 - captions.ghost!.scale.x / 2, scene.other.y, to.z + 0.01);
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

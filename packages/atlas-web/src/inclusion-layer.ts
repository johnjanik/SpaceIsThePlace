/* VI01 on the stage: the curve with its origin on the left, the classes of the
   bare curve on the right. Three kinds of arrow tell three relations apart: a
   dotted line for membership, a thick double arrow for forgetting the origin
   (from E01 to its curve here, from class to class in the order), a thin
   arrow with a hook for an inclusion. A step along an inclusion moves nothing.
   Only the frame around the same dot grows. */
import {
  BoxGeometry,
  BufferGeometry,
  CatmullRomCurve3,
  ConeGeometry,
  Curve,
  ExtrudeGeometry,
  Group,
  Line,
  LineBasicMaterial,
  LineDashedMaterial,
  LineLoop,
  LineSegments,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  PlaneGeometry,
  QuadraticBezierCurve3,
  Shape,
  SphereGeometry,
  Sprite,
  TorusGeometry,
  TubeGeometry,
  Vector3,
} from 'three';
import { arrowKind, className, realPieces, type InclusionSet, type InclusionView, type PlanePoint } from '@atlas/core';
import { nodeCardTexture } from './cards';
import { clearGroup, pathLabel } from './crossing-layer';

const MM = 0.001;
const AMBER = 0xe8b25a;
const TEAL = 0x5fc9c0;
const BLUE = 0x7aa2ff;
const OFF = 0x5b6472;
const TRAVEL = 700; // milliseconds
/** Terraces from the universe inwards. */
const FILL = [0x1a2438, 0x22324f, 0x2b426b, 0x385a8f];
const LIFT = 0.02;

type Rect = [number, number, number, number];

export interface InclusionLayer {
  group: Group;
  show(v: InclusionView): void;
  tick(): void;
  pickables(): Object3D[];
  /** What is drawn, read back for tests. */
  layout(): {
    picture: string; frame: number[] | null; origin: boolean; open: boolean; moving: boolean; notes: string[];
    regions: { id: string; solid: boolean }[]; arrows: { over: string; look: string; lit: boolean; ok: boolean }[]; examples: string[]; lines: number;
    points: Record<string, number[]>;
  };
}

/* ---------------- small shapes ---------------- */

const at = (x: number, y: number, z = 0) => new Vector3(x * MM, y * MM, z);
const mixed = (a: Rect, b: Rect, t: number) => a.map((v, i) => v + (b[i] - v) * t) as Rect;
const common = (a: Rect, b: Rect): Rect => [Math.max(a[0], b[0]), Math.max(a[1], b[1]), Math.min(a[2], b[2]), Math.min(a[3], b[3])];

function rounded(r: Rect, radius: number): Shape {
  const [x0, y0, x1, y1] = r.map((v) => v * MM);
  const k = Math.min(radius, (x1 - x0) / 2, (y1 - y0) / 2);
  const s = new Shape();
  s.moveTo(x0 + k, y0).lineTo(x1 - k, y0).quadraticCurveTo(x1, y0, x1, y0 + k).lineTo(x1, y1 - k).quadraticCurveTo(x1, y1, x1 - k, y1);
  s.lineTo(x0 + k, y1).quadraticCurveTo(x0, y1, x0, y1 - k).lineTo(x0, y0 + k).quadraticCurveTo(x0, y0, x0 + k, y0);
  return s;
}
function border(r: Rect, z: number, color: number, solid: boolean): LineLoop {
  const g = new BufferGeometry().setFromPoints(rounded(r, 0.022).getPoints(6).map((p) => new Vector3(p.x, p.y, z)));
  const l = new LineLoop(g, solid ? new LineBasicMaterial({ color }) : new LineDashedMaterial({ color, dashSize: 0.013, gapSize: 0.01 }));
  l.computeLineDistances();
  return l;
}
const flat = (color: number, opacity = 1) => new MeshBasicMaterial({ color, transparent: opacity < 1, opacity });
const tube = (c: Curve<Vector3>, radius: number, color: number, opacity = 1, parts = 40) => new Mesh(new TubeGeometry(c, parts, radius, 8), flat(color, opacity));
function tip(c: Curve<Vector3>, t: number, size: number, color: number, opacity = 1): Mesh {
  const m = new Mesh(new ConeGeometry(size, size * 2.6, 16), flat(color, opacity));
  m.position.copy(c.getPointAt(t));
  m.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), c.getTangentAt(t).normalize());
  return m;
}
const ball = (radius: number, color: number) => new Mesh(new SphereGeometry(radius, 20, 14), new MeshStandardMaterial({ color, emissive: color, emissiveIntensity: 0.25 }));
const ring = (radius: number, thick: number, color: number, opacity = 1) => new Mesh(new TorusGeometry(radius, thick, 10, 40), flat(color, opacity));

/* ---------------- the worked curve ---------------- */

/** The plane, bent so that the point at infinity comes into view: O stands at the right end of the branch. */
function bend([x, y]: PlanePoint): Vector3 {
  const u = x === Infinity ? 1 : x / (Math.abs(x) + 2);
  const v = x === Infinity ? 0 : y / (1 + Math.abs(y) ** (4 / 3));
  return new Vector3(u * 0.85 - 0.283, v * 0.45, 0);
}

/* ---------------- the layer ---------------- */

export function createInclusionLayer(set: InclusionSet, reducedMotion: () => boolean): InclusionLayer {
  const group = new Group();
  const pictures = { regions: new Group(), curve: new Group(), order: new Group() };
  const head = new Group();
  const rail = new Group();
  group.add(pictures.regions, pictures.curve, pictures.order, head, rail);
  const boxes = set.layout.regions;
  const spots = set.layout.examples;
  const forget = set.links.find((l) => arrowKind(l) === 'forget')!;
  const member = set.links.find((l) => arrowKind(l) === 'member' && l.from === set.anchor)!;
  const chain = set.links.filter((l) => arrowKind(l) === 'inside');
  const nest = [...chain.map((l) => l.from), set.universe].reverse();
  const depth = (id: string) => (nest.includes(id) ? nest.indexOf(id) : nest.length - 0.8) * LIFT;
  const stopOf = (over: string) => set.stops.find((s) => s.links?.includes(over))!.id;
  const overlapStop = (k: string) => set.stops.find((s) => s.overlap && set.overlaps.find((o) => o.id === s.overlap)!.second === k)?.id;

  /* One rail of steps for hands and controllers, the same on every picture. It also keeps the framing still. */
  const chips = set.stops.map((s, i) => {
    const chip = new Mesh(new BoxGeometry(0.222, 0.046, 0.01), new MeshStandardMaterial({ color: 0x20273a }));
    const row = Math.ceil(set.stops.length / 2);
    chip.position.set(((i % row) - (row - 1) / 2) * 0.234, i < row ? -0.372 : -0.428, 0);
    chip.userData.observe = s.id;
    const text = pathLabel(s.short, 0.028, '#e8eaf0');
    text.position.z = 0.007;
    chip.add(text);
    rail.add(chip);
    return chip;
  });
  /* The regions are the widest picture. A hidden bar spans them on every step, so all steps are framed alike. */
  const [left, right] = [Math.min(...Object.values(boxes).map((r) => r[0])) - 5, Math.max(...Object.values(boxes).map((r) => r[2])) + 5];
  const span = new Mesh(new BoxGeometry((right - left) * MM, 0.001, 0.001), new MeshBasicMaterial({ visible: false }));
  span.position.set(((left + right) / 2) * MM, -0.4, 0);
  rail.add(span);
  const picks: Object3D[] = [...chips];
  /* The origin has a switch of its own. Its text says what is, and a click changes it. */
  const lever = new Mesh(new BoxGeometry(0.21, 0.046, 0.01), new MeshStandardMaterial({ color: 0x20273a }));
  lever.position.set(-0.545, 0.345, 0);
  const leverText = { kept: pathLabel('O is marked', 0.028, '#ffffff'), gone: pathLabel('O is forgotten', 0.028, '#c9d4ea') };
  for (const sp of Object.values(leverText)) {
    sp.position.z = 0.007;
    lever.add(sp);
  }
  rail.add(lever);
  lever.userData.origin = true;
  picks.push(lever);
  const hit = <T extends Object3D>(o: T, stop: string | undefined): T => {
    if (stop) {
      o.userData.observe = stop;
      picks.push(o);
    }
    return o;
  };

  /* ---- regions ---- */
  const slab = (id: string, color: number, opacity: number) => {
    const m = new Mesh(new ExtrudeGeometry(rounded(boxes[id], 0.022), { depth: 0.012, bevelEnabled: false, curveSegments: 6 }), new MeshStandardMaterial({ color, transparent: opacity < 1, opacity }));
    m.position.z = depth(id) - 0.012;
    return m;
  };
  nest.forEach((id, i) => pictures.regions.add(slab(id, FILL[Math.min(i, FILL.length - 1)], 1)));
  {
    const plate = new Mesh(new ExtrudeGeometry(rounded(boxes[member.to], 0.006), { depth: 0.012, bevelEnabled: false }), new MeshStandardMaterial({ color: 0x2a2433 }));
    plate.position.z = -0.012;
    pictures.regions.add(hit(plate, stopOf(member.over)));
  }
  /* The tile stands low on its plate, so that the dotted line up to the name of the class has room. */
  const tileAt = at((boxes[member.to][0] + boxes[member.to][2]) / 2, boxes[member.to][1] + 88, 0.03);
  const tile = new Mesh(new BoxGeometry(0.075, 0.03, 0.05), new MeshStandardMaterial({ color: AMBER, transparent: true }));
  tile.position.copy(tileAt);
  pictures.regions.add(hit(tile, stopOf(member.over)));
  const origin = new Group();
  const originParts = [ball(0.0075, 0xffffff), ring(0.0135, 0.0018, 0xffffff)];
  origin.add(...originParts);
  const originRest = tileAt.clone().add(new Vector3(0.026, 0.0215, 0.03));
  origin.position.copy(originRest);
  pictures.regions.add(origin);
  const dots = new Map<string, Mesh>();
  for (const [id, [x, y]] of Object.entries(spots)) {
    const own = id === set.worked.example;
    const m = ball(own ? 0.0125 : 0.009, own ? AMBER : 0xd6dcea);
    const home = Object.keys(boxes).filter((k) => set.examples.find((e) => e.id === id)!.in[k]).map(depth);
    m.position.copy(at(x, y, Math.max(...home) + 0.012));
    /* Said once at birth: a compiled material takes no notice of a later change. */
    if (own) (m.material as MeshStandardMaterial).transparent = true;
    const name = pathLabel(set.examples.find((e) => e.id === id)!.label, 0.032, own ? '#f3d9a0' : '#e8eaf0');
    /* In the lowest band the names stand beside their points, clear of the borders. */
    if (y < -100) name.position.set(0.012 + name.scale.x / 2, 0, 0.004);
    else name.position.set(0, -0.03, 0.004);
    m.add(name);
    dots.set(id, m);
    const control = chain.find((l) => l.outside === id);
    pictures.regions.add(hit(m, own ? set.stops.find((s) => s.picture === 'curve' && s.origin === 'gone')?.id : control ? stopOf(control.over) : id === set.functor.misses ? stopOf(forget.over) : set.stops.find((s) => s.overlap && set.overlaps.some((o) => o.id === s.overlap && [o.secondOnly, o.neither].includes(id)))?.id));
  }
  const dynamic = new Group(); // borders, arrows and labels, which depend on the claims
  pictures.regions.add(dynamic);
  /* The frame around what the current step says about the object. */
  const frame = new Group();
  const sides = [0, 1, 2, 3].map(() => new Mesh(new BoxGeometry(1, 1, 0.004), flat(0xffffff)));
  frame.add(...sides);
  pictures.regions.add(frame);
  const setFrame = (r: Rect, z: number) => {
    const [x0, y0, x1, y1] = r.map((v) => v * MM);
    const w = 0.0034;
    sides.forEach((m, i) => {
      const level = i < 2;
      m.scale.set(level ? x1 - x0 + w : w, level ? w : y1 - y0 + w, 1);
      m.position.set(level ? (x0 + x1) / 2 : i === 2 ? x0 : x1, level ? (i === 0 ? y0 : y1) : (y0 + y1) / 2, z + 0.003);
    });
  };
  const forgetCurve = new QuadraticBezierCurve3(
    tileAt.clone().add(new Vector3(0.046, 0, 0)),
    tileAt.clone().add(dots.get(set.worked.example)!.position).multiplyScalar(0.5).add(new Vector3(-0.02, 0.008, 0.13)),
    dots.get(set.worked.example)!.position.clone().add(new Vector3(-0.024, 0.004, 0.004)),
  );
  const traveller = ball(0.0125, AMBER);
  pictures.regions.add(traveller);

  /* ---- the curve ---- */
  const marks = Object.fromEntries(set.worked.points.map((p): [string, PlanePoint] => [p, p === 'O' ? [Infinity, Infinity] : (p.replace(/[()]/g, '').replace(/−/g, '-').split(', ').map(Number) as PlanePoint)]));
  const spot = (p: string) => bend(marks[p]);
  const [oval, branch] = realPieces(set.worked.a);
  for (const piece of [oval, branch]) pictures.curve.add(tube(new CatmullRomCurve3(piece.map(bend), true), 0.0032, 0x9fb4dc, 1, 240));
  {
    const axis = new Line(new BufferGeometry().setFromPoints([new Vector3(-0.63, 0, 0), new Vector3(0.63, 0, 0)]), new LineDashedMaterial({ color: 0x3b4558, dashSize: 0.012, gapSize: 0.012 }));
    axis.computeLineDistances();
    pictures.curve.add(axis);
  }
  for (const p of set.worked.points) {
    const m = ball(0.0125, AMBER);
    m.position.copy(spot(p));
    const text = pathLabel(p, 0.036, '#f3d9a0');
    if (p === 'O') text.position.set(0.045, 0, 0.01);
    else text.position.set(p === '(0, 0)' ? 0.066 : -0.066, p === '(0, 0)' ? -0.032 : 0, 0.01);
    m.add(text);
    pictures.curve.add(m);
  }
  const marker = ring(0.024, 0.0028, 0xffffff);
  pictures.curve.add(marker);
  const maps = new Group();
  pictures.curve.add(maps);

  /* ---- the order ---- */
  const orderGroup = pictures.order;
  let orderBuilt = false;
  const cardAt = new Map<string, Vector3>();
  function buildOrder(v: InclusionView): void {
    orderBuilt = true;
    const levels = Math.max(...v.order.nodes.map((n) => n.level));
    const card = (title: string, p: Vector3, stop: string | undefined, stroke: string, fill: string) => {
      const m = new Mesh(new PlaneGeometry(0.25, 0.078), new MeshBasicMaterial({ map: nodeCardTexture({ title, shape: 'rect', stroke, fill, wPx: 460, hPx: 144 }), transparent: true }));
      m.position.copy(p);
      orderGroup.add(hit(m, stop));
    };
    for (const n of v.order.nodes) {
      const row = v.order.nodes.filter((m) => m.level === n.level);
      cardAt.set(n.id, new Vector3(0.2 + (row.indexOf(n) - (row.length - 1) / 2) * 0.38, 0.265 - (n.level / levels) * 0.55, 0));
    }
    for (const n of v.order.nodes) {
      const up = chain.find((l) => l.to === n.id);
      const over = set.stops.find((s) => s.overlap === n.id)?.id ?? overlapStop(n.id);
      card(n.label, cardAt.get(n.id)!, over ?? (up ? stopOf(up.over) : stopOf(forget.over)), '#6f86b5', '#1c2638');
    }
    const p = new Vector3(-0.5, cardAt.get(forget.to)!.y, 0);
    cardAt.set(forget.from, p);
    card(className(set, forget.from), p, stopOf(member.over), '#a58fd0', '#2a2433');
  }

  let arrows: { over: string; look: string; lit: boolean; ok: boolean }[] = [];
  let regions: { id: string; solid: boolean }[] = [];
  let notes: string[] = [];
  let lines = 0;
  let current: InclusionView | null = null;
  let from: { rect: Rect; z: number } | null = null;
  let to: { rect: Rect; z: number } | null = null;
  let since = 0;
  let moving = false;

  const say = (g: Group, text: string, h: number, color: string, p: Vector3, align = 0): Sprite => {
    const sp = pathLabel(text, h, color);
    sp.position.copy(p).setX(p.x + (align * sp.scale.x) / 2);
    g.add(sp);
    notes.push(text);
    return sp;
  };

  function drawForget(g: Group, c: Curve<Vector3>, ok: boolean, lit: boolean): void {
    const color = ok ? BLUE : OFF;
    const strength = lit ? 1 : 0.45;
    const end = ok ? 0.93 : 0.4;
    for (const s of [-1, 1]) {
      const pts = Array.from({ length: 25 }, (_, i) => c.getPointAt((i / 24) * end).add(new Vector3(0, s * 0.0055, 0)));
      g.add(tube(new CatmullRomCurve3(pts), 0.0022, color, strength));
    }
    if (ok) g.add(tip(c, 0.955, 0.0135, color, strength));
  }
  /** ⊂ as an arrow with a hook at its tail, across one boundary. */
  function drawInside(g: Group, x: number, y: number, z: number, ok: boolean, lit: boolean): void {
    const color = ok ? 0xc9d4ea : OFF;
    const strength = lit ? 1 : 0.45;
    const L = 0.032;
    const line = [new Vector3(-L * 0.75, 0.013, 0), new Vector3(-L - 0.004, 0.0065, 0), new Vector3(-L * 0.75, 0, 0), ...Array.from({ length: 5 }, (_, i) => new Vector3(-L * 0.5 + (i / 4) * L * (ok ? 1.3 : 0.7), 0, 0))];
    const c = new CatmullRomCurve3(line.map((p) => p.add(new Vector3(x, y, z))));
    g.add(tube(c, 0.0017, color, strength));
    if (ok) g.add(tip(c, 1, 0.007, color, strength));
  }

  function showRegions(v: InclusionView): void {
    clearGroup(dynamic);
    const kept = v.stop.origin === 'kept';
    const over = v.overlap;
    regions = v.regions.map((r) => ({ id: r.id, solid: r.verdict.ok || r.id === set.universe }));
    for (const r of regions) {
      dynamic.add(border(boxes[r.id], depth(r.id) + 0.0015, r.solid ? 0x7f95c4 : OFF, r.solid));
      const b = boxes[r.id];
      say(dynamic, className(set, r.id), 0.031, r.solid ? '#c9d4ea' : '#98a2b3', at(b[0] + 14, b[3] - 25, depth(r.id) + 0.006), 1);
    }
    /* The pairs live elsewhere: a sharp double border, and no terrace of the universe touches it. */
    const p = boxes[member.to];
    for (const k of [0, 7]) {
      const [x0, y0, x1, y1] = [p[0] + k, p[1] + k, p[2] - k, p[3] - k];
      dynamic.add(new LineLoop(new BufferGeometry().setFromPoints([at(x0, y0, 0.002), at(x1, y0, 0.002), at(x1, y1, 0.002), at(x0, y1, 0.002)]), new LineBasicMaterial({ color: 0xa58fd0 })));
    }
    say(dynamic, className(set, member.to), 0.031, '#d5c8f0', at((p[0] + p[2]) / 2, p[3] - 32, 0.012));
    say(dynamic, set.anchor, 0.034, '#f3d9a0', tileAt.clone().add(new Vector3(0, -0.036, 0.03)));
    const mark = say(dynamic, 'O', 0.028, '#ffffff', originRest.clone().add(new Vector3(0.027, 0.006, 0)));
    /* What was forgotten stays behind on the left, faintly. */
    for (const m of [...originParts, mark]) {
      const look = m.material as MeshBasicMaterial;
      look.transparent = true;
      look.opacity = kept ? 1 : 0.35;
    }
    say(dynamic, 'white frame: the class of this step · dotted: is one of · double: forgets the origin · hooked: lies inside · sizes and distances mean nothing', 0.024, '#98a2b3', new Vector3(0, -0.334, 0));

    arrows = [];
    const quiet = !!over;
    const functor = v.links.find((l) => l.arrow === 'forget')!;
    for (const l of v.links) {
      const lit = l.verdict.ok && !!v.stop.links?.includes(l.over);
      if (l.arrow === 'member') {
        /* From the object to the name of its class: the pair on the left, its curve on the right. */
        const pair = l.from === set.anchor;
        if (quiet && !pair) continue;
        const b = boxes[l.to];
        const [a, c] = pair
          ? [tileAt.clone().add(new Vector3(-0.028, 0.015, 0.026)), at((p[0] + p[2]) / 2 - 14, p[3] - 48, 0.012)]
          : [dots.get(set.worked.example)!.position.clone().add(new Vector3(-0.009, 0.013, 0)), at(b[0] + 100, b[3] - 30, depth(l.to) + 0.006)];
        const line = new Line(new BufferGeometry().setFromPoints([a, c]), new LineDashedMaterial({ color: l.verdict.ok ? 0xd5c8f0 : OFF, dashSize: 0.004, gapSize: 0.005 }));
        line.computeLineDistances();
        dynamic.add(line);
        /* The open side of the sign faces the name of the class above it. Beside the curve the hook stands too close for a second sign. */
        if (pair) say(dynamic, '∈', 0.034, l.verdict.ok ? (lit ? '#ffffff' : '#d5c8f0') : '#98a2b3', at((p[0] + p[2]) / 2 - 52, (tileAt.y / MM + 22 + p[3] - 48) / 2, 0.012)).material.rotation = Math.PI / 2;
        arrows.push({ over: l.over, look: 'dotted', lit, ok: l.verdict.ok });
      } else if (l.arrow === 'forget') continue; // it leads from class to class, and the order draws it
      else if (l.arrow === 'value') {
        const ok = l.verdict.ok && functor.verdict.ok;
        drawForget(dynamic, forgetCurve, ok, lit);
        const text = say(dynamic, functor.label, 0.03, lit ? '#cfdcff' : '#8fa3cc', at((p[2] + boxes[set.universe][0]) / 2 + 18, spots[set.worked.example][1] + 12, 0.05));
        text.material.opacity = lit ? 1 : 0.8;
        arrows.push({ over: l.over, look: 'double', lit, ok });
      } else if (!quiet) {
        const b = boxes[l.from];
        drawInside(dynamic, b[2] * MM, (spots[set.worked.example][1] + 34) * MM, depth(l.from) + 0.012, l.verdict.ok, lit);
        arrows.push({ over: l.over, look: 'hook', lit, ok: l.verdict.ok });
      }
    }

    if (over) {
      const box = boxes[over.second];
      const z = depth(over.second);
      const plate = slab(over.second, TEAL, 0.2);
      dynamic.add(plate, border(box, z + 0.0015, v.verdict.ok ? TEAL : OFF, v.verdict.ok));
      regions.push({ id: over.second, solid: v.verdict.ok });
      const own = at(box[2] - 10, over.open ? box[1] + 18 : box[3] - 18, z + 0.01);
      say(dynamic, className(set, over.second), 0.026, '#a9ece6', own, -1);
      const cut = common(boxes[over.first], box);
      if (over.open && v.verdict.ok) {
        const hatch: Vector3[] = [];
        const [x0, y0, x1, y1] = cut;
        for (let c = x0 + y0; c < x1 + y1; c += 13) hatch.push(at(Math.max(x0, c - y1), Math.min(y1, c - x0), z + 0.002), at(Math.min(x1, c - y0), Math.max(y0, c - x1), z + 0.002));
        dynamic.add(new LineSegments(new BufferGeometry().setFromPoints(hatch), new LineBasicMaterial({ color: 0xe0c56e, transparent: true, opacity: 0.6 })));
        say(dynamic, '?', 0.055, '#ffe39a', at((x0 + x1) / 2, (y0 + y1) / 2, z + 0.012));
      }
    }
    /* Where the four cases are not verified, their examples have no place to stand. */
    const cases = over && !v.verdict.ok ? [over.both, over.firstOnly, over.secondOnly, over.neither] : [];
    for (const [id, m] of dots) m.visible = v.shown.includes(id) && !cases.includes(id);
    dots.get(set.worked.example)!.visible = !kept || reducedMotion();
    (tile.material as MeshStandardMaterial).opacity = kept ? 1 : 0.35;
  }

  function showCurve(v: InclusionView): void {
    clearGroup(maps);
    const kept = v.stop.origin === 'kept';
    const w = set.worked;
    say(maps, `The real points of ${set.examples.find((e) => e.id === w.example)!.text}. The origin O is at infinity, and the plane is bent to show it.`, 0.026, '#98a2b3', new Vector3(0.2, -0.317, 0));
    /* The maps and their number are what the claims state. Without them the curve stands alone. */
    if (!v.verdict.ok) return;
    if (kept) {
      for (const p of [oval[24], branch[18], branch[41]]) {
        const a = bend(p);
        const c = new CatmullRomCurve3([a.clone().setY(-Math.abs(a.y) + 0.012), a.clone().setY(Math.abs(a.y) - 0.012)]);
        maps.add(tube(c, 0.0016, BLUE), tip(c, 1, 0.008, BLUE));
        const back = new CatmullRomCurve3([c.getPoint(1), c.getPoint(0)]);
        maps.add(tip(back, 1, 0.008, BLUE));
      }
      say(maps, '(x, y) ↦ (x, −y)', 0.04, '#cfdcff', new Vector3(0.28, 0.036, 0.02));
    } else {
      w.moves.forEach((j, i) => {
        if (j < i) return;
        const [a, b] = [spot(w.points[i]), spot(w.points[j])];
        const side = i === 0 ? 1 : -1;
        const mid = a.clone().add(b).multiplyScalar(0.5).add(new Vector3(0, side * 0.6, 0.12));
        const c = new QuadraticBezierCurve3(a, mid, b);
        const d = new QuadraticBezierCurve3(b, mid, a);
        const color = i === 0 ? BLUE : 0x6f86b5;
        maps.add(tube(c, 0.0022, color), tip(c, 0.965, 0.0105, color), tip(d, 0.965, 0.0105, color));
      });
      say(maps, v.map, 0.04, '#cfdcff', new Vector3(0.28, 0.036, 0.02));
    }
    say(maps, kept ? `${w.counts.kept} automorphisms over ℚ keep O` : `${w.counts.free} automorphisms over ℚ, ${w.counts.free - w.counts.kept} move O`, 0.034, '#8fb3ff', new Vector3(0.28, -0.04, 0.02));
    say(maps, kept ? 'this one and the identity' : `this one sends O to ${w.points[w.moves[0]]}`, 0.028, '#8fb3ff', new Vector3(0.28, -0.084, 0.02));
  }
  const strokes = new Group();
  orderGroup.add(strokes);
  function showOrder(v: InclusionView): void {
    if (!orderBuilt) buildOrder(v);
    clearGroup(strokes);
    lines = 0;
    for (const l of v.order.lines) {
      const [a, b] = [cardAt.get(l.from)!, cardAt.get(l.to)!];
      const low = a.clone().add(new Vector3((b.x - a.x) * 0.25, 0.041, 0));
      const high = b.clone().add(new Vector3((a.x - b.x) * 0.25, -0.041, 0));
      const g = new BufferGeometry().setFromPoints([low, high]);
      const line = l.verdict.ok ? new Mesh(new TubeGeometry(new CatmullRomCurve3([low, high]), 4, 0.002, 8), flat(0xc9d4ea)) : new Line(g, new LineDashedMaterial({ color: OFF, dashSize: 0.012, gapSize: 0.01 }));
      if ((line as Line).isLine) (line as Line).computeLineDistances();
      strokes.add(line);
      lines++;
      const mid = low.clone().add(high).multiplyScalar(0.5);
      const e = set.examples.find((x) => x.id === l.outside);
      if (!e || !l.verdict.ok) continue;
      const left = b.x > a.x || (b.x === a.x && a.x < 0.2);
      const side = a.x === b.x ? 1 : left === b.y > a.y ? -1 : 1;
      const m = ball(0.0075, 0xd6dcea);
      m.position.copy(mid).add(new Vector3(side * 0.03, 0, 0.004));
      strokes.add(m);
      say(strokes, e.label, 0.03, '#e8eaf0', m.position.clone().add(new Vector3(side * 0.016, 0, 0.004)), side);
    }
    /* The curve of the question stands in the lowest class. */
    const lands = v.order.lines.filter((l) => l.from === set.functor.lands);
    if (lands.every((l) => l.verdict.ok)) {
      const m = ball(0.0125, AMBER);
      m.position.copy(cardAt.get(set.functor.lands)!).add(new Vector3(0.155, 0, 0.004));
      strokes.add(m);
      say(strokes, set.examples.find((e) => e.id === set.worked.example)!.label, 0.034, '#f3d9a0', m.position.clone().add(new Vector3(0.022, 0, 0.004)), 1);
    }
    const [a, b] = [cardAt.get(forget.from)!, cardAt.get(forget.to)!];
    const link = v.links.find((l) => l.over === forget.over)!;
    const c = new QuadraticBezierCurve3(a.clone().add(new Vector3(0.13, 0, 0.004)), a.clone().add(b).multiplyScalar(0.5).add(new Vector3(0, 0.03, 0.06)), b.clone().add(new Vector3(-0.13, 0, 0.004)));
    drawForget(strokes, c, link.verdict.ok, true);
    arrows = [{ over: link.over, look: 'double', lit: link.verdict.ok, ok: link.verdict.ok }];
    say(strokes, link.label, 0.032, '#cfdcff', a.clone().add(b).multiplyScalar(0.5).add(new Vector3(0, 0.052, 0.04)));
    say(strokes, 'larger class above · ' + (v.order.lines.every((l) => l.verdict.ok) ? 'beside each line an example that lies only in the upper class' : 'a dashed line is not verified'), 0.026, '#98a2b3', new Vector3(0, -0.335, 0));
  }

  const target = (v: InclusionView): { rect: Rect; z: number } => {
    if (v.overlap) return { rect: common(boxes[v.overlap.first], boxes[v.overlap.second]), z: depth(v.overlap.second) };
    const id = v.link?.to ?? member.to;
    return { rect: boxes[id], z: id === member.to ? 0 : depth(id) };
  };

  const layer: InclusionLayer = {
    group,
    show(v) {
      const was = current;
      current = v;
      notes = [];
      for (const [k, g] of Object.entries(pictures)) g.visible = k === v.stop.picture;
      clearGroup(head);
      say(head, v.stop.label, 0.052, '#ffffff', new Vector3(0, 0.345, 0));
      if (v.stop.picture === 'regions') {
        showRegions(v);
        to = target(v);
        const before = was?.stop.picture === 'regions' ? target(was) : null;
        /* The frame grows out of the class it comes from. Between the two sides it does not slide: the token travels there. */
        from = before && (before.rect === boxes[member.to]) === (to.rect === boxes[member.to]) ? before : to;
      } else if (v.stop.picture === 'curve') showCurve(v);
      else showOrder(v);
      for (const c of chips) (c.material as MeshStandardMaterial).color.set(c.userData.observe === v.stop.id ? 0x3a62b8 : 0x20273a);
      lever.userData.observe = v.stop.toggle;
      for (const [k, sp] of Object.entries(leverText)) sp.visible = k === v.stop.origin;
      since = performance.now() - (reducedMotion() ? TRAVEL : 0);
      moving = true;
      layer.tick();
    },
    tick() {
      if (!moving || !current) return;
      const x = Math.min(1, (performance.now() - since) / TRAVEL);
      const t = x * x * (3 - 2 * x);
      const s = current.stop;
      if (s.picture === 'regions' && from && to) {
        setFrame(mixed(from.rect, to.rect, t), from.z + (to.z - from.z) * t);
        const along = current.link?.arrow === 'forget' && current.verdict.ok && t < 1;
        traveller.visible = along;
        if (along) traveller.position.copy(forgetCurve.getPointAt(t));
        dots.get(set.worked.example)!.visible = s.origin === 'gone' ? !along : true;
        (dots.get(set.worked.example)!.material as MeshStandardMaterial).opacity = s.origin === 'kept' ? 0.4 : 1;
      }
      if (s.picture === 'curve') {
        const kept = s.origin === 'kept';
        /* The translation exchanges the two real pieces, so nothing slides along the curve: the ring goes out at O and comes up where O lands. There it goes out again, because no point is marked any more. */
        const half = x < 0.5;
        marker.visible = kept || (current.verdict.ok && x < 1);
        marker.position.copy(spot(set.worked.points[kept || half ? 0 : set.worked.moves[0]]));
        marker.scale.setScalar(kept ? 1 : Math.max(0.001, half ? 1 - 2 * x : Math.sin((2 * x - 1) * Math.PI)));
      }
      moving = x < 1;
    },
    pickables: () => picks.filter((o) => { for (let p: Object3D | null = o; p && p !== group; p = p.parent) if (!p.visible) return false; return true; }),
    layout: () => ({
      picture: current?.stop.picture ?? '',
      frame: current?.stop.picture === 'regions' && to ? [...to.rect] : null,
      origin: current?.stop.origin === 'kept',
      open: !!current?.overlap?.open,
      moving,
      notes,
      regions,
      arrows,
      examples: [...dots].filter(([, m]) => m.visible).map(([id]) => id),
      lines,
      points: Object.fromEntries([...dots].map(([id, m]) => [id, m.position.toArray()])),
    }),
  };
  return layer;
}

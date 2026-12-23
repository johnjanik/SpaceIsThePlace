/* VI06 on the stage: one identity followed through one chart. The same layer
   lies over the chart in Worlds and draws the second route in Route, where it
   brings its own cards. The long route is solid and numbered, the direct one
   dashed. A link without support breaks off. The empty position is a dashed
   ring that no line reaches. */
import {
  BufferGeometry,
  ConeGeometry,
  Curve,
  CurvePath,
  EdgesGeometry,
  Group,
  LineBasicMaterial,
  LineDashedMaterial,
  LineLoop,
  LineSegments,
  LineCurve3,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  PlaneGeometry,
  SphereGeometry,
  Sprite,
  TorusGeometry,
  TubeGeometry,
  Vector3,
} from 'three';
import { stopAt, type CircuitView } from '@atlas/core';
import { nodeCardTexture } from './cards';
import { clearGroup, pathLabel } from './crossing-layer';
import { COLOR, INK } from './comparison-board';

const LONG = 0xe8b25a;
const DIRECT = 0x5fc9c0;
const OFF = 0x6b7280;
const BLUE = 0x7aa2ff;
const TRAVEL = 800; // milliseconds from one end to the other
const SEGMENTS = 60;
const SIDES = 8;

/** Where the layer draws: chart positions and arrows, or the cards of a route. */
export interface CircuitPlaces {
  spot(world: string): Vector3;
  rail(over: string): Curve<Vector3>;
  /** Where a link's label stands: how far along, how far off, and which end of the text is nearest (-1 its end, 0 its middle, 1 its start). */
  label(over: string): { t: number; off: Vector3; align: number };
  /** The same for the name of a position on the chart. */
  name?(world: string): { off: Vector3; align: number };
  note: Vector3;
  title: Vector3;
  cards: boolean;
}

export interface CircuitLayer {
  group: Group;
  show(v: CircuitView): void;
  tick(): void;
  pickables(): Object3D[];
  /** What is drawn, read back for tests. */
  layout(): { links: { over: string; reach: number; lit: boolean; dashed: boolean }[]; badges: number; empty: string | null; tokens: number[][]; notes: string[]; moving: boolean };
}

/** Leave out pieces of a tube: dashes for the direct route, the far end for a link without support. */
function cut(curve: Curve<Vector3>, radius: number, keep: (segment: number) => boolean): TubeGeometry {
  const g = new TubeGeometry(curve, SEGMENTS, radius, SIDES, false);
  const all = Array.from(g.index!.array);
  const each = SIDES * 6;
  g.setIndex(all.filter((_, i) => keep(Math.floor(i / each))));
  return g;
}

const beside = (text: Sprite, at: Vector3, align: number): Sprite => {
  text.position.copy(at).setX(at.x + (align * text.scale.x) / 2);
  return text;
};

/** The two routes over the global chart, or as cards of their own. */
export function createCircuitLayer(places: CircuitPlaces, reducedMotion: () => boolean): CircuitLayer {
  const group = new Group();
  const fixed = new Group();
  const lines = new Group();
  const note = new Group();
  const rings = new Group();
  group.add(fixed, lines, note, rings);
  const picks: Object3D[] = [];
  const links = new Map<string, { parts: Mesh[]; label: Sprite; look: string; reach: number; lit: boolean; dashed: boolean }>();
  const frames = new Map<string, Object3D>();
  const tokens = COLOR.map((_, i) => {
    const m = new Mesh(i === 0 ? new SphereGeometry(0.0115, 18, 12) : new TorusGeometry(0.013, 0.0038, 10, 28), new MeshStandardMaterial({ color: 0xffffff, emissive: 0x555555 }));
    m.visible = false;
    group.add(m);
    return m;
  });
  let built = false;
  let badges = 0;
  let emptyLabel: string | null = null;
  let notes: string[] = [];
  let runs: Curve<Vector3>[] = [];
  let since = 0;
  let moving = false;

  function build(v: CircuitView): void {
    built = true;
    const hit = (o: Object3D, stop: string) => {
      o.userData.observe = stop;
      picks.push(o);
    };
    const node = (key: string, title: string, sub: string, stop: string, ghost: boolean) => {
      const at = places.spot(key);
      if (places.cards) {
        const card = new Mesh(new PlaneGeometry(0.2, 0.084), new MeshBasicMaterial({
          map: nodeCardTexture({ title, sub, shape: 'rect', stroke: ghost ? '#8a93a5' : key === v.set.anchor ? '#7aa2ff' : '#8b7440', fill: ghost ? '#14171d' : '#1c2330', ghost, wPx: 370, hPx: 155 }), transparent: true,
        }));
        card.position.copy(at);
        fixed.add(card);
        hit(card, stop);
        const frame = new LineSegments(new EdgesGeometry(new PlaneGeometry(0.212, 0.096)), new LineBasicMaterial({ color: 0xffffff }));
        frame.position.copy(at).setZ(at.z + 0.002);
        rings.add(frame);
        frames.set(key, frame);
        return;
      }
      const ball = new Mesh(new SphereGeometry(0.024, 10, 8), new MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false }));
      ball.position.copy(at);
      fixed.add(ball);
      hit(ball, stop);
      const ring = new Mesh(new TorusGeometry(0.025, 0.0028, 10, 40), new MeshBasicMaterial({ color: 0xffffff }));
      ring.position.copy(at);
      rings.add(ring);
      frames.set(key, ring);
    };
    if (places.cards) {
      node(v.set.anchor, v.set.anchor, 'the curve', stopAt(v.set, v.set.binding.enters), false);
      const bind = cut(places.rail('binding'), 0.0018, (s) => s % 4 < 2);
      fixed.add(new Mesh(bind, new MeshBasicMaterial({ color: BLUE })));
    }
    for (const d of v.dots) {
      const stop = stopAt(v.set, d.world);
      if (!d.record) {
        node(d.world, 'empty', d.name, stop, true);
        emptyLabel = v.set.empty.label;
        if (!places.cards) {
          const loop = new LineLoop(new BufferGeometry().setFromPoints(Array.from({ length: 41 }, (_, i) => new Vector3(Math.cos((i / 40) * 2 * Math.PI) * 0.02, Math.sin((i / 40) * 2 * Math.PI) * 0.02, 0))),
            new LineDashedMaterial({ color: 0xb9c0cc, dashSize: 0.009, gapSize: 0.007 }));
          loop.computeLineDistances();
          loop.position.copy(places.spot(d.world));
          fixed.add(loop);
        }
        const text = pathLabel(emptyLabel, 0.032, '#b9c0cc');
        text.position.copy(places.spot(d.world)).add(new Vector3(0, places.cards ? -0.064 : -0.046, 0.01));
        fixed.add(text);
        continue;
      }
      const intake = d.record.status === 'intake';
      node(d.world, d.record.label ?? d.record.id, (intake ? 'intake · ' : '') + d.name.replace(' world', ''), stop, false);
      if (intake) badges++;
      if (places.name) {
        const { off, align } = places.name(d.world);
        const at = places.spot(d.world).add(off);
        fixed.add(beside(pathLabel(d.record.label ?? d.record.id, 0.04, '#f3d9a0'), at, align));
        if (intake) fixed.add(beside(pathLabel('intake', 0.026, '#c4b28a'), at.clone().add(new Vector3(0, -0.03, 0)), align));
      }
    }
    for (const l of v.links) {
      const curve = places.rail(l.over);
      const zone = new Mesh(new TubeGeometry(curve, 24, 0.015, 6, false), new MeshBasicMaterial());
      zone.visible = false; // seen by the ray only
      group.add(zone);
      hit(zone, v.set.stops.find((s) => s.link === l.over)!.id);
      const path = v.set.paths.findIndex((p) => p.links.includes(l.over));
      const n = v.set.paths[path].links.indexOf(l.over) + 1;
      const { t, off, align } = places.label(l.over);
      const label = pathLabel(path === 0 ? `${n} · ${l.label}` : `direct · ${l.label}`, 0.036, path === 0 ? '#f3d9a0' : '#a9ece6');
      beside(label, curve.getPointAt(t).add(off), align);
      fixed.add(label);
      links.set(l.over, { parts: [], label, look: '', reach: 0, lit: false, dashed: path > 0 });
    }
  }

  function drawLink(over: string, ok: boolean, lit: boolean): void {
    const l = links.get(over)!;
    const look = `${ok}/${lit}`;
    if (l.look === look) return;
    for (const m of l.parts) {
      m.removeFromParent();
      m.geometry.dispose();
      (m.material as MeshBasicMaterial).dispose();
    }
    const curve = places.rail(over);
    const mat = new MeshBasicMaterial({ color: ok ? (l.dashed ? DIRECT : LONG) : OFF, transparent: !lit, opacity: lit ? 1 : 0.45 });
    const end = ok ? SEGMENTS : Math.floor(SEGMENTS * 0.4);
    const tube = new Mesh(cut(curve, lit ? 0.0042 : 0.0024, (s) => s < end && (!l.dashed || s % 5 < 3)), mat);
    l.parts = [tube];
    if (ok) {
      const tip = new Mesh(new ConeGeometry(0.0105, 0.028, 14), mat.clone());
      const at = curve.getPointAt(places.cards ? 0.985 : 0.93);
      tip.position.copy(at);
      tip.quaternion.setFromUnitVectors(new Vector3(0, 1, 0), curve.getTangentAt(places.cards ? 0.985 : 0.93));
      l.parts.push(tip);
    }
    lines.add(...l.parts);
    Object.assign(l, { look, reach: end / SEGMENTS, lit });
    l.label.material.opacity = lit ? 1 : ok ? 0.75 : 0.4;
  }

  return {
    group,
    show(v) {
      if (!built) build(v);
      for (const l of v.links) drawLink(l.over, l.verdict.ok, l.verdict.ok && v.lit.includes(l.over));
      const s = v.stop;
      const link = v.links.find((l) => l.over === s.link);
      const now = s.kind === 'empty' ? [v.set.empty.world] : s.kind === 'binding' ? [v.set.anchor, v.set.binding.enters] : link ? [link.from, link.to] : [v.set.binding.enters, v.links.find((l) => links.get(l.over)!.dashed)!.to];
      for (const [key, frame] of frames) frame.visible = now.includes(key);

      clearGroup(note);
      notes = [];
      const say = (text: string, h: number, color: string, at: Vector3) => {
        const sp = pathLabel(text, h, color);
        sp.position.copy(at);
        note.add(sp);
        notes.push(text);
      };
      say(s.label, 0.055, '#ffffff', places.title);
      const line = (k: number) => places.note.clone().add(new Vector3(0, -0.042 * k, 0));
      if (s.kind === 'factor') v.factors.forEach((f, i) => say(`${f.example.name} at ${s.prime}: ${f.verdict.ok && v.verdict.ok ? f.factor.text : 'unavailable'}`, 0.042, v.verdict.ok ? INK[i] : '#98a2b3', line(i)));
      if (s.kind === 'factor' && v.verdict.ok && v.factors.every((f) => f.verdict.ok && f.form.ok))
        say(`counted ${v.factors.map((f) => f.factor.trace).join(', ')} · newforms ${v.factors.map((f) => f.factor.coefficient).join(', ')}`.replace(/-/g, '−'), 0.034, '#c4b28a', line(v.factors.length));
      if (s.kind === 'theorem') say(v.verdict.ok ? 'both routes, one series' : 'the routes do not meet', 0.042, v.verdict.ok ? '#8fb3ff' : '#98a2b3', line(0));

      /* What travels: along one link, or along both routes at once. */
      const along = (overs: string[]) => {
        const p = new CurvePath<Vector3>();
        for (const o of overs) p.add(places.rail(o));
        return p.curves.length === 1 ? p.curves[0] : p;
      };
      runs = !v.verdict.ok ? []
        : s.kind === 'link' ? [along([s.link!])]
        : s.kind === 'binding' && places.cards ? [places.rail('binding')]
        : s.kind === 'factor' || s.kind === 'theorem' ? v.set.paths.map((p) => along(p.links))
        : [];
      tokens.forEach((t, i) => { t.visible = i < runs.length; });
      since = performance.now() - (reducedMotion() ? TRAVEL : 0);
      moving = runs.length > 0;
      this.tick();
    },
    tick() {
      if (!moving) return;
      const x = Math.min(1, (performance.now() - since) / TRAVEL);
      const t = x * x * (3 - 2 * x);
      runs.forEach((c, i) => tokens[i].position.copy(c.getPointAt(t)).add(new Vector3(0, 0, 0.014)));
      moving = x < 1;
    },
    pickables: () => picks,
    layout: () => ({
      links: [...links].map(([over, l]) => ({ over, reach: l.reach, lit: l.lit, dashed: l.dashed })),
      badges,
      empty: emptyLabel,
      tokens: tokens.filter((t) => t.visible).map((t) => t.position.toArray()),
      notes,
      moving,
    }),
  };
}

/** Places for the Route view: cards on a plane, straight lines between their edges. */
export function routePlaces(layout: Record<string, [number, number]>, ends: Record<string, [string, string]>): CircuitPlaces {
  const xs = Object.values(layout).map((p) => p[0]);
  const ys = Object.values(layout).map((p) => p[1]);
  const mid = [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2];
  const spot = (w: string) => new Vector3((layout[w][0] - mid[0]) * 0.0011, (mid[1] - layout[w][1]) * 0.0011, 0);
  /* Stop where the line meets the card, so that every arrow head is seen. */
  const edge = (at: Vector3, to: Vector3) => {
    const d = to.clone().sub(at);
    const k = Math.min(0.108 / Math.max(1e-6, Math.abs(d.x)), 0.05 / Math.max(1e-6, Math.abs(d.y)));
    return at.clone().add(d.multiplyScalar(k));
  };
  return {
    spot,
    rail: (over) => {
      const [a, b] = ends[over].map(spot);
      return new LineCurve3(edge(a, b), edge(b, a));
    },
    label: (over) => {
      const [a, b] = ends[over].map(spot);
      if (Math.abs(a.y - b.y) < 0.01) return { t: 0.5, off: new Vector3(0, 0.03, 0.01), align: 0 };
      const side = Math.sign(a.y - b.y); // outside the frame the two routes make
      return { t: 0.5, off: new Vector3(side * 0.02, 0.012, 0.01), align: side };
    },
    note: spot(Object.keys(layout).reduce((a, b) => (layout[b][0] > layout[a][0] ? b : a))).add(new Vector3(-0.03, -0.085, 0.01)),
    title: new Vector3(0, (mid[1] - Math.min(...ys)) * 0.0011 + 0.13, 0.01),
    cards: true,
  };
}

/* VI02 on the stage: a curve comes back from its classifying map. On the left
   stands E over Spec ℚ, on the right the family U over E04, and between them
   the pullback P. Blue arrows go by way of Spec ℚ, teal ones by way of U or of
   the chart W. A step that a change breaks turns red and carries a cross, and
   whatever needed its result is an empty frame. A step without evidence is
   gray. E04 is drawn as four of its points, because no picture shows all of it. */
import {
  BoxGeometry,
  BufferGeometry,
  CatmullRomCurve3,
  Curve,
  ExtrudeGeometry,
  Group,
  Line,
  LineCurve3,
  LineDashedMaterial,
  LineSegments,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  QuadraticBezierCurve3,
  TubeGeometry,
  Vector3,
} from 'three';
import { planePoint, realPieces, type PlanePoint, type SquareSet, type SquareView, type StepState } from '@atlas/core';
import { clearGroup } from './crossing-layer';
import { AMBER, ball, bent, BLUE, createRail, cut, flat, labelsOf, OFF, once, ring, rounded, TEAL, tip, tube, write, type Labels, type Rail } from './shapes';

const MM = 0.001;
export const RED = 0xff6f5c;
export const QUIET = 0x6b7690;
/** The lines of the scaffold that only help to find the way. */
const GUIDE = 0xc9705f;
export const INK: Record<number, string> = { [BLUE]: '#cfdcff', [TEAL]: '#a9ece6', [RED]: '#ffb3a6', [AMBER]: '#f3d9a0', [QUIET]: '#98a2b3', [OFF]: '#98a2b3', 0xffffff: '#ffffff' };
const TRAVEL = 900; // milliseconds
const GLIDE = 800;
/** Between two curves of the family, in millimetres. */
const GAP = 120;
/** Height of one unit of the bent plane, for E and P and for the curves in U. */
const OWN = 0.16;
const MEMBER = 0.105;

/** whole; pale, because its step is still ahead; cut short; dashed, because it waits for another step; or not drawn. */
type Look = 'whole' | 'pale' | 'cut' | 'waiting' | 'none';

export interface SquareLayer {
  group: Group;
  /** from says where the two records stood in the world, when the reader comes from the scaffold. */
  show(v: SquareView, from?: Record<string, Vector3>): void;
  tick(): void;
  pickables(): Object3D[];
  /** What is drawn, read back for tests. */
  layout(): {
    picture: string; moving: boolean; tether: boolean; cell: string; nodes: Record<string, StepState>;
    arrows: { id: string; look: Look; color: string; from: number[]; to: number[] }[];
    /** Marked points and whether they are lit; lines between points of E and P; points of the chart. */
    marks: { on: string; label: string; lit: boolean }[]; ladder: [string, string][]; chart: string[] | null; equation: string | null;
    ends: string[]; tokens: number; notes: string[]; places: Record<string, number[]>;
  };
}

/** The bent plane, turned: O stands at the top, and x grows upwards. */
function bend(p: PlanePoint, size: number): Vector3 {
  const [u, v] = bent(p);
  return new Vector3(-v * 0.72 * size, (u - 0.25) * size, 0);
}
export const ease = (x: number) => x * x * (3 - 2 * x);

/** The rail of the fifteen steps, one row for each group. A hidden bar keeps the framing the same on every step. */
export function squareRail(set: SquareSet, into: Group): Rail {
  const groups = [...new Set(set.stops.map((s) => s.group))];
  const rail = createRail(groups.map((label) => ({ label, stops: set.stops.filter((s) => s.group === label) })), { top: -0.39, line: 0.054, pitch: 0.18, width: 0.172, text: 0.028, left: -0.35 });
  const span = new Mesh(new BoxGeometry(1.36, 0.001, 0.001), new MeshBasicMaterial({ visible: false }));
  span.position.set(0, -0.4, 0);
  into.add(rail.group, span);
  return rail;
}
/** The name of the step, and below it what is missing or fails. */
export function squareHead(v: SquareView): [string, number, string, Vector3][] {
  const [failed, missing] = (['broken', 'unavailable'] as const).map((x) => v.steps.find((s) => s.state === x));
  const below = !v.verdict.ok ? 'not available: ' + v.verdict.reason
    : failed ? `the step “${failed.label}” fails: ${failed.verdict.reason}`
    : missing ? `the step “${missing.label}” is not available: ${missing.verdict.reason}` : '';
  return [[v.stop.label, 0.054, '#ffffff', new Vector3(0, 0.41, 0)], [below, 0.031, INK[failed ? RED : OFF], new Vector3(0, 0.364, 0)]];
}

export function createSquareLayer(set: SquareSet, reducedMotion: () => boolean): SquareLayer {
  const group = new Group();
  const still = new Group();
  const live = new Group(); // drawn anew on every step
  group.add(still, live);

  /* ---- places ---- */
  const corner = (k: string) => new Vector3(...set.layout[k], 0).multiplyScalar(MM);
  const by = (p: Vector3, x: number, y: number, z = 0) => p.clone().add(new Vector3(x * MM, y * MM, z));
  const [E, P, U, S, M, W, J] = ['E01', 'P', 'U', 'SpecQ', 'E04', 'W', 'line'].map(corner);
  const middle = M.clone().add(S).add(P).add(U).multiplyScalar(0.25);
  const column = (id: string | null) => Math.max(0, set.members.findIndex((m) => m.id === id)) * GAP;
  const dot = (id: string | null) => by(M, column(id), 0, 0.004);
  const top = (id: string | null) => by(U, column(id), 0, 0.004).add(bend([Infinity, 0], MEMBER));
  const frameU: [number, number, number, number] = [-66, -96, 434, 112];
  const frameM: [number, number, number, number] = [-66, -50, 434, 50];
  const frameP: [number, number, number, number] = [-78, -104, 78, 136];
  const frameW: [number, number, number, number] = [-100, -70, 100, 70];
  /** The point (a, b) of the chart. On these bent scales the curves without a smooth equation form two rays, and a scale u moves a point on its own ray by u². */
  const inW = ([a, b]: [number, number]) => by(W, 68 + Math.sign(a) * Math.sqrt(Math.abs(a)) * 38, Math.cbrt(b) * 22, 0.004);
  const box = (p: Vector3, r: [number, number, number, number]) => rounded(r.map((x, i) => (i % 2 ? p.y : p.x) + x * MM) as [number, number, number, number], 0.02);

  const first = (f: (s: SquareSet['stops'][number]) => boolean) => set.stops.find(f)!.id;
  const builds = (step: string) => first((s) => s.step === step);
  const closer = (picture: string) => first((s) => s.picture === picture && !s.change);

  /* ---- what never changes: the rail, E, and E04 with its four points ---- */
  const rail = squareRail(set, still);

  const shape = once<TubeGeometry>();
  const drawCurve = (into: Group, p: Vector3, [a, b]: [number, number], size: number, color: number, opacity = 1) => {
    for (const [i, piece] of realPieces(a, b).entries()) {
      const line = shape([a, b, size, i].join(), () => new TubeGeometry(new CatmullRomCurve3(piece.map((x) => bend(x, size)), true), 180, size * 0.019, 8));
      const m = new Mesh(line, flat(color, opacity));
      m.position.copy(p);
      into.add(m);
    }
  };
  const plate = (p: Vector3, r: typeof frameU, color: number) => {
    const m = new Mesh(new ExtrudeGeometry(box(p, r), { depth: 0.012, bevelEnabled: false, curveSegments: 6 }), new MeshStandardMaterial({ color }));
    m.position.z = -0.022;
    return m;
  };
  const outline = (p: Vector3, r: typeof frameU, color: number, dashed = false) => {
    const l = new Line(new BufferGeometry().setFromPoints(box(p, r).getPoints(6).map((q) => new Vector3(q.x, q.y, -0.008))), new LineDashedMaterial({ color, dashSize: dashed ? 0.012 : 10, gapSize: dashed ? 0.01 : 0 }));
    l.computeLineDistances();
    return l;
  };
  const { source } = set.worked.numbers;
  drawCurve(still, E, source.at, OWN, AMBER);
  still.add(plate(M, frameM, 0x241f1c), outline(M, frameM, 0x8a6b3a));
  set.members.forEach((m) => {
    const d = ball(m.label ? 0.0095 : 0.0065, m.id === set.members[0].id ? AMBER : 0xd6dcea);
    d.position.copy(dot(m.id));
    still.add(d);
    if (m.label) write(still, m.label, 0.034, m.id === set.members[0].id ? INK[AMBER] : '#e8eaf0', by(dot(m.id), 12, 24, 0.01), 1);
  });
  const point = ball(0.013, 0xd6dcea);
  point.position.copy(S);
  still.add(point);
  /* The two records, as they stand on the scaffold. They are the two ends of the line for the reader. */
  const homes: Record<string, Vector3> = { E01: by(E, 0, -124, 0.01), E04: by(M, -28, -66, 0.01) };
  const tiles = Object.entries(homes).map(([id, home]) => {
    const m = new Mesh(new BoxGeometry(0.075, 0.03, 0.05), new MeshStandardMaterial({ color: AMBER }));
    m.position.copy(home);
    m.userData.passing = true;
    still.add(m);
    write(still, id, 0.034, INK[AMBER], by(home, -46, 0, 0.03), -1);
    return { id, home, mesh: m };
  });

  /* ---- where a hand, a pointer or a controller may point ---- */
  const zones = new Map<string, { zone: Mesh; shown: () => boolean }>();
  const zone = (id: string, stop: string, p: Vector3, w: number, h: number, z: number, shown: () => boolean = () => true) => {
    const m = new Mesh(new BoxGeometry(w * MM, h * MM, 0.002), new MeshBasicMaterial());
    m.position.copy(p).setZ(z);
    m.visible = false;
    m.userData.observe = stop;
    zones.set(id, { zone: m, shown });
    group.add(m);
  };
  const fine = (k: string) => now?.nodes[k] === 'ok';
  const pictures = (...p: string[]) => p.includes(now?.stop.picture ?? '');
  zone('E01', first((s) => s.picture === 'tether'), by(E, 0, -10), 130, 260, 0.02);
  zone('P', builds('restrict'), by(P, 0, 16), 150, 230, 0.02);
  zone('U', builds('universal'), by(U, 184, 0), 500, 200, 0.02);
  zone('SpecQ', builds('classify'), S, 60, 60, 0.02);
  zone('f', builds('classify'), S.clone().add(M).multiplyScalar(0.5), 340, 34, 0.02);
  zone('alpha', builds('identify'), E.clone().add(P).multiplyScalar(0.5), 130, 70, 0.02, () => fine('P'));
  zone('cell', builds('square'), middle, 110, 100, 0.02, () => !pictures('chart', 'field', 'tether'));
  zone('E04', closer('line'), by(M, 184, 0), 500, 100, 0.02);
  zone('line', closer('line'), by(J, 180, 0), 500, 40, 0.02, () => pictures('line'));
  zone('W', closer('chart'), W, 200, 140, 0.02, () => pictures('chart', 'field'));
  zone('O', closer('origin'), E.clone().add(bend([Infinity, 0], OWN)), 46, 40, 0.04);
  zone('f*e', closer('origin'), P.clone().add(bend([Infinity, 0], OWN)), 46, 40, 0.04, () => fine('P'));
  zone('e', closer('origin'), by(top(null), 185, 0), 460, 26, 0.04, () => fine('U'));

  /* ---- state ---- */
  let now: SquareView | null = null;
  let drawn: ReturnType<SquareLayer['layout']>['arrows'] = [];
  let marks: ReturnType<SquareLayer['layout']>['marks'] = [];
  let ladder: [string, string][] = [];
  let points: string[] | null = null;
  let equation: string | null = null;
  let ends: string[] = [];
  let notes: string[] = [];
  let old: Labels = new Map();
  let runs: { token: Mesh; legs: Curve<Vector3>[]; wait: number }[] = [];
  let tether: Line | null = null;
  let glide: Record<string, Vector3> | null = null;
  let since = 0;
  let moving = false;

  const say = (text: string, h: number, color: string, p: Vector3, align = 0) => {
    if (!text) return;
    notes.push(text);
    write(live, text, h, color, by(p, 0, 0, 0.02), align, old);
  };
  const cross = (p: Vector3, size: number, color = RED) => {
    for (const s of [-1, 1]) live.add(tube(new LineCurve3(by(p, -size, -size * s, 0.008), by(p, size, size * s, 0.008)), 0.0026, color, 1, 1));
  };
  /** An arrow whose head ends exactly where the curve ends. */
  const arrow = (id: string, c: Curve<Vector3>, look: Look, color: number, lit: boolean) => {
    const r = lit ? 0.0027 : 0.0018;
    const size = lit ? 0.0092 : 0.0068;
    const head = 1 - (1.3 * size) / c.getLength();
    drawn.push({ id, look, color: color === RED ? 'red' : color === OFF ? 'gray' : color === BLUE ? 'blue' : color === TEAL ? 'teal' : lit ? 'white' : 'quiet', from: c.getPoint(0).toArray(), to: c.getPoint(1).toArray() });
    if (look === 'none') return;
    const until = look === 'cut' ? 0.3 : head;
    live.add(new Mesh(cut(c, r, (i) => (i + 1) / 60 <= until && (look !== 'waiting' || i % 5 < 3)), flat(color, look === 'pale' || look === 'waiting' ? 0.6 : 1)));
    if (look === 'whole' || look === 'pale') live.add(tip(c, head, size, color, look === 'pale' ? 0.6 : 1));
    if (look === 'cut') cross(c.getPointAt(0.3), 9, color);
  };
  const run = (color: number, legs: Curve<Vector3>[], wait = 0) => {
    if (reducedMotion()) return;
    const token = ball(0.0105, color);
    token.visible = false;
    live.add(token);
    runs.push({ token, legs, wait });
  };
  /** A ring around the point of E04 where a way ends. */
  const end = (id: string | null, color: number, size = 0.019) => {
    const r = ring(size, 0.0022, color);
    r.position.copy(dot(id));
    live.add(r);
    ends.push(id ?? '');
  };
  const straight = (a: Vector3, b: Vector3) => new LineCurve3(a, b);

  const layer: SquareLayer = {
    group,
    show(v, from) {
      now = v;
      old = labelsOf(live);
      clearGroup(live);
      [drawn, marks, ladder, points, equation, ends, notes, runs, tether] = [[], [], [], null, null, [], [], [], null];
      rail.show(v.stop.id);
      const { stop, step } = v;
      const facts = v.verdict.ok;
      const { corners, counted } = v;
      const change = stop.change?.kind;
      const chart = pictures('chart', 'field');
      const both = v.cell !== 'none' && (stop.step === 'square' || v.cell === 'commutes');
      const hue = (id: string) => (['square', 'universal', 'second', 'lift', 'chart', 'coarse'].includes(id) ? TEAL : id === 'identify' ? 0xffffff : BLUE);
      const lit = (a: SquareView['arrows'][number]) =>
        both ? ['over', 'classify', 'square', 'universal'].includes(a.id)
        : pictures('line') ? ['universal', 'coarse'].includes(a.id)
        : pictures('field') ? ['lift', 'chart'].includes(a.id)
        : pictures('chart') ? ['lift', 'chart', 'classify', ...(change ? [] : ['identify'])].includes(a.id)
        : pictures('origin') ? ['identify', 'second'].includes(a.id)
        : !!a.step && a.step === step?.id;

      for (const line of squareHead(v)) say(...line);

      /* ---- the corners ---- */
      const given = v.nodes;
      const frameInk = (k: string) => (given[k] === 'ahead' ? 0x424c61 : OFF);
      say(set.nodes.E01.label, 0.05, INK[AMBER], by(E, -64, 106), -1);
      if (given.U === 'ok') {
        live.add(plate(U, frameU, 0x16232c), outline(U, frameU, 0x3f7773));
        set.members.forEach((m) => {
          const used = m.id === v.over && !pictures('line') && stop.step !== 'universal';
          drawCurve(live, by(U, column(m.id), 0), m.at, MEMBER, used ? TEAL : 0x9fb4dc, 1);
          /* The name of the map stands in the way of one of the dotted lines. */
          const [low, name] = [by(dot(m.id), 0, 10), column(m.id) === 2 * GAP];
          const down = [by(U, column(m.id), 0, 0.002).add(bend([realPieces(...m.at)[0][0][0], 0], MEMBER)), ...(name ? [by(low, 0, 135), by(low, 0, 98)] : []), low];
          const fibre = new LineSegments(new BufferGeometry().setFromPoints(down), new LineDashedMaterial({ color: used ? TEAL : QUIET, dashSize: 0.004, gapSize: 0.006 }));
          fibre.computeLineDistances();
          live.add(fibre);
        });
      } else live.add(outline(U, frameU, frameInk('U'), true));
      say(set.nodes.U.label, 0.05, given.U === 'ok' ? INK[TEAL] : INK[OFF], by(U, 412, -68));
      const own = counted ? v.lift.at : source.at;
      if (given.P === 'ok') {
        drawCurve(live, P, own, OWN, TEAL);
      } else {
        live.add(outline(P, frameP, frameInk('P'), true));
        if (given.P !== 'ahead') say(given.P === 'unavailable' ? 'not available' : given.P === 'broken' ? `no lift of ${set.terms.f.label}` : v.steps.find((s) => s.output.kind === 'pointed-family')!.verdict.reason, 0.028, INK[OFF], by(P, 0, 40));
      }
      say(set.nodes.P.label, 0.05, given.P === 'ok' ? INK[TEAL] : INK[OFF], by(P, -58, change === 'map' ? -4 : 106), -1);
      say(corners.SpecQ.label, 0.036, '#e8eaf0', by(S, 0, -34));

      /* ---- the arrows ---- */
      const lift = inW(v.lift.at);
      const routes: Record<string, { c: Curve<Vector3>; name?: [Vector3, number] }> = {
        over: { c: new QuadraticBezierCurve3(by(E, 52, -82), by(S, -175, 10), by(S, -22, 0)) },
        universal: { c: straight(by(U, 180, -102), by(M, 180, 56)), name: [by(M, 193, 127), 1] },
        classify: { c: change === 'reverse' ? straight(by(M, -70, 0), by(S, 24, 0)) : straight(by(S, 24, 0), by(M, -15, 0)), name: [S.clone().add(M).multiplyScalar(0.5).add(new Vector3(0, -0.027, 0)), 0] },
        restrict: { c: straight(by(P, 0, -160), by(S, 0, 22)) },
        second: { c: straight(by(P, 74, 0), by(U, -72, 0)) },
        identify: { c: straight(by(E, 78, -8), by(P, -78, 6)), name: [E.clone().add(P).multiplyScalar(0.5).add(new Vector3(0.004, 0.028, 0)), 0] },
        square: { c: new QuadraticBezierCurve3(by(E, 60, 84), by(P, 60, 246), by(U, -38, 50)), name: [by(P, 74, 200), 0] },
        lift: { c: new QuadraticBezierCurve3(by(S, 15, 17), by(lift, -120, -14), by(lift, -13, -1)) },
        chart: { c: new QuadraticBezierCurve3(by(lift, 11, -7), by(dot(v.over), -52, 84), by(dot(v.over), -8, 13)), name: [by(W, 16, -92), 0] },
        coarse: { c: straight(by(M, 180, -54), by(J, 180, 9)), name: [by(J, 193, 22), 1] },
      };
      const ladders = given.P === 'ok' && facts && (stop.id === closer('chart') || change === 'origin' || change === 'map');
      for (const a of v.arrows) {
        const route = routes[a.id];
        if (!route || !a.drawn || (['lift', 'chart'].includes(a.id) && !facts)) continue;
        const on = lit(a);
        const wrong = a.state === 'broken';
        const look: Look =
          a.state === 'ahead' ? (facts ? 'pale' : 'cut')
          : a.state === 'omitted' || (a.id === 'identify' && ladders) ? 'none'
          : a.id === 'square' && v.cell === 'commutes' ? 'whole'
          : a.state === 'waiting' ? 'waiting'
          : a.state === 'unavailable' || (wrong && change !== 'reverse') ? 'cut' : 'whole';
        const color = wrong ? RED : look === 'waiting' || look === 'cut' ? OFF : look === 'pale' ? BLUE : on ? hue(a.id) : QUIET;
        arrow(a.id, route.c, look, color, on);
        if (wrong && look === 'whole') cross(route.c.getPointAt(0.5), 11);
        const seen = look !== 'none' || a.state === 'omitted';
        if (route.name && seen && !(ladders && a.id === 'identify')) say(a.state === 'omitted' ? '?' : a.label, a.state === 'omitted' ? 0.09 : 0.036, a.state === 'omitted' ? '#ffe39a' : INK[color], ...route.name);
      }

      /* ---- the origin in three places ---- */
      const big = pictures('origin');
      const moved = stop.change?.kind === 'origin' ? stop.change.point : null;
      const spot = (p: Vector3, radius: number, color = 0xffffff) => {
        const b = ball(radius, color);
        b.position.copy(p);
        live.add(b);
      };
      const mark = (on: string, p: Vector3, label: string, at: Vector3, align: number) => {
        const r = ring(big ? 0.0195 : 0.0135, big ? 0.0026 : 0.0018, 0xffffff);
        spot(p, big ? 0.0105 : 0.0075);
        r.position.copy(p);
        live.add(r);
        say(label, big ? 0.044 : 0.036, '#ffffff', at, align);
        marks.push({ on, label, lit: big });
      };
      const onE = (p: PlanePoint) => by(E, 0, 0, 0.006).add(bend(p, OWN));
      const onP = (p: PlanePoint) => by(P, 0, 0, 0.006).add(bend(p, OWN));
      const O: PlanePoint = [Infinity, Infinity];
      const mE = onE(moved && facts ? moved : O);
      if (moved && facts) {
        /* The point at infinity is still a point of E. It is no longer the marked one. */
        spot(onE(O), 0.006, 0x9fb4dc);
        say(set.nodes.E01.mark!, 0.032, '#c9d4ea', by(onE(O), -16, 12), -1);
        mark('E01', mE, pointText(moved), by(mE, -24, 0), -1);
      } else mark('E01', mE, set.nodes.E01.mark!, by(mE, -22, 14), -1);
      if (given.P === 'ok') mark('P', onP(O), set.nodes.P.mark!, by(onP(O), 22, 14), 1);
      if (given.U === 'ok') {
        const line = straight(by(top(null), -34, 0), by(top(set.members[set.members.length - 1].id), 34, 0));
        live.add(tube(line, big || stop.step === 'universal' ? 0.0024 : 0.0014, 0xffffff, big || stop.step === 'universal' ? 1 : 0.55, 1));
        for (const m of set.members) spot(top(m.id), m.id === v.over && big ? 0.0105 : 0.006);
        if (v.over) {
          const r = ring(big ? 0.0195 : 0.0115, big ? 0.0026 : 0.0016, 0xffffff);
          r.position.copy(top(v.over));
          live.add(r);
        }
        say(set.nodes.U.mark!, big ? 0.044 : 0.036, '#ffffff', by(top(set.members[set.members.length - 1].id), 30, 0), 1);
        marks.push({ on: 'U', label: set.nodes.U.mark!, lit: big });
      }

      /* ---- the points of E and where α sends them ---- */
      if (ladders) {
        const image = new Map(v.sends);
        ladder = v.sends;
        for (const [p, q] of v.sends) {
          const [a, b] = [onE(planePoint(p)), onP(planePoint(q))];
          const isMark = !!moved && planePoint(p).join() === moved.join();
          const color = change === 'map' || isMark ? RED : 0xffffff;
          const c = straight(a, b);
          live.add(tube(c, isMark || !change ? 0.0019 : 0.0013, color, moved && !isMark ? 0.35 : 0.9, 1), tip(c, 1 - 0.03 / c.getLength(), 0.0072, color, moved && !isMark ? 0.35 : 1));
          if (p !== 'O') {
            const d = ball(0.0075, AMBER);
            d.position.copy(a);
            live.add(d);
            if (!isMark) say(p, 0.029, INK[AMBER], by(E, -72, 0).setY(a.y), -1);
          }
          if (isMark) cross(by(b, 0, 0), 9);
          if (![...image.values()].slice(0, [...image.keys()].indexOf(p)).includes(q) && q !== 'O') {
            if (!isMark) {
              const d = ball(0.0075, TEAL);
              d.position.copy(b);
              live.add(d);
            }
            say(q, 0.029, INK[TEAL], by(P, 72, 0).setY(b.y), 1);
          }
          if (!moved || isMark) run(change ? RED : 0xffffff, [c], change === 'map' ? TRAVEL + 200 : 0);
        }
        say(change === 'map' ? v.arrows.find((a) => a.id === 'identify')!.label : set.worked.numbers.map, 0.032, change ? INK[RED] : '#ffffff', change === 'map' ? by(E, 178, -112) : by(E, 154, 136));
      }
      if (counted) {
        say(source.equation, 0.031, INK[AMBER], by(E, -8, -163));
        /* A point of the chart that is no lift of f_E has its curve in the family alone. */
        if (given.P === 'ok') say(v.lift.equation, 0.031, INK[TEAL], by(P, -14, -184), -1);
        else say(v.lift.equation, 0.031, INK[TEAL], by(U, column(v.over), 132));
        equation = v.lift.equation;
      }

      /* ---- the two ways and what they come to ---- */
      if (v.joins) {
        /* φ belongs to P. The square of E has its own agreement. */
        const whole = v.joins === 'E01';
        const c = straight(by(middle, 40, 34, 0.004), by(middle, -34, -29, 0.004));
        const color = whole ? 0xffffff : QUIET;
        const aside = new Vector3(0.0045, -0.0053, 0);
        for (const s of [-1, 1]) live.add(new Mesh(cut(new LineCurve3(c.v1.clone().addScaledVector(aside, s), c.v2.clone().addScaledVector(aside, s)), 0.002, (i) => i < 52), flat(color)));
        live.add(tip(c, 0.93, 0.014, color));
        say(whole ? v.cell : 'φ', whole ? 0.034 : 0.036, whole ? '#ffffff' : '#c9d4ea', whole ? by(middle, 52, -30) : by(middle, 36, -12), whole ? 1 : 0);
      }
      /* The sign of a pullback: a small right angle next to the corner. */
      const angle = (p: Vector3) => {
        const L = 26;
        live.add(tube(straight(by(p, 0, L), by(p, 0, 0)), 0.0018, 0xffffff, 1, 1), tube(straight(by(p, 0.9, 0), by(p, -L, 0)), 0.0018, 0xffffff, 1, 1));
      };
      if (v.angles.includes('P')) angle(by(P, 100, -76));
      if (v.angles.includes('E01')) angle(by(E, 122, -84));

      /* ---- the chart ---- */
      if (chart) {
        live.add(plate(W, frameW, 0x1b1f33), outline(W, frameW, facts ? 0x5a6fa8 : OFF, !facts));
        say(set.nodes.W.label, 0.044, '#c9d4ea', by(W, 82, 90));
        if (facts) {
          const axis = new Line(new BufferGeometry().setFromPoints([by(W, -94, 0, 0), by(W, 94, 0, 0)]), new LineDashedMaterial({ color: 0x4a5672, dashSize: 0.006, gapSize: 0.006 }));
          axis.computeLineDistances();
          live.add(axis);
          /* 4a³ + 27b² = 0, that is a = −3t² and b = 2t³ */
          for (const t of [-2.3, 2.3]) live.add(tube(straight(inW([0, 0]), inW([-3 * t * t, 2 * t ** 3])), 0.0013, 0x7884a6, 1, 1));
          const spots: [string, [number, number], number][] = [[pointText(source.at), source.at, AMBER], [pointText(v.lift.at), v.lift.at, TEAL]];
          points = spots.map(([t]) => t);
          const apart = inW(source.at).distanceTo(inW(v.lift.at)) > 0.06;
          for (const [text, p, color] of spots) {
            const d = ball(0.0082, color);
            d.position.copy(inW(p));
            live.add(d);
            const near = p === source.at;
            /* The arrow into M leaves below the axis, so both texts stand above it. When the points are close, each text stands on its own side. */
            if (!pictures('field')) say(text, 0.028, INK[color], by(inW(p), near ? 6 : apart ? -4 : 8, near ? 22 : 19), near ? (apart ? 0 : 1) : apart ? 1 : -1);
          }
          if (pictures('field')) {
            /* Two orders of the same two operations, and one point where both end. */
            for (const s of [1, -1]) {
              const [a, b] = [inW(source.at), inW(v.lift.at)];
              const c = new QuadraticBezierCurve3(by(a, -3, s * 10), a.clone().add(b).multiplyScalar(0.5).add(new Vector3(0, s * 0.105, 0)), by(b, 3, s * 10));
              live.add(tube(c, 0.0018, 0xffffff), tip(c, 0.95, 0.0078, 0xffffff));
              run(0xffffff, [c]);
            }
            /* Over the larger field the two curves with one j are isomorphic. */
            const [a, b] = set.members.map((m) => dot(m.id));
            for (const y of [-3.2, 3.2]) live.add(tube(straight(by(a, 15, y), by(b, -15, y)), 0.0015, 0xffffff, 0.9, 1));
            say('√2', 0.032, '#ffffff', by(a.clone().add(b).multiplyScalar(0.5), 0, -21));
          }
        }
      }
      /* ---- the j-line ---- */
      if (pictures('line') && facts) {
        live.add(tube(straight(by(J, -60, 0), by(J, 420, 0)), 0.0018, 0x9fb4dc, 1, 1));
        const same = by(J, GAP / 2, 0, 0.004);
        set.members.forEach((m) => {
          const down = m.j === source.j ? same : by(J, column(m.id), 0, 0.004);
          const c = straight(by(dot(m.id), 0, -11), by(down, 0, 5));
          live.add(tube(c, 0.0016, m.label ? TEAL : QUIET, 1, 1));
          if (m.j === source.j) run(TEAL, [c]);
          const d = ball(m.label ? 0.0082 : 0.006, m.label ? TEAL : 0xd6dcea);
          d.position.copy(down);
          live.add(d);
          if (m.j !== source.j) say(m.j, 0.028, INK[QUIET], by(down, 0, -25));
        });
        say(source.j, 0.034, INK[TEAL], by(same, 0, -25));
      }
      /* What the corner is, where the step is about it. */
      const said = facts ? (stop.step === 'universal' ? ['U', 'E04'] : stop.step === 'classify' ? ['SpecQ', 'E04'] : stop.step === 'restrict' ? ['P'] : pictures('line') ? ['U', 'E04', 'line'] : []) : [];
      const beside: Record<string, [Vector3, number]> = { U: [by(U, 184, 134), 0], E04: [by(M, -136, -66), -1], line: [by(J, -72, 0), -1], SpecQ: [by(S, 0, -64), 0], P: [by(P, 12, 166), 0] };
      for (const k of said) say((k === 'line' ? corners[k].label + ': ' : '') + corners[k].text, 0.029, '#c9d4ea', ...beside[k]);

      /* ---- where a map leads, and what travels along it ---- */
      const way = (id: string) => routes[id].c;
      const fall = straight(by(top(E04()), 0, -8), dot(E04()));
      if (facts && stop.step === 'universal') {
        for (const [k, side] of [[0, 20], [2, 78], [3, 20]]) {
          const m = set.members[k];
          const x = by(U, column(m.id), 0, 0.006).add(bend(realPieces(...m.at).slice(-1)[0][side], MEMBER));
          const d = ball(0.0062, TEAL);
          d.position.copy(x);
          live.add(d);
          if (k === 0) say('x', 0.034, INK[TEAL], x, 1);
          run(TEAL, [straight(x, dot(m.id))]);
        }
      }
      if (facts && stop.step === 'classify') {
        run(BLUE, [way('classify')]);
        end(v.over, BLUE);
      }
      if (facts && stop.step === 'restrict') {
        run(BLUE, [way('restrict')]);
        run(TEAL, [way('second')]);
      }
      if (facts && stop.step === 'identify') run(0xffffff, [way('identify')]);
      if (both) {
        run(BLUE, [way('over'), way('classify')]);
        run(TEAL, [way('square'), fall]);
        end(v.over, 0xffffff);
      }
      if (facts && change === 'reverse') run(RED, [way('classify')]);
      if (pictures('chart') && facts) {
        run(TEAL, [way('lift'), way('chart')]);
        run(BLUE, [way('classify')]);
        end(set.members[0].id, BLUE);
        if (v.over !== set.members[0].id) end(v.over, TEAL);
        else end(v.over, TEAL, 0.0245);
      }
      if (big && facts && !change) {
        const [a, b, c] = [mE, onP(O), top(v.over)];
        for (const l of [straight(a, b), straight(b, c)]) live.add(tube(l, 0.0019, 0xffffff, 0.9, 1));
        run(0xffffff, [straight(a, b), straight(b, c)]);
      }

      /* ---- the line for the reader ---- */
      if (pictures('tether')) {
        tether = new Line(new BufferGeometry(), new LineDashedMaterial({ color: GUIDE, dashSize: 0.016, gapSize: 0.011 }));
        tether.userData.passing = true;
        live.add(tether);
        say('a line for the reader, no map', 0.032, '#f0b3a5', by(middle, -44, -14), 1);
        run(BLUE, [way('classify')], from ? GLIDE : 0);
      }
      /* What the colors and signs of this picture mean. Only what is there is explained, the most important first. */
      const shown = (f: (a: (typeof drawn)[number]) => boolean) => drawn.some((a) => a.look !== 'none' && f(a));
      const key = !facts ? ['gray with a cross: not available, the reason stands above']
        : pictures('tether') ? ['dashed line: helps to find the way', 'arrow: a mathematical map', 'dashed frame: built in a later step']
        : pictures('line') ? ['E04 and the j-line are drawn without order and distances', 'four points of E04 are shown']
        : pictures('field') && points ? [`from ${points[0]} to ${points[1]}`, 'upper way: scale, then extend', 'lower way: extend, then scale']
        : [
          change === 'map' ? 'red: this map has no inverse' : step?.state === 'broken' ? 'red with a cross: this fails' : '',
          v.steps.some((s) => s.state === 'omitted') ? 'question mark: the comparison that is missing' : change !== 'map' && shown((a) => a.look === 'waiting') ? 'dashed, no head: waits for the step that fails' : '',
          points ? 'two rays: not in W, because a root repeats there' : '',
          shown((a) => a.color === 'blue') ? 'blue: by way of Spec ℚ' : '',
          shown((a) => a.color === 'teal') ? `teal: by way of ${points ? 'W' : 'U'}` : '',
          v.angles.length ? 'right angle: a pullback' : '',
          v.joins ? `double arrow: ${v.joins === 'P' ? 'φ' : 'the two ways agree'}` : '',
          'white ring: the origin',
          points ? 'W has bent scales' : '',
          'each curve: its real points, bent so that infinity is at the top',
        ].filter(Boolean).reduce((a, x) => (a.join(' · ').length + x.length < 140 ? [...a, x] : a), [] as string[]);
      say(key.join(' · '), 0.026, '#98a2b3', new Vector3(0, -0.343, 0));

      glide = from && pictures('tether') && !reducedMotion() ? from : null;
      for (const t of tiles) t.mesh.position.copy(t.home);
      draw();
      since = 0;
      moving = runs.length > 0 || !!glide;
    },
    tick() {
      if (!moving) return;
      since ||= performance.now();
      const t = performance.now() - since;
      if (glide) {
        const x = Math.min(1, t / GLIDE);
        for (const m of tiles) m.mesh.position.lerpVectors(group.worldToLocal(glide[m.id].clone()), m.home, ease(x));
        draw();
        if (x === 1) glide = null;
      }
      moving = !!glide;
      for (const { token, legs, wait } of runs) {
        const x = (t - wait) / (TRAVEL * (legs.length > 1 ? 1.5 : 1));
        token.visible = x > 0 && x < 1;
        moving ||= x < 1;
        if (!token.visible) continue;
        const along = ease(x) * legs.length;
        const leg = Math.min(legs.length - 1, Math.floor(along));
        token.position.copy(legs[leg].getPointAt(Math.min(1, along - leg)));
      }
    },
    pickables: () => [...rail.chips, ...[...zones.values()].filter((z) => z.shown()).map((z) => z.zone)],
    layout: () => ({
      picture: now?.stop.picture ?? '', moving, tether: !!tether, cell: now?.cell ?? 'none', nodes: now?.nodes ?? {},
      arrows: drawn, marks, ladder, chart: points, equation, ends, tokens: runs.length, notes,
      places: Object.fromEntries([...zones].map(([id, z]) => [id, z.zone.position.toArray()])),
    }),
  };
  const E04 = () => now?.over ?? null;
  /** The line hangs between the two records, also while they move. */
  function draw(): void {
    if (!tether) return;
    const [a, b] = ['E04', 'E01'].map((id) => tiles.find((t) => t.id === id)!.mesh.position);
    tether.geometry.setFromPoints(new QuadraticBezierCurve3(a, by(middle, 40, 30, 0.05), b).getPoints(60));
    tether.computeLineDistances();
    tether.geometry.computeBoundingSphere();
    tether.geometry.computeBoundingBox();
  }
  return layer;
}
const pointText = (p: [number, number]) => `(${p.join(', ')})`.replace(/-/g, '−');

/* VI02 in the Route view: the five steps are stations, and every line carries
   one named input from the station that made it. So the reader sees what a step
   needs. When a step fails, its line breaks off and the stations behind it wait. */
import { CanvasTexture, CatmullRomCurve3, Group, Mesh, MeshBasicMaterial, Object3D, PlaneGeometry, TubeGeometry, Vector3 } from 'three';
import type { SquareSet, SquareView, StepState } from '@atlas/core';
import { nodeCardTexture, type NodeCardOptions } from './cards';
import { clearGroup } from './crossing-layer';
import { AMBER, ball, BLUE, cut, flat, labelsOf, OFF, once, TEAL, tip, tube, write, type Labels } from './shapes';
import { ease, INK, QUIET, RED, squareHead, squareRail } from './square-layer';

const TRAVEL = 900;
const CARD = { w: 0.215, h: 0.102 };
/** Where the stations stand, and where a given thing starts its lines. */
const STATION: Record<string, [number, number]> = { universal: [-0.268, 0.215], classify: [-0.268, 0.0], restrict: [0.022, 0.125], identify: [0.278, -0.1], square: [0.572, 0.04] };
const GIVEN: Record<string, [number, number]> = { 'pointed-elliptic': [-0.43, 0.25], E04: [-0.43, 0.13], SpecQ: [-0.43, 0.012], E01: [-0.43, -0.16], SN02: [0.1, -0.245] };
/** Inputs from top to bottom, and the lanes in which long lines pass other stations. */
const PORT: Record<string, string[]> = {
  universal: ['pointed-elliptic', 'E04'], classify: ['E04', 'SpecQ', 'E01'], restrict: ['U/M', 'f'], identify: ['P/S', 'E01', 'SN02'], square: ['U/M', 'P/S', 'f', 'alpha', 'E01'],
};
const LANE: Record<string, [number, number][]> = {
  'U/M square': [[-0.07, 0.235], [0.2, 0.235], [0.36, 0.19]],
  'f square': [[-0.05, 0.004], [0.2, 0.006], [0.36, 0.014]],
  'E01 square': [[-0.1, -0.185], [0.2, -0.187], [0.4, -0.172], [0.438, -0.09]],
};

export interface SquarePath {
  group: Group;
  show(v: SquareView): void;
  tick(): void;
  pickables(): Object3D[];
  layout(): {
    moving: boolean; tokens: number; notes: string[];
    stations: { id: string; state: StepState; lit: boolean; text: string }[];
    /** reach: how far a line gets, 1 when it arrives. */
    wires: { term: string; from: string | null; to: string; reach: number }[];
  };
}

export function createSquarePath(set: SquareSet, reducedMotion: () => boolean): SquarePath {
  const group = new Group();
  const live = new Group();
  group.add(live);
  const rail = squareRail(set, group);
  const cards: Mesh[] = [];
  let stations: ReturnType<SquarePath['layout']>['stations'] = [];
  let wires: ReturnType<SquarePath['layout']>['wires'] = [];
  let notes: string[] = [];
  let old: Labels = new Map();
  let runs: { token: Mesh; along: CatmullRomCurve3 }[] = [];
  let since = 0;
  let moving = false;

  const shape = once<TubeGeometry>();
  const port = (step: string, term: string) => {
    const all = PORT[step];
    const [x, y] = STATION[step];
    return new Vector3(x - CARD.w / 2, y + ((all.length - 1) / 2 - all.indexOf(term)) * (CARD.h / (all.length + 0.4)), 0);
  };
  const leaves = (from: string | null, term: string) => (from ? new Vector3(STATION[from][0] + CARD.w / 2, STATION[from][1], 0) : new Vector3(...GIVEN[term], 0));
  /** Lines leave and arrive level. */
  const route = (w: SquareView['wires'][number]) => {
    const [a, b] = [leaves(w.from, w.term), port(w.to, w.term)];
    const lane = (LANE[`${w.term} ${w.to}`] ?? []).map(([x, y]) => new Vector3(x, y, 0));
    const dx = Math.min(0.03, (b.x - a.x) / 4);
    return new CatmullRomCurve3([a, a.clone().setX(a.x + dx), ...lane, b.clone().setX(b.x - dx), b], false, 'centripetal');
  };
  const say = (text: string, h: number, color: string, p: Vector3, align = 0) => {
    if (!text) return;
    notes.push(text);
    write(live, text, h, color, p.clone().setZ(0.02), align, old);
  };

  const layer: SquarePath = {
    group,
    show(v) {
      old = labelsOf(live);
      const before = new Map(cards.map((c) => [c.userData.look as string, (c.material as MeshBasicMaterial).map as CanvasTexture]));
      clearGroup(live);
      cards.length = 0;
      [stations, wires, notes, runs] = [[], [], [], []];
      rail.show(v.stop.id);
      const { stop } = v;
      const w = set.worked.numbers;
      const facts = v.verdict.ok;
      const cited = [...stop.claims, ...(stop.cites ?? [])];
      const counted = facts && cited.some((c) => c === set.worked.comparison || c === set.worked.chart);
      const now = stop.step ?? stop.breaks;
      const lit = (s: SquareView['steps'][number]) => (now ? s.id === now : cited.includes(s.witness[0]) || (counted && s.id === 'identify'));
      const state = (id: string | null) => v.steps.find((s) => s.id === id)?.state ?? 'ok';
      for (const line of squareHead(v)) say(...line);

      for (const wire of v.wires) {
        const c = route(wire);
        const [from, to] = [state(wire.from), state(wire.to)];
        const ahead = to === 'ahead' || from === 'ahead';
        const stops = ['broken', 'omitted', 'unavailable'].includes(from);
        const reach = stops ? 0.4 : 1;
        const on = !stops && !ahead && from !== 'waiting' && v.steps.some((s) => s.id === wire.to && lit(s));
        const color = ahead ? 0x323b4d : stops ? (from === 'unavailable' ? OFF : RED) : from === 'waiting' || to === 'waiting' ? OFF : on ? (['U/M', 'P/S'].includes(wire.term) ? TEAL : wire.term === 'alpha' ? 0xffffff : BLUE) : QUIET;
        const dashed = from === 'waiting' || from === 'omitted';
        const line = shape([wire.term, wire.to, on, reach, dashed].join(), () => cut(c, on ? 0.0024 : 0.0016, (i) => (i + 1) / 90 <= reach && (!dashed || i % 5 < 3), 90));
        live.add(new Mesh(line, flat(color)));
        if (reach === 1 && !ahead) live.add(tip(c, 1 - 0.011 / c.getLength(), on ? 0.0078 : 0.0062, color));
        wires.push({ ...wire, reach });
        if (on && !reducedMotion() && facts) {
          const token = ball(0.0095, color);
          token.visible = false;
          live.add(token);
          runs.push({ token, along: c });
        }
      }
      for (const [term, [x, y]] of Object.entries(GIVEN)) {
        const t = set.terms[term];
        const d = ball(0.0085, t.record ? AMBER : 0xd6dcea);
        d.position.set(x, y, 0.004);
        live.add(d);
        say(t.label, 0.031, t.record ? INK[AMBER] : '#e8eaf0', new Vector3(x - 0.012, y, 0), -1);
      }
      for (const s of v.steps) {
        const [x, y] = STATION[s.id];
        const bad = s.state === 'broken';
        const off = s.state !== 'ok' && !bad;
        const on = lit(s) && s.state !== 'ahead';
        const numbers: Record<string, string> = counted ? { classify: w.source.equation, restrict: v.lift.equation, identify: s.state === 'ok' ? w.map : 'gives ' + s.output.label } : {};
        const text = s.state === 'waiting' || s.state === 'omitted' ? s.verdict.reason : bad ? 'fails' : s.state === 'unavailable' ? 'not available' : numbers[s.id] ?? 'gives ' + s.output.label;
        const look: NodeCardOptions = { title: s.label, sub: text, subPx: 34, shape: 'rect', wPx: 430, hPx: 204, ghost: off, stroke: bad ? '#ff6f5c' : on ? '#ffffff' : off ? '#4b566b' : '#6f86b5', fill: bad ? '#3a1f22' : on ? '#263556' : off ? '#121722' : '#1c2638' };
        const key = JSON.stringify(look);
        const card = new Mesh(new PlaneGeometry(CARD.w, CARD.h), new MeshBasicMaterial({ transparent: true, map: before.get(key) ?? nodeCardTexture(look) }));
        card.userData.look = key;
        card.position.set(x, y, 0.006);
        card.userData.observe = set.stops.find((q) => q.step === s.id)!.id;
        live.add(card);
        cards.push(card);
        if (bad) for (const k of [-1, 1]) live.add(tube(new CatmullRomCurve3([new Vector3(x + 0.088 - 0.01, y + 0.034 - 0.01 * k, 0.012), new Vector3(x + 0.088 + 0.01, y + 0.034 + 0.01 * k, 0.012)]), 0.0024, RED, 1, 1));
        if (s.id !== now && s.state === 'ok' && v.steps.some((q) => q.inputs.some((t) => t.id === s.out))) say(s.output.label, 0.034, '#e8eaf0', new Vector3(x + CARD.w / 2 + 0.02, y + 0.022, 0));
        stations.push({ id: s.id, state: s.state, lit: on, text });
      }
      const beside = stop.picture !== 'tether' && !v.steps.some(lit);
      say(beside ? 'This step looks at E04 itself. The route stays as it is.' : 'Each line carries an input to the step that needs it. Dots on the left and below are given.', 0.026, '#98a2b3', new Vector3(0, -0.343, 0));
      since = 0;
      moving = runs.length > 0;
    },
    tick() {
      if (!moving) return;
      since ||= performance.now();
      const x = Math.min(1, (performance.now() - since) / TRAVEL);
      for (const { token, along } of runs) {
        token.visible = x > 0 && x < 1;
        token.position.copy(along.getPointAt(ease(x)));
      }
      moving = x < 1;
    },
    pickables: () => [...rail.chips, ...cards],
    layout: () => ({ moving, tokens: runs.length, notes, stations, wires }),
  };
  return layer;
}

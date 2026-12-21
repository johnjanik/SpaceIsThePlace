/* Worlds view: a curated incarnation chart with a constellation, as a
   desk-scale upright panel. Content comes from the chart JSON via core;
   this module draws and answers picks with inspector HTML. */
import {
  BufferGeometry,
  ConeGeometry,
  Group,
  Line,
  LineBasicMaterial,
  LineDashedMaterial,
  Mesh,
  MeshBasicMaterial,
  MeshStandardMaterial,
  Object3D,
  PlaneGeometry,
  QuadraticBezierCurve3,
  SphereGeometry,
  Vector3,
} from 'three';
import type { AtlasData, Chart, ChartEdge } from '@atlas/core';
import { esc, labelSprite, nodeCardTexture } from '../cards';

const S = 0.0011; // chart units to meters
const CX = 650;
const CY = 430;

function toLocal(x: number, y: number, z = 0): Vector3 {
  return new Vector3((x - CX) * S, (CY - y) * S, z);
}

export interface WorldsView {
  group: Group;
  setChart(id: string): void;
  setIdent(key: string | null): void;
  chartId(): string;
  identKey(): string | null;
  pickables(): Object3D[];
  /** Returns inspector HTML and, for a dot, the selected record id. */
  handlePick(obj: Object3D): { html: string; ref?: string };
  worldCount(): number;
  dotRefs(): string[];
}

export function createWorldsView(data: AtlasData): WorldsView {
  const group = new Group();
  let chart: Chart = data.charts.get(data.chartOrder[0])!;
  let ident: string | null = Object.keys(chart.identities)[0] ?? null;
  let picks: Object3D[] = [];

  function edgeById(id: string): ChartEdge | undefined {
    return chart.edges.find((e) => e.id === id);
  }

  function rebuild(): void {
    group.clear();
    picks = [];
    /* edges first (behind nodes) */
    let edgeIdx = 0;
    for (const e of chart.edges) {
      const p0 = toLocal(e.p0[0], e.p0[1], 0.004);
      const c = toLocal(e.c[0], e.c[1], 0.004);
      const p1 = toLocal(e.p1[0], e.p1[1], 0.004);
      const curve = new QuadraticBezierCurve3(p0, c, p1);
      const geo = new BufferGeometry().setFromPoints(curve.getPoints(32));
      const mat = e.dashed
        ? new LineDashedMaterial({ color: 0xb8503f, dashSize: 0.02, gapSize: 0.013 })
        : new LineBasicMaterial({ color: 0xb8503f });
      const line = new Line(geo, mat);
      if (e.dashed) line.computeLineDistances();
      line.userData = { kind: 'edge', id: e.id };
      group.add(line);
      picks.push(line);
      const tip = (at: Vector3, from: Vector3) => {
        const cone = new Mesh(new ConeGeometry(0.008, 0.022, 10), new MeshBasicMaterial({ color: 0xb8503f }));
        cone.position.copy(at);
        cone.lookAt(at.clone().add(at.clone().sub(from)));
        cone.rotateX(Math.PI / 2);
        group.add(cone);
      };
      tip(p1, c);
      if (e.both) tip(p0, c);
      const t = edgeIdx % 2 ? 0.62 : 0.38;
      const mid = curve.getPoint(t);
      const tan = curve.getTangent(t);
      const perp = new Vector3(-tan.y, tan.x, 0).normalize();
      const side = edgeIdx % 4 < 2 ? 1 : -1;
      const supMark =
        e.support?.kind === 'claims' ? '  \u2713' + (e.support.refs?.length ?? 0)
        : e.support?.kind === 'navigation' ? '  \u00B7nav'
        : '  \u25CB';
      const lab = labelSprite(e.label + (e.scope ? '  [scope]' : '') + supMark, 32,
        e.support ? '#d8a090' : '#9b8578', 0.034);
      lab.position.copy(mid).add(perp.multiplyScalar(0.055 * side)).add(new Vector3(0, 0, 0.012));
      group.add(lab);
      edgeIdx++;
    }
    /* worlds */
    for (const [wid, w] of Object.entries(chart.worlds)) {
      const tex = nodeCardTexture({
        title: w.name,
        sub: w.tag ? '· ' + w.tag + ' ·' : w.ghost ? '· ghost ·' : undefined,
        shape: w.shape,
        stroke: w.stroke,
        fill: w.fill,
        ghost: w.ghost,
      });
      const plane = new Mesh(
        new PlaneGeometry(2 * w.rx * S * 1.15, 2 * w.ry * S * 1.3),
        new MeshStandardMaterial({ map: tex, transparent: true }),
      );
      plane.position.copy(toLocal(w.x, w.y, 0.002));
      plane.userData = { kind: 'world', id: wid };
      group.add(plane);
      picks.push(plane);
    }
    /* constellation */
    if (ident && chart.identities[ident]) {
      const I = chart.identities[ident];
      const dotPos = new Map<string, Vector3>();
      for (const [wid, dot] of Object.entries(I.dots)) {
        const w = chart.worlds[wid];
        const pos = toLocal(w.x, w.y + w.ry * 0.55, 0.014);
        if (dot === null) {
          const lab = labelSprite('( no reviewed manifestation )', 26, '#98a2b3', 0.034);
          lab.position.copy(pos);
          group.add(lab);
          continue;
        }
        dotPos.set(wid, pos);
        const rec = data.records.get(dot.ref)!;
        const registered = rec.status === 'registered';
        const sphere = new Mesh(
          new SphereGeometry(0.013, 20, 12),
          new MeshStandardMaterial({
            color: 0xe8b25a,
            transparent: !registered,
            opacity: registered ? 1 : 0.35,
            emissive: 0x442c08,
          }),
        );
        sphere.position.copy(pos);
        sphere.userData = { kind: 'dot', world: wid, ref: dot.ref };
        group.add(sphere);
        picks.push(sphere);
        const lab = labelSprite(rec.label ?? rec.id, 32, '#f3d9a0', 0.04);
        lab.position.copy(pos).add(new Vector3(0, -0.035, 0));
        group.add(lab);
      }
      for (const oe of I.edges) {
        const A = dotPos.get(oe.a);
        const B = dotPos.get(oe.b);
        const base = edgeById(oe.over);
        if (!A || !B || !base) continue;
        const mid = toLocal(base.c[0], base.c[1], 0.03);
        const curve = new QuadraticBezierCurve3(A, mid, B);
        const geo = new BufferGeometry().setFromPoints(curve.getPoints(28));
        const mat = oe.dashed
          ? new LineDashedMaterial({ color: 0xe8b25a, dashSize: 0.015, gapSize: 0.01 })
          : new LineBasicMaterial({ color: 0xe8b25a });
        const line = new Line(geo, mat);
        if (oe.dashed) line.computeLineDistances();
        line.userData = { kind: 'oedge', over: oe.over };
        group.add(line);
        picks.push(line);
      }
    }
    /* chart caption */
    const cap = labelSprite(chart.name + ' · draft', 36, '#98a2b3', 0.055);
    cap.position.copy(toLocal(CX, 40, 0.01));
    group.add(cap);
  }

  rebuild();

  return {
    group,
    setChart(id: string) {
      const c = data.charts.get(id);
      if (!c) return;
      chart = c;
      const keys = Object.keys(chart.identities);
      if (!ident || !keys.includes(ident)) ident = keys[0] ?? null;
      rebuild();
    },
    setIdent(key: string | null) {
      ident = key;
      rebuild();
    },
    chartId: () => chart.id,
    identKey: () => ident,
    pickables: () => picks,
    worldCount: () => Object.keys(chart.worlds).length,
    dotRefs: () => {
      if (!ident || !chart.identities[ident]) return [];
      return Object.values(chart.identities[ident].dots)
        .filter((d): d is { ref: string } => d !== null)
        .map((d) => d.ref);
    },
    handlePick(obj: Object3D) {
      const u = obj.userData as { kind: string; id?: string; ref?: string; over?: string; world?: string };
      if (u.kind === 'world') {
        const w = chart.worlds[u.id!];
        let h =
          '<div class="kind">' + esc(w.card.kind) + '</div><div class="iname">' + esc(w.card.title) + '</div>' +
          '<div>' + esc(w.card.body) + '</div>' +
          (w.card.extra ? '<div style="color:var(--muted)">' + esc(w.card.extra) + '</div>' : '');
        for (const op of w.ops)
          h += '<div class="iname" style="margin-top:6px">\u27F3 ' + esc(op.label) + '</div><div>' + esc(op.text) + '</div>';
        return { html: h };
      }
      if (u.kind === 'edge') {
        const e = edgeById(u.id!)!;
        const ev =
          e.support?.kind === 'claims'
            ? '<div><b>Evidence:</b> ' + (e.support.refs?.length ?? 0) + ' claim(s) · ' + esc((e.support.refs ?? []).join(', ')) + '</div>'
            : e.support?.kind === 'navigation'
              ? '<div><b>Evidence:</b> navigational connection; no mathematical assertion' + (e.support.note ? ' · ' + esc(e.support.note) : '') + '</div>'
              : '<div><b>Evidence:</b> unreviewed; no claims attached yet (\u25CB)</div>';
        return {
          html:
            '<div class="kind">comparison · ' + esc(e.card.dir) + '</div><div class="iname">' + esc(e.card.title) + '</div>' +
            '<div><b>Status:</b> ' + esc(e.card.status) + '</div>' + ev + '<div>' + esc(e.card.body) + '</div>',
        };
      }
      if (u.kind === 'oedge') {
        const I = chart.identities[ident!];
        const oe = I.edges.find((x) => x.over === u.over)!;
        return {
          html:
            '<div class="kind">object-level comparison (rides over: ' + esc(oe.over) + ')</div>' +
            '<div class="iname">' + esc(oe.label) + '</div><div>' + esc(oe.text) + '</div>',
        };
      }
      /* dot */
      const rec = data.records.get(u.ref!)!;
      return {
        html:
          '<div class="kind">manifestation in ' + esc(chart.worlds[u.world!].name) + ' · ' + rec.status + '</div>' +
          '<div class="iname">' + esc(rec.label ?? rec.id) + ' · ' + esc(rec.name) + '</div>' +
          '<div>' + esc(rec.text) + '</div><div class="src">' + esc(rec.src) + '</div>',
        ref: u.ref,
      };
    },
  };
}

/* Route view: the prime-to-adele tour as a desk-scale panel of node cards
   and links, stepped with traversal diffs rendered as inspector HTML. */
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
  Vector3,
} from 'three';
import type { AtlasData } from '@atlas/core';
import { traversedLinks } from '@atlas/core';
import { esc, labelSprite, nodeCardTexture } from '../cards';
import { clearGroup } from '../crossing-layer';

const S = 0.0011;
const CX = 690;
const CY = 300;
const PCOLORS: Record<string, string> = { S: '#5b8dd9', Sy: '#ee6677', D: '#53c47a', C: '#ccbb44', R: '#c06bd4' };
const PNAMES: Record<string, string> = { S: 'Structure', Sy: 'Symmetry', D: 'Dimension', C: 'Classification', R: 'Realization' };

function toLocal(x: number, y: number, z = 0): Vector3 {
  return new Vector3((x - CX) * S, (CY - y) * S, z);
}

export interface RouteView {
  group: Group;
  setStep(n: number): void;
  step(): number;
  stepCount(): number;
  stepHTML(): string;
  pickables(): Object3D[];
  handlePick(obj: Object3D): { html: string; ref?: string };
}

export function createRouteView(data: AtlasData): RouteView {
  const group = new Group();
  const route = data.route;
  let stepIdx = 0;
  let picks: Object3D[] = [];

  function rebuild(): void {
    clearGroup(group);
    picks = [];
    const s = route.steps[stepIdx];
    const done = traversedLinks(data, stepIdx);
    route.links.forEach((lk, i) => {
      const A = route.nodes[lk.a];
      const B = route.nodes[lk.b];
      const p0 = toLocal(A.x, A.y, 0.002);
      const p1 = toLocal(B.x, B.y, 0.002);
      const active = s.link === i;
      const color = active ? 0xffffff : done.has(i) ? 0xe8b25a : 0x55637d;
      const mat = lk.dashed
        ? new LineDashedMaterial({ color, dashSize: 0.018, gapSize: 0.012 })
        : new LineBasicMaterial({ color });
      const line = new Line(new BufferGeometry().setFromPoints([p0, p1]), mat);
      if (lk.dashed) line.computeLineDistances();
      group.add(line);
      const dir = p1.clone().sub(p0).normalize();
      const cone = new Mesh(new ConeGeometry(0.007, 0.02, 10), new MeshBasicMaterial({ color }));
      cone.position.copy(p1.clone().sub(dir.clone().multiplyScalar(0.03)));
      cone.lookAt(p1);
      cone.rotateX(Math.PI / 2);
      group.add(cone);
      const mid = p0.clone().add(p1).multiplyScalar(0.5);
      const dirv = p1.clone().sub(p0).normalize();
      const perp = new Vector3(-dirv.y, dirv.x, 0).normalize();
      if (perp.y < 0) perp.multiplyScalar(-1);
      const side = i % 2 ? -1 : 1;
      const lab = labelSprite(lk.label, 26, active ? '#ffffff' : '#d8a090', 0.03);
      lab.position.copy(mid).add(perp.multiplyScalar(0.052 * side)).add(new Vector3(0, 0, 0.01));
      group.add(lab);
    });
    for (const [nid, n] of Object.entries(route.nodes)) {
      const hl = s.nodes.includes(nid);
      const tex = nodeCardTexture({
        title: n.label,
        shape: 'rect',
        stroke: hl ? '#ffffff' : n.ghost ? '#8a93a5' : '#55637d',
        fill: n.ghost ? '#14171d' : '#1c2330',
        ghost: n.ghost,
        wPx: 512,
        hPx: 170,
      });
      const plane = new Mesh(new PlaneGeometry(0.19, 0.063), new MeshStandardMaterial({ map: tex, transparent: true }));
      plane.position.copy(toLocal(n.x, n.y, 0.006));
      plane.userData = { kind: 'rnode', id: nid };
      group.add(plane);
      picks.push(plane);
    }
    const cap = labelSprite(route.name + ' · step ' + (stepIdx + 1) + ' / ' + route.steps.length, 32, '#98a2b3', 0.05);
    cap.position.copy(toLocal(CX, 60, 0.01));
    group.add(cap);
  }

  function stepHTML(): string {
    const s = route.steps[stepIdx];
    let h =
      '<div class="iname">' + esc(s.title) + '</div><div>' + esc(s.text) + '</div>' +
      '<div class="qa"><div class="q">What stayed the same?</div><div class="a">' + esc(s.same) + '</div>' +
      '<div class="q">What was forgotten?</div><div class="a">' + esc(s.forgot) + '</div>' +
      '<div class="q">What extra choice would let me go back?</div><div class="a">' + esc(s.back) + '</div></div><div class="chips">';
    for (const [p, kind, note] of s.chips) {
      h +=
        '<div class="chip5"><span style="color:' + (PCOLORS[p] ?? '#fff') + '">' + esc(PNAMES[p] ?? p) + '</span>' +
        '<span class="st ' + kind + '">' + kind + '</span><span>' + esc(note) + '</span></div>';
    }
    h += '</div><div class="src">' + esc(s.refs) + '</div>';
    return h;
  }

  rebuild();

  return {
    group,
    setStep(n: number) {
      stepIdx = Math.max(0, Math.min(route.steps.length - 1, n));
      rebuild();
    },
    step: () => stepIdx,
    stepCount: () => route.steps.length,
    stepHTML,
    pickables: () => picks,
    handlePick(obj: Object3D) {
      const nid = (obj.userData as { id: string }).id;
      const n = route.nodes[nid];
      const rec = n.ref ? data.records.get(n.ref) : undefined;
      let h = '<div class="kind">route record' + (n.ghost ? ' · ghost' : '') + '</div><div class="iname">' + esc(n.label) + '</div>';
      if (rec) h += '<div>' + esc(rec.text) + '</div><div class="src">' + esc(rec.src) + '</div>';
      const out: { html: string; ref?: string } = { html: h };
      if (n.ref) out.ref = n.ref;
      return out;
    },
  };
}

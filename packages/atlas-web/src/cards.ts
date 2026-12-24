/* Canvas-texture helpers for labels and node cards. Presentation only. */
import { CanvasTexture, LinearFilter, Sprite, SpriteMaterial } from 'three';

function crisp(tex: CanvasTexture): CanvasTexture {
  tex.generateMipmaps = false;
  tex.minFilter = LinearFilter;
  tex.magFilter = LinearFilter;
  return tex;
}

/** A letter after an underscore, as in f_E, stands lower and smaller. Draws from the middle of the text and gives its width. */
function setText(g: CanvasRenderingContext2D, text: string, px: number, x: number, y: number, draw: (part: string, x: number, y: number) => void, weight = 600): number {
  const parts = text.split(/_(\p{L})/u).map((part, i) => ({ part, size: i % 2 ? 0.68 : 1, down: i % 2 ? px * 0.2 : 0 }));
  const font = (size: number) => { g.font = `${weight} ${px * size}px system-ui, sans-serif`; };
  const widths = parts.map((p) => { font(p.size); return g.measureText(p.part).width; });
  const all = widths.reduce((a, b) => a + b, 0);
  g.textAlign = 'left';
  let at = x - all / 2;
  parts.forEach((p, i) => {
    font(p.size);
    draw(p.part, at, y + p.down);
    at += widths[i];
  });
  return all;
}

/** Text sprite sized to its text (2x supersampled): h is world height, width follows. */
const probe = document.createElement('canvas').getContext('2d')!;

export function labelSprite(text: string, px = 44, color = '#f3d9a0', h = 0.07): Sprite {
  const SS = 2;
  const tw = Math.ceil(setText(probe, text, px * SS, 0, 0, () => {}));
  const c = document.createElement('canvas');
  c.width = tw + 80;
  c.height = Math.ceil(px * SS * 1.5);
  const g = c.getContext('2d')!;
  g.textBaseline = 'middle';
  g.lineWidth = 10;
  g.lineJoin = 'round'; // a sharp corner would leave spikes at M, N and v
  g.strokeStyle = 'rgba(10,13,18,0.9)';
  g.fillStyle = color;
  setText(g, text, px * SS, c.width / 2, c.height / 2, (part, x, y) => g.strokeText(part, x, y));
  setText(g, text, px * SS, c.width / 2, c.height / 2, (part, x, y) => g.fillText(part, x, y));
  const sp = new Sprite(
    new SpriteMaterial({ map: crisp(new CanvasTexture(c)), transparent: true, depthWrite: false }),
  );
  sp.scale.set((h * c.width) / c.height, h, 1);
  return sp;
}

export interface NodeCardOptions {
  title: string;
  sub?: string;
  shape: 'ellipse' | 'rect';
  stroke: string;
  fill: string;
  ghost?: boolean;
  wPx?: number;
  hPx?: number;
  /** Size of the second line. */
  subPx?: number;
}

/** A flat card texture for a chart world or route node. */
export function nodeCardTexture(o: NodeCardOptions): CanvasTexture {
  const W = o.wPx ?? 512;
  const H = o.hPx ?? 256;
  const SS = 2;
  const c = document.createElement('canvas');
  c.width = W * SS;
  c.height = H * SS;
  const g = c.getContext('2d')!;
  g.scale(SS, SS);
  g.lineWidth = 6;
  g.strokeStyle = o.stroke;
  g.fillStyle = o.fill;
  if (o.ghost) g.setLineDash([18, 14]);
  if (o.shape === 'ellipse') {
    g.beginPath();
    g.ellipse(W / 2, H / 2, W / 2 - 8, H / 2 - 8, 0, 0, 2 * Math.PI);
    g.fill();
    g.stroke();
  } else {
    g.beginPath();
    g.roundRect(8, 8, W - 16, H - 16, 26);
    g.fill();
    g.stroke();
  }
  g.setLineDash([]);
  g.fillStyle = o.ghost ? 'rgba(232,234,240,0.75)' : '#e8eaf0';
  const lines = wrap(o.title, 22);
  const baseY = H / 2 + (o.sub ? -14 : 0) - (lines.length - 1) * 22;
  lines.forEach((ln, i) => setText(g, ln, 40, W / 2, baseY + i * 44, (part, x, y) => g.fillText(part, x, y)));
  if (o.sub) {
    g.fillStyle = 'rgba(152,162,179,0.95)';
    setText(g, o.sub, o.subPx ?? 28, W / 2, baseY + lines.length * 44 + 2, (part, x, y) => g.fillText(part, x, y), 400);
  }
  const tex = new CanvasTexture(c);
  tex.generateMipmaps = false;
  tex.minFilter = LinearFilter;
  tex.magFilter = LinearFilter;
  return tex;
}

function wrap(text: string, max: number): string[] {
  const words = text.split(' ');
  const out: string[] = [];
  let line = '';
  for (const w of words) {
    if ((line + ' ' + w).trim().length > max && line) {
      out.push(line.trim());
      line = w;
    } else line = (line + ' ' + w).trim();
  }
  if (line) out.push(line);
  return out.slice(0, 3);
}

export function esc(s: string): string {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
}

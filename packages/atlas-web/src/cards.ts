/* Canvas-texture helpers for labels and node cards. Presentation only. */
import { CanvasTexture, Sprite, SpriteMaterial } from 'three';

export function labelSprite(text: string, px = 44, color = '#f3d9a0'): Sprite {
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 128;
  const g = c.getContext('2d')!;
  g.font = '600 ' + px + 'px system-ui, sans-serif';
  g.textAlign = 'center';
  g.lineWidth = 10;
  g.strokeStyle = 'rgba(10,13,18,0.9)';
  g.fillStyle = color;
  g.strokeText(text, 256, 78);
  g.fillText(text, 256, 78);
  const sp = new Sprite(new SpriteMaterial({ map: new CanvasTexture(c), transparent: true, depthWrite: false }));
  sp.scale.set(0.28, 0.07, 1);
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
}

/** A flat card texture for a chart world or route node. */
export function nodeCardTexture(o: NodeCardOptions): CanvasTexture {
  const W = o.wPx ?? 512;
  const H = o.hPx ?? 256;
  const c = document.createElement('canvas');
  c.width = W;
  c.height = H;
  const g = c.getContext('2d')!;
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
  g.textAlign = 'center';
  g.fillStyle = o.ghost ? 'rgba(232,234,240,0.75)' : '#e8eaf0';
  g.font = '600 40px system-ui, sans-serif';
  const lines = wrap(o.title, 22);
  const baseY = H / 2 + (o.sub ? -14 : 0) - (lines.length - 1) * 22;
  lines.forEach((ln, i) => g.fillText(ln, W / 2, baseY + i * 44));
  if (o.sub) {
    g.font = '28px system-ui, sans-serif';
    g.fillStyle = 'rgba(152,162,179,0.95)';
    g.fillText(o.sub, W / 2, baseY + lines.length * 44 + 2);
  }
  return new CanvasTexture(c);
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

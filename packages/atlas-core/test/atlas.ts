/* Two starting points for the tests: the live atlas, and the same atlas before
   anybody signed a claim. A signature must not break a test of behavior. */
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import type { AtlasData } from '../src/index.js';
import { loadAtlasFromDir } from '../src/node.js';

export const live = (): AtlasData => loadAtlasFromDir(resolve(dirname(fileURLToPath(import.meta.url)), '../../../../data'));

const restate = (from: string, to: string) => (d: AtlasData): AtlasData => {
  for (const c of Object.values(d.evidence!.claims))
    if (c.editStatus === from) {
      c.editStatus = to;
      delete c.reviewer;
    }
  return d;
};
export const sign = restate('reviewer-ready', 'accepted');
export const load = (): AtlasData => restate('accepted', 'reviewer-ready')(live());
export const changed = (f: (d: AtlasData) => void): AtlasData => {
  const d = load();
  f(d);
  return d;
};

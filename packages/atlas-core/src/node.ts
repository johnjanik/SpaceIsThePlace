/* Node host loader: reads the data directory from disk and assembles AtlasData.
   This entry alone touches the filesystem; the core index stays platform-pure. */
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
import { assembleAtlas } from './data.js';
import type { AtlasData, RawDataFiles } from './types.js';

export function readDataDir(dir: string): RawDataFiles {
  const raw: RawDataFiles = {};
  const walk = (d: string) => {
    for (const name of readdirSync(d)) {
      const p = join(d, name);
      if (statSync(p).isDirectory()) walk(p);
      else if (name.endsWith('.json'))
        raw[relative(dir, p).split(sep).join('/')] = JSON.parse(readFileSync(p, 'utf8'));
    }
  };
  walk(dir);
  return raw;
}

export function loadAtlasFromDir(dir: string): AtlasData {
  return assembleAtlas(readDataDir(dir));
}

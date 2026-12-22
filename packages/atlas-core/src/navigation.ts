/* One selection for every view: an anchor the reader started from and a focus
   they are looking at. Pure state and a link codec; hosts add the camera. */
import type { AtlasData } from './types.js';
import { crossing, type EvidenceFilter } from './evidence.js';

export const VIEWS = ['scaffold', 'worlds', 'route', 'wheel'] as const;
export type ViewName = (typeof VIEWS)[number];

export interface NavState {
  view: ViewName;
  lane: string;
  anchor: string | null;
  /** A record id, or 'floor:<value>' on the scaffold. */
  focus: string | null;
  crossing: string | null;
  filter: EvidenceFilter;
}

export const HOME: NavState = { view: 'scaffold', lane: 'kinddef', anchor: null, focus: null, crossing: null, filter: 'reviewed' };

/** Follow a construction from its source. The anchor stays, the focus moves. */
export function follow(data: AtlasData, nav: NavState, id: string): { nav: NavState; problem: string } {
  const x = crossing(data, id, nav.filter);
  if (!x) return { nav, problem: `Crossing ${id} is not in this build.` };
  if (!x.verdict.ok) return { nav, problem: `${x.label} is unavailable: ${x.verdict.reason}` };
  if (nav.focus !== x.from) return { nav, problem: `${x.label} starts at ${x.from}.` };
  return { nav: { ...nav, anchor: x.from, focus: x.to, crossing: id }, problem: '' };
}

/** Select something. Ends of the open crossing only move the focus; anything else starts over there. */
export function pick(data: AtlasData, nav: NavState, id: string | null): NavState {
  const x = nav.crossing ? crossing(data, nav.crossing, nav.filter) : null;
  if (x && id !== null && (id === x.from || id === x.to || id.startsWith('floor:'))) return { ...nav, focus: id };
  return { ...nav, anchor: id !== null && id.startsWith('floor:') ? null : id, focus: id, crossing: null };
}

/** Where 'return' leads when nothing earlier is remembered: the anchor in the default lens. */
export function origin(nav: NavState): NavState {
  return { ...nav, view: 'scaffold', lane: HOME.lane, focus: nav.anchor, crossing: null };
}

const KEYS = ['view', 'lane', 'anchor', 'focus', 'crossing', 'filter'] as const;

/** Compact link text; defaults are omitted so the home state is an empty string. */
export function encodeNav(nav: NavState): string {
  return KEYS.filter((k) => nav[k] !== null && nav[k] !== HOME[k] && !(k === 'focus' && nav.focus === nav.anchor))
    .map((k) => `${k}=${encodeURIComponent(String(nav[k]))}`)
    .join('&');
}

/** Read a link. Unknown or inconsistent parts are dropped and named, never guessed. */
export function decodeNav(data: AtlasData, text: string): { nav: NavState; problems: string[] } {
  const problems: string[] = [];
  const got = new Map<string, string>();
  for (const part of text.replace(/^#/, '').split('&')) {
    const i = part.indexOf('=');
    if (i <= 0) continue;
    let value = part.slice(i + 1);
    try {
      value = decodeURIComponent(value);
    } catch {
      problems.push(`The link has an unreadable ${part.slice(0, i)}.`);
      continue;
    }
    got.set(part.slice(0, i), value);
  }
  const nav: NavState = { ...HOME };
  const view = got.get('view');
  if (view !== undefined) {
    if ((VIEWS as readonly string[]).includes(view)) nav.view = view as ViewName;
    else problems.push(`There is no view called ${view}.`);
  }
  const lane = got.get('lane');
  if (lane !== undefined) {
    if (data.lanes.some((l) => l.id === lane)) nav.lane = lane;
    else problems.push(`There is no dimension lane called ${lane}.`);
  }
  const filter = got.get('filter');
  if (filter === 'accepted' || filter === 'reviewed') nav.filter = filter;
  else if (filter !== undefined) problems.push(`There is no evidence filter called ${filter}.`);
  const known = (id: string) => data.records.has(id) || /^floor:-?\d+(\.\d+)?$/.test(id);
  for (const k of ['anchor', 'focus'] as const) {
    const id = got.get(k);
    if (id === undefined) continue;
    if (known(id)) nav[k] = id;
    else problems.push(`There is no record ${id}.`);
  }
  if (nav.focus === null) nav.focus = nav.anchor;
  if (nav.anchor === null && nav.focus !== null && !nav.focus.startsWith('floor:')) nav.anchor = nav.focus;
  const cid = got.get('crossing');
  if (cid !== undefined) {
    const x = crossing(data, cid, nav.filter);
    if (!x) problems.push(`There is no crossing ${cid} in this build.`);
    else if (!x.verdict.ok) problems.push(`${x.label} is unavailable: ${x.verdict.reason}`);
    else if (nav.anchor !== x.from || (nav.focus !== x.to && nav.focus !== x.from && !nav.focus?.startsWith('floor:'))) problems.push(`${x.label} runs from ${x.from} to ${x.to}, which this link does not match.`);
    else nav.crossing = cid;
    /* An unusable crossing must not strand the reader at its far end. */
    if (nav.crossing === null) nav.focus = nav.anchor;
  } else if (nav.focus !== null && !nav.focus.startsWith('floor:')) nav.anchor = nav.focus;
  return { nav, problems };
}

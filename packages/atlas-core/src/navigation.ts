/* One selection for every view: an anchor the reader started from and a focus
   they are looking at, plus what is open and which choices are set aside.
   Pure state and a link codec; hosts add the camera. */
import type { AtlasData } from './types.js';
import { crossing, type EvidenceFilter } from './evidence.js';
import { observationSet } from './observation.js';
import { circuitEntries, circuitSet } from './circuit.js';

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
  /** Choices set aside, sorted. */
  withheld: string[];
  /** An open comparison, an observation set or a chart circuit, and the stop in use. Shown in Worlds or as a path in Route. */
  compare: string | null;
  observe: string | null;
}

export const HOME: NavState = {
  view: 'scaffold', lane: 'kinddef', anchor: null, focus: null, crossing: null, filter: 'reviewed', withheld: [], compare: null, observe: null,
};

type Step = { nav: NavState; problem: string };

/** Follow a construction from its source. The anchor stays, the focus moves. */
export function follow(data: AtlasData, nav: NavState, id: string): Step {
  const x = crossing(data, id, nav.filter, nav.withheld);
  if (!x) return { nav, problem: `Crossing ${id} is not in this build.` };
  if (!x.verdict.ok) return { nav, problem: `${x.label} is unavailable: ${x.verdict.reason}` };
  if (nav.focus !== x.from) return { nav, problem: `${x.label} starts at ${x.from}.` };
  return { nav: { ...nav, anchor: x.from, focus: x.to, crossing: id, compare: null, observe: null }, problem: '' };
}

/** The views that can show a comparison. */
const hosts = (view: ViewName) => view === 'worlds' || view === 'route';

/** What an open comparison steps through, in order, and the records it may be entered from. */
export function comparisonStops(data: AtlasData, id: string): { label: string; anchor: string; entries: string[]; stops: string[] } | null {
  const pair = observationSet(data, id);
  if (pair) return { label: pair.label, anchor: pair.anchor, entries: [pair.anchor], stops: pair.observations.map((o) => o.id) };
  const tour = circuitSet(data, id);
  return tour && { label: tour.label, anchor: tour.anchor, entries: circuitEntries(data, tour), stops: tour.stops.map((s) => s.id) };
}

/** Open a comparison at one stop. The focus stays on the record the reader came from. Opens in Route for a reader already there. */
export function compareAt(data: AtlasData, nav: NavState, id: string, observeId?: string): Step {
  const set = comparisonStops(data, id);
  if (!set) return { nav, problem: `Comparison ${id} is not in this build.` };
  if (nav.focus === null || !set.entries.includes(nav.focus)) return { nav, problem: `${set.label} starts at ${set.anchor}.` };
  const observe = observeId ?? set.stops[0];
  if (!set.stops.includes(observe)) return { nav, problem: `${set.label} has no observation ${observe}.` };
  return { nav: { ...nav, view: hosts(nav.view) ? nav.view : 'worlds', anchor: set.anchor, crossing: null, compare: id, observe }, problem: '' };
}

/** The neighbouring observation. The choices in Worlds wrap around; a path in Route has two ends. */
export function stepObservation(data: AtlasData, nav: NavState, d: number): NavState {
  const stops = nav.compare ? comparisonStops(data, nav.compare)?.stops : undefined;
  if (!stops) return nav;
  const i = stops.indexOf(nav.observe!) + d;
  const at = nav.view === 'route' ? Math.max(0, Math.min(stops.length - 1, i)) : (i + stops.length) % stops.length;
  return { ...nav, observe: stops[at] };
}

/** Change view. A comparison moves between Worlds and Route and closes elsewhere, which leaves the reader at its anchor. */
export function visit(nav: NavState, view: ViewName): NavState {
  return hosts(view) || !nav.compare ? { ...nav, view } : { ...nav, view, focus: nav.anchor, compare: null, observe: null };
}

/** Set a choice aside or take it back. */
export function hold(nav: NavState, choice: string, held: boolean): NavState {
  const rest = nav.withheld.filter((c) => c !== choice);
  return { ...nav, withheld: held ? rest : [...rest, choice].sort() };
}

/** Select something. Ends of the open crossing only move the focus; anything else starts over there. */
export function pick(data: AtlasData, nav: NavState, id: string | null): NavState {
  const x = nav.crossing ? crossing(data, nav.crossing, nav.filter) : null;
  if (x && id !== null && (id === x.from || id === x.to || id.startsWith('floor:'))) return { ...nav, focus: id };
  if (nav.compare && id === nav.anchor) return nav;
  return { ...nav, anchor: id !== null && id.startsWith('floor:') ? null : id, focus: id, crossing: null, compare: null, observe: null };
}

/** Where 'return' leads when nothing earlier is remembered: the start of a crossing, or the record a comparison was entered from, in the default lens. */
export function origin(nav: NavState): NavState {
  const at = nav.compare ? nav.focus : nav.anchor;
  return { ...nav, view: 'scaffold', lane: HOME.lane, anchor: at, focus: at, crossing: null, compare: null, observe: null };
}

const KEYS = ['view', 'lane', 'anchor', 'focus', 'crossing', 'filter', 'compare', 'observe'] as const;

/** Compact link text; defaults are omitted so the home state is an empty string. */
export function encodeNav(nav: NavState): string {
  const parts = KEYS.filter((k) => nav[k] !== null && nav[k] !== HOME[k] && !(k === 'focus' && nav.focus === nav.anchor) && !(k === 'view' && nav.compare && nav.view === 'worlds'))
    .map((k) => `${k}=${encodeURIComponent(String(nav[k]))}`);
  if (nav.withheld.length) parts.push('without=' + nav.withheld.map(encodeURIComponent).join(','));
  return parts.join('&');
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
  let nav: NavState = { ...HOME };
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
  const choices = new Set(Object.values(data.evidence?.applications ?? {}).flatMap((a) => a.choices.map((c) => c.id)));
  for (const c of new Set((got.get('without') ?? '').split(',').filter(Boolean))) {
    if (choices.has(c)) nav = hold(nav, c, false);
    else problems.push(`There is no choice called ${c}.`);
  }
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
  const cmp = got.get('compare');
  if (cid !== undefined) {
    const x = crossing(data, cid, nav.filter, nav.withheld);
    if (!x) problems.push(`There is no crossing ${cid} in this build.`);
    else if (!x.verdict.ok) problems.push(`${x.label} is unavailable: ${x.verdict.reason}`);
    else if (nav.anchor !== x.from || (nav.focus !== x.to && nav.focus !== x.from && !nav.focus?.startsWith('floor:'))) problems.push(`${x.label} runs from ${x.from} to ${x.to}, which this link does not match.`);
    else nav.crossing = cid;
    /* An unusable crossing must not strand the reader at its far end. */
    if (nav.crossing === null) nav.focus = nav.anchor;
  } else if (nav.focus !== null && !nav.focus.startsWith('floor:')) nav.anchor = nav.focus;
  if (cmp !== undefined && nav.crossing === null) {
    const step = compareAt(data, nav, cmp, got.get('observe'));
    if (step.problem) problems.push(step.problem);
    nav = step.nav;
  }
  return { nav, problems };
}

/** Take up a remembered state, which an earlier build may have saved with fewer fields or with names that are gone.
    Unlike a link, it may hold an open crossing whose choice was set aside since. */
export function reviveNav(data: AtlasData, saved: Partial<NavState>): { nav: NavState; problems: string[] } {
  const { filter, withheld, ...rest } = { ...HOME, ...saved };
  const place = decodeNav(data, encodeNav({ ...HOME, ...rest }));
  const evidence = decodeNav(data, encodeNav({ ...HOME, filter, withheld }));
  return {
    nav: { ...place.nav, filter: evidence.nav.filter, withheld: evidence.nav.withheld },
    problems: [...place.problems, ...evidence.problems],
  };
}

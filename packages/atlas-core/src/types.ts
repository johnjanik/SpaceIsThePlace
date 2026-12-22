/* Schema 0.1.0 types. See data/schema/SCHEMA.md; changes here track schemaVersion bumps. */
import type { EvidenceView } from './evidence.js';

export type RecordStatus = 'registered' | 'intake' | 'ghost';
export type Panel = 'cls' | 'base' | 'obs';
export type ChipKind = 'kept' | 'changed' | 'lost' | 'gained';

export interface Principle {
  id: string;
  name: string;
  cycleOrder: number;
  color: string;
  defaultLane: string; // a lane id, or the sentinel 'defaultDimLane'
  displayDivisor: number;
}

export interface PrincipleCardRow {
  text: string;
  rank: string;
}

export interface RecordEntry {
  id: string;
  label?: string;
  name: string;
  kind: string;
  status: RecordStatus;
  panel?: Panel;
  text: string;
  src: string;
  measurements?: Record<string, number>;
  defaultDimLane?: string;
  dimPark?: string;
  principles?: Record<string, PrincipleCardRow>;
  principleParks?: Record<string, string>;
  conjectural?: Record<string, number>;
}

export interface UiLane {
  id: string;
  ln: string | null; // LANES.md lane id; null for the kind-default pseudo-lane
  name: string;
  note: string;
}

export interface SamenessNotion {
  id: string;
  name: string;
  domain: string;
  status: string;
}

export interface EdgeCard {
  dir: string;
  status: string;
  text: string;
  src: string;
}

export interface RelationEdge {
  id: string;
  a: string;
  b: string;
  label: string;
  card: EdgeCard;
}

export interface ChartWorldCard {
  kind: string;
  title: string;
  body: string;
  extra?: string;
}

export interface ChartInteriorColumn {
  id: string;
  label: string;
  ghost: boolean;
}

export interface ChartWorld {
  x: number;
  y: number;
  rx: number;
  ry: number;
  shape: 'ellipse' | 'rect';
  name: string;
  fill: string;
  stroke: string;
  card: ChartWorldCard;
  ops: { label: string; text: string }[];
  interior?: { w: number; h: number; cols: ChartInteriorColumn[] };
  ghost?: boolean;
  tag?: string;
}

export interface ChartEdge {
  id: string;
  from: string;
  to: string;
  p0: [number, number];
  c: [number, number];
  p1: [number, number];
  label: string;
  dashed: boolean;
  both?: boolean;
  scope?: boolean;
  /** 0.1.1: what backs the drawn edge; absence means unreviewed, never assumed supported. */
  support?: { kind: 'claims' | 'navigation'; refs?: string[]; note?: string };
  card: { title: string; dir: string; status: string; body: string };
}

export interface ChartDotRef {
  ref: string;
  col?: string;
}

export interface ChartObjectEdge {
  over: string;
  a: string;
  b: string;
  dashed: boolean;
  scope?: boolean;
  label: string;
  text: string;
}

export interface ChartIdentity {
  name: string;
  blurb: string;
  dots: Record<string, ChartDotRef | null>;
  edges: ChartObjectEdge[];
}

export interface Chart {
  schemaVersion: string;
  id: string;
  name: string;
  note: string;
  worlds: Record<string, ChartWorld>;
  edges: ChartEdge[];
  identities: Record<string, ChartIdentity>;
}

export interface RouteNode {
  x: number;
  y: number;
  label: string;
  ghost?: boolean;
  ref?: string;
}

export interface RouteStep {
  title: string;
  text: string;
  same: string;
  forgot: string;
  back: string;
  chips: [string, ChipKind, string][];
  nodes: string[];
  link?: number;
  refs: string;
}

export interface Route {
  schemaVersion: string;
  id: string;
  name: string;
  source: string;
  nodes: Record<string, RouteNode>;
  links: { a: string; b: string; label: string; dashed?: boolean }[];
  steps: RouteStep[];
}

export interface WheelView {
  schemaVersion: string;
  records: string[];
  divisors: Record<string, number>;
  principleLanes: Record<string, string>;
}

export interface ScaffoldView {
  schemaVersion: string;
  placed: string[];
  gutter: string[];
  badges: {
    floorValue: number;
    lanes: string[];
    card: { title: string; text: string; src: string };
  }[];
  panelTitles: Record<Panel, string>;
}

export interface AtlasData {
  records: Map<string, RecordEntry>;
  principles: Principle[]; // sorted by cycleOrder
  lanes: UiLane[];
  sameness: SamenessNotion[];
  edges: RelationEdge[];
  chartOrder: string[];
  charts: Map<string, Chart>;
  route: Route;
  wheelView: WheelView;
  scaffoldView: ScaffoldView;
  /** Derived evidence projection; absent in builds without the preview. */
  evidence?: EvidenceView;
}

/** Raw parsed JSON of the data directory, keyed by file path as in SCHEMA.md. */
export type RawDataFiles = Record<string, unknown>;

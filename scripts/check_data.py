#!/usr/bin/env python3
"""Validate the data/ directory against data/schema/SCHEMA.md (version 0.1.0)."""
import json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
fails = []

def load(rel):
    with open(DATA / rel, encoding="utf-8") as f:
        return json.load(f)

def fail(msg):
    fails.append(msg)

records = {r["id"]: r for r in load("entities/records.json")["records"]}
principles = load("entities/principles.json")["principles"]
lanes = load("entities/lanes.json")["lanes"]
sameness = load("entities/sameness.json")["notions"]
edges = load("relations/edges.json")["edges"]
chart_order = load("charts/index.json")["order"]
charts = {cid: load(f"charts/{cid}.json") for cid in chart_order}
route = load("routes/prime-to-adele.json")
wheel = load("views/wheel.json")
scaffold = load("views/scaffold.json")

# records
STATUSES = {"registered", "intake", "ghost"}
for rid, r in records.items():
    for field in ("name", "kind", "status", "text", "src"):
        if not r.get(field):
            fail(f"record {rid}: missing {field}")
    if r.get("status") not in STATUSES:
        fail(f"record {rid}: bad status {r.get('status')}")

# principles: cycle orders 1..n
orders = sorted(p["cycleOrder"] for p in principles)
if orders != list(range(1, len(principles) + 1)):
    fail(f"principles: cycleOrder not 1..n: {orders}")
pids = {p["id"] for p in principles}

# relations edges
for e in edges:
    for end in (e["a"], e["b"]):
        if end not in records:
            fail(f"relations edge {e['id']}: endpoint {end} unresolved")

# charts
for cid, ch in charts.items():
    worlds = ch["worlds"]
    eids = set()
    for e in ch["edges"]:
        eids.add(e["id"])
        if e["from"] not in worlds or e["to"] not in worlds:
            fail(f"chart {cid} edge {e['id']}: endpoint missing")
    for k, ident in ch.get("identities", {}).items():
        for wid, dot in ident["dots"].items():
            if wid not in worlds:
                fail(f"chart {cid} identity {k}: world {wid} missing")
            if dot is not None and dot["ref"] not in records:
                fail(f"chart {cid} identity {k}: ref {dot['ref']} unresolved")
        for oe in ident["edges"]:
            if oe["over"] not in eids:
                fail(f"chart {cid} identity {k}: over {oe['over']} missing")
            for end in (oe["a"], oe["b"]):
                if ident["dots"].get(end) is None:
                    fail(f"chart {cid} identity {k}: object edge endpoint {end} has no dot")

# route
nodes = route["nodes"]
for nid, n in nodes.items():
    if "ref" in n and n["ref"] not in records:
        fail(f"route node {nid}: ref {n['ref']} unresolved")
for lk in route["links"]:
    if lk["a"] not in nodes or lk["b"] not in nodes:
        fail("route link endpoint missing")
for i, s in enumerate(route["steps"]):
    if len(s["chips"]) != 5:
        fail(f"route step {i}: {len(s['chips'])} chips, want 5")
    for ch_ in s["chips"]:
        if ch_[0] not in pids:
            fail(f"route step {i}: chip principle {ch_[0]} unknown")
        if ch_[1] not in ("kept", "changed", "lost", "gained"):
            fail(f"route step {i}: chip kind {ch_[1]} unknown")
    for nid in s["nodes"]:
        if nid not in nodes:
            fail(f"route step {i}: node {nid} missing")
    if "link" in s and not (0 <= s["link"] < len(route["links"])):
        fail(f"route step {i}: link index out of range")

# wheel view
div = wheel["divisors"]
for rid in wheel["records"]:
    r = records.get(rid)
    if not r:
        fail(f"wheel: record {rid} unresolved"); continue
    for p in principles:
        P = p["id"]
        lane = wheel["principleLanes"][P]
        lane = r.get("defaultDimLane") if lane == "defaultDimLane" else lane
        v = (r.get("measurements") or {}).get(lane)
        parked = (r.get("principleParks") or {}).get(P) or (P == "D" and r.get("dimPark"))
        if v is None and not parked:
            fail(f"wheel: {rid} principle {P} has neither value nor park reason")
        if v is not None and abs(v) > div[P] + 1e-9:
            fail(f"wheel: {rid} {P} value {v} exceeds divisor {div[P]}")

# scaffold view
for rid in scaffold["placed"] + scaffold["gutter"]:
    if rid not in records:
        fail(f"scaffold: record {rid} unresolved")
for rid in scaffold["placed"]:
    r = records[rid]
    if not r.get("defaultDimLane") or r["defaultDimLane"] not in (r.get("measurements") or {}):
        fail(f"scaffold: placed record {rid} lacks default-lane measurement")
known_ln = {l["ln"] for l in lanes if l["ln"]}
for rid, r in records.items():
    for k in (r.get("measurements") or {}):
        if k.startswith("LN-D") and k not in known_ln:
            fail(f"record {rid}: dimension lane {k} not in lanes.json")

print(f"records {len(records)} · principles {len(principles)} · lanes {len(lanes)} · "
      f"sameness {len(sameness)} · charts {len(charts)} · chart edges "
      f"{sum(len(c['edges']) for c in charts.values())} · relations {len(edges)} · "
      f"route steps {len(route['steps'])} · wheel records {len(wheel['records'])} · "
      f"scaffold placed {len(scaffold['placed'])} + gutter {len(scaffold['gutter'])}")
if fails:
    print("\nFAIL:")
    for m in fails:
        print(" -", m)
    sys.exit(1)
print("OK: data validates against schema 0.1.0")

# bundle freshness
bundle_path = DATA / "bundle.js"
if bundle_path.exists():
    txt = bundle_path.read_text(encoding="utf-8")
    payload = txt[txt.index("window.ATLAS_DATA=") + len("window.ATLAS_DATA="):].rstrip().rstrip(";")
    bundled = json.loads(payload)
    fresh = {}
    for p in sorted(DATA.rglob("*.json")):
        fresh[p.relative_to(DATA).as_posix()] = json.load(open(p, encoding="utf-8"))
    if bundled != fresh:
        print("FAIL: data/bundle.js is stale; run scripts/build_bundle.py")
        sys.exit(1)
    print("OK: bundle.js matches data/*.json")
else:
    print("note: no data/bundle.js (offline fallback absent)")

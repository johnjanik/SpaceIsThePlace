#!/usr/bin/env python3
"""Validate the data/ directory against data/schema/SCHEMA.md (version 0.1.2).

Honors ATLAS_DATA_DIR so the self-test (scripts/check_data_selftest.py) can run
this validator against deliberately broken copies of the data.
"""
import json, os, re, sys, pathlib
from math import isqrt

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = pathlib.Path(os.environ.get("ATLAS_DATA_DIR", ROOT / "data"))
fails = []

def load(rel):
    with open(DATA / rel, encoding="utf-8") as f:
        return json.load(f)

def load_jsonl(rel):
    path = DATA / rel
    if not path.exists():
        fail(f"{rel}: missing (schema 0.1.1 requires it; an empty file is valid)")
        return []
    out = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                fail(f"{rel} line {n}: not valid JSON ({e})")
    return out

def fail(msg):
    fails.append(msg)

def dup_check(items, what):
    seen = set()
    for i in items:
        if i in seen:
            fail(f"duplicate {what} {i}")
        seen.add(i)

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")

def person_check(entry, ctx, accepted):
    p = entry.get("proposer")
    if not isinstance(p, dict) or p.get("kind") not in ("human", "llm", "script") or not p.get("name"):
        fail(f"{ctx}: proposer needs kind (human | llm | script) and name")
    if accepted:
        r = entry.get("reviewer")
        if not isinstance(r, dict) or not r.get("name"):
            fail(f"{ctx}: accepted without reviewer")

# ---------- load (raw lists first, so duplicate IDs cannot vanish into maps) ----------
records_raw = load("entities/records.json")["records"]
dup_check([r["id"] for r in records_raw], "record id")
records = {r["id"]: r for r in records_raw}
principles = load("entities/principles.json")["principles"]
dup_check([p["id"] for p in principles], "principle id")
lanes = load("entities/lanes.json")["lanes"]
dup_check([l["id"] for l in lanes], "lane id")
sameness = load("entities/sameness.json")["notions"]
dup_check([s["id"] for s in sameness], "sameness notion id")
edges = load("relations/edges.json")["edges"]
dup_check([e["id"] for e in edges], "relations edge id")
edgetypes = load("entities/edgetypes.json")["families"]
dup_check([f["id"] for f in edgetypes], "edge-type family id")
et_subtypes = {}
for f in edgetypes:
    if not f.get("subtypes") or not all((f.get(k) or "").strip() for k in ("name", "requires", "licenses", "forbids", "citations")):
        fail(f"edge-type {f.get('id')}: incomplete registry entry")
    et_subtypes[f["id"]] = set(f.get("subtypes") or [])
chart_order = load("charts/index.json")["order"]
charts = {cid: load(f"charts/{cid}.json") for cid in chart_order}
route = load("routes/prime-to-adele.json")
wheel = load("views/wheel.json")
scaffold = load("views/scaffold.json")
decisions = load_jsonl("decisions/log.jsonl")
crosswalk = load_jsonl("review/crosswalk.jsonl")
claims = load_jsonl("claims/claims.jsonl")

# ---------- schema stamps: additive 0.1.x only; 0.2 is a protocol event ----------
for rel in ("entities/records.json",):
    stamp = load(rel).get("schemaVersion", "")
    if not re.match(r"^0\.1\.", stamp):
        fail(f"{rel}: schemaVersion {stamp} outside the 0.1.x family")

# ---------- records ----------
STATUSES = {"registered", "intake", "ghost"}
for rid, r in records.items():
    for field in ("name", "kind", "status", "text", "src"):
        if not r.get(field):
            fail(f"record {rid}: missing {field}")
    if r.get("status") not in STATUSES:
        fail(f"record {rid}: bad status {r.get('status')}")

# ---------- principles: cycle orders 1..n ----------
orders = sorted(p["cycleOrder"] for p in principles)
if orders != list(range(1, len(principles) + 1)):
    fail(f"principles: cycleOrder not 1..n: {orders}")
pids = {p["id"] for p in principles}

# ---------- relations edges ----------
for e in edges:
    for end in (e["a"], e["b"]):
        if end not in records:
            fail(f"relations edge {e['id']}: endpoint {end} unresolved")
    # 0.1.2: optional typed references (ET registry); legacy untyped edges stay valid
    for t in e.get("etypes") or []:
        fam = t.get("family")
        ctx2 = f"relations edge {e['id']} etype"
        if fam not in et_subtypes:
            fail(f"{ctx2}: unknown family {fam}")
        elif t.get("subtype") not in et_subtypes[fam]:
            fail(f"{ctx2}: unknown subtype {t.get('subtype')} for {fam}")
        if fam == "ET05" and not (t.get("params") or {}).get("family"):
            fail(f"{ctx2}: ET05 requires params.family (the compactification or ambient family)")
edge_ids = {e["id"] for e in edges}

# ---------- decision log: shape, authorship, replay ----------
DEC_ACTIONS = {"baseline", "register", "alias", "merge", "split", "specialize", "retire", "open", "revert"}
dup_check([d.get("event") for d in decisions], "decision event")
retired = {}         # id -> event that retired it
redirect = {}        # id -> ("id", successor) or ("split", successors, mapping-or-None)
effects = {}         # event -> (retired ids, redirected ids) for revert
known = set()        # baseline ids plus successors of accepted events
all_accepted_successors = []
if decisions and decisions[0].get("action") != "baseline":
    fail("decision log: a non-empty log must start with a baseline event (WP0)")
for idx, d in enumerate(decisions):
    ev = d.get("event") or "<unnamed>"
    ctx = f"decision {ev}"
    action = d.get("action")
    status = d.get("status")
    preds = d.get("predecessors") or []
    succs = d.get("successors") or []
    if action not in DEC_ACTIONS:
        fail(f"{ctx}: bad action {action}")
        continue
    if status not in ("proposed", "accepted", "rejected"):
        fail(f"{ctx}: bad status {status}")
    if not DATE_RE.match(d.get("date") or ""):
        fail(f"{ctx}: bad or missing date")
    for field in ("scope", "reason", "evidence"):
        if not d.get(field) and action != "revert":
            fail(f"{ctx}: missing {field}")
    person_check(d, ctx, accepted=(status == "accepted"))
    # per-action shape
    if action == "baseline":
        if idx != 0:
            fail(f"{ctx}: baseline only as the first event")
        if preds or len(succs) < 1:
            fail(f"{ctx}: baseline needs no predecessors and the full id list as successors")
        if status != "accepted":
            fail(f"{ctx}: baseline must be accepted")
        known.update(succs)
        continue
    if action == "register":
        if idx == 0:
            fail(f"{ctx}: register cannot be the first event (that is the baseline)")
        if preds or len(succs) < 1:
            fail(f"{ctx}: register needs no predecessors and at least 1 successor")
        if status == "accepted":
            for s_ in succs:
                if s_ in retired:
                    fail(f"{ctx}: retired id {s_} cannot be re-registered")
                elif s_ in known:
                    fail(f"{ctx}: id {s_} is already known to the log")
            known.update(succs)
            all_accepted_successors.extend((ev, s_) for s_ in succs)
        continue
    if action == "alias" and (len(preds) != 1 or succs or not d.get("spellings")):
        fail(f"{ctx}: alias needs 1 predecessor, 0 successors and spellings")
    if action == "merge" and (len(preds) < 2 or len(succs) != 1):
        fail(f"{ctx}: merge needs at least 2 predecessors and exactly 1 successor")
    if action == "split":
        if len(preds) != 1 or len(succs) < 2:
            fail(f"{ctx}: split needs 1 predecessor and at least 2 successors")
        mp = d.get("mapping")
        if mp is not None:
            for k, v in mp.items():
                if v not in succs:
                    fail(f"{ctx}: mapping {k} -> {v} is not a successor")
    if action == "specialize" and (len(preds) != 1 or len(succs) < 1):
        fail(f"{ctx}: specialize needs 1 predecessor and at least 1 successor")
    if action == "retire" and (len(preds) != 1 or len(succs) > 1):
        fail(f"{ctx}: retire needs 1 predecessor and at most 1 successor")
    if action == "open" and (len(preds) < 1 or succs):
        fail(f"{ctx}: open needs at least 1 predecessor and no successors")
    if action == "revert" and not d.get("reverts"):
        fail(f"{ctx}: revert needs the event it reverts")
    if status != "accepted":
        continue
    # replay
    if action == "revert":
        target = d.get("reverts")
        if target not in effects:
            fail(f"{ctx}: reverts {target}, which is no earlier accepted event with effects")
        else:
            undo_ret, undo_red = effects.pop(target)
            for i in undo_ret:
                retired.pop(i, None)
            for i in undo_red:
                redirect.pop(i, None)
        continue
    for p in preds:
        if p in retired:
            fail(f"{ctx}: retired id {p} used as predecessor (retired by {retired[p]})")
        elif p not in known:
            fail(f"{ctx}: predecessor {p} unknown (not in the baseline, never introduced)")
    for s in succs:
        if s in retired:
            fail(f"{ctx}: retired id {s} reused as successor")
        known.add(s)
    all_accepted_successors.extend((ev, s) for s in succs)
    ev_ret, ev_red = [], []
    if action == "merge":
        for p in preds:
            if p != succs[0]:
                retired[p] = ev; redirect[p] = ("id", succs[0]); ev_ret.append(p); ev_red.append(p)
    elif action == "split":
        p = preds[0]
        retired[p] = ev; redirect[p] = ("split", succs, d.get("mapping")); ev_ret.append(p); ev_red.append(p)
    elif action == "retire":
        p = preds[0]
        retired[p] = ev; ev_ret.append(p)
        if succs:
            redirect[p] = ("id", succs[0]); ev_red.append(p)
    effects[ev] = (ev_ret, ev_red)

for rid, ev in retired.items():
    if rid in records:
        fail(f"decision {ev}: retired id {rid} still present in records.json")
for ev, s in all_accepted_successors:
    if s not in records and s not in retired:
        fail(f"decision {ev}: successor {s} not live in records.json and never retired")
for rid in sorted(known - set(retired)):
    if rid not in records:
        fail(f"decision log: id {rid} is live per the log but missing from records.json (silent deletion)")

def resolve(rid, ctx, context=None, trail=()):
    """Follow the redirect map from rid to live record id(s); report breaks."""
    seen = set(trail)
    cur = rid
    while True:
        if cur in seen:
            fail(f"{ctx}: redirect cycle at {cur}")
            return None
        seen.add(cur)
        if cur in records:
            return [cur]
        step = redirect.get(cur)
        if step is None:
            fail(f"{ctx}: redirect target {cur} not live")
            return None
        if step[0] == "id":
            cur = step[1]
        else:
            # Audit every branch without context. A component key may
            # disambiguate a split, but cannot mask a cycle on a sibling.
            chosen = (step[2] or {}).get(context)
            out = []
            for s in ([chosen] if chosen else step[1]):
                got = resolve(s, ctx, context, seen)
                if got:
                    out.extend(got)
            return list(dict.fromkeys(out))

for rid in list(redirect):
    resolve(rid, f"decision {retired.get(rid, '?')}")

# ---------- crosswalk ----------
XW_REL = {"defines", "illustrates", "compares", "qualifies", "mentions"}
XW_RES = {"resolved", "partial", "ambiguous", "missing", "out-of-scope"}
dup_check([c.get("key") for c in crosswalk], "crosswalk key")
for c in crosswalk:
    key = c.get("key") or "<unkeyed>"
    ctx = f"crosswalk {key}"
    parent = c.get("parent")
    if not parent or not key.startswith(parent + "#") or key == parent + "#":
        fail(f"{ctx}: key must be <parent>#<slug> with parent {parent}")
    for field in ("spelling", "locator"):
        if not c.get(field):
            fail(f"{ctx}: missing {field}")
    for m in c.get("maps") or []:
        if m.get("rel") not in XW_REL:
            fail(f"{ctx}: bad rel {m.get('rel')}")
        if m.get("type") not in ("record", "review"):
            fail(f"{ctx}: bad map type {m.get('type')}")
        elif not m.get("to"):
            fail(f"{ctx}: map missing target")
        elif m["type"] == "record" and m["to"] not in records:
            if m["to"] in redirect:
                options = resolve(m["to"], ctx, key)
                if options and len(options) > 1 and c.get("resolution") == "resolved":
                    fail(f"{ctx}: ambiguous split {m['to']} -> {options}")
            else:
                fail(f"{ctx}: target {m['to']} unresolved")
    res = c.get("resolution")
    if res not in XW_RES:
        fail(f"{ctx}: bad resolution {res}")
    elif res != "resolved" and not c.get("reason"):
        fail(f"{ctx}: resolution {res} requires a reason")
    person_check(c, ctx, accepted=False)

# ---------- claims ----------
MATH_STATUS = {"established", "conjectural", "contested", "unknown"}
EDIT_STATUS = {"draft", "evidence-pending", "reviewer-ready", "accepted", "na", "blocked", "superseded"}
dup_check([c.get("id") for c in claims], "claim id")
claim_ids = {c.get("id") for c in claims}
domains = {}
edge_claims = {}
known_ln = {l["ln"] for l in lanes if l.get("ln")}
# the lane registry of record is docs/LANES.md; claims may cite any registered lane
lanes_md = ROOT / "docs" / "LANES.md"
registry_ln = set(re.findall(r"LN-[A-Z]+\d+", lanes_md.read_text(encoding="utf-8"))) if lanes_md.exists() else None
for c in claims:
    cid = c.get("id") or "<unnamed>"
    ctx = f"claim {cid}"
    if not str(cid).startswith("CLM-"):
        fail(f"{ctx}: id must start with CLM-")
    sub = c.get("subject") or {}
    st = sub.get("type")
    ref = sub.get("ref")
    domain = c.get("domain", {})
    if not isinstance(domain, dict) or any(not k.strip() or
            not (type(v) is int or isinstance(v, str) and v.strip()) for k, v in domain.items()):
        fail(f"{ctx}: domain must be a flat object of integers or nonempty strings")
        domain = {}
    if "prime" in domain:
        p = domain["prime"]
        if type(p) is not int or p < 2 or any(p % i == 0 for i in range(2, isqrt(p)+1)):
            fail(f"{ctx}: invalid domain.prime {p}")
    if "primeClass" in domain and (domain["primeClass"] != "odd" or "prime" in domain):
        fail(f"{ctx}: invalid or conflicting primeClass")
    key = (st, sub.get("chart"), ref, sub.get("lane"), c.get("predicate"))
    domains.setdefault(key, []).append((cid, domain))
    if st == "record":
        if ref not in records:
            fail(f"{ctx}: subject record {ref} unresolved")
        lane = sub.get("lane")
        if lane is not None:
            if not str(lane).startswith("LN-"):
                fail(f"{ctx}: lane {lane} is not an LN- id")
            elif registry_ln is not None and lane not in registry_ln:
                fail(f"{ctx}: lane {lane} not in the LANES.md registry")
    elif st == "edge":
        if ref not in edge_ids:
            fail(f"{ctx}: subject edge {ref} unresolved")
    elif st == "chart-edge":
        chart = sub.get("chart")
        if chart not in charts:
            fail(f"{ctx}: subject chart {chart} unresolved")
        elif ref not in {e["id"] for e in charts[chart]["edges"]}:
            fail(f"{ctx}: subject chart edge {ref} unresolved in {chart}")
        else:
            identity = domain.get("identity")
            if identity is not None:
                instance = charts[chart].get("identities", {}).get(identity, {})
                if not any(link["over"] == ref for link in instance.get("edges", [])):
                    fail(f"{ctx}: identity {identity} does not use {chart}/{ref}")
            edge_claims.setdefault((chart, ref), set()).add(cid)
    elif st == "route-step":
        if not isinstance(ref, int) or not (0 <= ref < len(route["steps"])):
            fail(f"{ctx}: subject route step {ref} out of range")
    else:
        fail(f"{ctx}: bad subject type {st}")
    for field in ("predicate", "value", "hypotheses", "source"):
        if not c.get(field):
            fail(f"{ctx}: missing {field}")
    if c.get("mathStatus") not in MATH_STATUS:
        fail(f"{ctx}: bad mathStatus {c.get('mathStatus')}")
    es = c.get("editStatus")
    if es not in EDIT_STATUS:
        fail(f"{ctx}: bad editStatus {es}")
    elif es in ("na", "blocked", "superseded") and not c.get("reason"):
        fail(f"{ctx}: editStatus {es} requires a reason")
    person_check(c, ctx, accepted=(es == "accepted"))
    for dep in c.get("dependsOn") or []:
        if dep not in claim_ids:
            fail(f"{ctx}: dependsOn {dep} unresolved")

for key, rows in domains.items():
    if len(rows) < 2:
        continue
    seen = {}
    for claim_id, domain in rows:
        if not domain:
            fail(f"claim {claim_id}: repeated {key[-1]} requires domain")
        token = tuple(sorted(domain.items()))
        if token in seen:
            fail(f"claim {claim_id}: duplicate domain for {key[-1]} with {seen[token]}")
        seen[token] = claim_id

# ---------- derived review view: generated, never authored ----------
review_path = DATA / "views/review.json"
if review_path.exists():
    import importlib.util as _ilu
    _spec = _ilu.spec_from_file_location("build_review_view", ROOT / "scripts/build_review_view.py")
    _mod = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_mod)
    if json.load(open(review_path, encoding="utf-8")) != _mod.build(DATA):
        fail("views/review.json is stale; run scripts/build_review_view.py (then build_bundle.py)")
else:
    fail("views/review.json missing; run scripts/build_review_view.py")

# ---------- Stacks corpus sidecar: citation audit and internal consistency ----------
corpus_dir = DATA / "corpus/stacks"
if (corpus_dir / "tags.txt").exists():
    stacks_tags = set()
    for line in open(corpus_dir / "tags.txt", encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            stacks_tags.add(line.split(",", 1)[0])
    tag_re = re.compile(r"stacks\.math\.columbia\.edu/tag/([0-9A-Z]{4})|Tag ([0-9A-Z]{4})")
    for p in sorted(DATA.rglob("*")):
        if p.suffix not in (".json", ".jsonl") or "corpus" in p.parts or p.name == "bundle.js":
            continue
        for mm in tag_re.finditer(p.read_text(encoding="utf-8", errors="ignore")):
            cited = mm.group(1) or mm.group(2)
            if cited not in stacks_tags:
                fail(f"{p.relative_to(DATA)}: cited Stacks tag {cited} is not in the Stacks tags file")
    rows = [json.loads(l) for l in open(corpus_dir / "corpus.jsonl", encoding="utf-8") if l.strip()]
    if not rows or not rows[0].get("meta") or not rows[0].get("upstreamSha"):
        fail("corpus/stacks/corpus.jsonl: first line must be the meta record with upstreamSha")
    else:
        citems = rows[1:]
        dup_check([c.get("tag") for c in citems], "corpus item tag")
        have = {c.get("tag") for c in citems}
        for seed in rows[0].get("seeds") or []:
            if seed not in have:
                fail(f"corpus/stacks: seed {seed} has no corpus item")
        for c in citems:
            for dep in c.get("dependsOn") or []:
                if dep not in stacks_tags:
                    fail(f"corpus/stacks item {c.get('tag')}: dependsOn {dep} not in the Stacks tags file")

# ---------- charts ----------
for cid, ch in charts.items():
    worlds = ch["worlds"]
    eids = set()
    dup_check([e["id"] for e in ch["edges"]], f"chart {cid} edge id")
    for e in ch["edges"]:
        eids.add(e["id"])
        if e["from"] not in worlds or e["to"] not in worlds:
            fail(f"chart {cid} edge {e['id']}: endpoint missing")
        sup = e.get("support")
        ctx = f"chart {cid} edge {e['id']}"
        expected = edge_claims.get((cid, e["id"]), set())
        refs = []
        if sup is not None:
            if not isinstance(sup, dict) or sup.get("kind") not in ("claims", "navigation"):
                fail(f"{ctx}: bad support kind")
            elif sup["kind"] == "claims":
                refs = sup.get("refs")
                if not isinstance(refs, list) or not refs or not all(isinstance(r, str) for r in refs):
                    fail(f"{ctx}: support requires a nonempty list of claim IDs")
                    refs = []
                dup_check(refs, f"{ctx} support claim")
                for ref in refs:
                    if ref not in claim_ids:
                        fail(f"{ctx}: support claim {ref} unresolved")
                    elif ref not in expected:
                        fail(f"{ctx}: support claim {ref} targets a different subject")
        for missing in sorted(expected.difference(refs)):
            fail(f"{ctx}: missing support for {missing}")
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

# ---------- route ----------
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

# ---------- wheel view ----------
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

# ---------- scaffold view ----------
for rid in scaffold["placed"] + scaffold["gutter"]:
    if rid not in records:
        fail(f"scaffold: record {rid} unresolved")
for rid in scaffold["placed"]:
    r = records[rid]
    if not r.get("defaultDimLane") or r["defaultDimLane"] not in (r.get("measurements") or {}):
        fail(f"scaffold: placed record {rid} lacks default-lane measurement")
for rid, r in records.items():
    for k in (r.get("measurements") or {}):
        if k.startswith("LN-D") and k not in known_ln:
            fail(f"record {rid}: dimension lane {k} not in lanes.json")

print(f"records {len(records)} · principles {len(principles)} · lanes {len(lanes)} · "
      f"sameness {len(sameness)} · charts {len(charts)} · chart edges "
      f"{sum(len(c['edges']) for c in charts.values())} · relations {len(edges)} · "
      f"route steps {len(route['steps'])} · wheel records {len(wheel['records'])} · "
      f"scaffold placed {len(scaffold['placed'])} + gutter {len(scaffold['gutter'])} · "
      f"decisions {len(decisions)} · crosswalk {len(crosswalk)} · claims {len(claims)}")
if fails:
    print("\nFAIL:")
    for m in fails:
        print(" -", m)
    sys.exit(1)
print("OK: data validates against schema 0.1.2")

# bundle freshness (app-facing *.json only; .jsonl review artifacts are not bundled)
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

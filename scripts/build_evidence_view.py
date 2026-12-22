#!/usr/bin/env python3
"""Generate data/views/evidence.json, the viewer's evidence projection (VI00b).

Inputs: docs/review/applications/*.json (proposed typed applications), the claim
stream, records, relations, the edge-type registry, docs/LANES.md and the R05
signature table. Output: only what those applications reach. Each claim comes
with its prerequisite closure, hypotheses, source and both statuses.

The projection accepts nothing. A blocked claim may appear as an explanation;
whether it supports a step is decided by the queries in packages/atlas-core.
Deterministic: no timestamps, sorted claims. Run after a change to any input,
then scripts/build_bundle.py and scripts/check_data.py."""
import json, os, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
APPS = pathlib.Path(os.environ.get("ATLAS_APPLICATIONS_DIR", ROOT / "docs/review/applications"))

# Proposed participant signatures. Named roles are unordered; a list is ordered.
# "base" relates the output's base to its inputs; "at" fixes the required base.
SIGNATURES = {
    "ET09.base-change": {"roles": {"change": ["pointed-curve", "base-map"]}, "out": "pointed-curve", "base": "extend"},
    "ET03.apply-functor": {"roles": {"analytic": "pointed-curve"}, "out": "pointed-complex-manifold", "base": "same", "at": "ℂ"},
}
STATES = {"undefined", "na", "infinite", "unreviewed"}
ANSWERS = ("kept", "changed", "lost", "back")


class EvidenceError(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise EvidenceError(why)


def unique(pairs):
    keys = [k for k, _ in pairs]
    for k in keys:
        need(keys.count(k) == 1, f"duplicate role or field {k}")
    return dict(pairs)


def lane_registry():
    lanes = {}
    for line in (ROOT / "docs/LANES.md").read_text(encoding="utf-8").splitlines():
        p = [x.strip() for x in line.split("|")]
        if len(p) == 7 and re.fullmatch(r"LN-D\d+", p[1]):
            lanes[p[1]] = {"name": p[2], "rank": p[4], "domain": p[5]}
    return lanes


def slug(title):
    return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", title.lower()).strip())


def locator(ref, ctx):
    path, _, anchor = ref.partition("#")
    file = ROOT / path
    need(file.is_file(), f"{ctx}: source {path} not found")
    if anchor:
        heads = {slug(m) for m in re.findall(r"^#+ (.+)$", file.read_text(encoding="utf-8"), re.M)}
        need(anchor in heads, f"{ctx}: source heading #{anchor} not found in {path}")


def r05_rows():
    rows = {}
    for line in (ROOT / "docs/review/charts/r-05.md").read_text(encoding="utf-8").splitlines():
        p = [x.strip() for x in line.split("|")]
        if len(p) == 9 and "→" in p[2]:
            rows[p[1]] = p[2:8]
    return rows


def check_steps(app, types):
    """Typed ports: roles, tuple order, kinds, bases, no forward reference."""
    name, terms = app["id"], app["participants"]
    ready = {t for t, v in terms.items() if v.get("record") or v["kind"] == "base-map"} - {app["display"][1]}
    for st in app["steps"]:
        ctx = f"application {name} step {st['id']}"
        need(st["type"] in types, f"{ctx}: unknown edge type {st['type']}")
        need(st["type"] in SIGNATURES, f"{ctx}: no participant signature for {st['type']}")
        sig = SIGNATURES[st["type"]]
        need(set(st["roles"]) == set(sig["roles"]), f"{ctx}: roles {sorted(st['roles'])} differ from the signature")
        used = []
        for role, want in sig["roles"].items():
            got = st["roles"][role]
            need(isinstance(got, list) == isinstance(want, list), f"{ctx}: role {role} has the wrong shape")
            pairs = list(zip(got, want)) if isinstance(want, list) else [(got, want)]
            need(not isinstance(want, list) or len(got) == len(want), f"{ctx}: role {role} has the wrong length")
            for term, kind in pairs:
                need(term in terms, f"{ctx}: unresolved participant {term}")
                need(terms[term]["kind"] == kind, f"{ctx}: {term} is a {terms[term]['kind']} where {role} needs a {kind}")
                need(term in ready, f"{ctx}: {term} is used before it is constructed")
                used.append(terms[term])
        out = terms.get(st["out"])
        need(out is not None and out["kind"] == sig["out"], f"{ctx}: output {st['out']} is not a {sig['out']}")
        obj = used[0]
        if sig["base"] == "extend":
            move = used[1]
            need(obj["base"] == move["source"] and out["base"] == move["target"], f"{ctx}: bases do not match along {move['label']}")
        else:
            need(out["base"] == obj["base"] == sig["at"], f"{ctx}: needs an input over {sig['at']}")
        ready.add(st["out"])
    need(app["steps"][-1]["out"] == app["display"][1], f"application {name}: last output is not {app['display'][1]}")


def build(data_dir=None, apps_dir=None):
    data = pathlib.Path(data_dir) if data_dir else DATA
    apps_dir = pathlib.Path(apps_dir) if apps_dir else APPS
    load = lambda rel: json.loads((data / rel).read_text(encoding="utf-8"))
    records = {r["id"]: r for r in load("entities/records.json")["records"]}
    edges = {e["id"]: e for e in load("relations/edges.json")["edges"]}
    types = {f"{f['id']}.{s}" for f in load("entities/edgetypes.json")["families"] for s in f["subtypes"]}
    claims = {c["id"]: c for c in (json.loads(l) for l in (data / "claims/claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())}
    lanes, rows = lane_registry(), r05_rows()
    applications, reached, measurements = {}, set(), {}

    def cite(ids, ctx):
        for i in ids:
            need(i in claims, f"{ctx}: claim {i} unresolved")
        reached.update(ids)

    for path in sorted(apps_dir.glob("*.json")):
        app = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
        name, ctx = app["id"], f"application {app['id']}"
        need(name == path.stem and name not in applications, f"{ctx}: id must match its file name")
        need(app["status"] == "proposed" or app.get("reviewer"), f"{ctx}: only a named reviewer lifts the preview status")
        edge = edges.get(app["edge"])
        need(edge is not None, f"{ctx}: relation {app['edge']} unresolved")
        need(app["display"] == [edge["a"], edge["b"]], f"{ctx}: display differs from relation {app['edge']}")
        for t, v in app["participants"].items():
            need(("record" in v or v["kind"] == "base-map" or v.get("text")), f"{ctx}: local term {t} needs an explanation")
            need("record" not in v or v["record"] in records, f"{ctx}: participant {t} unresolved")
        check_steps(app, types)
        # Reverse support: the steps cite exactly the claims about this relation.
        about = {i for i, c in claims.items() if c["subject"] == {"type": "edge", "ref": app["edge"]}}
        cited = {i for st in app["steps"] for i in st["witness"]}
        need(all(st["witness"] for st in app["steps"]), f"{ctx}: every step needs a witness")
        need(cited == about, f"{ctx}: witnesses {sorted(cited)} differ from the claims on {app['edge']}, {sorted(about)}")
        cite(cited, ctx)
        # The packet may explain R05's signature. It may not change it.
        locator(app["signature"], ctx)
        display, steps, slots, result, scope, ids = rows[name]
        need(display == "→".join(app["display"]) and steps.split() == [s["type"] for s in app["steps"]]
             and dict(s.split("=") for s in slots.split()) == {r: ",".join(v) if isinstance(v, list) else v for s in app["steps"] for r, v in s["roles"].items()}
             and result == app["steps"][-1]["out"] and scope == app["scope"]["key"]
             and {f"CLM-{int(i):04d}" for i in ids.split()} == cited, f"{ctx}: differs from the R05 signature row")
        need(set(app["answers"]) == set(ANSWERS), f"{ctx}: answers must be {', '.join(ANSWERS)}")
        for kind in ANSWERS:
            need(app["answers"][kind], f"{ctx}: answer {kind} is empty")
            for a in app["answers"][kind]:
                need(a["claims"] or a.get("source"), f"{ctx}: answer {kind} has neither claim nor source")
                cite(a["claims"], f"{ctx} answer {kind}")
                if a.get("source"):
                    locator(a["source"], f"{ctx} answer {kind}")
        for c in app["contrast"]:
            cite([c["claim"]], f"{ctx} contrast")
        # Dimension readings of the participating records come from claims.
        for v in app["participants"].values():
            rid = v.get("record")
            for i, c in claims.items():
                s = c["subject"]
                if rid and s.get("type") == "record" and s["ref"] == rid and s.get("lane") in lanes:
                    stored = records[rid].get("measurements", {}).get(s["lane"])
                    need(stored is None or str(stored) == c["value"], f"{ctx}: {i} says {c['value']}, records.json says {stored} for {rid} {s['lane']}")
                    measurements[rid, s["lane"]] = {"subject": rid, "lane": s["lane"], "value": float(c["value"]) if "." in c["value"] else int(c["value"]),
                                                    "base": v["base"], "claim": i}
                    cite([i], ctx)
        for p in app["parks"]:
            key = p["subject"], p["lane"]
            need(p["subject"] in records and p["lane"] in lanes, f"{ctx}: park {key} unresolved")
            need(p["state"] in STATES and p["reason"].strip(), f"{ctx}: park {key} needs a state and a reason")
            need(key not in measurements and p["lane"] not in records[p["subject"]].get("measurements", {}), f"{ctx}: {key} has a value and cannot also park")
            locator(p["source"], f"{ctx} park {key}")
            measurements[key] = {k: p[k] for k in ("subject", "lane", "state", "reason", "source")}
        applications[name] = app

    # Prerequisite closure, rejecting cycles.
    state = {}

    def visit(i, trail):
        need(i in claims, f"claim {trail[-1] if trail else '?'}: dependsOn {i} unresolved")
        need(state.get(i) != "open", f"dependency cycle through {i}")
        if state.get(i) == "done":
            return
        state[i] = "open"
        for d in claims[i].get("dependsOn", []):
            visit(d, trail + [i])
        state[i] = "done"

    for i in sorted(reached):
        visit(i, [])
    keep = ("subject", "predicate", "value", "hypotheses", "source", "mathStatus", "editStatus", "reason", "domain", "reviewer", "dependsOn")
    lanes_used = {m["lane"] for m in measurements.values()}
    return {
        "schemaVersion": "0.1.2", "projection": 1, "status": "preview",
        "generatedBy": "scripts/build_evidence_view.py",
        "note": "Derived display data for proposed applications. The claim stream decides status; the R05 review decides signatures. Never edit by hand.",
        "signatures": {t: SIGNATURES[t] for t in sorted({s["type"] for a in applications.values() for s in a["steps"]})},
        "lanes": {k: v for k, v in lanes.items() if k in lanes_used},
        "applications": applications,
        "measurements": [measurements[k] for k in sorted(measurements)],
        "claims": {i: {k: claims[i][k] for k in keep if k in claims[i]} for i in sorted(state)},
    }


if __name__ == "__main__":
    out = build()
    (DATA / "views/evidence.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"evidence.json: {len(out['applications'])} application(s), {len(out['claims'])} claims, {len(out['measurements'])} readings and parks")

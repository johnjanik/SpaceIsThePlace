#!/usr/bin/env python3
"""Self-test for scripts/check_data.py (canonicalization plan §8: insert
deliberately broken copies and confirm the expected error names the offending
ID). Each case copies data/ to a temp directory, mutates it, runs the validator
with ATLAS_DATA_DIR pointed there, and checks the outcome. Extend this file
with a case for every validator added to check_data.py.
With an argument, only the cases whose name contains it run."""
import json, os, shutil, subprocess, sys, tempfile, pathlib
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECK = ROOT / "scripts" / "check_data.py"
PROP = {"kind": "script", "name": "selftest", "date": "2026-12-20"}
REV = {"name": "selftest-human", "date": "2026-12-20"}
ONLY = " ".join(sys.argv[1:])
pending, pool = [], ThreadPoolExecutor(max_workers=os.cpu_count() or 2)


def jread(d, rel):
    return json.load(open(d / rel, encoding="utf-8"))


def jwrite(d, rel, obj):
    json.dump(obj, open(d / rel, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def jsonl_write(d, rel, rows):
    with open(d / rel, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def rebundle(d):
    """Regenerate bundle.js for a mutated copy (mirror of scripts/build_bundle.py)."""
    bundle = {}
    for p in sorted(d.rglob("*.json")):
        bundle[p.relative_to(d).as_posix()] = json.load(open(p, encoding="utf-8"))
    (d / "bundle.js").write_text(
        "/* generated */\nwindow.ATLAS_DATA=" + json.dumps(bundle, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8")


def dec(event, action, preds, succs, status="accepted", **kw):
    d = {"event": event, "date": "2026-12-20", "action": action, "predecessors": preds,
         "successors": succs, "scope": "selftest", "reason": "selftest", "evidence": "docs/selftest",
         "proposer": PROP, "status": status}
    if status == "accepted":
        d["reviewer"] = REV
    d.update(kw)
    return d


def baseline(d, extra=()):
    ids = [r["id"] for r in jread(d, "entities/records.json")["records"]] + list(extra)
    return dec("DEC-0000", "baseline", [], ids)


def claim(cid, subject, edit="draft", **kw):
    c = {"id": cid, "subject": subject, "predicate": "p", "value": "v", "hypotheses": "h",
         "source": "docs/selftest", "mathStatus": "established", "editStatus": edit,
         "proposer": PROP, "dependsOn": []}
    if edit == "accepted":
        c["reviewer"] = REV
    c.update(kw)
    return c


def xw(key, maps, resolution="resolved", **kw):
    c = {"key": key, "parent": key.split("#")[0], "spelling": "x", "locator": "docs/selftest",
         "maps": maps, "resolution": resolution, "proposer": PROP}
    c.update(kw)
    return c


def case(name, mutate, expect=None, apps=None):
    """expect=None: must pass. expect=str: must fail and print that substring.
    apps mutates a copy of the application packets before the data.
    Copies are mutated here, in order; only the validator runs are concurrent."""
    if ONLY not in name:
        return
    td = pathlib.Path(tempfile.mkdtemp(prefix="atlas-selftest-"))
    dst, app_dir = td / "data", td / "applications"
    try:
        shutil.copytree(ROOT / "data", dst)
        shutil.copytree(ROOT / "docs/review/applications", app_dir)
        shutil.copytree(ROOT / "docs/review/comparisons", td / "comparisons")
        if apps:
            apps(app_dir)
        mutate(dst)
    except BaseException:
        shutil.rmtree(td, ignore_errors=True)
        raise
    pending.append((name, expect, pool.submit(validate, td, dst, app_dir)))


def validate(td, dst, app_dir):
    try:
        return subprocess.run([sys.executable, str(CHECK)],
                              env=dict(os.environ, ATLAS_DATA_DIR=str(dst), ATLAS_APPLICATIONS_DIR=str(app_dir)),
                              capture_output=True, text=True)
    finally:
        shutil.rmtree(td, ignore_errors=True)


def report():
    fails = 0
    for name, expect, job in pending:
        p = job.result()
        out = p.stdout + p.stderr
        if (p.returncode == 0) if expect is None else (p.returncode != 0 and expect in out):
            print("ok - " + name)
        else:
            fails += 1
            print(f"not ok - {name} :: rc={p.returncode}\n{out[-900:]}")
    print(f"# check_data selftest: {len(pending) - fails} passed, {fails} failed")
    return 1 if fails else 0


# -- happy path: a full synthetic flow through every 0.1.1 artifact ----------
def happy(d):
    recs = jread(d, "entities/records.json")
    recs["records"].append({"id": "ZNEW", "name": "selftest instance", "kind": "object · test",
                            "status": "intake", "panel": "obs", "text": "selftest", "src": "docs/selftest"})
    jwrite(d, "entities/records.json", recs)
    # Replacing the claims stream invalidates reverse links on every chart.
    for path in (d / "charts").glob("*.json"):
        chart = jread(d, path)
        for edge in chart.get("edges", []):
            if edge.get("support", {}).get("kind") == "claims":
                edge.pop("support")
        jwrite(d, path, chart)
    eds = jread(d, "relations/edges.json")
    eds["edges"][0]["etypes"] = [{"family": "ET07", "subtype": "mapping-object"},
                                 {"family": "ET05", "subtype": "degenerates-to",
                                  "params": {"family": "ambient Weierstrass family"}}]
    jwrite(d, "relations/edges.json", eds)
    ch = jread(d, "charts/global.json")
    e0 = ch["edges"][0]["id"]
    ch["edges"][0]["support"] = {"kind": "claims", "refs": ["CLM-T4"]}
    ch["edges"][1]["support"] = {"kind": "navigation", "note": "selftest"}
    jwrite(d, "charts/global.json", ch)
    rebundle(d)
    jsonl_write(d, "decisions/log.jsonl", [
        baseline(d, extra=["ZOLD"]),
        dec("DEC-0001", "merge", ["ZOLD", "A02"], ["A02"]),
        dec("DEC-0002", "alias", ["A02"], [], spellings=["adele ring", "ring of adeles"]),
        dec("DEC-0003", "open", ["C01", "C02"], [], status="proposed"),
        dec("DEC-0004", "specialize", ["B04"], ["ZNEW"]),
    ])
    jsonl_write(d, "review/crosswalk.jsonl", [
        xw("T01#adele-ring", [{"to": "ZOLD", "type": "record", "rel": "defines"},
                              {"to": "AC05", "type": "review", "rel": "compares"}]),
        xw("T01#mystery", [], resolution="ambiguous", reason="two readings"),
    ])
    jsonl_write(d, "claims/claims.jsonl", [
        claim("CLM-T1", {"type": "record", "ref": "C01", "lane": "LN-D06"}),
        claim("CLM-T2", {"type": "edge", "ref": "mapstack"}, edit="accepted"),
        claim("CLM-T3", {"type": "route-step", "ref": 8}, edit="blocked", reason="selftest"),
        claim("CLM-T4", {"type": "chart-edge", "chart": "global", "ref": e0}, dependsOn=["CLM-T2"]),
    ])


def regen_review(d):
    import importlib.util as ilu
    spec = ilu.spec_from_file_location("brv", ROOT / "scripts/build_review_view.py")
    mod = ilu.module_from_spec(spec); spec.loader.exec_module(mod)
    out = mod.build(d)
    (d / "views/review.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

def regen_evidence(d):
    import importlib.util as ilu
    spec = ilu.spec_from_file_location("bev", ROOT / "scripts/build_evidence_view.py")
    mod = ilu.module_from_spec(spec); spec.loader.exec_module(mod)
    jwrite(d, "views/evidence.json", mod.build(d, d.parent / "applications"))

def no_apps(a):
    for f in [*a.glob("*.json"), *(a.parent / "comparisons").glob("*.json")]:
        f.unlink()

def happy_with_view(d):
    happy(d)
    regen_review(d)
    regen_evidence(d)
    rebundle(d)

# The synthetic stream replaces every live claim, so no application can apply.
case("happy path: baseline, merge redirect, alias, specialize, crosswalk, claims, chart support", happy_with_view, apps=no_apps)

case("stale derived review view", lambda d: jsonl_write(d, "claims/claims.jsonl",
     [claim("CLM-T1", {"type": "record", "ref": "C01"})]),
     "views/review.json is stale")

def bad_stamp(d):
    recs = jread(d, "entities/records.json")
    recs["schemaVersion"] = "0.2.0"
    jwrite(d, "entities/records.json", recs)
case("schema stamp outside the 0.1.x family", bad_stamp, "schemaVersion 0.2.0 outside the 0.1.x family")

# -- raw uniqueness ----------------------------------------------------------
def dup_record(d):
    recs = jread(d, "entities/records.json")
    recs["records"].append(dict(recs["records"][0]))
    jwrite(d, "entities/records.json", recs)
case("duplicate record id", dup_record, "duplicate record id A02")

def dup_event(d):
    jsonl_write(d, "decisions/log.jsonl", [baseline(d), dec("DEC-0000", "open", ["C01"], [], status="proposed")])
case("duplicate decision event id", dup_event, "duplicate decision event DEC-0000")

# -- referential integrity (pre-existing check still alive) ------------------
def dangle_edge(d):
    eds = jread(d, "relations/edges.json")
    eds["edges"][0]["a"] = "ZZ99"
    jwrite(d, "relations/edges.json", eds)
case("dangling relations edge endpoint", dangle_edge, "endpoint ZZ99 unresolved")

# -- decision log replay ------------------------------------------------------
case("log without baseline", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [dec("DEC-0001", "alias", ["A02"], [], spellings=["x"])]),
     "must start with a baseline")

case("retired id still in records.json", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d), dec("DEC-0001", "merge", ["E02", "E01"], ["E01"])]),
     "retired id E02 still present")

case("retired id reused as predecessor", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d, extra=["ZOLD"]), dec("DEC-0001", "merge", ["ZOLD", "A02"], ["A02"]),
      dec("DEC-0002", "alias", ["ZOLD"], [], spellings=["x"])]),
     "retired id ZOLD used as predecessor")

case("split with a single successor", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d), dec("DEC-0001", "split", ["C01"], ["C01X"], status="proposed")]),
     "split needs 1 predecessor and at least 2 successors")

def split_copy(d, mapping=None, resolution="resolved"):
    jsonl_write(d, "decisions/log.jsonl", [
        baseline(d, extra=["ZOLD"]),
        dec("DEC-0001", "split", ["ZOLD"], ["A02", "A03"], mapping=mapping)])
    jsonl_write(d, "review/crosswalk.jsonl", [
        xw("X10-001#old", [{"type": "record", "to": "ZOLD", "rel": "defines"}],
           resolution=resolution, reason="Specify ring or units")])


case("split needs context", split_copy, "ambiguous split ZOLD")
case("split remains explicitly ambiguous", lambda d: split_copy(d, resolution="ambiguous"))
case("context selects successor", lambda d: split_copy(d, {"X10-001#old": "A02"}))
case("split cycle", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d, extra=["ZOLD"]), dec("DEC-0001", "split", ["ZOLD"], ["A02", "ZOLD"])]),
     "redirect cycle at ZOLD")
case("redirect loop", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d, extra=["ZOLD"]), dec("DEC-0001", "retire", ["ZOLD"], ["ZOLD"])]),
     "redirect cycle at ZOLD")
case("accepted decision without reviewer", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d), {**dec("DEC-0001", "alias", ["A02"], [], spellings=["x"]), "reviewer": None}]),
     "accepted without reviewer")

case("dangling redirect target", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d, extra=["ZOLD"]), dec("DEC-0001", "retire", ["ZOLD"], ["ZGONE"])]),
     "not live")

case("silent deletion (baseline id vanished)", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d, extra=["ZPHANTOM"])]),
     "ZPHANTOM is live per the log but missing")

case("unknown predecessor", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d), dec("DEC-0001", "alias", ["ZTYPO"], [], spellings=["x"])]),
     "predecessor ZTYPO unknown")

case("register as the first event", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [dec("DEC-0000", "register", [], ["ZNEW"])]),
     "register cannot be the first event")

case("register of an already-known id", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d), dec("DEC-0001", "register", [], ["A02"])]),
     "id A02 is already known to the log")

case("register of a retired id", lambda d: jsonl_write(d, "decisions/log.jsonl",
     [baseline(d, extra=["ZOLD"]), dec("DEC-0001", "merge", ["ZOLD", "A02"], ["A02"]),
      dec("DEC-0002", "register", [], ["ZOLD"])]),
     "retired id ZOLD cannot be re-registered")

# -- claims -------------------------------------------------------------------
case("claim accepted without reviewer", lambda d: jsonl_write(d, "claims/claims.jsonl",
     [{**claim("CLM-T1", {"type": "record", "ref": "C01"}, edit="accepted"), "reviewer": None}]),
     "claim CLM-T1: accepted without reviewer")

case("claim with an unregistered lane", lambda d: jsonl_write(d, "claims/claims.jsonl",
     [claim("CLM-T1", {"type": "record", "ref": "C01", "lane": "LN-D99"})]),
     "lane LN-D99 not in the LANES.md registry")

case("claim with unresolved subject", lambda d: jsonl_write(d, "claims/claims.jsonl",
     [claim("CLM-T1", {"type": "record", "ref": "ZZ99"})]),
     "subject record ZZ99 unresolved")

case("claim blocked without reason", lambda d: jsonl_write(d, "claims/claims.jsonl",
     [claim("CLM-T1", {"type": "record", "ref": "C01"}, edit="blocked")]),
     "editStatus blocked requires a reason")

case("claim with unresolved dependency", lambda d: jsonl_write(d, "claims/claims.jsonl",
     [claim("CLM-T1", {"type": "record", "ref": "C01"}, dependsOn=["CLM-NOPE"])]),
     "dependsOn CLM-NOPE unresolved")

# -- crosswalk ----------------------------------------------------------------
case("crosswalk bad resolution vocabulary", lambda d: jsonl_write(d, "review/crosswalk.jsonl",
     [xw("T01#x", [], resolution="done")]),
     "bad resolution done")

case("crosswalk unresolved record target", lambda d: jsonl_write(d, "review/crosswalk.jsonl",
     [xw("T01#x", [{"to": "ZZ99", "type": "record", "rel": "mentions"}])]),
     "target ZZ99 unresolved")

case("crosswalk unreasoned ambiguity", lambda d: jsonl_write(d, "review/crosswalk.jsonl",
     [xw("T01#x", [], resolution="ambiguous")]),
     "resolution ambiguous requires a reason")

# -- Stacks corpus sidecar ------------------------------------------------------
def phantom_citation(d):
    rows = [json.loads(l) for l in open(d / "claims/claims.jsonl", encoding="utf-8") if l.strip()]
    rows[0]["source"] += " · Tag ZZ9Z"
    jsonl_write(d, "claims/claims.jsonl", rows)
    regen_review(d)
case("citation of a nonexistent Stacks tag", phantom_citation,
     "cited Stacks tag ZZ9Z is not in the Stacks tags file")

def corpus_dup(d):
    rows = [json.loads(l) for l in open(d / "corpus/stacks/corpus.jsonl", encoding="utf-8") if l.strip()]
    rows.append(rows[1])
    with open(d / "corpus/stacks/corpus.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
case("duplicate corpus item tag", corpus_dup, "duplicate corpus item tag")

def seed_without_item(d):
    rows = [json.loads(l) for l in open(d / "corpus/stacks/corpus.jsonl", encoding="utf-8") if l.strip()]
    rows[0]["seeds"] = rows[0]["seeds"] + ["0ABC"]
    with open(d / "corpus/stacks/corpus.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
case("corpus seed without an item", seed_without_item, "seed 0ABC has no corpus item")

def compact_citation(d, text):
    path = d / "claims/claims.jsonl"
    original = path.read_text(encoding="utf-8")
    assert "Stacks Project 072S and 0AFN" in original
    path.write_text(original.replace("Stacks Project 072S and 0AFN", text), encoding="utf-8")
    regen_review(d)


for citation in ("Stacks Project ZZ9Z and 0AFN", "Stacks Project 072S and ZZ9Z",
                 "Stacks Project 072S, ZZ9Z", "https://stacks.math.columbia.edu/tag/ZZ9Z"):
    case("invalid citation " + citation, lambda d: compact_citation(d, citation),
         "cited Stacks tag ZZ9Z is not in the Stacks tags file")

for filename in ("NOTICE.md", "COPYING-stacks", "tags.txt", "corpus.jsonl"):
    case("missing " + filename, lambda d: (d / "corpus/stacks" / filename).unlink(),
         "missing or empty " + filename)


def corpus_change(d, change):
    path = "corpus/stacks/corpus.jsonl"
    rows = [json.loads(line) for line in (d / path).read_text(encoding="utf-8").splitlines()]
    change(rows)
    jsonl_write(d, path, rows)


def remove_direct(rows):
    rows.remove(next(item for item in rows[1:] if item["tag"] == "01W3"))
    rows[0]["items"] -= 1


case("missing immediate dependency with correct count",
     lambda d: corpus_change(d, remove_direct), "direct dependency 01W3 has no corpus item")
for field, value, message in [
    ("items", 400, "metadata item count mismatch"),
    ("upstreamSha", "unverified", "invalid upstreamSha"),
    ("depth", True, "expected stacks-project at depth 1"),
    ("depth", 2, "expected stacks-project at depth 1"),
    ("seeds", [], "seed/citation mismatch"),
]:
    case("invalid corpus metadata " + field,
         lambda d: corpus_change(d, lambda rows: rows[0].update({field: value})), message)

for field, value, message in [
    ("tag", "ZZ9Z", "unknown item tag"),
    ("chapter", "other-chapter", "label mismatch"),
    ("statement", "(not extracted: test)", "missing extracted statement"),
    ("source", "https://example.org", "source mismatch"),
    ("dependsOn", ["ZZ9Z"], "unknown dependency"),
    ("dependsOn", "01W6", "must be a list of tags"),
]:
    case("invalid corpus item " + field,
         lambda d: corpus_change(d, lambda rows: rows[1].update({field: value})), message)


# -- evidence projection (VI00b) -------------------------------------------------
def app_change(change, name="analytify.json"):
    def run(a):
        f = a / name
        app = json.loads(f.read_text(encoding="utf-8"))
        change(app)
        f.write_text(json.dumps(app, ensure_ascii=False), encoding="utf-8")
    return run

def evidence_case(name, change, expect, file="analytify.json"):
    case("evidence: " + name, lambda d: None, expect, apps=app_change(change, file))

def claims_change(change):
    def run(d):
        rows = [json.loads(l) for l in open(d / "claims/claims.jsonl", encoding="utf-8") if l.strip()]
        change({r["id"]: r for r in rows})
        jsonl_write(d, "claims/claims.jsonl", rows)
        regen_review(d)
    return run

def reorder_roles(d):
    jwrite(d, "views/evidence.json", jread(d, "views/evidence.json"))
case("evidence: named role and field order carry no meaning", reorder_roles,
     apps=app_change(lambda a: [st.update(dict(reversed(list(st.items())))) or st.update(roles=dict(reversed(list(st["roles"].items())))) for st in a["steps"]]))

evidence_case("swapped ordered inputs", lambda a: a["steps"][0]["roles"]["change"].reverse(),
              "Q→C is a base-map where change needs a pointed-curve")
evidence_case("analytify before extending scalars", lambda a: a["steps"][1]["roles"].update(analytic="E01"),
              "needs an input over ℂ")
evidence_case("steps out of order", lambda a: a["steps"].reverse(), "EC is used before it is constructed")
evidence_case("display reversed into an inverse", lambda a: a["display"].reverse(), "display differs from relation analytify")
evidence_case("unresolved participant", lambda a: a["steps"][0]["roles"].update(change=["E99", "Q→C"]), "unresolved participant E99")
evidence_case("unregistered edge type", lambda a: a["steps"][1].update(type="ET03.teleport"), "unknown edge type ET03.teleport")
evidence_case("witness about another relation", lambda a: a["steps"][0].update(witness=["CLM-0075"]), "differ from the claims on analytify")
evidence_case("scope widened past R05", lambda a: a["scope"].update(key="pointed/any"), "differs from its signature row in docs/review/charts/r-05.md")
evidence_case("loss statement without a source", lambda a: a["answers"]["lost"][0].pop("source"), "answer lost has neither claim nor source")
evidence_case("park over a recorded value", lambda a: a["parks"][0].update(subject="E02"), "has a value and cannot also park")
evidence_case("accepted without a reviewer", lambda a: a.update(status="accepted"), "only a named reviewer lifts the preview status")

# The other branches and the comparisons (VI03 to VI05)
evidence_case("a step that constructs its own start", lambda a: a["steps"][2].update(out="E01"),
              "a step cannot construct the start E01", "intmodel.json")
evidence_case("a chosen model that is not the output", lambda a: a["steps"][0]["roles"].update(model="E01"),
              "E01 is a pointed-curve where model needs a integral-model", "intmodel.json")
evidence_case("a branch hiding its live relation", lambda a: a.update(edge=None),
              "a relation between its ends exists and must be named", "intmodel.json")
evidence_case("a split that does not add up", lambda a: a["split"]["parts"].pop(),
              "the split does not add up to CLM-0064", "intmodel.json")
evidence_case("a choice nobody uses", lambda a: a["choices"].append({"id": "basis", "label": "x", "text": "x"}),
              "differ from those used", "derham.json")
evidence_case("de Rham made covariant", lambda a: a["steps"][0].update(variance="covariant"),
              "variance must be contravariant", "derham.json")
evidence_case("étale cohomology without the algebraic closure", lambda a: a["steps"][1]["roles"].update(curve="E01"),
              "needs an input over ℚ̄", "ladic.json")
evidence_case("coefficients over the wrong field", lambda a: a["coefficients"].update(field="ℚ"),
              "coefficient field differs from the base of E06", "ladic.json")
evidence_case("coefficients that own a floor", lambda a: a["coefficients"].update(subject="E02", claim="CLM-0063"),
              "E02 has a floor, so its coefficients cannot stand in for one", "derham.json")
evidence_case("a rank promoted to a floor", lambda a: a["rows"][8].update(floor=True),
              "CLM-0063 is not a floor of E02", "../comparisons/e01-dimensions.json")
evidence_case("a table row with another record's claim", lambda a: a["rows"][0].update(claim="CLM-0061"),
              "CLM-0061 is not about E01", "../comparisons/e01-dimensions.json")
evidence_case("a principle answered by another record", lambda a: a["cells"]["E05"].update(S=["CLM-0069"]),
              "CLM-0069 is not about E05", "../comparisons/e01-principles.json")
evidence_case("an equal value sold as an isomorphism", lambda a: a["observations"][1].update(notion="SN02"),
              "equal values are SN12, never an isomorphism", "../comparisons/twist.json")
evidence_case("a stop that skips a principle", lambda a: a["observations"][1]["path"]["chips"].pop(2),
              "a stop has one chip per principle, in order", "../comparisons/twist.json")
evidence_case("something kept where nothing was measured", lambda a: a["observations"][5]["path"]["chips"][0].__setitem__(1, "kept"),
              "without a value nothing can be kept, changed or gained", "../comparisons/twist.json")
evidence_case("a different curve in the comparison", lambda a: a["examples"][1].update(a=-9, equation="y² = x³ − 9x"),
              "is not a pointed-isomorphism claim about", "../comparisons/twist.json")
evidence_case("an altered coefficient behind the same label", lambda a: a["examples"][1].update(a=-9),
              "Et is not written as y² = x³ − 9x", "../comparisons/twist.json")
evidence_case("a value without a claim", lambda a: a["observations"][4]["results"].pop(),
              "needs 2 claims that state its values", "../comparisons/twist.json")
evidence_case("the two curves' claims exchanged", lambda a: a["observations"][4]["results"].reverse(),
              "CLM-0323 is not a frobenius-trace claim about y² = x³ − x, 5", "../comparisons/twist.json")
case("evidence: a claim with the wrong trace", claims_change(lambda c: c["CLM-0321"].update(value="2")),
     "CLM-0321 says 2, the calculation gives -2")
case("evidence: a claim with the wrong point count", claims_change(lambda c: c["CLM-0323"].update(hypotheses=c["CLM-0323"]["hypotheses"].replace("1, 0, 1, 1, 0", "1, 0, 1, 0, 1"))),
     "CLM-0323 states other point counts")
case("evidence: an isomorphism claimed over ℚ", claims_change(lambda c: c["CLM-0316"].update(value="isomorphic")),
     "CLM-0316 says isomorphic, the calculation gives not isomorphic")

# The elliptic circuit through the global chart (VI06)
CIRCUIT = "../comparisons/langlands.json"
evidence_case("a circuit link witnessed by M04", lambda a: a["links"][0].update(witness=["CLM-0115"]),
              "CLM-0115 is about m04, not h1e", CIRCUIT)
evidence_case("a circuit link without a witness", lambda a: a["links"][1].update(witness=[]), "link modularity: needs a witness", CIRCUIT)
evidence_case("a circuit bound to the other identity", lambda a: a["binding"].update(identity="m04"),
              "the binding is not about M04", CIRCUIT)
evidence_case("a circuit bound by a similar name", lambda a: a["binding"].update(identity="h1E"), "global has no identity h1E", CIRCUIT)
evidence_case("a converse theorem slipped into the circuit", lambda a: a["links"][3].update(over="converse"),
              "links differ from those of h1e", CIRCUIT)
evidence_case("a route out of order", lambda a: a["paths"][0]["links"].reverse(), "path long is not connected in order", CIRCUIT)
evidence_case("a circuit scope widened past its row", lambda a: a["links"][1]["scope"].update(key="h1e/all-p"),
              "link modularity: differs from its signature row", CIRCUIT)
evidence_case("the empty position given a claim", lambda a: a["stops"][8].update(claims=["CLM-0187"]), "an empty position has no claim", CIRCUIT)
evidence_case("another position declared empty", lambda a: a["empty"].update(world="auto"), "auto is not the empty position", CIRCUIT)
evidence_case("something kept at the empty position", lambda a: a["stops"][8]["path"]["chips"][0].__setitem__(1, "kept"),
              "without a value nothing can be kept, changed or gained", CIRCUIT)
evidence_case("an Euler factor with ℓ = p", lambda a: a["stops"][6].update(ell=5), "needs a prime ℓ other than p = 5", CIRCUIT)
evidence_case("a good factor at a singular prime", lambda a: a["stops"][6].update(prime=2), "is singular modulo 2, so it has no good factor there", CIRCUIT)
evidence_case("a circuit accepted without a reviewer", lambda a: a.update(status="accepted"), "circuit langlands: only a named reviewer lifts the preview status", CIRCUIT)
case("evidence: a circuit prerequisite about M04", claims_change(lambda c: c["CLM-0079"].update(dependsOn=c["CLM-0079"]["dependsOn"] + ["CLM-0116"])),
     "rests on CLM-0116, which is about m04")
case("evidence: E's claim rescoped to M04", claims_change(lambda c: c["CLM-0078"].update(domain={"identity": "m04"})),
     "CLM-0078 is about m04, not h1e")

# The modular side of the two worked curves
case("evidence: a newform claim with another expansion", claims_change(lambda c: c["CLM-0331"].update(hypotheses=c["CLM-0331"]["hypotheses"].replace("6q¹³", "4q¹³"))),
     "CLM-0331 states another expansion")
case("evidence: a claim with the wrong conductor", claims_change(lambda c: c["CLM-0330"].update(value="32")),
     "CLM-0330 says 32, the calculation gives 64")
case("evidence: a newform claim that leaves out its level", claims_change(lambda c: c["CLM-0332"].update(dependsOn=["CLM-0073"])),
     "CLM-0332 does not rest on CLM-0330")
evidence_case("a newform at another level", lambda a: a["newforms"][1].update(level=32), "has conductor 64, not 32", CIRCUIT)
evidence_case("the old form offered at level 64", lambda a: a["newforms"][1].update(eta={"4": 2, "8": 2}), "T₅ does not tell this form from the old ones", CIRCUIT)
evidence_case("an eta quotient of the wrong weight", lambda a: a["newforms"][0].update(eta={"8": 3}), "not a cusp form of weight 2 and level 32", CIRCUIT)
evidence_case("the newforms of the two curves exchanged", lambda a: a["newforms"].reverse(), "needs one newform for each worked curve, in order", CIRCUIT)
evidence_case("an expansion that stops too early", lambda a: a["newforms"][0].update(terms=4), "CLM-0331 states another expansion", CIRCUIT)

# The inclusions around E01 (VI01)
NEST = "../comparisons/inclusions.json"

def link(cmp, over):
    return next(l for l in cmp["links"] if l["over"] == over)

def turn(cmp, over):
    """Reverse an inclusion, ends and slots alike."""
    l = link(cmp, over)
    l.update({"from": l["to"], "to": l["from"], "result": l["from"], "slots": {"smaller": l["to"], "larger": l["from"]}})

def loop(cmp):
    cmp["links"].append(dict(link(cmp, "scheme"), over="loop", result="curves", slots={"smaller": "schemes", "larger": "curves"}, **{"from": "schemes", "to": "curves"}))

def between(cmp):
    """One more class between the curves and the schemes, which the order leaves out."""
    cmp["classes"]["mid"] = dict(cmp["classes"]["curves"], label="mid")
    cmp["classes"]["curves"]["on"] = "mid"
    for e in cmp["examples"]:
        e["in"]["mid"] = True

evidence_case("a class of the order's middle left out", between, "the order leaves out a class between two of its classes", NEST)
evidence_case("a class without a name", lambda a: a["classes"]["curves"].pop("label"), "curves has no name or no explanation", NEST)
evidence_case("an overlap without a name", lambda a: a["overlaps"][1].pop("label"), "open has no name", NEST)
evidence_case("a reversed inclusion", lambda a: turn(a, "genus"), "CLM-0341 is about genus-one, curves, not curves, genus-one", NEST)
evidence_case("a containment cycle", loop, "the inclusions run in a circle through", NEST)
evidence_case("a full subcategory nobody claimed", lambda a: link(a, "genus").update(steps=["ET01.full-subcategory-of"]),
              "needs a claim that states full-subcategory, CLM-0341 states class-inclusion", NEST)
evidence_case("a functor drawn as a boundary", lambda a: link(a, "forget").update(steps=["ET01.subclass-of"], slots={"smaller": "pointed", "larger": "genus-one"}),
              "pointed is no class of the universe and has no boundary there", NEST)
evidence_case("a classifying map drawn as a boundary", lambda a: link(a, "genus").update(steps=["ET10.classifying-map"]), "ET10.classifying-map draws no link here", NEST)
evidence_case("a converse without a counterexample", lambda a: link(a, "genus").update(outside="D"), "needs an example that lies only in curves", NEST)
evidence_case("a fact about the functor left out", lambda a: link(a, "forget")["witness"].pop(), "the witness must state the four facts about forget-origin", NEST)
evidence_case("an inclusion with another scope", lambda a: link(a, "proper")["scope"].update(key="ℂ-schemes"), "link proper: differs from its signature row", NEST)
evidence_case("a duplicate line in the order", lambda a: a["order"].append(["genus-one", "schemes"]), "genus-one in schemes already follows from the rest of the order", NEST)
evidence_case("a line nobody verified", lambda a: a["order"].append(["rational-point", "genus-one"]), "nothing verifies that rational-point lies in genus-one", NEST)
evidence_case("a line missing from the order", lambda a: a["order"].remove(["cases", "rational-point"]), "the order leaves out an inclusion of cases", NEST)
evidence_case("an open overlap hidden in the order", lambda a: a["order"].append(["rank-100", "curves"]), "is not decided, so the order cannot hold both", NEST)
evidence_case("curves with an origin put into the order", lambda a: a["order"].append(["pointed", "genus-one"]), "pointed has no place in the order", NEST)
evidence_case("an overlap without a joint witness", lambda a: a["overlaps"][0].update(both=None), "a decided overlap needs a joint witness", NEST)
evidence_case("an open overlap drawn as decided", lambda a: a["overlaps"][1].update(both="E"), "nobody has decided it, so it has no joint witness", NEST)
evidence_case("a witness for an open overlap", lambda a: a["examples"][0]["in"].update({"rank-100": True}), "an example lies in both, so it is not open", NEST)
evidence_case("an example in the wrong corner", lambda a: a["overlaps"][0].update(firstOnly="N"), "N is no example for firstOnly", NEST)
evidence_case("an example that leaves a larger class", lambda a: a["examples"][1]["in"].update({"curves": False}), "genus-one says nothing about D", NEST)
evidence_case("an example drawn on the wrong side", lambda a: a["layout"]["examples"].update(D=[60, 20]), "the drawing puts D on the wrong side of rational-point", NEST)
evidence_case("a class drawn across its boundary", lambda a: a["layout"]["regions"].update(curves=[-240, -200, 285, 150]), "the drawing puts curves outside of finite-type", NEST)
evidence_case("the pair counted among the curves", lambda a: link(a, "member").update({"to": "genus-one", "result": "genus-one", "slots": {"object": "E01", "class": "genus-one"}}),
              "E01 with its origin is no object of the universe", NEST)
evidence_case("the functor applied to its own value", lambda a: link(a, "curve")["slots"].update(input="C"), "link curve: must be the value of forget-origin at E01", NEST)
evidence_case("the value of the functor in a smaller class", lambda a: link(a, "under").update({"to": "rational-point", "result": "rational-point", "slots": {"object": "C", "class": "rational-point"}}),
              "the four links around forget-origin must close a square", NEST)
evidence_case("a class in the place of the value", lambda a: a["functor"].update(value="genus-one"), "the value of a functor is an object and no class", NEST)
evidence_case("a square with a side missing", lambda a: a["links"].remove(link(a, "under")), "needs the anchor in its class, the functor, its value there", NEST)
evidence_case("a functor that turns maps around", lambda a: link(a, "forget")["slots"].update(variance="contravariant"), "forgetting keeps the direction of maps", NEST)
evidence_case("curves with an origin drawn into the universe", lambda a: a["layout"]["regions"].update(pointed=[-660, -135, -200, 105]), "the drawing puts pointed into the universe", NEST)
evidence_case("an origin on a scheme", lambda a: a["stops"][4].update(origin="kept", toggle="forget"), "nothing in the universe has an origin", NEST)
evidence_case("a link without its answers", lambda a: a["stops"][4].pop("path"), "a link, and only a link, says what it keeps", NEST)
evidence_case("a stop on another claim", lambda a: a["stops"][8].update(claims=["CLM-0344"]), "stop open: must rest on CLM-0345", NEST)
evidence_case("a line of the order written twice", lambda a: a["order"].append(["genus-one", "curves"]), "the order repeats a line", NEST)
evidence_case("a step without its limit", lambda a: a["stops"][4].pop("limit"), "stop genus: a text is missing", NEST)
evidence_case("an open overlap drawn as an order", lambda a: a["stops"][8].update(picture="order"), "stop open: a link or an overlap, and nothing else, is drawn as regions", NEST)
evidence_case("a translation without a formula", lambda a: a["worked"].update(shift="(1, 0)"), "no formula is written for the translation by (1, 0)", NEST)
evidence_case("inclusions accepted without a reviewer", lambda a: a.update(status="accepted"), "inclusions inclusions: only a named reviewer lifts the preview status", NEST)
case("evidence: a claim with the wrong number of automorphisms", claims_change(lambda c: c["CLM-0349"].update(value="4")), "CLM-0349 says 4, the calculation gives 8")
case("evidence: a claim with a rational point too few", claims_change(lambda c: c["CLM-0346"].update(value="O, (0, 0), (1, 0)")), "CLM-0346 says O, (0, 0), (1, 0), the calculation gives")
case("evidence: a full functor that forgets structure", claims_change(lambda c: c["CLM-0338"].update(value="true")), "forgets structure when it is faithful and not full")
case("evidence: a functor that misses a curve and reaches all", claims_change(lambda c: c["CLM-0340"].update(value="true")), "forget-origin misses D, so it is not essentially surjective")
case("evidence: a functor that tells isomorphic curves apart", claims_change(lambda c: c["CLM-0339"].update(value="false")), "the step says that pairs with isomorphic curves are isomorphic")
case("evidence: a fact that is neither true nor false", claims_change(lambda c: c["CLM-0339"].update(value="yes")), "each fact about forget-origin is true or false")
case("evidence: a translation with another formula", claims_change(lambda c: c["CLM-0347"].update(value="(x, y) ↦ (1/x, y/x²)")), "CLM-0347 says (x, y) ↦ (1/x, y/x²), the calculation gives (x, y) ↦ (−1/x, y/x²)")
case("evidence: an open question declared settled", claims_change(lambda c: c["CLM-0345"].update(mathStatus="established")), "a decided overlap needs a joint witness")

# The pullback square of the classifier (VI02)
SQUARE = "../comparisons/classifier.json"

def stop(cmp, name):
    return next(s for s in cmp["stops"] if s["id"] == name)

def swap(rows, i, k):
    rows[i], rows[k] = rows[k], rows[i]

evidence_case("a changed origin blamed on another step", lambda a: stop(a, "other-origin").update(breaks="square"), "stop other-origin: this change breaks identify, not square", SQUARE)
evidence_case("a missing comparison that breaks nothing", lambda a: stop(a, "no-comparison").update(breaks="universal"), "stop no-comparison: this change breaks square, not universal", SQUARE)
evidence_case("a reversed classifying map blamed on another step", lambda a: stop(a, "reversed").update(breaks="restrict"), "stop reversed: this change breaks classify, not restrict", SQUARE)
evidence_case("a control that breaks nothing", lambda a: stop(a, "same-j")["change"].update(at=[-81, 0]), "stop same-j: this change breaks nothing", SQUARE)
evidence_case("a change with other numbers than its text", lambda a: stop(a, "same-j")["change"].update(at=[-9, 0]), "stop same-j: the text and the table are about y² = x³ − 4x", SQUARE)
evidence_case("another new origin than the text names", lambda a: stop(a, "other-origin")["change"].update(point=[1, 0]), "stop other-origin: the text names another point", SQUARE)
evidence_case("a change without the claim behind it", lambda a: stop(a, "doubling").update(claims=["CLM-0333"]), "stop doubling: must rest on CLM-0354", SQUARE)
evidence_case("a step that also changes something", lambda a: stop(a, "square").update({k: stop(a, "doubling").pop(k) for k in ("change", "breaks")}), "stop square: a step builds the square and changes nothing", SQUARE)
evidence_case("a closer look among the changes", lambda a: stop(a, "extend").update(group=stop(a, "doubling")["group"]), "the changes, and nothing else, stand in one row", SQUARE)
evidence_case("an origin off the curve", lambda a: stop(a, "other-origin")["change"].update(point=[2, 0]), "stop other-origin: FAIL: the new mark is a point of the curve", SQUARE)
evidence_case("a j-invariant without its claim", lambda a: a["worked"]["j"].pop(), "calculation: needs the j-invariant of each of the two curves", SQUARE)
evidence_case("a failure written by hand", lambda a: stop(a, "square").update(fails="nothing"), "stop square: the calculation says how a change fails", SQUARE)
evidence_case("a control left out", lambda a: a["stops"].remove(stop(a, "no-comparison")), "needs each of the five changes once", SQUARE)
evidence_case("the classifying map drawn backwards", lambda a: next(x for x in a["arrows"] if x["id"] == "classify").update({"from": "E04", "to": "SpecQ"}), "step classify: differs from its signature row", SQUARE)
evidence_case("square steps out of order", lambda a: swap(a["steps"], 0, 1), "steps differ from those of docs/review/classif.json", SQUARE)
evidence_case("a square stop out of order", lambda a: swap(a["stops"], 1, 2), "the stops must follow the steps in order", SQUARE)
evidence_case("a pullback witnessed by the universal family", lambda a: a["steps"][2].update(witness=["CLM-0333"]), "needs a claim on classif that states family-pullback, CLM-0333 states universal-family", SQUARE)
evidence_case("a step on the claim of another step", lambda a: stop(a, "restrict").update(claims=["CLM-0333"]), "stop restrict: must rest on CLM-0334", SQUARE)
evidence_case("a square with another scope", lambda a: a["scope"].update(key="pointed/ℂ"), "step universal: differs from its signature row", SQUARE)
evidence_case("a pullback of the wrong kind", lambda a: a["terms"]["P/S"].update(kind="scheme"), "output P/S is not a pointed-family", SQUARE)
evidence_case("a square signed by nobody", lambda a: a.update(reviewer={}), "square classifier: the reviewer has no name", SQUARE)
evidence_case("a square signed by a program", lambda a: a.update(status="accepted", reviewer={"kind": "llm", "name": "Claude", "date": "2026-12-24"}), "square classifier: the reviewer has no name", SQUARE)
evidence_case("a square on another relation", lambda a: a.update(relation="analytify"), "must be entered at the two ends of analytify", SQUARE)
evidence_case("an arrow that nothing supports", lambda a: next(x for x in a["arrows"] if x["id"] == "chart").pop("claims"), "arrow chart: needs a step or a claim", SQUARE)
evidence_case("a fourth mark for the origin", lambda a: a["nodes"]["SpecQ"].update(mark="O"), "the origin has three marks", SQUARE)
evidence_case("a corner without a place", lambda a: a["layout"].pop("P"), "the layout must place every corner", SQUARE)
evidence_case("a value that nobody calculated in the opening text", lambda a: a.update(text="{other}"), "no calculated value is called other", SQUARE)
evidence_case("two marks with one name", lambda a: a["nodes"]["P"].update(mark="O"), "the three marks need three names", SQUARE)
evidence_case("a value that nobody calculated", lambda a: stop(a, "example").update(says="{other}"), "no calculated value is called other", SQUARE)
evidence_case("another curve in the place of E", lambda a: swap(a["members"], 0, 1), "the first two curves of the family must be those of the calculation", SQUARE)
evidence_case("a square step without its answers", lambda a: stop(a, "square").pop("path"), "a step, and only a step, says what it keeps", SQUARE)
evidence_case("a corner whose closer look is missing", lambda a: a["stops"].remove(stop(a, "coarse")), "a corner opens a closer look that no stop shows", SQUARE)
evidence_case("a family of three curves", lambda a: a["members"].pop(), "the picture shows four curves", SQUARE)
evidence_case("one point of the classifier drawn twice", lambda a: a["members"][3].update(at=[0, 64]), "only the first two share a j-invariant", SQUARE)
evidence_case("a singular curve in the family", lambda a: a["members"][3].update(at=[-3, 2]), "B is a singular curve", SQUARE)
evidence_case("a corner at no point", lambda a: a["layout"].update(P=[]), "the layout must place every corner", SQUARE)
evidence_case("two corners at one place", lambda a: a["layout"].update(P=a["layout"]["U"]), "two corners stand at one place", SQUARE)
evidence_case("the second projection drawn backwards", lambda a: next(x for x in a["arrows"] if x["id"] == "second").update({"from": "U", "to": "P"}), "the picture draws ten arrows, each in one direction", SQUARE)
evidence_case("a square accepted without a reviewer", lambda a: a.update(status="accepted"), "square classifier: only a named reviewer lifts the preview status", SQUARE)
case("evidence: a square that does not rest on the comparison", claims_change(lambda c: c["CLM-0336"].update(dependsOn=["CLM-0334"])), "CLM-0336 does not rest on CLM-0335, which gives alpha")
case("evidence: a claim with another comparison", claims_change(lambda c: c["CLM-0353"].update(value="(x, y) ↦ (8x, 4y)")), "CLM-0353 says (x, y) ↦ (8x, 4y), the calculation gives (x, y) ↦ (4x, 8y)")
case("evidence: a claim with another discriminant", claims_change(lambda c: c["CLM-0353"].update(hypotheses=c["CLM-0353"]["hypotheses"].replace("2¹²", "2¹⁰"))), "CLM-0353 does not state 2¹²")
case("evidence: a doubling map of another degree", claims_change(lambda c: c["CLM-0354"].update(hypotheses=c["CLM-0354"]["hypotheses"].replace("degree 4", "degree 2"))), "CLM-0354 does not state degree 4")

def fill_dyn(d):
    g = jread(d, "charts/global.json")
    g["identities"]["h1e"]["dots"]["dyn"] = {"ref": "A10"}
    jwrite(d, "charts/global.json", g)
case("evidence: the empty position filled from M04", fill_dyn, "dyn is not the empty position")

def duplicate_role(a):
    f = a / "analytify.json"
    t = f.read_text(encoding="utf-8")
    assert '"analytic": "EC"' in t
    f.write_text(t.replace('"analytic": "EC"', '"analytic": "EC", "analytic": "E01"'), encoding="utf-8")
case("evidence: duplicate role", lambda d: None, "duplicate role or field analytic", apps=duplicate_role)

case("evidence: stale projection after a claim edit",
     claims_change(lambda c: c["CLM-0061"].update(hypotheses="changed")), "views/evidence.json is stale")
case("evidence: dependency cycle",
     claims_change(lambda c: c["CLM-0054"].update(dependsOn=["CLM-0061"])), "dependency cycle through")
case("evidence: claim and record disagree",
     claims_change(lambda c: c["CLM-0062"].update(value="3")), "CLM-0062 says 3, records.json says 2 for E02 LN-D01")

# -- edge-type registry (0.1.2) ------------------------------------------------
def bad_family(d):
    eds = jread(d, "relations/edges.json")
    eds["edges"][0]["etypes"] = [{"family": "ET99", "subtype": "glue"}]
    jwrite(d, "relations/edges.json", eds)
case("typed edge with unknown family", bad_family, "unknown family ET99")

def bad_subtype(d):
    eds = jread(d, "relations/edges.json")
    eds["edges"][0]["etypes"] = [{"family": "ET07", "subtype": "teleport"}]
    jwrite(d, "relations/edges.json", eds)
case("typed edge with unknown subtype", bad_subtype, "unknown subtype teleport for ET07")

def et05_without_family(d):
    eds = jread(d, "relations/edges.json")
    eds["edges"][0]["etypes"] = [{"family": "ET05", "subtype": "degenerates-to"}]
    jwrite(d, "relations/edges.json", eds)
case("ET05 reference without its compactification parameter", et05_without_family,
     "ET05 requires params.family")

def typed_refs(d, value):
    edges = jread(d, "relations/edges.json")
    edges["edges"][0]["etypes"] = value
    jwrite(d, "relations/edges.json", edges)
    rebundle(d)


for value in ({}, None, "ET07"):
    case("invalid etypes container " + repr(value), lambda d: typed_refs(d, value),
         "etypes must be a list")
case("malformed reference", lambda d: typed_refs(d, [None]), "etype[0]: expected an object")
case("non-string family", lambda d: typed_refs(d, [{"family": []}]), "unknown family []")
case("non-string subtype", lambda d: typed_refs(d, [{"family": "ET07", "subtype": {}}]),
     "unknown subtype {}")
case("invalid params container", lambda d: typed_refs(d, [
    {"family": "ET07", "subtype": "mapping-object", "params": []}]), "params must be an object")
for value in ("  ", 42, True, None, ["family"]):
    case("invalid degeneration family " + repr(value), lambda d: typed_refs(d, [
        {"family": "ET05", "subtype": "degenerates-to", "params": {"family": value}}]),
         "ET05 requires params.family")


# -- chart support ------------------------------------------------------------
def bad_support(d):
    ch = jread(d, "charts/global.json")
    ch["edges"][0]["support"] = {"kind": "claims", "refs": ["CLM-NOPE"]}
    jwrite(d, "charts/global.json", ch)
case("chart support referencing a missing claim", bad_support, "support claim CLM-NOPE unresolved")

def mutate_support(d, refs):
    chart = jread(d, "charts/global.json")
    flow = next(e for e in chart["edges"] if e["id"] == "flow")
    if refs is None:
        flow.pop("support")
    else:
        flow["support"]["refs"] = refs
    jwrite(d, "charts/global.json", chart)
    rebundle(d)


case("claim on wrong chart edge", lambda d: mutate_support(d, ["CLM-0115"]),
     "edge flow: support claim CLM-0115 targets a different subject")
case("record claim on chart edge", lambda d: mutate_support(d, ["CLM-0093"]),
     "edge flow: support claim CLM-0093 targets a different subject")
case("duplicate support", lambda d: mutate_support(d, ["CLM-0119"]*2),
     "duplicate chart global edge flow support claim CLM-0119")
case("malformed refs", lambda d: mutate_support(d, "CLM-0119"),
     "edge flow: support requires a nonempty list")
case("missing support", lambda d: mutate_support(d, None), "missing support for CLM-0119")
case("partial support", lambda d: mutate_support(d, ["CLM-0119"]), "missing support for CLM-0124")


def change_domain(d, cid, domain):
    path = "claims/claims.jsonl"
    rows = [json.loads(line) for line in (d / path).read_text().splitlines() if line.strip()]
    row = next(r for r in rows if r["id"] == cid)
    if domain is None:
        row.pop("domain")
    else:
        row["domain"] = domain
    jsonl_write(d, path, rows)


case("missing point", lambda d: change_domain(d, "CLM-0044", None), "CLM-0044: repeated symmetry requires domain")
case("nested domain", lambda d: change_domain(d, "CLM-0124", {"prime": [3]}), "CLM-0124: domain must be a flat object")
case("nonprime", lambda d: change_domain(d, "CLM-0124", {"prime": 9}), "CLM-0124: invalid domain.prime")
case("conflicting prime scopes", lambda d: change_domain(d, "CLM-0110", {"prime": 2, "primeClass": "odd"}),
     "CLM-0110: invalid or conflicting primeClass")
case("duplicate prime scope", lambda d: change_domain(d, "CLM-0130", {"prime": 3, "identity": "m04"}),
     "CLM-0130: duplicate domain for faithful-on with CLM-0124")
case("wrong identity", lambda d: change_domain(d, "CLM-0119", {"identity": "h1e"}),
     "CLM-0119: identity h1e does not use global/flow")

sys.exit(report())

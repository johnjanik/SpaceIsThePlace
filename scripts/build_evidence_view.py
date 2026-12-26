#!/usr/bin/env python3
"""Generate data/views/evidence.json, the viewer's evidence projection (VI00b).

Inputs: docs/review/applications/*.json (proposed typed applications),
docs/review/comparisons/*.json (dimension table, observations, chart circuit, inclusions, square),
the claim stream, the charts, records, relations, the edge-type registry, docs/LANES.md and the
signature table each application names. Output: only what those reach. Each
claim comes with its prerequisite closure, hypotheses, source and both statuses.

The projection accepts nothing. A blocked claim may appear as an explanation;
whether it supports a step is decided by the queries in packages/atlas-core.
Deterministic: no timestamps, sorted claims. Run after a change to any input,
then scripts/build_bundle.py and scripts/check_data.py."""
import importlib.util, json, os, pathlib, re
from fractions import Fraction
from math import isqrt

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
APPS = pathlib.Path(os.environ.get("ATLAS_APPLICATIONS_DIR", ROOT / "docs/review/applications"))

# Proposed participant signatures. Named roles are unordered; a list is ordered.
# A functor step also names its recipe. "at" and "to" fix the bases of the first
# input and the output; "extend" reads them off the base map. A role listed in
# "names" is the choice being made, so it is the output rather than an input.
SIGNATURES = {
    "ET09.base-change": {"roles": {"change": ["pointed-curve", "base-map"]}, "out": "pointed-curve", "base": "extend"},
    "ET09.generic-fiber-of": {"roles": {"pullback": ["integral-model", "base-point"]}, "out": "curve", "at": "ℤ", "to": "ℚ"},
    "ET07.choose-model": {"roles": {"curve": "pointed-curve", "model": "integral-model"}, "names": "model", "out": "integral-model", "at": "ℚ", "to": "ℤ"},
    "ET04.sameness-witness": {"roles": {"comparison": ["curve", "pointed-curve"]}, "out": "isomorphism", "at": "ℚ", "to": "ℚ"},
    "ET03.apply-functor:analytification": {"roles": {"analytic": "pointed-curve"}, "out": "pointed-complex-manifold", "at": "ℂ", "to": "ℂ", "variance": "covariant"},
    "ET03.apply-functor:de-rham-h1": {"roles": {"curve": "pointed-curve"}, "out": "filtered-space", "at": "ℚ", "to": "ℚ", "variance": "contravariant"},
    "ET03.apply-functor:l-adic-h1": {"roles": {"curve": "pointed-curve"}, "out": "galois-representation", "at": "ℚ̄", "to": "ℚℓ", "variance": "contravariant"},
}
SUPPLIED = {"base-map", "base-point"}
STATES = {"undefined", "na", "infinite", "unreviewed"}
ANSWERS = ("kept", "changed", "lost", "back")


class EvidenceError(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise EvidenceError(why)


def check_status(x, ctx):
    """A preview ends with the name of a person. An empty entry is no name."""
    who = x.get("reviewer")
    need(who is None or (isinstance(who, dict) and str(who.get("name") or "").strip() and who.get("kind") not in ("llm", "script")), f"{ctx}: the reviewer has no name")
    need((x["status"] == "proposed") == (who is None), f"{ctx}: only a named reviewer lifts the preview status, and both entries change together")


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
    """GitHub's heading anchor: every space becomes a hyphen, also around a dropped sign."""
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", title.lower()).strip())


def locator(ref, ctx):
    path, _, anchor = ref.partition("#")
    file = ROOT / path
    need(file.is_file(), f"{ctx}: source {path} not found")
    if anchor:
        heads = {slug(m) for m in re.findall(r"^#+ (.+)$", file.read_text(encoding="utf-8"), re.M)}
        need(anchor in heads, f"{ctx}: source heading #{anchor} not found in {path}")


def signature_rows(path):
    rows = {}
    for line in (ROOT / path).read_text(encoding="utf-8").splitlines():
        p = [x.strip() for x in line.split("|")]
        if len(p) == 9 and "→" in p[2]:
            rows[p[1]] = p[2:8]
    return rows


def signature_key(step):
    return step["type"] + (":" + step["recipe"] if "recipe" in step else "")


def check_steps(app, types):
    """Typed ports: roles, tuple order, kinds, bases, no forward reference."""
    name, terms = app["id"], app["participants"]
    ready = {t for t, v in terms.items() if v.get("record") or v["kind"] in SUPPLIED} - {app["display"][1]}
    for st in app["steps"]:
        ctx, key = f"application {name} step {st['id']}", signature_key(st)
        need(st["type"] in types, f"{ctx}: unknown edge type {st['type']}")
        need(key in SIGNATURES, f"{ctx}: no participant signature for {key}")
        sig = SIGNATURES[key]
        need(set(st["roles"]) == set(sig["roles"]), f"{ctx}: roles {sorted(st['roles'])} differ from the signature")
        need(st.get("variance") == sig.get("variance"), f"{ctx}: variance must be {sig.get('variance', 'absent')}")
        need(st["out"] != app["display"][0], f"{ctx}: a step cannot construct the start {st['out']}")
        used = []
        for role, want in sig["roles"].items():
            got = st["roles"][role]
            need(isinstance(got, list) == isinstance(want, list), f"{ctx}: role {role} has the wrong shape")
            pairs = list(zip(got, want)) if isinstance(want, list) else [(got, want)]
            need(not isinstance(want, list) or len(got) == len(want), f"{ctx}: role {role} has the wrong length")
            for term, kind in pairs:
                need(term in terms, f"{ctx}: unresolved participant {term}")
                need(terms[term]["kind"] == kind, f"{ctx}: {term} is a {terms[term]['kind']} where {role} needs a {kind}")
                if role == sig.get("names"):
                    need(term == st["out"], f"{ctx}: {role} must be the output {st['out']}")
                    continue
                need(term in ready, f"{ctx}: {term} is used before it is constructed")
                used.append(terms[term])
        out = terms.get(st["out"])
        need(out is not None and out["kind"] == sig["out"], f"{ctx}: output {st['out']} is not a {sig['out']}")
        obj = used[0]
        if sig.get("base") == "extend":
            move = used[1]
            need(obj["base"] == move["source"] and out["base"] == move["target"], f"{ctx}: bases do not match along {move['label']}")
        else:
            need(obj["base"] == sig["at"], f"{ctx}: needs an input over {sig['at']}")
            need(out["base"] == sig["to"], f"{ctx}: {st['out']} must be over {sig['to']}")
        ready.add(st["out"])
    need(app["display"][1] in ready, f"application {name}: no step constructs {app['display'][1]}")


def number(text):
    return float(text) if "." in text else int(text)


# ---------- exact arithmetic for the observations ----------
# The viewer recomputes all of this in TypeScript and compares.

def rational_root(q, n):
    """The nonnegative rational x with x**n = q, or None. n is 2 or 4."""
    if q < 0:
        return None
    for _ in range(n // 2):
        a, b = isqrt(q.numerator), isqrt(q.denominator)
        if a * a != q.numerator or b * b != q.denominator:
            return None
        q = Fraction(a, b)
    return q


def scaling(a1, a2, d=None):
    """u with u^4 a1 = a2 over Q, or over Q(sqrt d) for d > 0. Curves y^2 = x^3 + ax."""
    ratio = Fraction(a2, a1)
    x = rational_root(ratio, 4)
    if x is not None:
        return str(x)
    # In a real quadratic field a fourth root of a rational is x or x*sqrt(d).
    x = rational_root(ratio / (d * d), 4) if d else None
    return None if x is None else ("" if x.numerator == 1 else str(x.numerator)) + f"√{d}" + ("" if x.denominator == 1 else f"/{x.denominator}")


def script(name):
    """A check script as a module, for its exact arithmetic."""
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def observe(obs, examples, ctx):
    """One output per example. A null key never equals anything."""
    need(all(e["b"] == 0 and e["a"] != 0 for e in examples), f"{ctx}: the recipes cover y² = x³ + ax only")
    if obs["recipe"] == "j":
        out = [Fraction(1728 * 4 * e["a"] ** 3, 4 * e["a"] ** 3 + 27 * e["b"] ** 2) for e in examples]
        return [{"key": str(j), "text": f"j = {j}"} for j in out]
    if obs["recipe"] == "isomorphism":
        d = {"Q": None, "Q(√2)": 2}[obs["field"]]
        u = scaling(examples[0]["a"], examples[1]["a"], d)
        keys = [examples[0]["id"], examples[0]["id"] if u else examples[1]["id"]]
        return [{"key": k, "text": f"≅ by u = {u}" if u else f"class of {e['name']}"} for k, e in zip(keys, examples)]
    need(obs["recipe"] == "trace", f"{ctx}: unknown recipe {obs['recipe']}")
    p, count, out = obs["prime"], script("check_pilot_05").example, []
    for e in examples:
        try:
            counts, poly = count(e["a"], p)
            out.append({"key": str(-poly[1]), "text": f"{sum(counts) + 1} points, trace {-poly[1]}".replace("-", "−"), "counts": counts})
        except ValueError:
            out.append({"key": None, "text": f"singular modulo {p}"})
    return out


def check_results(obs, cmp, claims, cite, ctx):
    """Each value is stated by a claim about that very equation, and the claim agrees with the calculation."""
    out, eqs = obs["outputs"], [e["equation"] for e in cmp["examples"]]
    if obs["recipe"] == "isomorphism":
        same = out[0]["key"] == out[1]["key"]
        want = [("pointed-isomorphism", {"pair": ", ".join(eqs), "base": obs["field"].replace("Q", "ℚ")}, out[0]["text"].replace("≅", "isomorphic") if same else "not isomorphic")]
    elif obs["recipe"] == "j":
        want = [("j-invariant", {"example": q}, o["key"]) for q, o in zip(eqs, out)]
    else:
        want = [("equation-reduction" if o["key"] is None else "frobenius-trace", {"example": q, "prime": obs["prime"]}, o["key"] or "singular") for q, o in zip(eqs, out)]
    ids = obs.get("results", [])
    need(len(ids) == len(want), f"{ctx}: needs {len(want)} claims that state its values")
    cite(ids, ctx)
    for i, (predicate, domain, value) in zip(ids, want):
        c = claims[i]
        need(c["subject"] == {"type": "record", "ref": cmp["anchor"]} and c["predicate"] == predicate and c.get("domain") == domain, f"{ctx}: {i} is not a {predicate} claim about {', '.join(map(str, domain.values()))}")
        need(c["value"] == value, f"{ctx}: {i} says {c['value']}, the calculation gives {value}")
        for o in out if len(ids) == 1 else [out[ids.index(i)]]:
            o["claim"] = i
    for i, o in zip(ids, out):
        if "counts" in o:
            stated = f"{sum(o['counts']) + 1} points, by x: {', '.join(map(str, o['counts']))}, and"
            need(stated in claims[i]["hypotheses"], f"{ctx}: {i} states other point counts")


def check_stop(stop, principles, ctx, absent):
    """The Route card of one stop: three answers and one chip per principle, in cycle order."""
    stop = stop or {}
    need(set(stop) == {"same", "forgot", "back", "chips"} and all(stop[k] for k in stop), f"{ctx}: a stop needs same, forgot, back and chips")
    need([c[0] for c in stop["chips"]] == principles, f"{ctx}: a stop has one chip per principle, in order")
    need(all(len(c) == 3 and c[1] in ("kept", "changed", "lost", "gained") and c[2].strip() for c in stop["chips"]), f"{ctx}: a chip needs a kind and a note")
    if absent:
        need(all(c[1] == "lost" for c in stop["chips"]), f"{ctx}: without a value nothing can be kept, changed or gained")


def check_picture(app, records, claims, types, cite, ctx):
    """Arcs, choices, coefficients, the split and comparisons of one application."""
    terms, drawn = app["participants"], []
    outs = {s["id"]: s["out"] for s in app["steps"]}
    for arc in app["draw"]:
        need(all(terms.get(arc[k], {}).get("record") for k in ("from", "to")), f"{ctx}: arc ends must be records")
        need("via" not in arc or (arc["via"] == outs.get(arc["steps"][0]) and "record" not in terms[arc["via"]]), f"{ctx}: arc passes through {arc.get('via')}, which its first step does not construct")
        drawn += arc["steps"]
    need(drawn == [s["id"] for s in app["steps"]], f"{ctx}: the arcs must draw every step once, in order")
    choices = [c["id"] for c in app["choices"]]
    comparisons = app.get("comparisons", [])
    asked = {v["choice"] for v in terms.values() if "choice" in v} | {n for c in comparisons for n in c["needs"]}
    need(len(set(choices)) == len(choices) and set(choices) == asked, f"{ctx}: choices {sorted(choices)} differ from those used, {sorted(asked)}")
    for c in comparisons:
        need(c["type"] in types, f"{ctx}: unknown edge type {c['type']}")
        need(c["claims"], f"{ctx}: comparison {c['id']} needs a claim")
        need("with" not in c or c["with"] in records, f"{ctx}: comparison {c['id']} reaches no record")
        cite(c["claims"], f"{ctx} comparison {c['id']}")
    coeff = app.get("coefficients")
    if coeff:
        rid, c = coeff["subject"], claims.get(coeff["claim"], {})
        cite([coeff["claim"]], f"{ctx} coefficients")
        need(c["subject"] == {"type": "record", "ref": rid} and number(c["value"]) == coeff["value"], f"{ctx}: coefficients differ from {coeff['claim']}")
        need(not any(k.startswith("LN-D") for k in records[rid].get("measurements", {})), f"{ctx}: {rid} has a floor, so its coefficients cannot stand in for one")
        need(coeff["park"].strip(), f"{ctx}: {rid} needs a reason for resting on no floor")
        need(terms[rid]["base"] == coeff["field"], f"{ctx}: coefficient field differs from the base of {rid}")
        for part in coeff["cells"] + ([coeff["action"]] if coeff["action"] else []):
            need(part.get("claim") or part.get("source"), f"{ctx}: {part['label']} has neither claim nor source")
            if part.get("claim"):
                cite([part["claim"]], f"{ctx} coefficients")
            else:
                locator(part["source"], f"{ctx} coefficients")
    split = app.get("split")
    if split:
        cite([split["total"]] + [q["claim"] for q in split["parts"] if q.get("claim")], f"{ctx} split")
        for q in split["parts"]:
            need(q.get("claim") or q.get("source"), f"{ctx}: split part {q['label']} has neither claim nor source")
            need(not q.get("claim") or number(claims[q["claim"]]["value"]) == q["value"], f"{ctx}: split part {q['label']} differs from {q.get('claim')}")
            if q.get("source"):
                locator(q["source"], f"{ctx} split")
        need(number(claims[split["total"]]["value"]) == sum(q["value"] for q in split["parts"]), f"{ctx}: the split does not add up to {split['total']}")


def polynomial(b, c):
    """1 + bT + cT² for rational b and c, written out."""
    out = "1"
    for q, t in ((Fraction(b), "T"), (Fraction(c), "T²")):
        if q:
            n, d = abs(q.numerator), q.denominator
            out += (" − " if q < 0 else " + ") + ("" if n == 1 else str(n)) + t + ("" if d == 1 else f"/{d}")
    return out


def check_newforms(cmp, twist, claims, cite, ctx):
    """The newform of each worked curve, from its conductor and an eta quotient. Point counts play no part here."""
    calc, below = script("check_pilot_05").newforms, None
    need([f["example"] for f in cmp["newforms"]] == [e["id"] for e in twist["examples"]], f"{ctx}: needs one newform for each worked curve, in order")
    for f, e in zip(cmp["newforms"], twist["examples"]):
        at, parts = f"{ctx} newform {f['example']}", {int(d): r for d, r in f["eta"].items()}
        level, _ = calc.conductor(e["a"])
        need(f["level"] == level, f"{at}: {e['equation']} has conductor {level}, not {f['level']}")
        try:
            a = calc.newform(parts, level, f["terms"], below)
        except ValueError as err:
            raise EvidenceError(f"{at}: {err}") from None
        below = below or (level, a)
        f.update(text=calc.eta_text(parts), series=calc.series(a), coefficients=a[1:])
        cite([f["conductor"], f["claim"]], at)
        for i, ref, predicate, value in ((f["conductor"], cmp["anchor"], "conductor", str(level)), (f["claim"], cmp["form"], "newform", f["text"])):
            c = claims[i]
            need((c["subject"], c["predicate"], c.get("domain")) == ({"type": "record", "ref": ref}, predicate, {"example": e["equation"]}), f"{at}: {i} is not a {predicate} claim about {e['equation']}")
            need(c["value"] == value, f"{at}: {i} says {c['value']}, the calculation gives {value}")
        need(f"Expansion: {f['series']}" in claims[f["claim"]]["hypotheses"], f"{at}: {f['claim']} states another expansion")
        need(f["conductor"] in claims[f["claim"]]["dependsOn"], f"{at}: {f['claim']} does not rest on {f['conductor']}")


def euler_factors(stop, twist, forms, ctx):
    """The good Euler polynomial of each worked curve at one prime: geometric Frobenius on E06, from the point count.
    Beside it stands the coefficient of the newform, which must be the same number."""
    p, ell = stop["prime"], stop["ell"]
    need(all(n > 1 and all(n % d for d in range(2, n)) for n in (p, ell)) and p != ell, f"{ctx}: needs a prime ℓ other than p = {p}")
    seen = next((o for o in twist["observations"] if o["recipe"] == "trace" and o["prime"] == p), None)
    need(seen is not None, f"{ctx}: {twist['id']} has no count at {p}")
    out = []
    for e, o, f in zip(twist["examples"], seen["outputs"], forms):
        need(o["key"] is not None, f"{ctx}: {e['equation']} is singular modulo {p}, so it has no good factor there")
        a = int(o["key"])
        need(p <= len(f["coefficients"]), f"{ctx}: the expansion for {e['name']} stops before {p}")
        need(f["coefficients"][p - 1] == a, f"{ctx}: the count gives {a} and the newform {f['coefficients'][p - 1]} for {e['equation']}")
        out.append({"example": e["id"], "points": sum(o["counts"]) + 1, "trace": a, "text": polynomial(-a, p),
                    "arithmetic": polynomial(Fraction(-a, p), Fraction(1, p)),
                    "coefficient": f["coefficients"][p - 1], "claim": o["claim"], "form": f["claim"]})
    return out


def check_circuit(cmp, records, chart, twist, types, principles, claims, cite):
    """One identity followed through one chart. Support for another identity on the same arrow never counts."""
    ctx, bind = f"circuit {cmp['id']}", cmp["binding"]
    check_status(cmp, ctx)
    need(bind["record"] == cmp["anchor"] and cmp["anchor"] in records, f"{ctx}: the binding must start at the anchor")
    ident = chart["identities"].get(bind["identity"]) if chart and chart["id"] == bind["chart"] else None
    need(ident is not None, f"{ctx}: {bind['chart']} has no identity {bind['identity']}")
    dots = {w: d["ref"] if d else None for w, d in ident["dots"].items()}
    need(dots.get(bind["enters"]), f"{ctx}: {bind['enters']} holds no record")
    need(bind["claims"], f"{ctx}: the binding needs a claim")
    cite(bind["claims"], f"{ctx} binding")
    need(all(claims[i]["subject"] == {"type": "record", "ref": dots[bind["enters"]]} for i in bind["claims"]), f"{ctx}: the binding is not about {dots[bind['enters']]}")
    locator(bind["source"], ctx)
    locator(cmp["source"], ctx)

    arrows = {e["id"]: e for e in chart["edges"]}
    on = lambda c: c["subject"]["type"] == "chart-edge" and c["subject"].get("chart") == chart["id"]
    whose = lambda i: claims[i].get("domain", {}).get("identity")
    cited = lambda arrow: [i for i in arrow.get("support", {}).get("refs", []) if i in claims]
    mine = {i for i, c in claims.items() if on(c) and whose(i) == bind["identity"]}
    rows, given = signature_rows(cmp["signature"]), {l["over"]: l for l in ident["edges"]}
    need([l["over"] for l in cmp["links"]] and {l["over"] for l in cmp["links"]} == set(given) and len(given) == len(cmp["links"]), f"{ctx}: links differ from those of {bind['identity']}, {sorted(given)}")
    for l in cmp["links"]:
        at, g, arrow = f"{ctx} link {l['over']}", given[l["over"]], arrows[l["over"]]
        need((g["a"], g["b"]) == (arrow["from"], arrow["to"]), f"{at}: runs against its arrow")
        l["from"], l["to"] = g["a"], g["b"]
        need(l["witness"], f"{at}: needs a witness")
        for i in l["witness"]:
            need(i in claims, f"{at}: claim {i} unresolved")
            need(whose(i) == bind["identity"], f"{at}: {i} is about {whose(i) or 'no identity'}, not {bind['identity']}")
            need(on(claims[i]) and claims[i]["subject"]["ref"] == l["over"] and i in cited(arrow), f"{at}: {i} does not support this arrow")
        cite(l["witness"], at)
        l["elsewhere"] = [{"claim": i, "identity": whose(i)} for i in cited(arrow) if i not in l["witness"]]
        need(all(t in types for t in l["steps"]), f"{at}: unknown edge type")
        row = rows.get(l["over"])
        need(row is not None, f"{at}: no signature row in {cmp['signature']}")
        need(row[0] == f"{dots[g['a']]}→{dots[g['b']]}" and row[1].split() == l["steps"] and dict(s.split("=") for s in row[2].split()) == l["slots"]
             and row[3] == l["result"] and row[4] == l["scope"]["key"] and [f"CLM-{int(i):04d}" for i in row[5].split()] == l["witness"], f"{at}: differs from its signature row in {cmp['signature']}")
    need({i for l in cmp["links"] for i in l["witness"]} == mine, f"{ctx}: witnesses differ from the claims on {bind['identity']}, {sorted(mine)}")

    # Two ordered routes with the same ends, using every link once.
    by = {l["over"]: l for l in cmp["links"]}
    need(sorted(o for p in cmp["paths"] for o in p["links"]) == sorted(by), f"{ctx}: the paths must use every link once")
    for p in cmp["paths"]:
        hops = [by[o] for o in p["links"]]
        need(all(a["to"] == b["from"] for a, b in zip(hops, hops[1:])), f"{ctx}: path {p['id']} is not connected in order")
    need({(by[p["links"][0]]["from"], by[p["links"][-1]]["to"]) for p in cmp["paths"]} == {(bind["enters"], by[cmp["paths"][0]["links"][-1]]["to"])}, f"{ctx}: the paths must share both ends")

    # The empty position stays empty until a claim about this identity says otherwise.
    empty = cmp["empty"]
    need([w for w, r in dots.items() if r is None] == [empty["world"]], f"{ctx}: {empty['world']} is not the empty position")
    touching = [e for e in chart["edges"] if empty["world"] in (e["from"], e["to"])]
    empty["elsewhere"] = [{"over": e["id"], "claims": len(cited(e)), "identities": sorted({whose(i) for i in cited(e)} - {None}),
                           "blocked": any(cited(e)) and all(claims[i]["editStatus"] == "blocked" for i in cited(e)),
                           "reason": next((claims[i]["reason"] for i in cited(e) if claims[i]["editStatus"] == "blocked"), "")} for e in touching]
    need(set(cmp["layout"]) == {cmp["anchor"], *dots}, f"{ctx}: the layout must place the anchor and every position")

    stops = cmp["stops"]
    need(len({s["id"] for s in stops}) == len(stops), f"{ctx}: duplicate stop")
    need([s["link"] for s in stops if s["kind"] == "link"] == [o for p in cmp["paths"] for o in p["links"]], f"{ctx}: the stops must follow the links in path order")
    need([sum(s["kind"] == k for s in stops) for k in ("binding", "theorem", "empty")] == [1, 1, 1], f"{ctx}: needs one binding, one theorem and one empty stop")
    need(twist and twist["kind"] == "observation" and twist["anchor"] == cmp["anchor"], f"{ctx}: examples {cmp['examples']} unresolved")
    need(cmp["form"] in dots.values(), f"{ctx}: {cmp['form']} is no position of {bind['identity']}")
    check_newforms(cmp, twist, claims, cite, ctx)
    for s in stops:
        at = f"{ctx} stop {s['id']}"
        need(s["kind"] in ("binding", "link", "factor", "theorem", "empty"), f"{at}: unknown kind {s['kind']}")
        if s["kind"] == "link":
            need(s["claims"] == by[s["link"]]["witness"], f"{at}: must rest on the witness of {s['link']}")
        if s["kind"] == "factor":
            s["factors"] = euler_factors(s, twist, cmp["newforms"], at)
            cite([f["claim"] for f in s["factors"]], at)
        need(s["claims"] or s["kind"] == "empty", f"{at}: needs a claim")
        need(not (s["kind"] == "empty" and s["claims"]), f"{at}: an empty position has no claim")
        cite(s["claims"] + s.get("cites", []), at)
        if s.get("source"):
            locator(s["source"], at)
        check_stop(s.get("path"), principles, at, s["kind"] == "empty")
    # Nothing used here may rest on a claim about another identity.
    seen, queue = set(), [i for f in cmp["newforms"] for i in (f["claim"], f["conductor"])] + [i for s in stops for i in s["claims"] + s.get("cites", [])] + [i for l in cmp["links"] for i in l["witness"]]
    while queue:
        i = queue.pop()
        if i not in seen and i in claims:
            seen.add(i)
            need(whose(i) in (None, bind["identity"]), f"{ctx}: rests on {i}, which is about {whose(i)}")
            queue += claims[i].get("dependsOn", [])
    return cmp


def above(pairs, start):
    """Everything that contains a class, by the given inclusions (smaller, larger)."""
    seen, queue = set(), [start]
    while queue:
        at = queue.pop()
        queue += [b for a, b in pairs if a == at and b not in seen]
        seen |= {b for a, b in pairs if a == at}
    return seen


# What a claim must say before a link of this type may be drawn.
STATES_INCLUSION = {"ET01.subclass-of": "class-inclusion", "ET01.subcategory-of": "subcategory", "ET01.full-subcategory-of": "full-subcategory"}


def check_inclusions(cmp, records, types, principles, claims, cite):
    """Classes of objects of one universe, and a functor that leads there from outside.
    A boundary is drawn only for a property. A functor or a classifying map never supplies one."""
    ctx, classes = f"inclusions {cmp['id']}", cmp["classes"]
    check_status(cmp, ctx)
    need(cmp["anchor"] in records, f"{ctx}: anchor unresolved")
    need((ROOT / cmp["check"]).is_file(), f"{ctx}: check {cmp['check']} not found")
    locator(cmp["source"], ctx)
    need([k for k, c in classes.items() if c["kind"] == "universe"] == [cmp["universe"]], f"{ctx}: needs one common universe")
    for k, c in classes.items():
        need(c["kind"] in ("universe", "predicate", "groupoid") and ("on" in c) == (c["kind"] == "predicate"), f"{ctx}: {k} has the wrong kind")
        need("on" not in c or classes.get(c["on"], {}).get("kind") in ("universe", "predicate"), f"{ctx}: {k} is a property of nothing in the universe")
    for k, x in [*classes.items(), *((e["id"], e) for e in cmp["examples"])]:
        need(x.get("label") and x.get("text"), f"{ctx}: {k} has no name or no explanation")
    for x in [*cmp["links"], *cmp["overlaps"]]:
        need(x.get("label"), f"{ctx}: {x.get('over') or x.get('id')} has no name")
    inside = {k for k, c in classes.items() if c["kind"] != "groupoid"}

    def states(i, at, predicate, domain, ref=None):
        need(i in claims, f"{at}: claim {i} unresolved")
        c = claims[i]
        need(c["predicate"] == predicate, f"{at}: needs a claim that states {predicate}, {i} states {c['predicate']}")
        need(c["subject"] == {"type": "record", "ref": ref or cmp["anchor"]} and c.get("domain") == domain, f"{at}: {i} is about {', '.join(map(str, c.get('domain', {}).values()))}, not {', '.join(map(str, domain.values()))}")
        return c

    # Links: a member and a functor, the value of the functor at that member, then inclusions up to the universe.
    links, rows, fun = cmp["links"], signature_rows(cmp["signature"]), cmp["functor"]
    forget = next((l for l in links if l["steps"][0] == "ET03.forget-structure"), None)
    need(fun["value"] not in classes, f"{ctx}: the value of a functor is an object and no class")
    pairs = [(l["from"], l["to"]) for l in links if l["steps"][0] in STATES_INCLUSION]
    for a, _ in pairs:
        need(a not in above(pairs, a), f"{ctx}: the inclusions run in a circle through {a}")
    for l in links:
        at, slots, kind = f"{ctx} link {l['over']}", l["slots"], l["steps"][0]
        need(len(l["steps"]) == 1 and kind in types, f"{at}: unknown edge type")
        need(l["witness"], f"{at}: needs a witness")
        # What is said about the value of the functor at the anchor follows from what the anchor is.
        about = all(i in claims and claims[i]["subject"] == {"type": "record", "ref": cmp["anchor"]} for i in l["witness"])
        if kind == "ET01.instance-of":
            need((slots["object"], slots["class"], l["result"]) == (l["from"], l["to"], l["to"]), f"{at}: ends differ from its slots")
            need({cmp["anchor"]: l["to"] in classes and l["to"] not in inside, fun["value"]: l["to"] in inside}.get(l["from"], False),
                 f"{at}: {cmp['anchor']} with its origin is no object of the universe, and {fun['value']} is no object outside of it")
            need(forget is None or l["to"] == forget["from" if l["from"] == cmp["anchor"] else "to"], f"{at}: the four links around {fun['name']} must close a square")
            need(about, f"{at}: the witness is not about {cmp['anchor']}")
        elif kind == "ET03.apply-functor":
            need(slots == {"functor": fun["name"], "input": cmp["anchor"]} and (l["from"], l["to"], l["result"]) == (cmp["anchor"], fun["value"], fun["value"]), f"{at}: must be the value of {fun['name']} at {cmp['anchor']}")
            need(about, f"{at}: the witness is not about {cmp['anchor']}")
        elif kind == "ET03.forget-structure":
            need((slots["source"], slots["target"], l["result"]) == (l["from"], l["to"], l["to"]) and l["from"] not in inside and l["to"] in inside, f"{at}: must lead from outside into the universe")
            need(slots["variance"] == "covariant", f"{at}: forgetting keeps the direction of maps")
            facts = fun["facts"]
            need(slots["functor"] == fun["name"] and list(facts) == ["faithful-on", "full-on", "essentially-injective-on", "essentially-surjective-on"] and l["witness"] == list(facts.values()), f"{at}: the witness must state the four facts about {fun['name']}")
            value = {p: states(i, at, p, {"functor": slots["functor"]}, claims.get(i, {}).get("subject", {}).get("ref"))["value"] for p, i in facts.items()}
            need(set(value.values()) <= {"true", "false"}, f"{at}: each fact about {fun['name']} is true or false")
            need(value["faithful-on"] == "true" and value["full-on"] == "false", f"{at}: a functor forgets structure when it is faithful and not full")
            need(value["essentially-injective-on"] == "true", f"{at}: the step says that pairs with isomorphic curves are isomorphic")
            need(value["essentially-surjective-on"] == "false", f"{at}: {fun['name']} misses {fun['misses']}, so it is not essentially surjective")
        else:
            need(kind in STATES_INCLUSION, f"{at}: {kind} draws no link here")
            need((slots["smaller"], slots["larger"], l["result"]) == (l["from"], l["to"], l["to"]), f"{at}: ends differ from its slots")
            need({l["from"], l["to"]} <= inside, f"{at}: {', '.join({l['from'], l['to']} - inside)} is no class of the universe and has no boundary there")
            need(len(l["witness"]) == 1, f"{at}: needs one witness")
            states(l["witness"][0], at, STATES_INCLUSION[kind], slots)
        cite(l["witness"], at)
        row = rows.get(l["over"])
        need(row is not None, f"{at}: no signature row in {cmp['signature']}")
        need(row[0] == f"{l['from']}→{l['to']}" and row[1].split() == l["steps"] and dict(s.split("=") for s in row[2].split()) == slots
             and row[3] == l["result"] and row[4] == l["scope"]["key"] and [f"CLM-{int(i):04d}" for i in row[5].split()] == l["witness"], f"{at}: differs from its signature row in {cmp['signature']}")
    need([l["steps"][0] for l in links if l["steps"][0] not in STATES_INCLUSION] == ["ET01.instance-of", "ET03.forget-structure", "ET03.apply-functor", "ET01.instance-of"],
         f"{ctx}: needs the anchor in its class, the functor, its value there and the class of the value, in this order")
    path = [l for l in links if l["steps"][0] in STATES_INCLUSION]
    need(path and path[0]["from"] == forget["to"] and path[-1]["to"] == cmp["universe"] and all(a["to"] == b["from"] for a, b in zip(path, path[1:])), f"{ctx}: the inclusions must lead from the target of {fun['name']} to the universe, in order")

    # Examples: a statement about a class needs an object the class speaks about, and larger classes keep their members.
    known = pairs + [(k, classes[k]["on"]) for k in classes if "on" in classes[k]]
    examples = {e["id"]: e["in"] for e in cmp["examples"]}
    need(len(examples) == len(cmp["examples"]), f"{ctx}: duplicate example")
    for e, has in examples.items():
        need(set(has) <= inside and has.get(cmp["universe"]) is True, f"{ctx}: {e} must be an object of the universe")
        for k, yes in has.items():
            need("on" not in classes[k] or has.get(classes[k]["on"]) is True, f"{ctx}: {k} says nothing about {e}")
            need(not yes or all(has.get(b) is True for b in above(known, k)), f"{ctx}: {e} lies in {k} but not in a larger class")
    is_in = lambda e, k: examples.get(e, {}).get(k)
    for l in links:
        if l["steps"][0] in STATES_INCLUSION:
            need(is_in(l.get("outside"), l["to"]) is True and is_in(l["outside"], l["from"]) is False, f"{ctx} link {l['over']}: needs an example that lies only in {l['to']}")

    # Overlaps: a joint witness decides one. Without a witness it stays open, and the claim says unknown.
    overlaps = {o["id"]: o for o in cmp["overlaps"]}
    need(len(overlaps) == len(cmp["overlaps"]) and not set(overlaps) & set(classes), f"{ctx}: duplicate overlap")
    for o in cmp["overlaps"]:
        at, a, b = f"{ctx} overlap {o['id']}", o["first"], o["second"]
        need(a != b and {a, b} <= inside and classes[a].get("on") == classes[b].get("on") is not None, f"{at}: needs two properties of the same objects")
        unknown = states(o["claim"], at, "class-overlap", {"first": a, "second": b})["mathStatus"] == "unknown"
        need(unknown == (o["both"] is None), f"{at}: {'nobody has decided it, so it has no joint witness' if unknown else 'a decided overlap needs a joint witness'}")
        need(not unknown or not any(is_in(e, a) and is_in(e, b) for e in examples), f"{at}: an example lies in both, so it is not open")
        for role, want in (("both", (True, True)), ("firstOnly", (True, False)), ("secondOnly", (False, True)), ("neither", (False, False))):
            need(o[role] is None if role == "both" and unknown else (is_in(o[role], a), is_in(o[role], b)) == want, f"{at}: {o[role]} is no example for {role}")
        cite([o["claim"]], at)
    decided = {i: o for i, o in overlaps.items() if o["both"]}
    target = forget["to"]
    lands = decided.get(fun["lands"])
    need(lands is not None and lands["first"] == target and fun["misses"] == lands["firstOnly"], f"{ctx}: {fun['name']} must reach a decided overlap in {target} and miss its other example")

    # The order: verified inclusions without their transitive duplicates, and a place for every overlap of two classes in it.
    order = [tuple(p) for p in cmp["order"]]
    nodes = {n for p in order for n in p}
    need(len(set(order)) == len(order), f"{ctx}: the order repeats a line")
    need({classes[k]["on"] for k in nodes & inside if "on" in classes[k]} <= nodes, f"{ctx}: the order leaves out a class between two of its classes")
    known += [(i, o[k]) for i, o in decided.items() for k in ("first", "second")]
    need(nodes <= inside | set(decided), f"{ctx}: {', '.join(sorted(nodes - inside - set(decided)))} has no place in the order")
    need({n for p in pairs for n in p} | set(decided) <= nodes, f"{ctx}: the order leaves out a class")
    for a, b in order:
        need(b in above(known, a), f"{ctx}: nothing verifies that {a} lies in {b}")
    for a, b in order:
        need(b not in above([p for p in order if p != (a, b)], a), f"{ctx}: {a} in {b} already follows from the rest of the order")
    for a in sorted(nodes):
        need(above(known, a) & nodes == above(order, a), f"{ctx}: the order leaves out an inclusion of {a}")
        for b in sorted(nodes):
            need(a >= b or b in above(known, a) or a in above(known, b) or any({o["first"], o["second"]} == {a, b} for o in decided.values()), f"{ctx}: the overlap of {b} and {a} is not decided, so the order cannot hold both")

    # The drawing says the same: a point lies in a rectangle exactly when the example lies in the class.
    boxes, dots = cmp["layout"]["regions"], cmp["layout"]["examples"]
    need(set(boxes) == set(classes) and set(dots) == set(examples), f"{ctx}: the layout must place every class and every example")
    holds = lambda box, x, y: box[0] < x < box[2] and box[1] < y < box[3]
    for a, b in known:
        if a in boxes:
            need(holds(boxes[b], *boxes[a][:2]) and holds(boxes[b], *boxes[a][2:]), f"{ctx}: the drawing puts {a} outside of {b}")
    for k in set(classes) - inside:
        x0, y0, x1, y1 = boxes[k]
        u = boxes[cmp["universe"]]
        need(x1 < u[0] or u[2] < x0 or y1 < u[1] or u[3] < y0, f"{ctx}: the drawing puts {k} into the universe")
    for e, has in examples.items():
        for k, yes in has.items():
            need(holds(boxes[k], *dots[e]) == yes, f"{ctx}: the drawing puts {e} on the wrong side of {k}")
    for o in cmp["overlaps"]:
        (a0, b0, a1, b1), (c0, d0, c1, d1) = boxes[o["first"]], boxes[o["second"]]
        need(max(a0, c0) < min(a1, c1) and max(b0, d0) < min(b1, d1), f"{ctx}: the drawing leaves no room for the overlap {o['id']}")

    # The worked curve, calculated again.
    calc, worked = script("check_inclusions"), cmp["worked"]
    need(any(e["id"] == worked["example"] for e in cmp["examples"]), f"{ctx}: example {worked['example']} unresolved")
    equation = next(e["text"] for e in cmp["examples"] if e["id"] == worked["example"])
    need((worked["a"], equation) == (-1, "y² = x³ − x"), f"{ctx}: the calculation covers y² = x³ − x only")
    points, kept, free = [calc.label(P) for P in calc.POINTS], *calc.automorphisms()
    need(worked["shift"] in points[1:], f"{ctx}: {worked['shift']} is no rational point other than O")
    need(worked["shift"] in calc.FORMULA, f"{ctx}: no formula is written for the translation by {worked['shift']}")
    for key, predicate, domain, value in (("pointsClaim", "rational-points", {}, ", ".join(points)), ("shiftClaim", "translation", {"point": worked["shift"]}, calc.FORMULA[worked["shift"]]),
                                          ("kept", "automorphism-order", {"base": "ℚ", "origin": "kept"}, str(kept)), ("free", "automorphism-order", {"base": "ℚ", "origin": "free"}, str(free))):
        c = states(worked[key], f"{ctx} worked curve", predicate, {"example": equation, **domain})
        need(c["value"] == value, f"{ctx} worked curve: {worked[key]} says {c['value']}, the calculation gives {value}")
        cite([worked[key]], ctx)
    worked.update(points=points, moves=calc.permutation(calc.POINTS[points.index(worked["shift"])]), counts={"kept": kept, "free": free})

    stops = {s["id"]: s for s in cmp["stops"]}
    need(len(stops) == len(cmp["stops"]), f"{ctx}: duplicate stop")
    need([k for s in cmp["stops"] for k in s.get("links", [])] == [l["over"] for l in links], f"{ctx}: the stops must follow the links in order")
    need([s["overlap"] for s in cmp["stops"] if "overlap" in s] == [o["id"] for o in cmp["overlaps"]], f"{ctx}: every overlap needs its stop")
    by = {l["over"]: l for l in links}
    for s in cmp["stops"]:
        at = f"{ctx} stop {s['id']}"
        need(s["picture"] in ("regions", "curve", "order") and s["origin"] in ("kept", "gone"), f"{at}: unknown picture")
        need((s["picture"] == "regions") == ("links" in s or "overlap" in s), f"{at}: a link or an overlap, and nothing else, is drawn as regions")
        need(all(s.get(k) for k in ("group", "short", "label", "says", "limit")), f"{at}: a text is missing")
        need(s["toggle"] in stops and stops[s["toggle"]]["origin"] != s["origin"], f"{at}: its switch must change the origin")
        rest = list(dict.fromkeys(i for k in s["links"] for i in by[k]["witness"])) if "links" in s else [overlaps[s["overlap"]]["claim"]] if "overlap" in s \
            else [l["witness"][0] for l in links if l["steps"][0] in STATES_INCLUSION] + [o["claim"] for o in decided.values()] if s["picture"] == "order" \
            else [worked["kept"]] if s["origin"] == "kept" else [worked["shiftClaim"], worked["free"]]
        need(s["claims"] == rest, f"{at}: must rest on {', '.join(rest)}")
        need(s["picture"] == "curve" or (s["origin"] == "kept") == ("links" in s and by[s["links"][0]]["to"] not in inside), f"{at}: nothing in the universe has an origin")
        cite(s["claims"] + s.get("cites", []), at)
        need(("path" in s) == ("links" in s), f"{at}: a link, and only a link, says what it keeps and what leads back")
        if "path" in s:
            check_stop(s["path"], principles, at, False)
    return cmp


# The five steps of a square over a classifier: the kind of each input, the kind of the result, and what the witness has to state.
# "legs" is an ordered pair.
SQUARE = {
    "ET10.universal-family": ({"classifier": "classifier", "problem": "problem"}, "universal-family", "universal-family"),
    "ET10.classifying-map": ({"base": "test-scheme", "classifier": "classifier", "family": "pointed-family"}, "classifying-map", "classifying-point"),
    "ET09.base-change": ({"legs": ["classifying-map", "universal-family"]}, "pointed-family", "family-pullback"),
    "ET04.sameness-witness": ({"source": "pointed-family", "target": "pointed-family", "notion": "notion"}, "pointed-isomorphism", "pointed-isomorphism"),
    "ET12.cartesian": ({"map": "classifying-map", "projection": "universal-family", "family": "pointed-family", "pullback": "pointed-family", "comparison": "pointed-isomorphism"},
                       "cartesian-square", "cartesian-square"),
}


def fill(x, names, ctx):
    """A name in braces stands for a calculated value, so a text cannot state another one."""
    if isinstance(x, list):
        return [fill(v, names, ctx) for v in x]
    if isinstance(x, dict):
        return {k: fill(v, names, ctx) for k, v in x.items()}
    if not isinstance(x, str):
        return x
    for name in re.findall(r"\{(\w+)\}", x):
        need(name in names, f"{ctx}: no calculated value is called {name}")
    return re.sub(r"\{(\w+)\}", lambda m: names[m[1]], x)


# The ten arrows of the picture. packages/atlas-web/src/square-layer.ts draws each of them in this direction.
SQUARE_ARROWS = {"over": ("E01", "SpecQ"), "universal": ("U", "E04"), "classify": ("SpecQ", "E04"), "restrict": ("P", "SpecQ"), "second": ("P", "U"),
                 "identify": ("E01", "P"), "square": ("E01", "U"), "lift": ("SpecQ", "W"), "chart": ("W", "E04"), "coarse": ("E04", "line")}


def check_square(cmp, records, edges, types, principles, claims, cite):
    """The pullback square over a classifier, in the typed steps of its review fixture.
    A control changes one thing. The calculation must then fail at the step that the control names."""
    ctx, edge = f"square {cmp['id']}", edges.get(cmp["relation"])
    check_status(cmp, ctx)
    need(edge is not None, f"{ctx}: relation {cmp['relation']} unresolved")
    need(cmp["anchor"] == edge["a"] and cmp["entries"] == [edge["a"], edge["b"]], f"{ctx}: must be entered at the two ends of {cmp['relation']}")
    need((ROOT / cmp["check"]).is_file(), f"{ctx}: check {cmp['check']} not found")
    locator(cmp["source"], ctx)
    calc, terms = script("check_square"), cmp["terms"]
    need(cmp["fixture"] == calc.FIXTURE, f"{ctx}: the calculation reads {calc.FIXTURE}")
    fixture = calc.fixture()
    need(fixture["edge"] == cmp["relation"], f"{ctx}: the fixture is about {fixture['edge']}")
    for k, x in [*terms.items(), *cmp["nodes"].items()]:
        need(x.get("label") and x.get("text"), f"{ctx}: {k} has no name or no explanation")
        need("record" not in x or x["record"] in records, f"{ctx}: {k} unresolved")

    def rests(ids):
        seen, queue = set(), list(ids)
        while queue:
            i = queue.pop()
            if i not in seen and i in claims:
                seen.add(i)
                queue += claims[i].get("dependsOn", [])
        return seen

    # Steps: type, inputs and result come from the fixture, the witness from the packet, and the signature row repeats both.
    steps, arrows, rows, made = cmp["steps"], {a["id"]: a for a in cmp["arrows"]}, signature_rows(cmp["signature"]), {}
    need([s["id"] for s in steps] == [s["id"] for s in fixture["steps"]], f"{ctx}: steps differ from those of {cmp['fixture']}")
    outs = {s["out"] for s in fixture["steps"]}
    need(len(arrows) == len(cmp["arrows"]), f"{ctx}: duplicate arrow")
    for s, given in zip(steps, fixture["steps"]):
        at = f"{ctx} step {s['id']}"
        s.update({k: given[k] for k in ("type", "roles", "out")})
        need(s["type"] in types and s["type"] in SQUARE, f"{at}: {s['type']} builds no square")
        need(s.get("label") and s.get("short"), f"{at}: has no name")
        ports, result, predicate = SQUARE[s["type"]]
        need(set(s["roles"]) == set(ports), f"{at}: roles {sorted(s['roles'])} differ from the signature")
        need(len(s["witness"]) == 1 and s["witness"][0] in claims, f"{at}: needs one witness")
        c = claims[s["witness"][0]]
        need(c["subject"] == {"type": "edge", "ref": cmp["relation"]} and c["predicate"] == predicate, f"{at}: needs a claim on {cmp['relation']} that states {predicate}, {s['witness'][0]} states {c['predicate']}")
        for role, want in ports.items():
            got = s["roles"][role]
            for term, kind in zip(got, want) if isinstance(want, list) else [(got, want)]:
                need(terms.get(term, {}).get("kind") == kind, f"{at}: {term} is a {terms.get(term, {}).get('kind')} where {role} needs a {kind}")
                need(term not in outs or term in made, f"{at}: {term} is used before it is constructed")
                need(term not in outs or made[term] in rests(s["witness"]), f"{at}: {s['witness'][0]} does not rest on {made.get(term)}, which gives {term}")
        need(terms.get(s["out"], {}).get("kind") == result, f"{at}: output {s['out']} is not a {result}")
        made[s["out"]] = s["witness"][0]
        cite(s["witness"], at)
        arrow, row = arrows.get(s["id"]), rows.get(s["id"])
        need(arrow is not None and arrow.get("step") == s["id"], f"{at}: no arrow draws it")
        need(row is not None, f"{at}: no signature row in {cmp['signature']}")
        need(row[0] == f"{arrow['from']}→{arrow['to']}" and row[1].split() == [s["type"]]
             and dict(x.split("=") for x in row[2].split()) == {r: ",".join(v) if isinstance(v, list) else v for r, v in s["roles"].items()}
             and row[3] == s["out"] and row[4] == cmp["scope"]["key"] and [f"CLM-{int(i):04d}" for i in row[5].split()] == s["witness"], f"{at}: differs from its signature row in {cmp['signature']}")
    need(set(terms) == {t for s in steps for v in s["roles"].values() for t in (v if isinstance(v, list) else [v])} | outs, f"{ctx}: terms differ from those of the steps")

    # The picture: every arrow belongs to a step or cites a claim, and the three marks are one origin.
    nodes, order = cmp["nodes"], [s["id"] for s in steps]
    need(set(cmp["layout"]) == set(nodes) and all(isinstance(p, list) and [type(x) for x in p] == [int, int] for p in cmp["layout"].values()), f"{ctx}: the layout must place every corner")
    need(len({tuple(p) for p in cmp["layout"].values()}) == len(nodes), f"{ctx}: two corners stand at one place")
    for a in cmp["arrows"]:
        need(a["from"] in nodes and a["to"] in nodes and a["from"] != a["to"], f"{ctx} arrow {a['id']}: its ends are no corners")
        need(a["step"] in order and "claims" not in a if "step" in a else a.get("claims"), f"{ctx} arrow {a['id']}: needs a step or a claim")
        cite(a.get("claims", []), f"{ctx} arrow {a['id']}")
    need(all(any(k in (a["from"], a["to"]) for a in cmp["arrows"]) for k in nodes), f"{ctx}: a corner has no arrow")
    need({a["id"]: (a["from"], a["to"]) for a in cmp["arrows"]} == SQUARE_ARROWS and next(a for a in cmp["arrows"] if a["id"] == "second").get("step") == "restrict", f"{ctx}: the picture draws ten arrows, each in one direction")
    need([k for k, v in nodes.items() if "mark" in v] == ["E01", "P", "U"], f"{ctx}: the origin has three marks, on E01, P and U")

    # The numbers, each from the calculation and stated by its claim.
    w, by = calc.worked(), cmp["worked"]
    pair = lambda other: f"{w['source']['equation']}, {other['equation']}"

    def states(i, predicate, subject, domain, value=None, words=()):
        at = f"{ctx} calculation"
        need(i in claims, f"{at}: claim {i} unresolved")
        c = claims[i]
        need((c["subject"], c["predicate"], c.get("domain")) == (subject, predicate, domain), f"{at}: {i} is not a {predicate} claim about {', '.join((domain or {'': subject['ref']}).values())}")
        need(value is None or c["value"] == value, f"{at}: {i} says {c['value']}, the calculation gives {value}")
        for word in words:
            need(word in c["hypotheses"], f"{at}: {i} does not state {word}")
        cite([i], at)

    relation, curve, classifier = {"type": "edge", "ref": cmp["relation"]}, {"type": "record", "ref": edge["b"]}, {"type": "record", "ref": edge["a"]}
    states(by["chart"], "weierstrass-chart", classifier, None)
    states(by["comparison"], "chart-comparison", relation, {"pair": pair(w["lift"]), "base": "ℚ"}, w["map"],
           [w["inverse"], w["second"], f"{w['factor']} and", w["jump"], str(w["source"]["discriminant"]), str(w["lift"]["discriminant"]), calc.point(w["lift"]["at"])])
    states(by["twist"], "pointed-isomorphism", curve, {"pair": pair(w["twist"]), "base": "ℚ"}, "not isomorphic", [w["twist"]["needs"]])
    states(by["extended"], "pointed-isomorphism", curve, {"pair": pair(w["twist"]), "base": w["field"]}, "isomorphic by u = √2", [w["twist"]["map"]])
    need(len(by["j"]) == 2, f"{ctx} calculation: needs the j-invariant of each of the two curves")
    for i, e in zip(by["j"], (w["source"], w["twist"])):
        states(i, "j-invariant", curve, {"example": e["equation"]}, e["j"])
    states(by["points"], "rational-points", curve, {"example": w["source"]["equation"]}, ", ".join(a for a, _ in w["points"]))
    need(calc.doubling() == len(w["points"]) == 4, f"{ctx} calculation: x ↦ 2x must send all four rational points to O")
    states(by["doubling"], "commuting-square", relation, None, None, ["multiplication by 2", "degree 4", "all four rational points to O"])
    by["numbers"] = w
    for m in cmp["members"]:
        need(calc.classif.delta(*m["at"]) != 0, f"{ctx}: {m['id']} is a singular curve")
        m.update(calc.curve(*m["at"]))
    need(len(cmp["members"]) == 4 and len({m["j"] for m in cmp["members"]}) == 3, f"{ctx}: the picture shows four curves, and only the first two share a j-invariant")
    need([m["at"] for m in cmp["members"][:2]] == [w["source"]["at"], w["twist"]["at"]], f"{ctx}: the first two curves of the family must be those of the calculation")
    need([tuple(m["at"]) for m in cmp["members"]] == list(calc.MEMBERS), f"{ctx}: the family shows other curves than the calculation")
    need(len({tuple(m["at"]) for m in cmp["members"]}) == len({m["id"] for m in cmp["members"]}) == len(cmp["members"]), f"{ctx}: duplicate curve in the family")
    names = calc.names(w)
    for part in ("text", "terms", "nodes", "arrows", "stops"):
        cmp[part] = fill(cmp[part], names, ctx)

    stops = cmp["stops"]
    need(len({s["id"] for s in stops}) == len(stops), f"{ctx}: duplicate stop")
    need(len({cmp["nodes"][k]["mark"] for k in ("E01", "P", "U")} - {""}) == 3, f"{ctx}: the three marks need three names")
    need([s["step"] for s in stops if "step" in s] == order, f"{ctx}: the stops must follow the steps in order")
    need(stops[0]["picture"] == "tether" and all(s["picture"] != "tether" for s in stops[1:]), f"{ctx}: must begin with the line for the reader")
    need(sorted(s["change"]["kind"] for s in stops if "change" in s) == ["lift", "map", "omit", "origin", "reverse"], f"{ctx}: needs each of the five changes once")
    need({"origin", "line", "chart"} <= {s["picture"] for s in stops if "change" not in s}, f"{ctx}: a corner opens a closer look that no stop shows")
    witness = {s["id"]: s["witness"] for s in steps}
    # A change and a closer look rest on the claims that state their numbers.
    support = {"reverse": witness["classify"], "origin": [*witness["identify"], by["comparison"]], "lift": [by["twist"], *by["j"]], "omit": [*witness["square"], by["comparison"]], "map": [by["doubling"]],
               "see line": [by["twist"], *by["j"]], "see chart": [by["chart"], by["comparison"]], "see field": [by["comparison"]]}
    for s in stops:
        at = f"{ctx} stop {s['id']}"
        need("step" not in s or ("change" not in s and s["picture"] == "square"), f"{at}: a step builds the square and changes nothing")
        need(s["picture"] in ("tether", "square", "origin", "line", "chart", "field"), f"{at}: unknown picture")
        need(all(s.get(k) for k in ("group", "short", "label", "says", "limit", "claims")), f"{at}: a text or a claim is missing")
        need(("path" in s) == ("step" in s or s["picture"] == "line"), f"{at}: a step, and only a step, says what it keeps and what leads back")
        if "path" in s:
            check_stop(s["path"], principles, at, False)
        rest = witness[s["step"]] if "step" in s else [i for k in ("universal", "restrict", "identify") for i in witness[k]] if s["picture"] == "origin" and "change" not in s else s["claims"]
        need(s["claims"] == rest, f"{at}: must rest on {', '.join(rest)}")
        cite(s["claims"] + s.get("cites", []), at)
        want = support.get(s["change"]["kind"] if "change" in s else "see " + s["picture"], [])
        need(set(want) <= set(s["claims"]), f"{at}: must rest on {', '.join(want)}")
        # What the picture calls by another name, or draws in another way, on this step alone.
        shown = s.get("shows", {})
        need(set(shown) <= {"labels", "arrows"} and set(shown.get("labels", {})) <= set(nodes) and set(shown.get("arrows", {})) <= set(arrows), f"{at}: shows something that is not in the picture")
        for i, x in shown.get("arrows", {}).items():
            need(set(x) <= {"from", "to", "label", "text"} and {x.get("from", arrows[i]["from"]), x.get("to", arrows[i]["to"])} == {arrows[i]["from"], arrows[i]["to"]}, f"{at}: {i} must keep its two ends")
        need(("breaks" in s) == ("change" in s), f"{at}: a change, and only a change, breaks a step")
        need("fails" not in s, f"{at}: the calculation says how a change fails")
        if "change" in s:
            try:
                step, s["fails"] = calc.breaks(s["change"], fixture)
            except (SystemExit, ValueError) as err:
                raise EvidenceError(f"{at}: {err}") from None
            need(step is not None, f"{at}: this change breaks nothing")
            need(step == s["breaks"], f"{at}: this change breaks {step}, not {s['breaks']}")
            need(s["change"]["kind"] != "lift" or s["change"]["at"] == w["twist"]["at"], f"{at}: the text and the table are about {w['twist']['equation']}")
            need(s["change"]["kind"] != "origin" or calc.point(s["change"]["point"]) in s["says"], f"{at}: the text names another point")
    changed = {s["group"] for s in stops if "change" in s}
    need(len(changed) == 1 and not any(s["group"] in changed for s in stops if "change" not in s), f"{ctx}: the changes, and nothing else, stand in one row")
    return cmp


def check_comparison(cmp, records, edges, principles, claims, lanes, cite):
    ctx = f"comparison {cmp['id']}"
    need(cmp["anchor"] in records, f"{ctx}: anchor unresolved")
    if cmp["kind"] == "dimensions":
        need(all(m in records for m in cmp["members"]), f"{ctx}: member unresolved")
        for r in cmp["rows"]:
            cite([r["claim"]], ctx)
            c = claims[r["claim"]]
            s = c["subject"]
            need(s["type"] == "record" and s["ref"] == r["subject"] and r["subject"] in cmp["members"], f"{ctx}: {r['claim']} is not about {r['subject']}")
            if "value" in r:
                need(re.search(rf"\b{r['value']}\b", c["value"]), f"{ctx}: {r['claim']} does not state {r['value']}")
            else:
                need(re.fullmatch(r"-?\d+(\.\d+)?", c["value"]), f"{ctx}: {r['claim']} has no numeric value")
                r["value"] = number(c["value"])
            # Only a recorded dimension of the object itself is a floor.
            stored = records[r["subject"]].get("measurements", {})
            floor = s.get("lane") in lanes and s["lane"] in stored
            need(floor == r.get("floor", False), f"{ctx}: {r['claim']} {'is' if floor else 'is not'} a floor of {r['subject']}")
            if s.get("lane"):
                r["lane"] = s["lane"]
        notes = cmp["notes"]
    elif cmp["kind"] == "principles":
        for rid, row in cmp["cells"].items():
            need(rid in records and set(row) == set(principles), f"{ctx}: {rid} must answer each principle once")
            for pid, ids in row.items():
                cite(ids, f"{ctx} {rid} {pid}")
                for i in ids:
                    s = claims[i]["subject"]
                    ends = {edges[s["ref"]]["a"], edges[s["ref"]]["b"]} if s["type"] == "edge" else {s["ref"]}
                    need(s["type"] in ("record", "edge") and rid in ends, f"{ctx}: {i} is not about {rid}")
        notes = []
    else:
        need(cmp["kind"] == "observation", f"{ctx}: unknown kind {cmp['kind']}")
        check_status(cmp, ctx)
        need((ROOT / cmp["check"]).is_file(), f"{ctx}: check {cmp['check']} not found")
        locator(cmp["source"], ctx)
        need(len({e["id"] for e in cmp["examples"]}) == len(cmp["examples"]) == 2, f"{ctx}: needs two distinct examples")
        for e in cmp["examples"]:
            shown = f"y² = x³ {'−' if e['a'] < 0 else '+'} {'' if abs(e['a']) == 1 else abs(e['a'])}x"
            need(e["equation"] == shown, f"{ctx}: {e['id']} is not written as {shown}")
        need(len({o["id"] for o in cmp["observations"]}) == len(cmp["observations"]), f"{ctx}: duplicate observation")
        for o in cmp["observations"]:
            need(o["notion"] in ("SN02", "SN12"), f"{ctx}: {o['id']} names no sameness notion")
            need((o["notion"] == "SN02") == (o["recipe"] == "isomorphism"), f"{ctx}: {o['id']} equal values are SN12, never an isomorphism")
            o["outputs"] = observe(o, cmp["examples"], f"{ctx} {o['id']}")
            check_results(o, cmp, claims, cite, f"{ctx} {o['id']}")
            check_stop(o.get("path"), principles, f"{ctx} {o['id']}", any(r["key"] is None for r in o["outputs"]))
        notes = cmp["observations"] + cmp["notes"]
    for n in notes:
        need(n["claims"] or n.get("source"), f"{ctx}: a statement has neither claim nor source")
        cite(n["claims"], ctx)
        if n.get("source"):
            locator(n["source"], ctx)
    return cmp


def build(data_dir=None, apps_dir=None):
    data = pathlib.Path(data_dir) if data_dir else DATA
    apps_dir = pathlib.Path(apps_dir) if apps_dir else APPS
    load = lambda rel: json.loads((data / rel).read_text(encoding="utf-8"))
    records = {r["id"]: r for r in load("entities/records.json")["records"]}
    edges = {e["id"]: e for e in load("relations/edges.json")["edges"]}
    types = {f"{f['id']}.{s}" for f in load("entities/edgetypes.json")["families"] for s in f["subtypes"]}
    claims = {c["id"]: c for c in (json.loads(l) for l in (data / "claims/claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())}
    principles = [p["id"] for p in sorted(load("entities/principles.json")["principles"], key=lambda p: p["cycleOrder"])]
    lanes = lane_registry()
    orders = set()
    applications, comparisons, reached, measurements = {}, {}, set(), {}

    def cite(ids, ctx):
        for i in ids:
            need(i in claims, f"{ctx}: claim {i} unresolved")
        reached.update(ids)

    for path in sorted(apps_dir.glob("*.json")):
        app = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
        name, ctx = app["id"], f"application {app['id']}"
        need(name == path.stem and name not in applications, f"{ctx}: id must match its file name")
        need(isinstance(app["order"], int) and app["order"] not in orders, f"{ctx}: order must be a distinct number")
        orders.add(app["order"])
        check_status(app, ctx)
        if app["edge"] is None:
            # No live relation: nothing may pretend otherwise.
            need(not any({e["a"], e["b"]} == set(app["display"]) for e in edges.values()), f"{ctx}: a relation between its ends exists and must be named")
            need(all(i in records for i in app["display"]), f"{ctx}: display unresolved")
        else:
            edge = edges.get(app["edge"])
            need(edge is not None, f"{ctx}: relation {app['edge']} unresolved")
            need(app["display"] == [edge["a"], edge["b"]], f"{ctx}: display differs from relation {app['edge']}")
        for t, v in app["participants"].items():
            need(("record" in v or v["kind"] in SUPPLIED or v.get("text")), f"{ctx}: local term {t} needs an explanation")
            need("record" not in v or v["record"] in records, f"{ctx}: participant {t} unresolved")
        check_steps(app, types)
        # Reverse support: the steps cite exactly the claims about this relation,
        # or, without a relation, the claims that define the target record.
        subject = {"type": "edge", "ref": app["edge"]} if app["edge"] else {"type": "record", "ref": app["display"][1]}
        about = {i for i, c in claims.items() if c["subject"] == subject and (app["edge"] or c["predicate"] == "structure")}
        cited = {i for st in app["steps"] for i in st["witness"]}
        need(all(st["witness"] for st in app["steps"]), f"{ctx}: every step needs a witness")
        need(cited == about, f"{ctx}: witnesses {sorted(cited)} differ from the claims on {subject['ref']}, {sorted(about)}")
        cite(cited, ctx)
        # The packet may explain its signature row. It may not change it.
        locator(app["signature"], ctx)
        row = signature_rows(app["signature"]).get(name)
        need(row is not None, f"{ctx}: no signature row in {app['signature']}")
        display, steps, slots, result, scope, ids = row
        need(display == "→".join(app["display"]) and steps.split() == [s["type"] for s in app["steps"]]
             and dict(s.split("=") for s in slots.split()) == {r: ",".join(v) if isinstance(v, list) else v for s in app["steps"] for r, v in s["roles"].items()}
             and result == app["steps"][-1]["out"] and scope == app["scope"]["key"]
             and {f"CLM-{int(i):04d}" for i in ids.split()} == cited, f"{ctx}: differs from its signature row in {app['signature']}")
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
        check_picture(app, records, claims, types, cite, ctx)
        # Dimension readings of the participating records come from claims.
        for v in app["participants"].values():
            rid = v.get("record")
            for i, c in claims.items():
                s = c["subject"]
                if rid and s.get("type") == "record" and s["ref"] == rid and s.get("lane") in lanes:
                    stored = records[rid].get("measurements", {}).get(s["lane"])
                    need(stored is None or str(stored) == c["value"], f"{ctx}: {i} says {c['value']}, records.json says {stored} for {rid} {s['lane']}")
                    measurements[rid, s["lane"]] = {"subject": rid, "lane": s["lane"], "value": number(c["value"]),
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

    packets = [(path.stem, json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)) for path in sorted((apps_dir.parent / "comparisons").glob("*.json"))]
    # A circuit reads the counts of an observation set, so it comes after them.
    for stem, cmp in sorted(packets, key=lambda p: p[1]["kind"] == "circuit"):
        need(cmp["id"] == stem and cmp["id"] not in comparisons, f"comparison {cmp['id']}: id must match its file name")
        if cmp["kind"] == "circuit":
            chart = f"charts/{cmp['binding']['chart']}.json"
            need((data / chart).is_file(), f"circuit {cmp['id']}: {chart} not found")
            check_circuit(cmp, records, load(chart), comparisons.get(cmp["examples"]), types, principles, claims, cite)
        elif cmp["kind"] == "inclusions":
            check_inclusions(cmp, records, types, principles, claims, cite)
        elif cmp["kind"] == "square":
            check_square(cmp, records, edges, types, principles, claims, cite)
        else:
            check_comparison(cmp, records, edges, principles, claims, lanes, cite)
        comparisons[cmp["id"]] = cmp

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
        "note": "Derived display data for proposed applications. The claim stream decides status; the signature tables wait for review. Never edit by hand.",
        "signatures": {t: SIGNATURES[t] for t in sorted({signature_key(s) for a in applications.values() for s in a["steps"]})},
        "lanes": {k: v for k, v in lanes.items() if k in lanes_used},
        "applications": applications,
        "comparisons": comparisons,
        "measurements": [measurements[k] for k in sorted(measurements)],
        "claims": {i: {k: claims[i][k] for k in keep if k in claims[i]} for i in sorted(state)},
    }


if __name__ == "__main__":
    out = build()
    (DATA / "views/evidence.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"evidence.json: {len(out['applications'])} applications, {len(out['comparisons'])} comparisons, {len(out['claims'])} claims, {len(out['measurements'])} readings and parks")

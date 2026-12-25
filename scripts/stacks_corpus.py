"""Shared Stacks citation, upstream label and depth-one audit rules."""
import json
import re

ENVS = ("definition", "lemma", "proposition", "theorem", "remark", "remarks",
        "example", "exercise", "situation", "equation", "section",
        "subsection", "subsubsection", "item")
KIND = {"definition": "record-candidate", "lemma": "claim-candidate",
        "proposition": "claim-candidate", "theorem": "claim-candidate",
        "situation": "context-candidate", "section": "navigation",
        "subsection": "navigation", "subsubsection": "navigation"}


def split_label(full):
    for env in ENVS:
        i = full.find("-" + env + "-")
        if i >= 0:
            return full[:i], env, full[i + len(env) + 2:]
        if full.endswith("-" + env):
            return full[: -len(env) - 1], env, ""
    return None, None, None


# Accept permanent URLs, "Tag …", and the compact lists used by claim sources.
TAG = r"[0-9A-Z]{4}\b"
CITATION = re.compile(
    rf"(?:stacks\.math\.columbia\.edu/tag/|\bTag\s+|\bStacks Project\s+)"
    rf"({TAG}(?:\s*(?:,\s*(?:and\s+)?|\band\s+){TAG})*)"
)
WORDS = ("stacks.math.columbia.edu/tag/", "Tag", "Stacks Project")  # every citation contains one of them


def citation_sources(root, data):
    sources = {}
    for base in (data, root / "docs", root / "scripts"):
        for p in sorted(base.rglob("*")):
            if p.suffix not in {".json", ".jsonl", ".md", ".py", ".ts", ".mjs"}:
                continue
            if data / "corpus" in p.parents or p == root / "scripts/check_data_selftest.py":
                continue
            text = p.read_text(encoding="utf-8")
            if not any(w in text for w in WORDS):  # most files, and much faster than the expression
                continue
            for match in CITATION.finditer(text):
                for tag in re.findall(TAG, match[1]):
                    sources.setdefault(tag, p)
    return sources


def index_labels(text):
    labels = {}
    for n, line in enumerate(text.splitlines(), 1):
        if line and not line.startswith("#"):
            tag, _, label = line.partition(",")
            if not re.fullmatch(TAG, tag) or not label or tag in labels:
                raise ValueError(f"invalid or duplicate index entry on line {n}")
            labels[tag] = label
    if not labels:
        raise ValueError("empty tag index")
    return labels


def audit(rows, labels, sources):
    errors = []
    for tag, path in sources.items():
        if tag not in labels:
            errors.append(f"{path}: cited Stacks tag {tag} is not in the Stacks tags file")
    if not rows or not isinstance(rows[0], dict) or rows[0].get("meta") is not True:
        return errors + ["first line must be the meta record"]
    meta = rows[0]
    if meta.get("corpus") != "stacks-project" or type(meta.get("depth")) is not int or meta["depth"] != 1:
        errors.append("expected stacks-project at depth 1")
    if not re.fullmatch(r"[0-9a-f]{40}", str(meta.get("upstreamSha"))):
        errors.append("invalid upstreamSha")
    if type(meta.get("items")) is not int or meta["items"] != len(rows) - 1:
        errors.append("metadata item count mismatch")

    def tags(value, where):
        if not isinstance(value, list) or not all(isinstance(t, str) for t in value):
            errors.append(f"{where} must be a list of tags")
            return set()
        if len(value) != len(set(value)):
            errors.append(f"duplicate tag in {where}")
        return set(value)

    seeds = tags(meta.get("seeds"), "seeds")
    if seeds != set(sources):
        errors.append(f"seed/citation mismatch {sorted(seeds ^ set(sources))}")
    have, required = set(), seeds.copy()
    for item in rows[1:]:
        if not isinstance(item, dict) or not isinstance(item.get("tag"), str):
            errors.append("expected item with string tag")
            continue
        tag = item["tag"]
        if tag in have:
            errors.append(f"duplicate corpus item tag {tag}")
        have.add(tag)
        if tag not in labels:
            errors.append(f"unknown item tag {tag}")
        elif split_label(labels[tag]) != (item.get("chapter"), item.get("env"), item.get("name")):
            errors.append(f"{tag}: label mismatch")
        if item.get("source") != f"https://stacks.math.columbia.edu/tag/{tag}":
            errors.append(f"{tag}: source mismatch")
        stmt = item.get("statement")
        if not isinstance(stmt, str) or not stmt.strip() or stmt.lstrip().startswith("(not extracted:"):
            errors.append(f"{tag}: missing extracted statement")
        deps = tags(item.get("dependsOn"), tag + " dependsOn")
        for dep in deps:
            if dep not in labels:
                errors.append(f"{tag}: unknown dependency {dep}")
        if tag in seeds:
            required.update(deps)
    for tag in sorted(required - have):
        role = "seed" if tag in seeds else "direct dependency"
        errors.append(f"{role} {tag} has no corpus item")
    if have - required:
        errors.append(f"outside depth-one closure {sorted(have - required)}")
    return errors


def check_corpus(root, data):
    folder = data / "corpus/stacks"
    files = ("tags.txt", "corpus.jsonl", "NOTICE.md", "COPYING-stacks")
    missing = [f"corpus/stacks: missing or empty {name}" for name in files
               if not (folder / name).is_file() or not (folder / name).stat().st_size]
    if missing:
        return missing
    try:
        labels = index_labels((folder / "tags.txt").read_text(encoding="utf-8"))
        rows = [json.loads(line) for line in (folder / "corpus.jsonl").read_text(
            encoding="utf-8").splitlines() if line.strip()]
        return ["corpus/stacks: " + e for e in audit(rows, labels, citation_sources(root, data))]
    except (ValueError, OSError) as exc:
        return [f"corpus/stacks: {exc}"]

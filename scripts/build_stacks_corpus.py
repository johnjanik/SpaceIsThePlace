#!/usr/bin/env python3
"""Generate the depth-capped Stacks corpus sidecar (pilot of 21 December 2026).

Usage: python3 -I scripts/build_stacks_corpus.py /path/to/stacks-project

Seeds come from data/, docs/ and scripts/ outside generated corpus and test fixtures. The corpus is the depth-1 closure: each seed, extracted in full,
plus every tag its statement and proof reference directly, also extracted;
dependencies of dependencies are listed in tag space but not expanded.

Deterministic for a pinned upstream SHA: the meta line records the SHA and
its commit date; items are sorted by tag; no wall-clock values enter the
output. Writes:
  data/corpus/stacks/corpus.jsonl   meta line, then one item per tag
  data/corpus/stacks/tags.txt       verbatim upstream tags/tags (citation audit)
Sidecar only: nothing here is bundled, globbed or rendered by the app, and
corpus membership changes the live graph in no way; promotion stays with the
crosswalk / register / claims pipeline.
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data/corpus/stacks"
# Support the documented python -I invocation without relying on the cwd.
sys.path.insert(0, str(ROOT / "scripts"))
from stacks_corpus import KIND, split_label, index_labels, citation_sources, audit


def extract(root, tag, label, tag_by_label):
    ch, env, name = split_label(label)
    item = {"tag": tag, "kind": KIND.get(env, "corpus-item"), "env": env,
            "chapter": ch, "name": name, "statement": "", "hasProof": False,
            "dependsOn": [], "source": f"https://stacks.math.columbia.edu/tag/{tag}"}
    tex = root / (str(ch) + ".tex")
    if env is None or not tex.exists():
        item["statement"] = "(not extracted: unparsed label)"
        return item
    src = tex.read_text(encoding="utf-8")
    local = label[len(ch) + 1:]
    stmt, proof = None, ""
    if env in ("section", "subsection", "subsubsection"):
        m = re.search(r"\\%s\{([^}]*)\}\s*\\label\{%s\}" % (env, re.escape(local)), src)
        stmt = m.group(1) if m else None
    else:
        m = re.search(r"\\begin\{(%s)\}(?:\[[^\]]*\])?\s*\\label\{%s\}(.*?)\\end\{\1\}" % (env, re.escape(local)), src, re.S)
        if m:
            stmt = m.group(2).strip()
            pm = re.match(r"\s*(?:\\noindent\s*)?\\begin\{proof\}(.*?)\\end\{proof\}", src[m.end():], re.S)
            if pm:
                proof, item["hasProof"] = pm.group(1), True
    if stmt is None:
        item["statement"] = f"(not extracted: {env} environment not matched)"
        return item
    item["statement"] = re.sub(r"\s+", " ", stmt).strip()
    refs = set()
    for r in re.findall(r"\\ref\{([^}]+)\}", stmt + proof):
        full = r if r in tag_by_label else str(ch) + "-" + r
        t = tag_by_label.get(full)
        if t and t != tag:
            refs.add(t)
    item["dependsOn"] = sorted(refs)
    return item


def main():
    root = pathlib.Path(sys.argv[1])
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

    if git("status", "--porcelain"):
        raise SystemExit("Use a clean upstream checkout for reproducible extraction")
    generate(root, git("rev-parse", "HEAD"), git("log", "-1", "--format=%cs"))


def generate(root, sha, date):
    tags_text = (root / "tags/tags").read_text(encoding="utf-8")
    label_by_tag = index_labels(tags_text)
    tag_by_label = {label: tag for tag, label in label_by_tag.items()}
    sources = citation_sources(ROOT, ROOT / "data")
    seeds = sorted(sources)
    for tag in seeds:
        if tag not in label_by_tag:
            raise SystemExit(f"{sources[tag]}: unknown Stacks tag {tag}")
    items = {}
    for s in seeds:
        items[s] = extract(root, s, label_by_tag[s], tag_by_label)
    for s in list(seeds):
        for dep in items[s]["dependsOn"]:
            if dep not in items:
                items[dep] = extract(root, dep, label_by_tag[dep], tag_by_label)

    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"meta": True, "corpus": "stacks-project", "depth": 1,
            "upstreamSha": sha, "upstreamDate": date,
            "license": "GFDL; see NOTICE.md and upstream COPYING",
            "generatedBy": "scripts/build_stacks_corpus.py",
            "proposer": {"kind": "script", "name": "build_stacks_corpus", "date": date},
            "mathStatus": "established", "editStatus": "draft",
            "seeds": seeds, "items": len(items)}
    errors = audit([meta, *items.values()], label_by_tag, sources)
    if errors:
        raise SystemExit("\n".join(errors))
    with open(OUT / "corpus.jsonl", "w", encoding="utf-8") as f:
        f.write(json.dumps(meta, ensure_ascii=False) + "\n")
        for t in sorted(items):
            f.write(json.dumps(items[t], ensure_ascii=False) + "\n")
    (OUT / "tags.txt").write_text(tags_text, encoding="utf-8")
    print(f"corpus: {len(seeds)} seeds -> {len(items)} items @ {sha[:9]} ({date})")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Probe a stacks-project checkout and extract a compatibility sample.

Usage: python3 -I scripts/stacks_corpus_probe.py /path/to/stacks-project [TAG ...]

Read-only analysis for the Stacks-corpus proposal: parses tags/tags, counts
items by environment type, and for each seed TAG extracts its statement
environment, locates the following proof where one exists, resolves every
\\ref{} to a permanent tag (bare labels get the chapter prefix; cross-chapter
references already carry it), and emits one corpus-candidate JSON line per
seed in the shape mapped to the atlas model:
  kind: record-candidate (definition), claim-candidate (lemma, proposition,
  theorem), context-candidate (situation), navigation (section, chapter)
Nothing here writes to data/ or depends on the atlas schema.
"""
import json, re, sys, pathlib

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


def main():
    root = pathlib.Path(sys.argv[1])
    seeds = [s.upper() for s in sys.argv[2:]]
    tag_by_label, label_by_tag = {}, {}
    counts, chapters = {}, set()
    for line in open(root / "tags" / "tags", encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        tag, label = line.split(",", 1)
        tag_by_label[label] = tag
        label_by_tag[tag] = label
        ch, env, _ = split_label(label)
        if env:
            counts[env] = counts.get(env, 0) + 1
            chapters.add(ch)
        else:
            counts["(unparsed)"] = counts.get("(unparsed)", 0) + 1
    print(f"tags: {len(label_by_tag)} · chapters: {len(chapters)}")
    for env, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"  {env:<14} {n}")

    for tag in seeds:
        label = label_by_tag.get(tag)
        if not label:
            print(f"\n{tag}: not in tags file"); continue
        ch, env, name = split_label(label)
        tex = (root / (ch + ".tex"))
        if not tex.exists():
            print(f"\n{tag}: chapter file {ch}.tex missing"); continue
        src = tex.read_text(encoding="utf-8")
        local = label[len(ch) + 1:]
        m = re.search(r"\\begin\{(%s)\}(?:\[[^\]]*\])?\s*\\label\{%s\}(.*?)\\end\{\1\}" % (env, re.escape(local)),
                      src, re.S) if env != "section" else None
        if env == "section":
            m2 = re.search(r"\\section\{([^}]*)\}\s*\\label\{%s\}" % re.escape(local), src)
            stmt = m2.group(1) if m2 else "(section heading not found)"
            proof = ""
        elif m:
            stmt = m.group(2).strip()
            tail = src[m.end():]
            pm = re.match(r"\s*(?:\\noindent\s*)?\\begin\{proof\}(.*?)\\end\{proof\}", tail, re.S)
            proof = pm.group(1) if pm else ""
        else:
            print(f"\n{tag}: environment {env}/{local} not found"); continue
        refs = set()
        for r in re.findall(r"\\ref\{([^}]+)\}", stmt + proof):
            full = r if split_label(r)[1] and r in tag_by_label else ch + "-" + r
            t = tag_by_label.get(full) or tag_by_label.get(r)
            if t and t != tag:
                refs.add(t)
        item = {
            "tag": tag, "kind": KIND.get(env, "corpus-item"), "env": env,
            "chapter": ch, "name": name,
            "statement": re.sub(r"\s+", " ", stmt)[:240],
            "dependsOn": sorted(refs),
            "source": f"https://stacks.math.columbia.edu/tag/{tag}",
            "mathStatus": "established", "editStatus": "draft",
            "proposer": {"kind": "script", "name": "stacks_corpus_probe", "date": "2026-12-21"},
        }
        print("\n" + json.dumps(item, ensure_ascii=False))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate data/views/review.json: the app-facing, derived summary of the
review stream (schema 0.1.1 rule: review status lives in the .jsonl streams;
anything the app displays is generated, never authored). Deterministic:
no timestamps, sorted keys. Regenerate after any claims change, then run
scripts/build_bundle.py and scripts/check_data.py."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def build(data_dir=None):
    data_dir = pathlib.Path(data_dir) if data_dir else DATA
    claims = [json.loads(l) for l in open(data_dir / "claims/claims.jsonl", encoding="utf-8") if l.strip()]
    claims = [c for c in claims if c.get("editStatus") not in ("superseded", "na")]  # these support nothing, so no card counts them
    records = {}
    totals = {"claims": len(claims), "accepted": 0, "proposed": 0, "blocked": 0}
    for c in claims:
        es = c.get("editStatus")
        bucket = "accepted" if es == "accepted" else "blocked" if es == "blocked" else "proposed"
        totals[bucket] += 1
        sub = c.get("subject") or {}
        if sub.get("type") == "record":
            row = records.setdefault(sub["ref"], {"accepted": 0, "proposed": 0, "blocked": 0})
            row[bucket] += 1
    return {
        "schemaVersion": "0.1.1",
        "generatedBy": "scripts/build_review_view.py",
        "note": "Derived display data. The claim stream (data/claims/claims.jsonl) is authoritative for status and scope; never edit this file by hand.",
        "totals": totals,
        "records": {k: records[k] for k in sorted(records)},
    }


if __name__ == "__main__":
    out = build()
    (DATA / "views/review.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1, sort_keys=False) + "\n", encoding="utf-8")
    print(f"review.json: {out['totals']}")

"""R10: the release report is fresh, and it reacts to a missing witness.

Every case works on a scratch copy of data/. Deleting a claim that something
still cites must fail and name the ID. Deleting it together with its citations
must rebuild, and lower exactly the counts that rested on it."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import build_release_report as release
from chart_packet import check, data, root


def scratch(change):
    folder = Path(tempfile.mkdtemp()) / 'data'
    shutil.copytree(data, folder)
    change(folder)
    return folder


def drop(folder, *ids, citations=False):
    path = folder / 'claims/claims.jsonl'
    kept = [c for c in map(json.loads, path.read_text(encoding='utf-8').splitlines()) if c['id'] not in ids]
    if citations:
        for c in kept:
            c['dependsOn'] = [d for d in c.get('dependsOn', []) if d not in ids]
        for chart in (folder / 'charts').glob('*.json'):
            d = json.loads(chart.read_text(encoding='utf-8'))
            for e in d.get('edges', []):
                support = e.get('support', {})
                if set(ids) & set(support.get('refs', [])):
                    support['refs'] = [r for r in support['refs'] if r not in ids]
                    if not support['refs']:
                        del e['support']
            chart.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    path.write_text(''.join(json.dumps(c, ensure_ascii=False) + '\n' for c in kept), encoding='utf-8')


def complaint(folder):
    run = subprocess.run([sys.executable, str(root / 'scripts/check_data.py')], capture_output=True, text=True,
                         env=dict(os.environ, ATLAS_DATA_DIR=str(folder)))
    return run.stdout + run.stderr if run.returncode else ''


def counts(folder=data):
    return {row[0]: row[5:7] for row in release.connections(release.load(release.Source(folder)))}


release.main()
start = json.loads(release.START.read_text(encoding='utf-8'))
check(len(start['revision']) in (40, 64) and start['claims'], 'starting revision')
full = counts()
cases = [
    # claims to delete, and the only counts that may fall
    (['CLM-0077'], {'Relations between records': [1, 1]}),
    (['CLM-0310', 'CLM-0311', 'CLM-0312'], {'Chart arrows': [1, 1]}),
    # The arrow keeps the evidence for E. Only the path of M04 loses its own.
    (['CLM-0115'], {'Paths of one object through a chart': [1, 1]}),
]
for ids, expected in cases:
    dangling = scratch(lambda folder: drop(folder, *ids))
    text = complaint(dangling)
    check(ids[0] in text, f'{ids[0]} is missing and nothing complains')
    clean = scratch(lambda folder: drop(folder, *ids, citations=True))
    after = counts(clean)
    lost = {k: [a - b for a, b in zip(full[k], after[k])] for k in full if full[k] != after[k]}
    check(lost == expected, f'{ids} lowered {lost}')
    print(f"  without {', '.join(ids)}: {', '.join(f'{k} {v[0]} fewer' for k, v in lost.items())}")
    for folder in (dangling, clean):
        shutil.rmtree(folder.parent)

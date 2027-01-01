"""R10: the release report is fresh, and it reacts to a missing witness.

Every case works on a scratch copy of data/. Deleting a claim that something
still cites must fail and name the ID. Deleting it together with its citations
must rebuild, and lower exactly the counts that rested on it. Accepting a named
subset must validate and change nothing but the reports."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import build_evidence_view
import build_release_report as release
import build_review_view
from chart_packet import check, data, root
from intake_packet import must_fail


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
    (['CLM-0120'], {'Relations between records': [1, 1]}),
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


def restate(folder, ids, **fields):
    """What a decision changes: the named claims, and the generated views."""
    path = folder / 'claims/claims.jsonl'
    claims = [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines()]
    for c in claims:
        if c['id'] in ids:
            c.update(fields)
    path.write_text(''.join(json.dumps(c, ensure_ascii=False) + '\n' for c in claims), encoding='utf-8')
    for view, build in (('review', build_review_view.build), ('evidence', build_evidence_view.build)):
        (folder / f'views/{view}.json').write_text(json.dumps(build(folder), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (folder / 'bundle.js').unlink()


# A second blocker cannot fill the cell. An active claim in the same cell can.
sample = dict(subject=dict(type='record', ref='sample'), predicate='dimension', editStatus='blocked')
grid = dict(records=['sample'], claims=[sample, sample.copy()])
check(release.gaps(grid) == (1, 4), 'duplicate blocked claims in one principle')
grid['claims'].append(dict(sample, editStatus='reviewer-ready'))
check(release.gaps(grid) == (0, 4), 'an active witness overrides a blocked alternative')
grid['claims'] = [dict(sample, editStatus='superseded'), dict(sample, editStatus='na')]
check(release.gaps(grid) == (0, 5), 'inactive claims leave a gap')

live = release.load(release.Source())
demonstrated = set(json.loads((data / 'views/evidence.json').read_text(encoding='utf-8'))['claims'])
subset = release.FIRST
shown = subset | {c['id'] for c in live['claims'] if c['id'] in demonstrated and release.usable(c)}
check(len(subset) == 62 and subset <= demonstrated, 'the first release differs from the list that readers got')
for name, group in (('first release', subset), ('list of later claims', shown)):
    check(all(d in group for c in live['claims'] if c['id'] in group for d in c['dependsOn']), f'the {name} needs a claim outside itself')
signed = scratch(lambda folder: restate(folder, subset, editStatus='accepted', reviewer=dict(kind='human', name='Test Person', date='2027-01-02')))
check(not complaint(signed), complaint(signed))
after = release.load(release.Source(signed))
page, words = release.report(after, start), release.reading(after, demonstrated)
accepted = sorted(subset | {c['id'] for c in live['claims'] if release.bucket(c) == 'accepted'})
pending = sum(release.bucket(c) == 'proposed' and c['id'] not in subset for c in live['claims'])
check(f'and {len(accepted)} claims: {release.ranges(accepted)}.' in page and f'{pending} proposed and' in page, 'the report does not name the accepted subset')
check(words.count('**Accepted** by Test Person.') == len(subset), 'the reading list does not show the acceptance')
shutil.rmtree(signed.parent)

# The sentences beside the snapshots: true now, and named as soon as a claim is accepted or a relation has a type.
check(not release.outdated(live), 'a sentence beside a snapshot is out of date')
if not any(release.bucket(c) == 'accepted' for c in live['claims']):
    check({line.split(':')[0] for line in release.outdated(after)} == {'README.md', 'COVERAGE_MATRIX.md', 'POST_PILOT_WORK_PLAN.md', 'REVIEW_QUEUE.md'}, 'an acceptance leaves a wrong sentence behind')
typed = dict(after, relations=[dict(e, etypes=[dict(family='ET10', subtype='classifying-map')]) for e in live['relations']])
holds = [*(release.UNTIL['accepted'] if not any(release.bucket(c) == 'accepted' for c in live['claims']) else []),
         *(release.UNTIL['typed'] if not any(e.get('etypes') for e in live['relations']) else [])]
lost = set(holds) - {line.split(': ', 1)[1] for line in release.outdated(typed)}
check(not lost, f'these sentences of UNTIL stand on no page: {sorted(lost)}')

# The work plan names every blocked claim and every arrow without other claims. Here all blocks go, and then every claim gets one.
held = {c['id'][4:] for c in live['claims'] if release.bucket(c) == 'blocked'}
for state, wrong in (('reviewer-ready', held), ('blocked', {c['id'][4:] for c in live['claims']} - held)):
    named = release.misplaced(dict(live, claims=[dict(c, editStatus=state) for c in live['claims']]))
    check({n for n in named if n.isdigit()} == wrong, f'with every claim {state} the list of blocked claims misses a change')
    check(state != 'blocked' or any('/' in n for n in named), 'the list of blocked claims misses an arrow')

# A claim that was replaced or does not apply fills no cell and is counted apart. The test takes the first claim that fills a cell alone.
cell = lambda c: (c['subject']['ref'], c['predicate']) if c['subject']['type'] == 'record' and c['predicate'] in release.PRINCIPLES and release.usable(c) else None
filled = release.Counter(map(cell, live['claims']))
old = next(c for c in live['claims'] if cell(c) and filled[cell(c)] == 1)
cards = build_review_view.build()['totals']
for state, word in (('superseded', 'replaced'), ('na', 'not applicable')):
    folder = scratch(lambda folder: restate(folder, {old['id']}, editStatus=state, reason='Set aside in a test.'))
    swapped = release.load(release.Source(folder))
    status = release.Counter(release.bucket(c) for c in swapped['claims'])
    check(old['predicate'] not in release.ready(swapped)[old['subject']['ref']], f'a claim that is {word} still fills a cell')
    check(f', {status[word]} {word}' in release.states(status) and 'Set aside in a test.' in release.reading(swapped, demonstrated), f'the pages do not name a claim that is {word}')
    check(build_review_view.build(folder)['totals'] == {**cards, 'claims': cards['claims'] - 1, release.bucket(old): cards[release.bucket(old)] - 1}, f'the cards count a claim that is {word}')
    shutil.rmtree(folder.parent)

check(release.ranges(['CLM-0001', 'CLM-0002', 'CLM-0004', 'CLM-0005', 'CLM-0006']) == '0001, 0002, 0004 to 0006', 'ranges')

# A claim that needs a later page would break the reading order.
early, late = live['claims'][0], live['claims'][-1]
early['dependsOn'] = [late['id']]
must_fail(f"{early['id']} needs {late['id']}", release.reading, live, demonstrated)
print(f'  accepting {len(subset)} claims in a copy leaves {pending} proposed')

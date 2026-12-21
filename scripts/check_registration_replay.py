#!/usr/bin/env python3
"""R01 historical replay. Keep this snapshot independent of the live log."""
import json
from pathlib import Path

data = Path(__file__).resolve().parents[1] / 'data'
# Sorted records.json IDs retrieved at 3105dde155ab213ddef6a5e8293072dba0255e563c2af0934cde9fb988a549ce
prior = set('A02 A03 A04 A05 A07 A08 A09 A10 A12 B03 B04 C01 C02 DG11 E01 E02 E03 E04 E06 F01 F02 F03 H01 H02 LEs M04 M05 M07 M08 MA10 R04 Z20 fE h1E'.split())
wave = set('M01 M02 M03 M06 M09 E05 H03 H04 B01 B02'.split())
events = list(map(json.loads, (data / 'decisions/log.jsonl').read_text().splitlines()))
roster = set()
for i, (action, expected) in enumerate([('baseline', prior), ('register', wave)]):
    event = events[i]
    ids = event['successors']
    if (event['event'] != f'DEC-{i:04}' or event['action'] != action or
            event['status'] != 'accepted' or event['predecessors'] or
            len(ids) != len(expected) or set(ids) != expected or roster.intersection(ids)):
        raise SystemExit(f'R01 replay mismatch at DEC-{i:04}')
    roster.update(ids)
# Later accepted transitions are handled by check_data.py against the new head.
if not any(e['status'] == 'accepted' for e in events[2:]):
    live = {r['id'] for r in json.loads((data / 'entities/records.json').read_text())['records']}
    if roster != live:
        raise SystemExit(f'R01 roster difference: {sorted(roster ^ live)}')
    for name in ('claims/claims.jsonl', 'review/crosswalk.jsonl'):
        rows = list(map(json.loads, (data / name).read_text().splitlines()))
        targets = ({r['subject']['ref'] for r in rows if r['subject']['type'] == 'record'}
                   if name.startswith('claims') else
                   {m['to'] for r in rows for m in r['maps'] if m['type'] == 'record'})
        if wave - targets:
            raise SystemExit(f'{name} missing Wave 1 targets: {sorted(wave - targets)}')
print('R01: prior 34 + 10 registered = 44 at DEC-0001')

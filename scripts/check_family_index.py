#!/usr/bin/env python3
"""R02: compare family navigation to the manuscript and both registers."""
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
docs = root / 'docs'
tex = (docs / 'SpaceIsThePlace.tex').read_text().splitlines()
index = (docs / 'review/charts/r-02.md').read_text().splitlines()
cross = {x['key']: x for x in map(json.loads, (root / 'data/review/crosswalk.jsonl').read_text().splitlines())}


def check(ok, msg):
    if not ok:
        raise SystemExit('Family index: '+msg)


def section(link):
    path, anchor = re.search(r'\(\.\./\.\./([^#]+)#([a-z0-9]+)\)', link).groups()
    return path+'#'+anchor, (docs / path).read_text().split('## '+anchor.upper()+'\n', 1)[1].split('\n## ', 1)[0]


ids = []
for row in index:
    if not re.match(r'^\| T\d\d ', row):
        continue
    _, key, family, source, codes, consumer, task, _ = map(str.strip, row.split('|'))
    ids.append(key)
    target, model = section(family)
    _, example = section(consumer)
    line = int(re.search(r'#L(\d+)', source)[1])
    check(tex[line-1].startswith(key+' & '), key+' manuscript')
    check(target.endswith('#'+key.lower()) and 'MSC2020 '+codes in model, key+' register')
    check(consumer.split(' · ')[-1] in example and task, key+' consumer')
    if key == 'T43':
        check('Proposed only' in task, key+' comparison boundary')
    else:
        check('['+key+']' in example, key+' backlink')
    c = cross[key+'#scope']
    check(c['maps'][0] == dict(type='review', to='docs/'+target, rel='defines')
          and c['locator'].endswith(':'+str(line)), key+' crosswalk')
    check(c['resolution'] == 'resolved' or c['resolution'] == 'partial' and c.get('reason'), key+' status')
check(ids == [f'T{i:02}' for i in range(1,46)], 'expected T01–T45 exactly once in order')
print('R02: 45 headings, 44 consumer backlinks, one proposed comparison')

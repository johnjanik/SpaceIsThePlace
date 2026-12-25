"""R09. The reviews of Q06 to Q08 and the supplementary names, then the packets against each other and against the charts."""
import json
import re
import unicodedata
from collections import defaultdict

import examples_cross_family
from chart_packet import check
from intake_packet import charts, crosswalk, ledger, matrix, must_fail, reviews, run

LEDGERS = ['02b', '03b', '06', '07', '08', '09']
KEY = r'\b[OQX]\d\d-\d{3}#[\w-]+'


def partition(texts):
    """Every intake row belongs to exactly one packet."""
    home = {}
    for number, text in texts.items():
        own, named = ledger(text)
        for row in sorted({line[0] for line in own + named}):
            check(row not in home, f'{row} is in two ledgers')
            home[row] = number
    for row in matrix():
        check(row in home, f'{row} is in no ledger')
    return home


def table(text, title, columns):
    """The lines of one table of a page."""
    part = text.split(f'\n## {title}\n')[1].split('\n## ')[0]
    lines = [[cell.strip() for cell in re.split(r'(?<!\\)\|', line)[1:-1]] for line in part.splitlines() if line.startswith('| ')]
    check(all(len(line) == columns for line in lines), f'{title} table')
    return lines[1:]


def plain(name):
    """A spelling without markup, digit forms, spaces, hyphens and plural."""
    name = unicodedata.normalize('NFKC', name)
    name = re.sub(r'\\(mathrm|mathbb|mathcal|mathfrak|operatorname|rm|text)\b', '', name)
    for word, sign in (('times', '×'), ('infty', '∞'), ('Gamma', 'Γ'), ('Theta', 'Θ'), ('alpha', 'α'), ('lambda', 'λ'), ('theta', 'θ')):
        name = name.replace('\\' + word, sign)
    return re.sub(r'(?<=[a-z]{4})s$', '', re.sub(r'[${}\\ \-–—_^(),]', '', name.lower()))


def names(text):
    """Names of one object agree in status. Equal spellings are listed as one object or as different ones."""
    parts = {part['key']: part for group in crosswalk().values() for part in group}
    same = table(text, 'One object under several names', 4)
    apart = table(text, 'One word for different objects', 3)
    groups = [set(re.findall(KEY, line[1])) for line in same + apart]
    for line, keys in zip(same + apart, groups):
        check(len(keys) > 1, f'{line[0]} has one name')
        for key in sorted(keys):
            check(key in parts, f'{key} is not a component')
    for line, keys in zip(same, groups):
        for key in sorted(keys):
            check(parts[key]['resolution'] == line[3], f'{key} is {parts[key]["resolution"]}, not {line[3]}')
    spelled = defaultdict(set)
    for key, part in parts.items():
        if part['parent'][0] != 'T':
            spelled[plain(part['spelling'])].add(key)
    for keys in spelled.values():
        if len({key.split('#')[0] for key in keys}) > 1:
            check(any(keys <= group for group in groups), f'{min(keys)} shares its spelling with {max(keys)}')
    return same, apart


def owners(text):
    """Every open point has an owner, a place in the register and a packet that explains it."""
    known, rows, count = reviews(), matrix(), 0
    for title in ('Names in the manuscript without a review', 'Statements without a source', 'Ambiguous names'):
        lines, head = table(text, title, 4), text.split(f'\n## {title}\n\n')[1].split('\n')[0]
        said = [1 if n == 'one' else int(n) for n in re.findall(r'\b(\d+|one) (?:points?|names?|remarks?)\b', head)]
        check(sum(said) == len(lines), f'{title}: the text counts {sum(said)} and the table has {len(lines)} lines')
        for owner, where, point, note in lines:
            check(owner and point, f'{where} owner')
            for key in re.findall(r'\[(\w+)\]\(', where) + re.findall(r'\b[OQX]\d\d-\d{3}\b|\bT\d\d\b(?!\])', where):
                check(key in known or key in rows, f'{key} is not in the register')
            page, anchor = re.search(r'\(([\w./-]+\.md)#([\w-]+)\)$', note).groups()
            target = (charts / page).read_text(encoding='utf-8')
            check(f'<a id="{anchor}">' in target or anchor == 'open-questions-for-a-person' and '## Open questions for a person' in target, f'{where} note')
            count += 1
    return count


def implications(text, ledgers):
    """Each corrected implication now stands in the ledger of its packet."""
    lines = table(text, 'Both directions of the implications', 5)
    for review, packet, field, new, why in lines:
        key = re.match(r'\[(\w+)\]', review)[1]
        own = [line for line in ledgers[re.match(r'\[R(\w+)\]', packet)[1]].splitlines() if line.startswith(f'| {key} |')]
        check(why and any(new in line for line in own), f'{key} {field}')
    return len({(line[0], line[1]) for line in lines})


def compared(text, claims):
    """Every arrow of the charts has one line, and the claims in it exist and belong to it."""
    stored = {f"{path.stem} · {edge['id']}" for path in (charts.parents[2] / 'data/charts').glob('*.json')
              for edge in json.loads(path.read_text(encoding='utf-8')).get('edges', [])}
    lines = {line[1]: line for line in table(text, 'Arrow by arrow', 5)}
    for arrow in sorted(stored):
        check(arrow in lines, f'{arrow} is not compared')
        for name in lines[arrow][2].split():
            subject = claims[name]['subject'] if name in claims else {}
            check(f"{subject.get('chart')} · {subject.get('ref')}" == arrow, f'{arrow} does not have {name}')
        check(lines[arrow][3] and lines[arrow][4], f'{arrow} result')
    return len(stored)


def sharpened(text, claims):
    """The claims that were made more precise have the new words."""
    lines = table(text, 'Claims made more precise', 5)
    for name, field, before, now, why in lines:
        check(now in claims[name][field] and why, f'{name} {field}')
    return len(lines)


run('09', r'Q0[678]', examples_cross_family)
ledgers = {number: (charts / f'r-{number}-ledger.md').read_text(encoding='utf-8') for number in LEDGERS}
packet, spelled, lists, page = ((charts / name).read_text(encoding='utf-8') for name in ('r-09.md', 'r-09-names.md', 'r-09-lists.md', 'r-09-charts.md'))
claims = {claim['id']: claim for claim in map(json.loads, filter(str.strip, (charts.parents[2] / 'data/claims/claims.jsonl').read_text(encoding='utf-8').splitlines()))}
home = partition(ledgers)
same, apart = names(spelled)
points, fixed = owners(lists), implications(packet, ledgers)
arrows, sharper = compared(page, claims), sharpened(page, claims)

row = next(row for row in home if home[row] == '06')
line = next(line for line in ledgers['06'].splitlines() if line.startswith(f'| {row} |'))
other = next(line for line in ledgers['07'].splitlines() if re.match(r'\| [OX]\d\d-', line))
must_fail(row, partition, {**ledgers, '07': ledgers['07'].replace(other, f'{other}\n{line}')})
must_fail(row, partition, {**ledgers, '06': '\n'.join(l for l in ledgers['06'].splitlines() if not l.startswith(f'| {row} |'))})
first = '| ' + ' | '.join(same[0]) + ' |'
key = min(re.findall(KEY, first))
wrong = 'partial' if same[0][3] == 'resolved' else 'resolved'
must_fail(key, names, spelled.replace(first, f'{first[:first.rindex(same[0][3])]}{wrong} |'))
must_fail(f'{key}x', names, spelled.replace(key, f'{key}x', 1))
must_fail('shares its spelling', names, spelled.replace('| ' + ' | '.join(apart[0]) + ' |\n', ''))
changed = table(packet, 'Both directions of the implications', 5)[0]
review = re.match(r'.(\w+)', changed[0])[1]
must_fail(f'{review} {changed[2]}', implications, packet, {**ledgers, **{n: ledgers[n].replace(changed[3], 'x') for n in ledgers}})
point = table(lists, 'Ambiguous names', 4)[0]
must_fail(f'{point[1]} note', owners, lists.replace(point[3], point[3].replace('#', '#no-', 1)))
arrow = table(page, 'Arrow by arrow', 5)[0]
must_fail(f'{arrow[1]} is not compared', compared, page.replace(f'| {arrow[1]} |', '| x |'), claims)
name, field, _, now, _ = table(page, 'Claims made more precise', 5)[0]
must_fail(f'{name} {field}', sharpened, page, {**claims, name: {**claims[name], field: claims[name][field].replace(now, '')}})
print(f'Cross-family: {len(home)} rows in {len(LEDGERS)} ledgers, {len(same)} objects with several names, {len(apart)} words with several meanings, '
      f'{fixed} implications corrected, {points} open points with an owner, '
      f'{arrows} arrows compared with the reviews, {sharper} claims made more precise, 9 broken copies caught')

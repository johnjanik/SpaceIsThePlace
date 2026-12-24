"""R09b. Every name that R09 left open has one line, and status, reviews and text agree with the register."""
import re

import examples_names
from chart_packet import check
from intake_packet import charts, corrections, crosswalk, examples, matrix, must_fail, reviews, worst

KEY = r'(?:[OQX]\d\d-\d{3}|T\d\d)#[\w-]+'
WAYS = {'widened', 'linked', 'new', 'readings', 'open', 'parts', 'later'}


def cells(line):
    return [cell.strip() for cell in re.split(r'(?<!\\)\|', line)[1:-1]]


def names(text):
    """One line per name: the status is the one of the crosswalk, and a resolved name has a review that defines it."""
    parts = {part['key']: part for group in crosswalk().values() for part in group}
    seen = {}
    for line in re.findall(rf'(?m)^\| {KEY} \|.+$', text.split('\n## Proposed links')[0]):
        key, _, status, way, defined, covers = cells(line)
        check(key in parts and key not in seen, f'{key} appears twice or is no component')
        now, maps = status.split(' → ')[-1], parts[key]['maps']
        check(now == parts[key]['resolution'], f'{key} is {parts[key]["resolution"]}, not {now}')
        check(way in WAYS and covers, f'{key} way')
        check(now != 'ambiguous' or way in ('readings', 'open', 'parts', 'later'), f'{key} is ambiguous and {way}')
        for review in re.findall(r'\[(\w+)\]\(', defined):
            check(any(m['to'].endswith(f'#{review.lower()}') and m['rel'] == 'defines' for m in maps), f'{key} is not defined by {review}')
        check(now != 'resolved' or way == 'parts' or any(m['rel'] == 'defines' for m in maps), f'{key} has no definition')
        seen[key] = way
    for key in (key for key, way in seen.items() if way == 'parts'):
        rest = [part for part in crosswalk()[key.split('#')[0]] if seen.get(part['key']) != 'parts']
        check(parts[key]['resolution'] == worst(rest), f'{key} does not follow its parts')
    for key, part in parts.items():
        check(part['resolution'] in ('resolved', 'out-of-scope') or key in seen, f'{key} is open and has no line')
    return seen


def written(text):
    """A new review stands in the row that the packet names, and the matrix links it."""
    known, rows, count = reviews(), matrix(), 0
    for key, row in re.findall(r'(?m)^\| \[(\w+)\]\([^)]+\) \| .+? \| ([OQX]\d\d-\d{3}) \| .+ \|$', text.split('\n## New reviews\n')[1].split('\n## ')[0]):
        check(key in known and known[key][1] == row and key in rows[row], f'{key} does not stand in {row}')
        count += 1
    return count


def ranges(text):
    """A general definition is announced in the review that has the Range line, once."""
    count = 0
    for key in re.findall(r'(?m)^- \*\*(\w+)\*\* range · ', text):
        page = (charts.parents[1] / reviews()[key][0]).read_text(encoding='utf-8')
        check(page.split(f'\n## {key}\n')[1].split('\n## ')[0].count('\n**Range.** ') == 1, f'{key} has no Range line')
        count += 1
    return count


packet, ledger = ((charts / name).read_text(encoding='utf-8') for name in ('r-09b.md', 'r-09b-ledger.md'))
parts = [(charts / name).read_text(encoding='utf-8') for name in re.findall(r'\]\((r-09b-[a-z0-9-]+\.md)\) \| \d+ \| \d+ \|', packet)]
check(len(parts) == len(list(charts.glob('r-09b-*.md'))) - 1, 'a page of changes is missing from the packet')
found, fresh, general = names(ledger), written(packet), sum(map(ranges, parts))

line = next(line for line in ledger.splitlines() if re.match(rf'\| {KEY} \|', line) and '→ resolved' in line)
key = cells(line)[0]
must_fail(key, names, ledger.replace('→ resolved', '→ partial', 1))
must_fail(key, names, ledger.replace(line, f'{line}\n{line}'))
must_fail(key, names, ledger.replace(line, re.sub(r'\[(\w+)\]\(', '[ZZ99](', line, count=1)))
still = next(line for line in ledger.splitlines() if re.match(rf'\| {KEY} \|', line) and re.search(r'\| (partial|ambiguous) \|', line))
must_fail(cells(still)[0], names, ledger.replace(still + '\n', ''))
first = re.search(r'\| \[(\w+)\]\([^)]+\) \| .+? \| ([OQX]\d\d-\d{3}) \|', packet.split('\n## New reviews\n')[1])
must_fail(first[1], written, packet.replace(first[0], first[0].replace(first[2], 'O01-001')))
print(f'R09b: {len(found)} names, {general} general definitions, {fresh} new reviews, {sum(map(corrections, parts))} changes in place, '
      f'{examples(examples_names)} exact examples, 5 broken copies caught')

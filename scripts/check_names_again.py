"""R09b. Every name that R09 left open has one line, and status, reviews and text agree with the register."""
import re

import examples_names
from chart_packet import check
from intake_packet import charts, corrections, crosswalk, examples, matrix, must_fail, reviews, worst

KEY = r'(?:[OQX]\d\d-\d{3}|T\d\d)#[\w-]+'
WAYS = {'widened', 'linked', 'new', 'readings', 'open', 'parts', 'later'}
SETTLED = {'derived', 'quoted', 'excerpt'}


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


def lookups(text, packet, queue):
    """A settled look-up names its reviews, what settles it and the way. It is no open line any more, and the three pages count alike."""
    head, *parts = text.split('\n## ')
    said = {way.lower(): int(n) for way, n in re.findall(r'(?m)^\| (\w+) \| (\d+) \|', head)}
    lines, open_lines, count = packet.split('\n## Open questions for a person\n')[1].split('\n## ')[0], [], {}
    for line in re.findall(r'(?m)^- (.+)$', lines):
        open_lines.append(line)
    for part in parts:
        way = part.split('\n')[0].lower()
        entries = part.split('\n- ')[1:]
        for entry in entries:
            line, _, says = entry.partition('\n  *Settled:* ')
            refs, _, what = line.partition(': ')
            check(re.findall(r'\[(\w+)\]\(', refs) and all(key in known for key in re.findall(r'\[(\w+)\]\(', refs)), f'{refs} is no review')
            check(says.strip() and '\n' not in says.strip(), f'{line[:90]} is settled by nothing')
            check(not any(what[:60] in old for old in open_lines), f'{line[:90]} is settled and open')
        count[way] = len(entries)
    check(count == said and set(count) <= SETTLED, f'the table of the settled look-ups says {said}, and there are {count}')
    total = sum(count.values())
    check(re.search(rf'(?m)^{total} more lines named a printed text', lines), f'the packet does not say that {total} look-ups are settled')
    names = sum(line.endswith('#src-names)') for line in open_lines)
    row = next(line for line in queue.splitlines() if line.startswith('| <a id="src-names">'))
    check(f', {names} lines |' in row and f' {total} more lines are [settled]' in row, f'the queue does not count {names} open and {total} settled look-ups')
    return total


packet, ledger, looked = ((charts / name).read_text(encoding='utf-8') for name in ('r-09b.md', 'r-09b-ledger.md', 'r-09b-lookups.md'))
queue, known = (charts.parent / 'REVIEW_QUEUE.md').read_text(encoding='utf-8'), reviews()
parts = [(charts / name).read_text(encoding='utf-8') for name in re.findall(r'\]\((r-09b-[a-z0-9-]+\.md)\) \| \d+ \| \d+ \|', packet)]
check(len(parts) == len(list(charts.glob('r-09b-*.md'))) - 2, 'a page of changes is missing from the packet')
found, fresh, general = names(ledger), written(packet), sum(map(ranges, parts))
settled = lookups(looked, packet, queue)

line = next(line for line in ledger.splitlines() if re.match(rf'\| {KEY} \|', line) and '→ resolved' in line)
key = cells(line)[0]
must_fail(key, names, ledger.replace('→ resolved', '→ partial', 1))
must_fail(key, names, ledger.replace(line, f'{line}\n{line}'))
must_fail(key, names, ledger.replace(line, re.sub(r'\[(\w+)\]\(', '[ZZ99](', line, count=1)))
still = next(line for line in ledger.splitlines() if re.match(rf'\| {KEY} \|', line) and re.search(r'\| (partial|ambiguous) \|', line))
must_fail(cells(still)[0], names, ledger.replace(still + '\n', ''))
first = re.search(r'\| \[(\w+)\]\([^)]+\) \| .+? \| ([OQX]\d\d-\d{3}) \|', packet.split('\n## New reviews\n')[1])
must_fail(first[1], written, packet.replace(first[0], first[0].replace(first[2], 'O01-001')))
entry = looked.split('\n- ')[1]
must_fail(entry.split('\n')[0][:60], lookups, looked.replace(entry, entry.split('\n  *Settled:* ')[0] + '\n', 1), packet, queue)
must_fail('settled and open', lookups, looked, packet.replace('\n## Open questions for a person\n', f"\n## Open questions for a person\n\n- {entry.splitlines()[0]}"), queue)
must_fail('the queue does not count', lookups, looked, packet, queue.replace(' more lines are [settled]', '0 more lines are [settled]'))
print(f'R09b: {len(found)} names, {general} general definitions, {fresh} new reviews, {sum(map(corrections, parts))} changes in place, '
      f'{settled} settled look-ups, {examples(examples_names)} exact examples, 8 broken copies caught')

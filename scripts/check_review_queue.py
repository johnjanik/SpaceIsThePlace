"""The page for the final review. Every question of a packet leads to an entry, every link has a target, and every name an answer settles is still open.
Every page with claims, every packet and every page with signatures has a reader in section 7.
The coverage matrix lists the same open rows, no more and no fewer, each under its state."""
import re

from chart_packet import check, root
from intake_packet import anchors, charts, crosswalk, matrix, must_fail, worst

page = root / 'docs/review/REVIEW_QUEUE.md'
PACKETS = ['r-02b.md', 'r-03b.md', 'r-06.md', 'r-07.md', 'r-08.md', 'r-09.md', 'r-09b.md', 'r-11.md']
ASKS = ['Contradictions between sections', 'Decisions', 'Ambiguous names']


def entries(text):
    """Each table line with an ID: the ID and its cells."""
    return [(key, line.split(' | ')) for key, line in re.findall(r'^\| <a id="([\w-]+)"></a>\1 \| (.+) \|$', text, re.M)]


def queue(text):
    """IDs are unique, links lead somewhere, and a promised row exists and is unsettled."""
    rows, cross, known, seen = matrix(), crosswalk(), {page: None}, set()
    for key, cells in entries(text):
        check(key not in seen, f'{key} appears twice')
        seen.add(key)
        for row in re.findall(r'\b(?:[OQX]\d\d-\d{3}|T\d\d)\b', cells[2] if len(cells) == 4 else ''):
            check(row in rows and worst(cross[row]) != 'resolved', f'{key} promises {row}')
    first = [cells for _, cells in entries(text.split('\n## 1. ')[1].split('\n## ')[0])]
    now = [len(first), len({row for cells in first for row in re.findall(r'\b(?:[OQX]\d\d-\d{3}|T\d\d)\b', cells[2])})]
    said = re.search(r'the (\d+|one) questions? resolves? (\d+|one) intake rows?\.', text)
    said = [1 if n == 'one' else int(n) for n in said.groups()] if said else [now[0], 0]
    check(said == now, f'the head counts {said} questions and rows of section 1, and there are {now}')
    for target, anchor in re.findall(r'\]\((?!https?:)([^)#]*)(?:#([^)]+))?\)', text):
        path = (page.parent / target).resolve() if target else page
        check(path.exists(), f'{target} does not exist')
        if anchor and path.suffix == '.md':
            known[path] = known.get(path) or anchors(path)
            check(anchor in known[path], f'{target}#{anchor} does not exist')
    return seen


def questions(text):
    """The open questions of a packet: doubts first, then the three kinds of notes that ask for a decision."""
    part = text.split('\n## Open questions for a person\n')[1].split('\n## ')[0]
    blocks = re.split(r'\n\*\*(.+?)\*\*\n', '\n' + part)
    wanted = [blocks[0]] + [body for title, body in zip(blocks[1::2], blocks[2::2]) if title in ASKS]
    return [line for body in wanted for line in body.splitlines() if line.startswith('- ')]


def linked(text, name, ids):
    """Every open question of a packet names the entry that answers it."""
    lines = questions(text)
    for line in lines:
        ends = re.findall(r'\[([\w-]+)\]\(\.\./REVIEW_QUEUE\.md#([\w-]+)\)', line)
        check(ends and all(a == b and a in ids for a, b in ends), f'{name}: {line[2:60]}')
    return len(lines)


def readers(text, pages):
    """The first column of section 7 names each of these pages. A line such as C01 to C03 stands for the charts between them too."""
    part = '\n'.join(line.split(' | ')[0] for line in text.split('\n## 7. ')[1].split('\n## ')[0].splitlines() if line.startswith('| '))
    for a, b in re.findall(r'\(charts/chart-(\d\d)\.md\) to \[C\d\d\]\(charts/chart-(\d\d)\.md\)', part):
        part += ''.join(f'](charts/chart-{n:02}.md)' for n in range(int(a), int(b)))
    for name in pages:
        check(f']({name})' in part, f'section 7 names no reader for {name}')
    return len(pages)


def unsettled(text):
    """The section of the matrix on open rows names every row that is not resolved, once and under its state."""
    named = {}
    for state, rows in re.findall(r'(?m)^\| (Partial|Ambiguous|Missing|Out of scope) \| ([^|]+) \|', text.split('\n## Rows that are not settled\n')[1].split('\n## ')[0]):
        for row in rows.split():
            check(row not in named, f'the matrix lists {row} twice')
            named[row] = state.lower().replace(' ', '-')
    states = {row: worst(parts) for row, parts in crosswalk().items() if worst(parts) != 'resolved'}
    wrong = sorted(row for row in set(named) | set(states) if named.get(row) != states.get(row))
    check(not wrong, f'the matrix lists these open rows wrongly: {wrong}')
    return len(states)


text = page.read_text(encoding='utf-8')
ids = queue(text)
packets = {name: (charts / name).read_text(encoding='utf-8') for name in PACKETS}
asked = sum(linked(packet, name, ids) for name, packet in packets.items())
here = [p.relative_to(page.parent).as_posix() for p in sorted(page.parent.rglob('*.md'))]
pages = sorted({*re.findall(r'^\[Read the page\]\(([^)]+)\)', (page.parent / 'RELEASE_CLAIMS.md').read_text(encoding='utf-8'), re.M),
                *(name for name in here if re.fullmatch(r'charts/(r-\d\d[a-z]?|chart-\d\d)\.md|visualization/VI\d\d_SIGNATURES\.md', name))})
check({f'charts/{name}' for name in PACKETS} <= set(pages), 'a packet with questions is no page')
readers(text, pages)

first = entries(text)[0][0]
settled = next(row for row, parts in sorted(crosswalk().items()) if worst(parts) == 'resolved')
line = next(line for line in text.splitlines() if line.startswith(f'| <a id="{first}">'))
must_fail(first, queue, text.replace(line, line + '\n' + line))
must_fail(settled, queue, f'{text}\n| <a id="probe"></a>probe | Question | Answer | {settled} | [R06](charts/r-06.md) |\n')
must_fail('charts/r-99.md', queue, text + '\n[lost](charts/r-99.md)\n')
packet = packets['r-06.md']
question = questions(packet)[0]
must_fail('r-06.md', linked, packet.replace(question, re.sub(r' → \[.*$', '', question)), 'r-06.md', ids)
must_fail('r-06.md', linked, packet, 'r-06.md', ids - set(re.findall(r'REVIEW_QUEUE\.md#([\w-]+)', question)))
must_fail('charts/r-11.md', readers, text.replace('| [R11](charts/r-11.md) |', '| R11 |'), pages)
must_fail('charts/r-06.md', readers, re.sub(r'(?m)^\| \[R06\]\(charts/r-06\.md\) \| (.+) \|$', r'| R06 | \1, see [R06](charts/r-06.md) |', text), pages)
must_fail('charts/chart-02.md', readers, text.replace('[C01](charts/chart-01.md) to [C03](charts/chart-03.md)', '[C01](charts/chart-01.md), [C03](charts/chart-03.md)'), pages)
ledger = (root / 'docs/COVERAGE_MATRIX.md').read_text(encoding='utf-8')
rows = unsettled(ledger)
if rows:  # the first open row, whichever it is by now: under a wrong state, then in place of another one
    state, row = re.search(r'(?m)^\| (Partial|Ambiguous|Missing|Out of scope) \| ([OQTX]\d\d\S*)', ledger).groups()
    must_fail(row, unsettled, ledger.replace(f'| {state} | {row}', f"| {'Partial' if state == 'Missing' else 'Missing'} | {row}", 1))
    must_fail(row, unsettled, ledger.replace(f'| {state} | {row}', f'| {state} | {settled}', 1))
print(f'Review queue: {len(ids)} entries answer {asked} open questions of {len(PACKETS)} packets, {len(pages)} pages have a reader, the matrix lists {rows} open rows, {8 + 2 * bool(rows)} broken copies caught')

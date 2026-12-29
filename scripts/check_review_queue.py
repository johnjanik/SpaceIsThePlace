"""The page for the final review. Every question of a packet leads to an entry, every link has a target, and every name an answer settles is still open."""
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


text = page.read_text(encoding='utf-8')
ids = queue(text)
packets = {name: (charts / name).read_text(encoding='utf-8') for name in PACKETS}
asked = sum(linked(packet, name, ids) for name, packet in packets.items())

first = entries(text)[0][0]
settled = next(row for row, parts in sorted(crosswalk().items()) if worst(parts) == 'resolved')
line = next(line for line in text.splitlines() if line.startswith(f'| <a id="{first}">'))
cells = line.split(' | ')
must_fail(first, queue, text.replace(line, line + '\n' + line))
must_fail(settled, queue, text.replace(line, ' | '.join([*cells[:3], settled, *cells[4:]])))
must_fail('charts/r-99.md', queue, text + '\n[lost](charts/r-99.md)\n')
packet = packets['r-06.md']
question = questions(packet)[0]
must_fail('r-06.md', linked, packet.replace(question, re.sub(r' → \[.*$', '', question)), 'r-06.md', ids)
must_fail('r-06.md', linked, packet, 'r-06.md', ids - set(re.findall(r'REVIEW_QUEUE\.md#([\w-]+)', question)))
print(f'Review queue: {len(ids)} entries answer {asked} open questions of {len(PACKETS)} packets, 5 broken copies caught')

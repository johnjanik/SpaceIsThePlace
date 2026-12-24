"""Checks shared by the intake packets R06 to R09 and by the second readings R02b and R03b. The packet and its ledger are the input."""
import json
import os
import re

from chart_packet import check, data, root

docs = root / 'docs'
charts = docs / 'review/charts'
HEAD = r'\n## ([A-Z]+\d{2})\n\n\*\*.+?\*\* · (?:([OQX]\d\d-\d{3}) · )?MSC2020 (.+)\n'
ROW = r'\| (?:[OQX]\d\d-\d{3}|T\d\d) \|'
ORDER = ['resolved', 'out-of-scope', 'partial', 'ambiguous', 'missing']


def reviews():
    """Every review: its file, its intake row, its MSC codes. A family is its own row."""
    found = {}
    for path in sorted(docs.glob('*_[0-9][0-9]_*.md')):
        if path.name.startswith(('FAMILIES', 'OBJECTS', 'CLASSIFIERS', 'SUPPLEMENTAL')):
            for key, row, codes in re.findall(HEAD, path.read_text(encoding='utf-8')):
                found[key] = (path.name, row or key, codes)
    return found


def matrix():
    """Every intake row and the reviews its cell links to."""
    rows = {}
    for line in (docs / 'COVERAGE_MATRIX.md').read_text(encoding='utf-8').splitlines():
        if re.match(ROW, line):
            rows[line.split('|')[1].strip()] = re.findall(r'\[(\w+)\]\([A-Z_0-9]+\.md', line)
    return rows


def crosswalk():
    parts = {}
    for part in map(json.loads, (data / 'review/crosswalk.jsonl').read_text(encoding='utf-8').splitlines()):
        parts.setdefault(part['parent'], []).append(part)
    return parts


def ledger(text):
    """One line with six cells per review, one line with five cells per name read through other reviews."""
    own, named = [], []
    for line in text.split('\n## Proposed links')[0].splitlines():
        if re.match(ROW, line):
            cells = [cell.strip() for cell in re.split(r'(?<!\\)\|', line)[1:-1]]
            check(len(cells) in (5, 6), f'{cells[0]} ledger line')
            (own if len(cells) == 6 else named).append(cells)
    return own, named


def worst(parts):
    """A row or a review is as settled as its least settled component."""
    return max((part['resolution'] for part in parts), key=ORDER.index)


def coverage(text, families):
    """Compare a ledger with the reviews, the matrix and the crosswalk. The first wrong ID is named."""
    known, rows, cross = reviews(), matrix(), crosswalk()
    own, named = ledger(text)
    listed, seen = {line[0] for line in own + named}, set()
    for row, link, codes, scope, _, state in own:
        key, path, anchor = re.fullmatch(r'\[(\w+)\]\(\.\./\.\./(\w+\.md)#(\w+)\)', link).groups()
        check(key not in seen and key.lower() == anchor and known.get(key) == (path, row, codes), f'{row} {key} review')
        parts = [part for part in cross.get(row, []) if any(m['to'] == f'docs/{path}#{anchor}' for m in part['maps'])]
        check(parts and scope, f'{row} {key} component')
        check(state == worst(parts), f'{row} {key} status')
        seen.add(key)
    for row, _, _, state, _ in named:
        check(row in cross and state == worst(cross[row]), f'{row} status')
    for row in sorted(rows):
        check(not re.match(families, row) or row in listed, f'{row} is not in the ledger')
    for key, (_, row, _) in known.items():
        check(row not in listed or key in seen, f'{row} {key} has no ledger line')
    for row in sorted(listed):
        targets = ' '.join(m['to'] for part in cross.get(row, []) for m in part['maps'])
        for key in rows[row]:
            check(re.search(rf'(#{key.lower()}|· {key}|(^| ){key})( |$)', targets), f'{row} does not map {key}')
    return len(seen), len(named), listed


def anchors(path):
    """Heading anchors as GitHub makes them, and explicit ones."""
    text = path.read_text(encoding='utf-8')
    found, times = set(re.findall(r'<a id="([\w-]+)"></a>', text)), {}
    for title in re.findall(r'^#+ (.+)$', re.sub(r'^```.*?^```', '', text, flags=re.S | re.M), re.M):
        plain = re.sub(r'<[^>]+>', '', re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', title)).strip().lower()
        name = re.sub(r'\s', '-', re.sub(r'[^\w\s-]', '', plain))
        found.add(f'{name}-{times[name]}' if name in times else name)
        times[name] = times.get(name, 0) + 1
    return found


def from_packet(text, path):
    """A page as a packet quotes it: its relative links start in the packet folder."""
    def link(match):
        target = (path.parent / match[1]).resolve() if match[1] else path
        return f"]({os.path.relpath(target, charts)}{match[2] or ''})"
    return re.sub(r'\]\((?!\w+:)([^)\s#]*)(#[^)\s]*)?\)', link, text)


def corrections(text):
    """Each published correction must be the text that now stands in the review."""
    known, count = reviews(), 0
    for key, new in re.findall(r'^- \*\*(\w+)\*\* .*\n  Now: “(.*)”$', text, re.M):
        path = docs / known[key][0]
        section = path.read_text(encoding='utf-8').split(f'\n## {key}\n')[1].split('\n## ')[0]
        check(new in from_packet(section, path), f'{key} correction is not in the review')
        count += 1
    for name, new in re.findall(r'^- \[.+?\]\(((?:\.\./)*[\w/-]+\.md)(?:#[\w-]+)?\) .*\n  Now: “(.*)”$', text, re.M):
        path = (charts / name).resolve()
        check(new in from_packet(path.read_text(encoding='utf-8'), path), f'{path.name} correction is not in the text')
        count += 1
    check(count == len(re.findall(r'^  Now: “', text, re.M)), 'a correction was not compared with the reviews')
    return count


def must_fail(expected, test, *arguments):
    """A deliberately broken copy has to fail and to name the ID that was broken."""
    try:
        test(*arguments)
    except SystemExit as error:
        check(expected in str(error), f'broken copy named the wrong ID: {error}')
        return
    check(False, f'broken copy of {expected} passed')


def broken(text, families):
    """Break the first line of each kind in every way a careless edit could."""
    own = [line for line in text.splitlines() if re.match(ROW + r' \[', line)]
    first, second = own[0], own[1]
    row, cells = first.split('|')[1].strip(), first.split(' | ')
    status = 'partial' if cells[-1].startswith('resolved') else 'resolved'
    copies = [
        (row, text.replace(first+'\n', '')),
        (row, text.replace(first, ' | '.join([*cells[:-1], status+' |']))),
        (row, text.replace(first, ' | '.join([*cells[:2], '00A00', *cells[3:]]))),
        (row, text.replace(first, first+'\n'+first)),
        (row, text.replace(first, first.replace(cells[1], second.split(' | ')[1]))),
    ]
    for expected, copy in copies:
        check(copy != text, f'fixture for {expected}')
        must_fail(expected, coverage, copy, families)
    return len(copies)


def examples(module):
    """Run the exact examples. A function name starts with the ID of its review or with the word contrast."""
    known, count = reviews(), 0
    for name, test in vars(module).items():
        if re.fullmatch(r'[a-z]+\d\d_\d+|contrast_[a-z]+', name):
            check(name.startswith('contrast_') or name.split('_')[0].upper() in known, name)
            try:
                test()
            except AssertionError as error:
                raise SystemExit(f'Example {name} failed') from error
            count += 1
    return count


def run(number, families, module):
    """Everything a packet has to satisfy. Returns the rows it settles."""
    packet = (charts / f'r-{number}.md').read_text(encoding='utf-8')
    text = (charts / f'r-{number}-ledger.md').read_text(encoding='utf-8')
    own, named, rows = coverage(text, families)
    print(f'R{number}: {own} reviews and {named} further names in {len(rows)} intake rows, '
          f'{corrections(packet)} corrections in place, {examples(module)} exact examples, {broken(text, families)} broken ledgers caught')
    return rows

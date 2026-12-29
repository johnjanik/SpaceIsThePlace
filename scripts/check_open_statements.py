"""R11. Every quoted sentence stands in its place, the head counts the lines, every report names a source, every correction is in the text, and every offered addition still fits its page."""
import re

from chart_packet import check
from intake_packet import charts, corrections, docs, from_packet, must_fail, reviews

VERDICTS = ['still open', 'announced', 'settled', 'corrected', 'project', 'nothing open']
PAIR = r'^  (?:After|Before|Replace)[^“\n]*: “(.+)”\n  (?:Add|By)[^“\n]*: “(.+)”$'


def plain(text):
    """The words of a page without link addresses."""
    return re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)


def section(path, anchor):
    """The text under one heading. An explicit anchor or none stands for the whole page."""
    text = path.read_text(encoding='utf-8')
    if not anchor or f'<a id="{anchor}">' in text:
        return text
    for part in re.split(r'^(?=## )', text, flags=re.M):
        title = re.sub(r'[^\w\s-]', '', part.splitlines()[0].lstrip('# ').strip().lower())
        if re.sub(r'\s', '-', title) == anchor:
            return part
    check(False, f'{path.name}#{anchor} does not exist')


def lines(text):
    """The table of all statements: place, words, verdict, what the words were compared with."""
    rows = [[cell.strip() for cell in re.split(r'(?<!\\)\|', line)[1:-1]] for line in text.splitlines() if line.startswith('| [')]
    check(rows and all(len(row) == 4 for row in rows), 'a line of the table has not four cells')
    return rows


def statements(text, packet):
    """The quoted words stand in the section that the line names, and the packet counts the verdicts."""
    count, rows = dict.fromkeys(VERDICTS, 0), lines(text)
    for place, words, verdict, note in rows:
        name, target, anchor = re.fullmatch(r'\[(.+?)\]\(((?:\.\./)*[\w./-]+\.md)(?:#([\w-]+))?\)', place).groups()
        check(verdict in count and note, f'{name} verdict')
        check(verdict not in ('announced', 'settled', 'corrected') or '](http' in note, f'{name} names no source')
        count[verdict] += 1
        quote = re.fullmatch(r'“(.+)”', words)
        check(quote, f'{name} has no quotation')
        check(quote[1] in plain(section((charts / target).resolve(), anchor)), f'{name} does not say: {quote[1][:60]}')
    said = {name: int(number) for name, number in re.findall(r'^\| ([a-z ]+) \| (\d+) \|', packet, re.M)}
    check(said == count, f'the packet counts {said}, the table has {count}')
    check(f'has {len(rows)} sentences' in packet and f'each of the {len(rows)} sentences' in text, 'the number of sentences')
    return len(rows)


def additions(text, packet):
    """An addition fits as long as its page has the old words. A page that has the new words has taken it."""
    known, taken = reviews(), 0
    entries = re.split(r'^(?=- <a id=)', text, flags=re.M)[1:]
    for number, entry in enumerate(entries, 1):
        head = re.match(rf'- <a id="a{number}"></a>\*\*{number}\*\* · \[(\w+)\]\(\.\./\.\./(\w+\.md)(?:#(\w+))?\) · ', entry)
        check(head, f'addition {number} has a wrong head')
        name, page, anchor = head.groups()
        check(anchor is None or (known[name][0] == page and name.lower() == anchor), f'addition {number} names another page')
        path = docs / page
        shared = path.read_text(encoding='utf-8').split('\n### Sources and related records\n')[1:]
        now, pairs = from_packet('\n'.join([section(path, anchor), *shared]), path), re.findall(PAIR, entry, re.M)
        check(pairs and 2 * len(pairs) == len(re.findall(r'^  ', entry, re.M)), f'addition {number} has no words')
        new = [b in now for _, b in pairs]
        check(all(new) or all(a in now for a, _ in pairs), f'addition {number} does not fit {name}')
        taken += all(new)
    check(f'has {len(entries)} of them' in packet and f'\n{len(entries)} sentences that a page could have' in text, 'the number of additions')
    for number in re.findall(r'\(r-11-additions\.md#a(\d+)\)', packet):
        check(int(number) <= len(entries), f'addition {number} does not exist')
    return len(entries), taken


packet, table, offers = ((charts / name).read_text(encoding='utf-8') for name in ('r-11.md', 'r-11-statements.md', 'r-11-additions.md'))
total, changed, (offered, taken) = statements(table, packet), corrections(packet), additions(offers, packet)
place, words, verdict, note = lines(table)[0]
reported = next(row for row in lines(table) if row[2] == 'announced')
old = re.search(PAIR, offers, re.M)[1]
now = re.search(r'^  Now: “(.+)”$', packet, re.M)[1]
broken = [
    (place[1:place.index(']')], statements, table.replace(words, '“never written”', 1), packet),
    ('the packet counts', statements, table.replace(f'| {words} | {verdict} |', f'| {words} | {next(v for v in VERDICTS if v not in (verdict, "announced", "settled", "corrected"))} |', 1), packet),
    ('names no source', statements, table.replace(reported[3], 'Announced.', 1), packet),
    ('addition 1 ', additions, offers.replace(old, 'never written', 1), packet),
    ('correction is not in the review', corrections, packet.replace(now, 'never written', 1)),
]
for expected, test, *copy in broken:
    must_fail(expected, test, *copy)
print(f'R11: {total} statements in place, {changed} corrections in the text, {offered} additions fit their pages, {taken} of them taken, {len(broken)} broken copies caught')

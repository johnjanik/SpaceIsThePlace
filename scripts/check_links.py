"""Every relative link in the documents leads to a file of the repository, and every anchor to a heading or an ID there."""
import re
from functools import lru_cache

from chart_packet import check, root
from intake_packet import anchors, must_fail

pages = [root / 'README.md', *sorted((root / 'docs').rglob('*.md')), *sorted((root / 'data').rglob('*.md')),
         *sorted((root / 'packages').glob('*/*.md'))]
known = lru_cache(None)(anchors)
LINK = re.compile(r'\]\((?!\w+:)([^)\s#]*)(?:#([^)\s]*))?\)')


def links(text, path):
    """Code is skipped. The first link that leads nowhere is named with its page."""
    count = 0
    for target, anchor in LINK.findall(re.sub(r'^```.*?^```|`[^`\n]*`', '', text, flags=re.S | re.M)):
        goal = (path.parent / target).resolve() if target else path
        check(goal.exists(), f'{path.name}: {target} does not exist')
        check(not anchor or goal.suffix != '.md' or anchor in known(goal), f'{path.name}: {target}#{anchor} does not exist')
        count += 1
    return count


total = sum(links(path.read_text(encoding='utf-8'), path) for path in pages)

packet = root / 'docs/review/charts/r-09.md'
text = packet.read_text(encoding='utf-8')
copies = [('](../../COVERAGE_MATRIX.md', '](COVERAGE_MATRIX.md', 'COVERAGE_MATRIX.md does not exist'),
          ('#sc09)', '#SC09)', '#SC09 does not exist'),
          ('(r-09-names.md)', '(r-09-names.md#nowhere)', 'r-09-names.md#nowhere')]
for right, wrong, expected in copies:
    check(right in text, right)
    must_fail(expected, links, text.replace(right, wrong, 1), packet)

print(f'Links: {total} relative links on {len(pages)} pages lead somewhere, {len(copies)} broken copies caught')

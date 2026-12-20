"""Check supplemental, classifier, object, family and M1 Markdown registers and their reverse links. Requires Poppler."""
from collections import defaultdict
from pathlib import Path
import re
import subprocess

docs = Path(__file__).resolve().parents[1] / 'docs'
pdf = docs / 'msc2020_mathematics_subject_classification_system.pdf'
source = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], encoding='utf8')
codes = set(re.findall(r'(?m)^\s*(\d\d[A-Z]\d\d)\s', source))
links = defaultdict(list)
records = set()
used = set()
assignments = 0
for name in ('FOUNDATIONS', 'DIMENSIONS', 'ARITHMETIC'):
    for line in (docs / (name + '.md')).read_text().splitlines():
        if not line.startswith('|') or line.startswith(('| ID |', '|---')):
            continue
        fields = [v.strip() for v in line.strip('|').split('|')]
        key, rows, tags = fields[:3]
        if len(fields) != 8 or not all(fields) or not re.fullmatch('[A-Z][0-9]{2}', key) or key in records:
            raise ValueError(line)
        records.add(key)
        for row in rows.split():
            links[row].append(f'[{key}]({name}.md) {tags}')
        if len(set(tags.split())) != len(tags.split()) or not set(tags.split()) <= codes:
            raise ValueError((key, tags, set(tags.split()) - codes))
        used.update(tags.split())
        assignments += len(tags.split())

ledger = (docs / 'COVERAGE_MATRIX.md').read_text()
def check_fields(key, part):
    if not re.search(r'(?m)^\| Principle \| [^|\n]+ \|\n\|---\|---\|\n(?:\| [^\n]+ \|\n){5}', part):
        raise ValueError((key, 'broken principle table'))
    principles = re.findall(r'^\| (\w+) \| [^|\n]+ \|$', part, re.M)
    if principles != ['Principle', 'Structure', 'Symmetry', 'Dimension', 'Classification', 'Realization']:
        raise ValueError((key, principles))
    if re.findall(r'\*\*(G|T|Cn|Sch)\*\* [^\s*]', part) != ['G', 'T', 'Cn', 'Sch']:
        raise ValueError((key, 'language assessment missing'))


family_names = {}
for first in (1, 16, 31):
    name = f'FAMILIES_{first:02}_{first+14:02}'
    parts = (docs / (name + '.md')).read_text().split('\n## ')[1:]
    if len(parts) != 15:
        raise ValueError((name, 'expected 15 family sections'))
    for number, part in enumerate(parts, first):
        key = f'T{number:02}'
        match = re.match(rf'{key}\n\n\*\*(.+?)\*\* · MSC2020 (.+)\n', part)
        if not match or key in records:
            raise ValueError((name, key, 'missing, duplicate or out of order'))
        title, tags = match.groups()
        values = tags.split()
        if not values or len(values) != len(set(values)) or not set(values) <= codes:
            raise ValueError((key, tags, set(values) - codes))
        check_fields(key, part)
        family_names[key] = title
        records.add(key)
        used.update(values)
        assignments += len(values)
        links[key].append(f'[{key}]({name}.md#{key.lower()}) {tags}')

# A compound intake label may have multiple models. Some models serve two labels.
models = {f'K{n:02}': f'O01-{n:03}' for n in range(1, 22)}
models.update({f'P{n:02}': f'O02-{n:03}' for n in range(1, 24)})
models.update({f'D{n:02}': f'O03-{n:03}' for n in range(1, 10)})
models.update({f'L{n:02}': f'O04-{n:03}' for n in range(1, 23)})
models.update({f'G{n:02}': f'O05-{n:03}' for n in range(1, 19)})
models.update({f'I{n:02}': f'O06-{n:03}' for n in range(1, 14)})
models.update({f'J{n:02}': f'O07-{n:03}' for n in range(1, 12)})
models.update({f'N{n:02}': f'O08-{n:03}' for n in range(1, 26)})
models.update({f'V{n:02}': f'O09-{n:03}' for n in range(1, 7)})
models.update({f'Y{n:02}': f'O10-{n:03}' for n in range(1, 21)})
models.update({'Y21': 'O10-001', 'Y22': 'O10-010'})
models.update({f'Y{n:02}': 'O10-003' for n in range(23, 29)})
models.update({f'W{n:02}': f'O11-{n:03}' for n in range(1, 14)})
models.update({'W14': 'O11-007', 'W15': 'O11-008', 'W16': 'O11-009',
               'W17': 'O11-012', 'W18': 'O11-001'})
models.update({f'U{n:02}': f'O12-{n:03}' for n in range(1, 17)})
models.update({'U17': 'O12-001', 'U18': 'O12-015', 'U19': 'O12-007',
               'U20': 'O12-016', 'U21': 'O12-006'})
models.update({f'Z{n:02}': f'O13-{n:03}' for n in range(1, 13)})
models.update({'Z13': 'O13-001', 'Z14': 'O13-003', 'Z15': 'O13-006',
               'Z16': 'O13-011', 'Z17': 'O13-012', 'Z18': 'O13-012',
               'Z19': 'O13-010', 'Z20': 'O13-012'})
models.update({f'DG{n:02}': f'O14-{n:03}' for n in range(1, 12)})
models.update({'DG12': 'O14-001', 'DG13': 'O14-003', 'DG14': 'O14-004',
               'DG15': 'O14-005', 'DG16': 'O14-008', 'DG17': 'O14-011'})
models.update({f'ST{n:02}': f'O15-{n:03}' for n in range(1, 18)})
models.update({'ST18': 'O15-006', 'ST19': 'O15-010', 'ST20': 'O15-016',
               'ST21': 'O15-007', 'ST22': 'O15-005', 'ST23': 'O15-015'})
models.update({f'DC{n:02}': f'O16-{n:03}' for n in range(1, 15)})
models.update({'DC15': 'O16-007', 'DC16': 'O16-005', 'DC17': 'O16-012',
               'DC18': 'O16-013', 'DC19': 'O16-011'})
models.update({f'MD{n:02}': f'O17-{n:03}' for n in range(1, 15)})
models.update({'MD15': 'O17-004', 'MD16': 'O17-010', 'MD17': 'O17-010',
               'MD18': 'O17-005', 'MD19': 'O17-013', 'MD20': 'O17-013',
               'MD21': 'O17-006', 'MD22': 'O17-014'})
models.update({f'AM{n:02}': f'O18-{n:03}' for n in range(1, 11)})
models.update({'AM11': 'O18-006', 'AM12': 'O18-007', 'AM13': 'O18-008',
               'AM14': 'O18-009', 'AM15': 'O18-010', 'AM16': 'O18-010',
               'AM17': 'O18-006'})
models.update({f'NQ{n:02}': f'O19-{n:03}' for n in range(1, 24)})
models['NQ24'] = 'O19-016'
models.update({f'OS{n:02}': f'O20-{n:03}' for n in range(1, 12)})
models.update({f'OS{n}': 'O20-004' for n in range(12, 17)})
models.update({'OS17': 'O20-003', 'OS18': 'O20-010', 'OS19': 'O20-011',
               'OS20': 'O20-011', 'OS21': 'O20-005'})
models.update({f'DY{n:02}': f'O21-{n:03}' for n in range(1, 16)})
models.update({'DY16': 'O21-003', 'DY17': 'O21-009', 'DY18': 'O21-011',
               'DY19': 'O21-013', 'DY20': 'O21-014', 'DY21': 'O21-015',
               'DY22': 'O21-002'})
models.update({f'MA{n:02}': f'O22-{n:03}' for n in range(1, 11)})
models.update({'MA11': 'O22-003', 'MA12': 'O22-003', 'MA13': 'O22-006',
               'MA14': 'O22-008', 'MA15': 'O22-009', 'MA16': 'O22-009',
               'MA17': 'O22-007', 'MA18': 'O22-007'})
models.update({f'MA{n}': 'O22-010' for n in range(19, 26)})
models['N26'] = 'O08-002'
models['N27'] = 'O08-016'
models['N28'] = 'O08-024'
models['J12'] = 'O07-001'
models['J13'] = 'O07-002'
models['I14'] = 'O06-012'
models['G19'] = 'O05-015'
models['L23'] = 'O04-006'
models['P24'] = 'O02-008'
models.update({f'CL{n:02}': f'Q01-{n:03}' for n in range(1, 16)})
models.update({'CL16': 'Q01-006', 'CL17': 'Q01-011', 'CL18': 'Q01-012',
               'CL19': 'Q01-012', 'CL20': 'Q01-015', 'CL21': 'Q01-015',
               'CL22': 'Q01-013'})
models.update({f'SG{n:02}': f'Q02-{n:03}' for n in range(1, 11)})
models.update({'SG11': 'Q02-008', 'SG12': 'Q02-002', 'SG13': 'Q02-010'})
models.update({f'ZD{n:02}': f'Q03-{n:03}' for n in range(1, 16)})
models.update({'ZD16': 'Q03-005', 'ZD17': 'Q03-003', 'ZD18': 'Q03-006',
               'ZD19': 'Q03-006', 'ZD20': 'Q03-008', 'ZD21': 'Q03-008',
               'ZD22': 'Q03-011', 'ZD23': 'Q03-014', 'ZD24': 'Q03-012',
               'ZD25': 'Q03-003'})
models.update({f'FL{n:02}': f'Q04-{n:03}' for n in range(1, 23)})
# Scope reverse links to the example each row indexes.
floor_links = {
    'FL01': {
        'Q03-008': '14D23',
        'X08-008': '14D23',
        'Q03-007': '14A30',
        'Q03-014': '18G80',
    },
    'FL02': {
        'O01-002': '54F45',
        'O02-015': '54F45',
        'X08-001': '54F45',
        'O02-012': '54D10',
        'X08-010': '14D23',
        'O22-001': '14C15',
        'O20-001': '46L05',
    },
    'FL03': {
        'X08-028': '57K10',
        'O11-007': '20E42',
        'X08-003': '13C15',
        'O19-002': '46L55',
        'O19-004': '47L80',
    },
    'FL04': {
        'O08-003': '57K20',
        'O10-005': '14H52',
        'O18-002': '14G35',
        'O15-008': '14D23',
        'X08-018': '14D23',
        'O17-008': '14D23',
        'O19-006': '58B34',
        'X08-019': '58B32',
        'O19-015': '58B32',
        'X08-004': '13C15',
    },
    'FL05': {
        'X08-020': '57K35',
        'X08-021': '57K35',
        'X08-022': '57K35',
        'X08-023': '57K35',
        'X08-024': '57K35',
        'X08-025': '57K35',
        'X08-026': '57K35',
        'X08-027': '57K35',
        'O15-011': '57K35',
        'X08-057': '22E15',
        'X08-028': '57K10',
        'X08-029': '57K30',
        'O08-006': '53D10',
        'O15-012': '55R10',
        'O19-011': '57R30',
        'X08-019': '58B32',
        'O19-014': '58B32',
        'O19-015': '58B32',
        'O12-002': '14G40',
    },
    'FL06': {
        'O05-012': '53C50',
        'Q08-009': '81T13',
        'X08-036': '14J28',
        'X08-037': '14K05',
        'X08-033': '32J15',
        'X08-035': '32J15',
        'X08-034': '53D05',
        'X08-030': '57R55',
        'X08-031': '57K40',
        'O18-004': '14G35',
        'X08-064': '14K10',
        'O17-010': '14J10',
        'O19-017': '14F08',
        'O19-005': '58B34',
        'O19-007': '53D55',
    },
    'FL07': {
        'O08-006': '53D10',
        'O08-014': '53C25',
        'X09-025': '53C50',
        'O17-005': '14D22',
        'Q06-012': '14D22',
    },
    'FL08': {
        'X08-038': '14J32',
        'X08-039': '14J32',
        'X08-040': '14J70',
        'O08-012': '53C15',
        'O07-007': '53C28',
        'X08-063': '14M15',
        'O11-003': '14M15',
        'X08-065': '14H10',
        'O17-007': '14H10',
        'X08-066': '14K10',
        'O17-009': '14K10',
        'O18-005': '14G35',
        'O19-018': '14F08',
    },
    'FL09': {
        'X08-045': '53C29',
        'O08-016': '53C29',
        'X08-032': '57R60',
        'X08-043': '57T15',
        'O19-016': '46L67',
    },
    'FL10': {
        'X08-044': '53C29',
        'O08-016': '53C29',
        'X08-041': '53C26',
        'X08-042': '14J32',
        'X08-055': '22E15',
        'O17-011': '14G35',
        'O19-010': '58B34',
    },
    'FL11': {
        'X08-054': '22E15',
        'O08-006': '53D10',
    },
    'FL12': {
        'Q08-016': '81T30',
        'X09-026': '83E50',
        'Q08-033': '83E50',
        'X08-056': '22E15',
    },
    'FL13': {
        'X09-032': '83E50',
        'X09-036': '83E50',
        'Q08-018': '83E50',
    },
    'FL14': {
        'X08-049': '53C35',
        'X09-033': '14J27',
    },
    'FL15': {
        'X08-058': '22E15',
    },
    'FL16': {
        'X08-048': '53C35',
    },
    'FL17': {
        'X08-046': '11H31',
        'X08-047': '11H55',
    },
    'FL18': {
        'Q08-016': '81T30',
    },
    'FL19': {
        'X08-059': '20G41',
        'X08-060': '20G41',
        'X08-061': '20G41',
        'X08-062': '20G41',
    },
    'FL21': {
        'O10-010': '14A15',
    },
    'FL22': {
        'O21-007': '46C05',
        'O21-008': '46E15',
        'O21-009': '46A04',
        'O21-011': '58D15',
        'O21-012': '58D15',
        'O21-014': '70S20',
        'O21-015': '18A30',
    },
}
models.update({
    'PR01': 'Q05-001',
    'PR02': 'Q05-001',
    'PR03': 'Q05-002',
    'PR04': 'Q05-002',
    'PR05': 'Q05-003',
    'PR06': 'Q05-003',
    'PR07': 'Q05-004',
    'PR08': 'Q05-005',
    'PR09': 'Q05-006',
    'PR10': 'Q05-006',
    'PR11': 'Q05-007',
    'PR12': 'Q05-008',
    'PR13': 'Q05-008',
    'PR14': 'Q05-008',
    'PR15': 'Q05-009',
    'PR16': 'Q05-010',
    'PR17': 'Q05-011',
})
models.update({f'LC{n:02}': f'Q06-{n:03}' for n in range(1, 20)})
models.update({'LC20': 'Q06-019', 'LC21': 'Q06-020', 'LC22': 'Q06-021'})
# Local and global quantum comparisons share a source row but differ in status.
incarnations = {
    'LI01': ('Q07-001', 'Theorem'),
    'LI02': ('Q07-002', 'Theorem'),
    'LI03': ('Q07-003', 'Theorem'),
    'LI04': ('Q07-004', 'Theorem'),
    'LI05': ('Q07-005', 'Theorem'),
    'LI06': ('Q07-006', 'Theorem'),
    'LI07': ('Q07-007', 'Theorem'),
    'LI08': ('Q07-008', 'Theorem'),
    'LI09': ('Q07-008', 'Conjecture'),
    'LI10': ('Q07-009', 'Physical prediction'),
    'LI11': ('Q07-010', 'Proposal'),
}
models.update({key: row for key, (row, _) in incarnations.items()})
# The scope applies to the stated model or comparison, not the entire field.
physics = {
    'PH01': ('Q08-001', 'Model'),
    'PH02': ('Q08-002', 'Model'),
    'PH35': ('Q08-002', 'Model'),
    'PH03': ('Q08-003', 'Model'),
    'PH04': ('Q08-004', 'Model'),
    'PH05': ('Q08-005', 'Model'),
    'PH06': ('Q08-006', 'Model'),
    'PH07': ('Q08-007', 'Model'),
    'PH08': ('Q08-008', 'Model'),
    'PH09': ('Q08-009', 'Model'),
    'PH10': ('Q08-010', 'Model'),
    'PH11': ('Q08-011', 'Model'),
    'PH12': ('Q08-012', 'Framework'),
    'PH36': ('Q08-012', 'Framework'),
    'PH13': ('Q08-013', 'Framework'),
    'PH37': ('Q08-013', 'Theorem'),
    'PH14': ('Q08-014', 'Theorem'),
    'PH15': ('Q08-015', 'Theorem'),
    'PH16': ('Q08-016', 'Model'),
    'PH17': ('Q08-017', 'Framework'),
    'PH18': ('Q08-018', 'Model'),
    'PH38': ('Q08-018', 'Conjecture'),
    'PH19': ('Q08-019', 'Proposal'),
    'PH39': ('Q08-019', 'Framework'),
    'PH40': ('Q08-019', 'Theorem'),
    'PH20': ('Q08-020', 'Model'),
    'PH21': ('Q08-021', 'Theorem'),
    'PH22': ('Q08-022', 'Theorem'),
    'PH23': ('Q08-023', 'Theorem'),
    'PH24': ('Q08-024', 'Theorem'),
    'PH25': ('Q08-025', 'Theorem'),
    'PH26': ('Q08-026', 'Theorem'),
    'PH27': ('Q08-027', 'Theorem'),
    'PH28': ('Q08-028', 'Theorem'),
    'PH29': ('Q08-029', 'Theorem'),
    'PH30': ('Q08-030', 'Theorem'),
    'PH31': ('Q08-031', 'Theorem'),
    'PH32': ('Q08-032', 'Physical prediction'),
    'PH33': ('Q08-033', 'Conjecture'),
    'PH34': ('Q08-034', 'Theorem'),
}
models.update({key: row for key, (row, _) in physics.items()})
# Seven factor types plus the core theorem and three model-specific applications.
factors = {
    'FT01': ('Q09-001', 'Iₙ'),
    'FT02': ('Q09-001', 'I∞'),
    'FT03': ('Q09-002', 'II₁'),
    'FT04': ('Q09-003', 'II∞'),
    'FT05': ('Q09-004', 'III₀'),
    'FT06': ('Q09-004', 'IIIλ'),
    'FT07': ('Q09-004', 'III₁'),
    'FT08': ('Q09-003', 'Core theorem'),
    'FT09': ('Q09-002', 'Observer model'),
    'FT10': ('Q09-003', 'Large-N model'),
    'FT11': ('Q09-003', 'Entropy comparison'),
}
models.update({key: row for key, (row, _) in factors.items()})
# Keep spectral assertions attached to the operator and domain in each record.
spectral_models = {
    'SC01': ('Q10-001', 'Continuous'),
    'SC02': ('Q10-001', 'Discrete'),
    'SC03': ('Q10-001', 'Absorption'),
    'SC04': ('Q10-001', 'Conditional'),
    'SC05': ('Q10-001', 'Distributional'),
    'SC06': ('Q10-002', 'Mixed'),
    'SC07': ('Q10-002', 'Spherical'),
    'SC08': ('Q10-002', 'Regularized'),
    'SC09': ('Q10-003', 'Automorphic'),
    'SC10': ('Q10-003', 'Local'),
    'SC11': ('Q10-003', 'Local'),
    'SC12': ('Q10-004', 'Compact family'),
    'SC13': ('Q10-004', 'Scoped result'),
    'SC14': ('Q10-004', 'Comparison'),
}
models.update({key: row for key, (row, _) in spectral_models.items()})
# A local theorem or finite calculation does not establish the absolute candidate.
absolute_components = {
    'AC01': ('Q11-001', 'Open requirement'),
    'AC02': ('Q11-002', 'Local theorem'),
    'AC03': ('Q11-002', 'Benchmark'),
    'AC04': ('Q11-003', 'Cover theorem'),
    'AC05': ('Q11-004', 'Finite comparison'),
    'AC06': ('Q11-004', 'Finite comparison'),
    'AC07': ('Q11-004', 'Benchmark'),
    'AC08': ('Q11-005', 'Finite calculation'),
    'AC09': ('Q11-005', 'Restricted result'),
    'AC10': ('Q11-006', 'Open requirement'),
    'AC11': ('Q11-006', 'Finite calculation'),
    'AC12': ('Q11-001', 'Conjectural comparison'),
}
models.update({key: row for key, (row, _) in absolute_components.items()})
# Direct reviews for supplemental mentions without an earlier model.
supplemental = {
    'SX01': ('X05-001', 'Definition'),
    'SX02': ('X05-002', 'Convention'),
    'SX03': ('X05-003', 'Definition'),
    'SX04': ('X05-004', 'Example'),
    'SX05': ('X05-007', 'Theorem'),
    'SX06': ('X05-008', 'Definition'),
    'SX07': ('X05-009', 'Theorem'),
    'SX08': ('X05-019', 'Universal property'),
    'SX09': ('X05-021', 'Universal property'),
    'SX10': ('X05-026', 'Example'),
    'SX11': ('X05-029', 'Analogy'),
    'SX12': ('X06-005', 'Construction'),
    'SX13': ('X06-006', 'Theorem'),
    'SX14': ('X06-010', 'Theorem'),
    'SX15': ('X08-013', 'Theorem'),
    'SX16': ('X08-014', 'Theorem'),
    'SX17': ('X08-015', 'Theorem'),
    'SX18': ('X08-050', 'Theorem'),
    'SX19': ('X08-052', 'Theorem'),
    'SX20': ('X10-046', 'Unverified target'),
    'SX21': ('X10-047', 'Unverified target'),
    'SX22': ('X10-048', 'Unverified target'),
}
models.update({key: row for key, (row, _) in supplemental.items()})
additional_rows = {
    'AC01': ['X10-031', 'O22-010'],
    'AC02': ['X10-041', 'X06-008'],
    'AC03': ['X07-006', 'X07-008', 'X07-016'],
    'AC04': ['X10-042', 'X10-019', 'X06-031'],
    'AC05': ['X10-043', 'X02-005', 'X06-001', 'X07-001'],
    'AC06': ['X05-015', 'X05-027'],
    'AC07': ['X07-011', 'X07-012', 'X07-013', 'X07-014'],
    'AC08': ['X10-044', 'X10-039', 'X10-038', 'X07-017'],
    'AC09': ['X10-033', 'X10-034', 'X10-040'],
    'AC10': ['X10-045'],
    'AC11': ['X07-014'],
    'AC12': ['X05-030', 'O22-007'],
    'SC01': ['X10-024', 'X10-025', 'X10-026', 'X10-021'],
    'SC02': ['X10-016', 'X10-017', 'X10-006'],
    'SC03': ['X10-020', 'X10-022'],
    'SC04': ['X10-023'],
    'SC05': ['X06-029', 'X06-004'],
    'SC06': ['X06-027'],
    'SC07': ['X06-020', 'X06-021'],
    'SC08': ['X06-028'],
    'SC09': ['X10-008', 'X06-003'],
    'SC10': ['X06-016'],
    'SC11': ['X06-017', 'X06-014', 'X06-012'],
    'SC12': ['X06-025', 'X06-026'],
    'SC13': ['X06-024', 'O17-014'],
    'SC14': ['X06-026'],
    'FT01': ['X09-007', 'O20-001'],
    'FT02': ['X09-008'],
    'FT03': ['X09-009', 'O01-021'],
    'FT04': ['X09-010', 'O20-004'],
    'FT05': ['X09-011'],
    'FT06': ['X09-012'],
    'FT07': ['X09-013', 'O20-011', 'X10-009'],
    'FT08': ['X09-014', 'X09-015', 'X09-016', 'X09-017'],
    'FT09': ['X09-020'],
    'FT10': ['X09-021', 'X09-022', 'X09-024'],
    'FT11': ['X09-018', 'X09-019'],
    'PH01': ['O04-019'],
    'PH02': ['O04-020', 'O08-005'],
    'PH35': ['O08-017'],
    'PH04': ['O08-006'],
    'PH05': ['O06-012'],
    'PH06': ['X09-028'],
    'PH07': ['O05-012'],
    'PH08': ['O04-022'],
    'PH09': ['O04-018'],
    'PH11': ['O06-011'],
    'PH12': ['X09-004'],
    'PH13': ['X09-001', 'X09-002', 'X09-003'],
    'PH37': ['X09-005'],
    'PH15': ['O16-005'],
    'PH18': ['X09-032', 'X09-034', 'X09-036', 'X09-037'],
    'PH38': ['X09-035', 'X09-024'],
    'PH39': ['O20-005'],
    'PH20': ['X09-025', 'X09-027'],
    'PH23': ['X03-001', 'X03-003'],
    'PH24': ['O03-002', 'O03-003'],
    'PH27': ['X02-001', 'X02-002', 'X02-003'],
    'PH30': ['X09-041'],
    'PH31': ['X09-040'],
    'PH32': ['X09-039', 'X09-030', 'X09-031'],
    'PH33': ['X09-026', 'X09-029', 'X09-022', 'X09-023'],
    'PH34': ['O11-012'],
    'LI01': ['X07-005', 'X07-003'],
    'LI02': ['X06-009', 'X07-007', 'X06-007'],
    'LI03': ['X10-028', 'X06-021'],
    'LI04': ['X06-018', 'X07-015'],
    'LI05': ['X06-030', 'X10-029'],
    'LI06': ['X06-022', 'X06-023'],
    'LI07': ['X06-025'],
    'LI10': ['Q08-032', 'X09-030', 'X09-039'],
    'LI11': ['O22-007', 'X10-030'],
    'LC01': ['O18-010', 'X10-028', 'Q07-003'],
    'LC02': ['X10-027'],
    'LC03': ['O18-006', 'X06-011'],
    'LC04': ['O18-007'],
    'LC05': ['O13-012', 'X10-029', 'Q07-005'],
    'LC06': ['O18-008'],
    'LC07': ['X06-019', 'O11-012'],
    'LC08': ['O18-009'],
    'LC09': ['O17-012', 'X06-022'],
    'LC10': ['O17-013', 'X06-023'],
    'LC11': ['O17-014', 'O17-006'],
    'LC12': ['O17-005'],
    'LC13': ['X06-020'],
    'LC14': ['X06-015', 'X06-002'],
    'LC15': ['X06-030', 'Q07-004'],
    'LC17': ['X06-028'],
    'LC18': ['X06-004'],
    'LC19': ['X07-016'],
    'LC21': ['X10-041'],
    'LC22': ['O22-007', 'X10-030', 'Q07-010'],
    'PR01': ['O01-001'],
    'PR02': ['O02-001', 'O02-003'],
    'PR03': ['O10-009'],
    'PR04': ['X01-001', 'X01-002', 'X01-003'],
    'PR05': ['O13-003'],
    'PR06': ['O13-005'],
    'PR07': ['O02-021'],
    'PR08': ['O15-016'],
    'PR09': ['O15-001', 'O15-003'],
    'PR10': ['O15-005', 'O15-007', 'X01-005'],
    'PR11': ['O15-013', 'O15-017'],
    'PR12': ['X03-005'],
    'PR13': ['X03-006', 'X09-006'],
    'PR14': ['X03-007'],
    'PR15': ['O01-021', 'O20-004'],
    'PR16': ['O22-003'],
    'PR17': ['O16-011', 'X04-005'],
    'ZD01': ['O01-001', 'O02-015', 'X08-001'],
    'ZD02': ['O04-003', 'O10-003', 'X08-036', 'Q04-005', 'Q04-006'],
    'ZD03': ['O10-009', 'O12-008', 'O12-009', 'X08-003', 'X08-004'],
    'ZD04': ['O02-015', 'O12-013', 'X08-001', 'X08-002', 'Q04-002'],
    'ZD05': ['O05-008', 'X08-001'],
    'ZD06': ['O03-003'],
    'ZD07': ['O16-001', 'Q04-001'],
    'ZD08': ['O15-005', 'O15-007', 'Q04-001', 'Q04-002', 'X08-006', 'X08-008', 'X08-010'],
    'ZD09': ['O20-005', 'O20-006', 'X03-009'],
    'ZD11': ['O20-001', 'O20-004', 'Q05-009', 'Q09-001', 'Q09-002', 'Q09-004'],
    'ZD12': ['O06-005', 'O06-013', 'X08-001'],
    'ZD13': ['O05-001', 'Q03-004'],
    'ZD14': ['O03-004', 'O03-006', 'O03-009', 'X08-016'],
    'ZD15': ['O21-007', 'O20-001', 'X09-006', 'Q04-022'],
    'ZD16': ['O05-008', 'X08-001'],
    'ZD17': ['O10-005', 'Q01-009'],
    'ZD18': ['O15-015', 'O15-016', 'O03-003'],
    'ZD19': ['O12-011', 'O12-010', 'Q03-003'],
    'ZD20': ['O17-012', 'O17-007', 'Q01-008', 'X08-009'],
    'ZD21': ['O15-007', 'O17-001', 'X05-023'],
    'ZD22': ['Q05-009', 'X10-033', 'X10-037'],
    'ZD23': ['O03-007', 'O16-006', 'Q04-001'],
    'ZD24': ['O06-007', 'O06-008', 'O06-009'],
    'ZD25': ['O10-005', 'O12-004', 'O17-008', 'Q03-002', 'Q04-004', 'X07-007', 'X07-008', 'X07-009', 'X07-010', 'X08-005', 'X08-017'],
    'SG01': ['O04-019', 'O04-021', 'Q01-004', 'X08-011'],
    'SG02': ['O05-010', 'O04-022', 'Q01-002', 'X08-012'],
    'SG03': ['O05-011', 'O05-012', 'O07-004'],
    'SG04': ['O08-001', 'O08-002', 'Q02-001'],
    'SG05': ['O08-004', 'O08-005', 'O08-017', 'Q02-001'],
    'SG06': ['O08-007', 'O08-008', 'Q02-002', 'Q02-004', 'Q02-005', 'X08-054'],
    'SG07': ['O08-011', 'Q02-006', 'X08-055'],
    'SG08': ['O08-009', 'O08-010', 'X08-056'],
    'SG09': ['O08-016', 'Q04-009', 'Q04-015', 'X08-045', 'X08-058'],
    'SG10': ['O08-016', 'Q04-010', 'X08-044'],
    'SG11': ['O08-013', 'X08-049', 'Q04-010'],
    'SG12': ['O04-022', 'O05-010', 'Q02-001'],
    'SG13': ['Q02-007', 'Q02-008', 'O08-010', 'O08-011', 'O08-016', 'Q04-010', 'X08-041', 'X08-053'],
    'CL01': ['O03-005', 'X02-004'],
    'CL02': ['O03-005', 'O04-017', 'Q02-002'],
    'CL03': ['O03-005', 'O04-017', 'Q01-007'],
    'CL04': ['O03-005', 'Q02-001', 'Q01-002'],
    'CL05': ['Q01-004', 'O03-005', 'X05-020'],
    'CL06': ['O03-005', 'O04-018', 'X02-004'],
    'CL07': ['O03-004', 'O03-003', 'Q03-014'],
    'CL08': ['O17-007', 'O15-006', 'O10-002'],
    'CL09': ['O17-008', 'O10-005', 'Q03-003'],
    'CL10': ['O17-009', 'O10-004', 'O18-005'],
    'CL11': ['O17-004', 'O15-014', 'Q03-008'],
    'CL12': ['O17-005', 'O17-013', 'Q06-012', 'X02-002'],
    'CL13': ['O17-006', 'O17-014', 'Q06-011'],
    'CL14': ['O17-002', 'X01-003'],
    'CL15': ['O18-010', 'O18-009', 'O22-006', 'Q06-001', 'X10-028'],
    'CL16': ['O15-005', 'O15-007', 'Q03-008', 'Q05-006', 'X02-004'],
    'CL17': ['O17-004'],
    'CL18': ['O04-022', 'O17-013'],
    'CL19': ['O17-013', 'X02-002'],
    'CL20': ['O18-010', 'O22-006', 'X10-027', 'X10-028'],
    'CL21': ['O18-010', 'O18-008', 'Q06-002', 'Q06-006', 'X10-027'],
    'CL22': ['O17-006', 'O17-014', 'Q06-011', 'Q01-011'],
    'MA01': ['X07-001', 'X07-002', 'X07-003', 'Q04-002', 'X06-013'],
    'MA02': ['X07-006', 'X06-031'],
    'MA03': ['O22-002'],
    'MA04': ['O03-007', 'O16-011'],
    'MA05': ['O16-012', 'X04-003', 'X04-004'],
    'MA06': ['Q01-015', 'O18-010', 'Q06-001', 'Q07-003', 'X10-028'],
    'MA07': ['Q06-021', 'Q07-010', 'X10-030', 'Q11-004', 'X10-041'],
    'MA08': ['O12-007', 'O14-003', 'O15-016', 'X10-011', 'X10-014'],
    'MA09': ['X10-001', 'X10-005', 'Q10-001', 'O19-013'],
    'MA10': ['O16-011', 'Q06-021', 'Q07-010', 'Q11-001', 'Q11-002', 'Q11-003', 'Q11-004', 'Q11-005', 'Q11-006', 'X10-031', 'X10-041', 'X10-042', 'X10-043', 'X10-045'],
    'MA11': ['O22-002', 'O22-004'],
    'MA12': ['O10-005', 'X07-007', 'X07-008', 'X07-009', 'X07-016', 'X07-017', 'Q06-019'],
    'MA13': ['O18-010', 'Q07-003', 'X10-027', 'X10-028'],
    'MA14': ['O12-007', 'X10-012', 'X10-014', 'X10-016'],
    'MA15': ['X10-003', 'X10-004', 'X10-007', 'Q07-001'],
    'MA16': ['Q10-001', 'X10-005', 'X10-006', 'X10-007', 'X10-016', 'X10-017', 'X10-019', 'O20-011'],
    'MA17': ['Q06-002', 'Q07-005', 'O18-010', 'X10-027'],
    'MA18': ['X10-030', 'X10-032', 'X10-035', 'X10-038', 'X10-040'],
    'MA19': ['X07-010', 'X10-032', 'X10-033', 'O06-003'],
    'MA20': ['X10-034', 'X10-035', 'X10-036', 'O06-003', 'O06-013'],
    'MA21': ['X10-037', 'X10-033', 'Q05-009', 'Q03-011'],
    'MA22': ['X07-017', 'X10-038', 'X10-039', 'X10-044', 'Q11-005'],
    'MA23': ['X10-040', 'X10-044', 'X10-036'],
    'MA24': ['O22-001', 'O21-003', 'X06-031', 'X07-003', 'X07-011', 'X07-012', 'X07-014', 'X10-018', 'X10-019', 'X10-043', 'Q11-004'],
    'MA25': ['X10-045', 'Q11-006'],
    'DY01': ['X05-022', 'Q03-002'],
    'DY02': ['O21-001', 'O21-003'],
    'DY03': ['O04-017', 'X10-018'],
    'DY04': ['O02-017', 'O02-018', 'O21-001', 'X05-016', 'Q03-004'],
    'DY05': ['O02-015', 'Q03-004', 'X05-016'],
    'DY06': ['O20-009', 'O21-001'],
    'DY07': ['Q04-022', 'Q03-015'],
    'DY08': ['Q04-022'],
    'DY09': ['Q04-022', 'X05-016'],
    'DY10': ['O21-012', 'X05-024', 'X05-020'],
    'DY11': ['O21-012', 'Q04-022', 'X05-022'],
    'DY12': ['Q04-022', 'X05-014'],
    'DY13': ['Q04-022'],
    'DY14': ['O21-012', 'Q04-022', 'Q08-003'],
    'DY15': ['O10-014', 'X05-017', 'Q04-022'],
    'DY16': ['Q10-001', 'X10-016', 'X10-017', 'X10-018', 'X10-019', 'X06-031', 'X07-003', 'X07-012', 'O20-011'],
    'DY17': ['O21-012', 'Q04-022', 'X05-014'],
    'DY18': ['O21-010', 'X05-014', 'X05-024'],
    'DY19': ['O21-007', 'Q04-022'],
    'DY20': ['O04-018', 'O15-003', 'Q08-008', 'Q08-009', 'Q04-022', 'X05-023'],
    'DY21': ['O10-015', 'O02-015', 'O02-017', 'X05-016', 'Q04-022'],
    'DY22': ['O21-011', 'X05-014'],
    'OS01': ['O06-011', 'Q03-011', 'Q03-015', 'Q04-002', 'X09-007'],
    'OS02': ['Q04-002', 'Q05-008'],
    'OS03': ['X03-001', 'X03-002', 'X03-003', 'Q05-008'],
    'OS04': ['X09-007', 'X09-008', 'Q08-010'],
    'OS05': ['Q03-009', 'X03-009', 'Q04-003'],
    'OS06': ['Q03-009', 'Q03-011', 'X03-009', 'X09-009'],
    'OS07': ['X03-008', 'X03-009', 'Q03-009', 'O04-003'],
    'OS08': ['Q03-002'],
    'OS09': ['O15-003', 'O19-006', 'O19-011', 'O19-013', 'O21-006', 'X03-004', 'X09-009'],
    'OS10': ['O20-001'],
    'OS11': ['X10-002', 'X10-009', 'X10-017', 'O19-013'],
    'OS12': ['Q03-011', 'Q05-009', 'X09-009'],
    'OS13': ['Q03-011', 'X09-010'],
    'OS14': ['X09-011', 'X09-012', 'X09-013'],
    'OS15': ['X09-014', 'X03-005'],
    'OS16': ['X09-010', 'X09-013', 'X09-014', 'X09-015', 'X09-016', 'X09-017', 'O19-013'],
    'OS17': ['O20-004', 'X09-006', 'X03-005', 'X03-006', 'Q03-015'],
    'OS18': ['X03-010', 'O19-004'],
    'OS19': ['X10-009', 'X10-010', 'X09-008', 'X09-013', 'X09-014', 'X09-006'],
    'OS20': ['O22-009', 'Q10-001', 'X10-001', 'X10-002', 'X10-005', 'X10-006', 'X10-007', 'X10-009', 'X10-016', 'X10-017'],
    'OS21': ['O20-002', 'Q04-002', 'Q03-009', 'O05-001'],
    'NQ01': ['O20-001', 'X03-007', 'Q05-008'],
    'NQ02': ['Q04-003', 'O19-013'],
    'NQ03': ['Q03-015', 'Q08-010', 'O20-001'],
    'NQ04': ['Q04-003', 'O20-003'],
    'NQ05': ['Q04-006', 'Q03-009'],
    'NQ06': ['O19-005', 'O19-013', 'O20-005', 'Q04-004', 'Q03-009', 'X03-009'],
    'NQ07': ['Q04-006', 'O20-005', 'X03-008'],
    'NQ08': ['O19-004'],
    'NQ09': ['O19-010', 'Q04-005'],
    'NQ10': ['Q03-009', 'O20-005', 'O20-007'],
    'NQ11': ['O04-014', 'O19-006', 'Q04-005', 'X03-004'],
    'NQ12': ['O19-011', 'X03-004'],
    'NQ13': ['O20-003', 'X03-004', 'X09-017'],
    'NQ14': ['O19-022', 'Q04-005'],
    'NQ15': ['O19-023', 'Q04-004', 'Q04-005', 'Q03-009'],
    'NQ16': ['O08-016', 'O19-005', 'Q04-009'],
    'NQ17': ['O16-006', 'Q04-006'],
    'NQ18': ['Q04-008'],
    'NQ19': ['O19-001'],
    'NQ20': ['O19-021'],
    'NQ21': ['X03-006'],
    'NQ22': ['O19-020', 'X03-005'],
    'NQ23': ['O19-015'],
    'NQ24': ['O19-022'],
    'AM01': ['O12-006', 'Q10-002'],
    'AM02': ['Q04-004', 'O10-005'],
    'AM03': ['O17-008', 'Q01-009'],
    'AM04': ['Q04-006'],
    'AM05': ['O17-009', 'Q01-010', 'Q04-008'],
    'AM06': ['Q06-003', 'X06-011'],
    'AM07': ['Q06-004'],
    'AM08': ['Q06-006', 'O11-004'],
    'AM09': ['Q06-008', 'Q06-009', 'O17-012'],
    'AM10': ['O22-006', 'Q01-015', 'Q06-001', 'Q07-003', 'X10-028'],
    'AM11': ['Q06-003', 'X06-011', 'X05-012', 'Q10-003'],
    'AM12': ['Q06-004', 'X06-015'],
    'AM13': ['Q06-006', 'Q06-005', 'O13-012'],
    'AM14': ['O18-002', 'O11-007', 'X05-012'],
    'AM15': ['O22-006', 'X10-028', 'Q07-003'],
    'AM16': ['Q06-002', 'Q01-015', 'X10-027', 'Q07-005'],
    'AM17': ['O13-006', 'Q06-003'],
    'MD01': ['X01-002', 'X01-005', 'X02-004', 'Q05-006'],
    'MD02': ['Q01-014', 'X06-015'],
    'MD03': ['O11-004', 'Q01-014'],
    'MD04': ['Q01-011'],
    'MD05': ['Q06-012', 'X06-015'],
    'MD06': ['Q01-013', 'Q06-012'],
    'MD07': ['Q01-008', 'Q04-008', 'Q08-016'],
    'MD08': ['O10-005', 'Q01-009', 'O18-003', 'Q04-004', 'O15-008'],
    'MD09': ['Q01-010', 'O10-004', 'Q04-008', 'O18-005'],
    'MD10': ['O10-003', 'X08-036', 'Q04-006'],
    'MD11': ['Q04-010', 'Q06-003', 'O18-005', 'O18-006', 'X06-011'],
    'MD12': ['Q01-006', 'Q06-009', 'Q07-006', 'X08-009'],
    'MD13': ['Q01-012', 'Q06-012', 'Q07-006', 'X02-002'],
    'MD14': ['Q01-013', 'Q06-011'],
    'MD15': ['Q01-011', 'O17-012'],
    'MD16': ['X08-041', 'Q04-010', 'O17-002'],
    'MD17': ['X08-042', 'Q04-010'],
    'MD18': ['Q06-012'],
    'MD19': ['Q01-012', 'Q06-010', 'Q07-006', 'O16-002', 'Q03-007'],
    'MD20': ['Q01-012', 'X06-031', 'O12-011'],
    'MD21': ['Q08-009', 'Q04-006'],
    'MD22': ['Q06-011', 'O17-004'],
    'DC01': ['Q03-007', 'Q04-001', 'X05-020', 'X01-003'],
    'DC02': ['Q03-008', 'X08-006', 'X01-001', 'Q05-007'],
    'DC03': ['O03-007', 'O12-008'],
    'DC04': ['O15-006', 'X01-007'],
    'DC05': ['O08-005', 'X08-008'],
    'DC06': ['Q03-014'],
    'DC07': ['O02-017', 'O15-015', 'X04-001', 'X01-006'],
    'DC08': ['X04-001', 'X05-014'],
    'DC09': ['X04-001', 'X05-005'],
    'DC10': ['X04-002'],
    'DC11': ['X04-005', 'Q05-011'],
    'DC12': ['X04-003', 'X01-005', 'Q05-003'],
    'DC13': ['X04-007', 'X05-012', 'X05-013', 'X05-028'],
    'DC14': ['X04-006', 'X04-008', 'X04-009', 'X05-011', 'X05-014', 'X05-020'],
    'DC15': ['X04-001', 'X05-016'],
    'DC16': ['Q03-007', 'Q08-015'],
    'DC17': ['X04-004', 'O22-005', 'Q05-010', 'X04-006'],
    'DC18': ['X04-007'],
    'DC19': ['X04-005', 'O22-004', 'Q05-011'],
    'ST01': ['Q05-006', 'X05-006'],
    'ST02': ['X01-005'],
    'ST03': ['O19-011', 'X03-004', 'X05-022'],
    'ST04': ['O04-018', 'Q01-006', 'X01-007'],
    'ST05': ['O17-001', 'Q05-006', 'X01-001', 'X01-007'],
    'ST06': ['O17-007', 'Q01-008', 'X08-010', 'Q04-002'],
    'ST07': ['X02-004', 'X05-023'],
    'ST08': ['Q04-004'],
    'ST09': ['O04-013', 'Q04-003'],
    'ST10': ['Q04-003'],
    'ST11': ['O04-013', 'Q04-005'],
    'ST12': ['O04-018', 'Q04-005'],
    'ST13': ['O03-004', 'Q01-007', 'Q03-014', 'Q05-007', 'X02-004'],
    'ST14': ['X09-038', 'Q05-006'],
    'ST15': ['O02-014', 'X01-002', 'X01-003', 'X01-004', 'X01-005'],
    'ST16': ['O02-021', 'O22-008', 'Q05-004', 'Q05-005', 'X10-011'],
    'ST17': ['O03-009', 'Q03-014', 'Q05-005', 'Q05-007', 'X05-028'],
    'ST18': ['Q03-008'],
    'ST19': ['Q04-004'],
    'ST21': ['Q01-006', 'Q03-008', 'X02-004', 'X08-006', 'X08-008'],
    'ST22': ['O17-004', 'O17-012', 'Q01-011', 'Q06-009', 'Q07-006', 'X08-009'],
    'ST23': ['O17-004', 'Q01-011', 'X01-005'],
    'DG02': ['O01-010'],
    'DG04': ['X05-025'],
    'DG05': ['O15-005', 'O15-007', 'Q05-006'],
    'DG07': ['O01-016', 'X05-018'],
    'DG09': ['X05-014', 'O12-009'],
    'DG10': ['X05-011'],
    'DG11': ['O10-008', 'O12-008', 'X05-011', 'X10-015'],
    'DG12': ['O13-003', 'Q05-003'],
    'DG13': ['X10-013', 'X10-014', 'O22-008'],
    'DG14': ['O09-004', 'X05-018'],
    'DG15': ['O15-005', 'O15-007', 'Q05-006', 'Q03-008'],
    'DG16': ['X05-010', 'X05-025'],
    'DG17': ['O12-008', 'O12-009', 'X10-015'],
    'Z01': ['O08-002'],
    'Z13': ['O08-002', 'Q04-002'],
    'Z14': ['Q05-003'],
    'Z05': ['Q05-003'],
    'Z08': ['O15-015'],
    'Z09': ['O15-007', 'Q05-006'],
    'Z10': ['Q05-006'],
    'Z19': ['Q06-009', 'Q07-005'],
    'Z11': ['Q08-028', 'Q01-010', 'Q01-009', 'O18-002', 'Q04-004'],
    'Z12': ['Q06-005', 'Q07-005', 'X10-029'],
    'Z17': ['Q06-005', 'X10-029'],
    'Z18': ['Q06-006', 'Q06-008', 'O18-008', 'O18-009'],
    'Z20': ['Q06-002', 'Q01-015', 'X10-027', 'O18-010'],
    'U02': ['Q04-005'],
    'U04': ['X08-005'],
    'U06': ['O04-013', 'O18-002', 'O18-003', 'Q04-004', 'Q10-002'],
    'U07': ['O22-008', 'Q05-005', 'X10-011', 'X10-013', 'X10-014', 'X10-006'],
    'U08': ['Q03-003', 'Q04-003', 'X08-003'],
    'U09': ['Q04-004', 'X08-004'],
    'U10': ['Q04-002', 'Q05-002'],
    'U11': ['Q03-006', 'X06-031'],
    'U12': ['Q07-002', 'X10-001'],
    'U13': ['Q07-004', 'X08-002'],
    'U14': ['Q05-002'],
    'U15': ['Q05-002'],
    'U16': ['X07-001', 'X07-002', 'Q04-002'],
    'U18': ['Q05-002'],
    'U19': ['O22-008', 'Q10-001', 'X10-006', 'X10-012', 'X10-016', 'X10-017'],
    'U20': ['X06-031', 'X07-002', 'X07-003', 'X07-011', 'X07-014', 'X10-019'],
    'U21': ['Q10-003', 'X10-008'],
    'W01': ['X08-025'],
    'W18': ['Q04-003', 'Q04-010', 'Q04-011', 'Q04-012', 'Q04-015', 'Q04-019', 'X08-053', 'X08-054', 'X08-055', 'X08-056', 'X08-058', 'X08-059', 'X08-060', 'X08-061', 'X08-062'],
    'W13': ['Q04-005', 'X08-057'],
    'W03': ['Q04-008', 'X08-063'],
    'W06': ['O05-018', 'O15-007'],
    'W14': ['O05-009', 'Q04-003'],
    'W08': ['O01-014'],
    'W15': ['X08-051'],
    'W11': ['Q08-027', 'X02-001', 'X06-013'],
    'W12': ['Q08-034'],
    'W17': ['O18-008', 'Q06-006', 'Q06-007', 'X06-019'],
    'Y02': ['Q01-008'],
    'Y04': ['Q01-010'],
    'Y05': ['Q01-009','Q03-003'],
    'Y06': ['O11-002'],
    'Y08': ['O01-016'],
    'Y11': ['O12-008','Q03-003','X08-003'],
    'Y17': ['O11-003','O11-004','X08-063','Q04-008'],
    'Y18': ['Q05-002'],
    'Y19': ['O12-009','X08-004','Q04-004'],
    'Y22': ['Q01-014'],
    'Y24': ['X08-036'],
    'Y26': ['X08-037'],
    'Y28': ['X08-040'],
    'V03': ['O04-005'],
    'V04': ['O10-002'],
    'V06': ['O04-013','O15-007','Q05-006'],
    'N01': ['Q02-004'],
    'N02': ['Q02-004'],
    'N03': ['Q04-004','Q08-013'],
    'N04': ['Q02-005'],
    'N05': ['Q02-005','Q04-004','Q08-002'],
    'N07': ['Q02-006'],
    'N08': ['Q02-006'],
    'N09': ['Q02-008'],
    'N10': ['Q02-008','Q04-010','X08-041'],
    'N11': ['Q02-007','Q04-008','Q04-010','X08-038','X08-040','X08-042'],
    'N12': ['Q04-008'],
    'N13': ['Q04-014','X08-049'],
    'N16': ['Q02-009','Q04-009','X08-045'],
    'N27': ['Q02-010','Q04-010','X08-044'],
    'N17': ['Q08-002'],
    'N25': ['Q08-018'],
    'J07': ['Q04-008'],
    'J08': ['X08-022','X09-025','X09-027','Q08-033'],
    'I03': ['X10-034'],
    'I07': ['Q08-005'],
    'I10': ['X10-035'],
    'I11': ['Q03-015','X03-005'],
    'I12': ['Q08-005'],
    'I13': ['Q03-012','X10-035','X10-036'],
    'I14': ['Q08-005','X10-010'],
    'G07': ['X08-002'],
    'G08': ['X08-001','Q03-005'],
    'G10': ['Q02-002','X08-021'],
    'G11': ['Q02-003'],
    'G12': ['Q08-006','Q08-007','X09-028'],
    'G15': ['X08-026'],
    'G17': ['X08-022'],
    'L18': ['Q01-006','Q08-009'],
    'L19': ['Q08-001'],
    'L20': ['Q08-002'],
    'L22': ['Q01-012','Q08-008','Q08-009'],
    'P07': ['O02-002'],
    'D03': ['Q01-007'],
    'D04': ['Q01-007', 'X08-016'],
    'D06': ['Q03-014'],
    'D07': ['Q03-014'],
    'D09': ['Q03-014'],
}
def check_floor(key, part, values):
    header = '| Example | MSC2020 | Convention | Placement or qualification |\n|---|---|---|---|\n'
    if part.count(header) != 1:
        raise ValueError((key, 'missing or repeated example table'))
    rows = part.split(header)[1].split('\n\n', 1)[0].splitlines()
    assigned = []
    for line in rows:
        fields = [cell.strip() for cell in line.strip('|').split('|')]
        if len(fields) != 4 or not all(fields):
            raise ValueError((key, line))
        tags = fields[1].split()
        if len(tags) != len(set(tags)) or not set(tags) <= codes:
            raise ValueError((key, tags))
        if (fields[2] == 'Unassigned') != (key == 'FL20'):
            raise ValueError((key, 'unexpected placement status'))
        for ref in fields[2].split():
            if ref.startswith('ZD') and ref not in models:
                raise ValueError((key, ref))
        assigned.extend(tags)
    if list(dict.fromkeys(assigned)) != values:
        raise ValueError((key, 'example codes disagree with heading', assigned))


model_keys = set()
model_titles = {}
registers = {'O': 'OBJECTS', 'Q': 'CLASSIFIERS', 'X': 'SUPPLEMENTAL'}
paths = [path for prefix in registers.values()
         for path in sorted(docs.glob(f'{prefix}_[0-9][0-9]_*.md'))]
for path in paths:
    sections = path.read_text().split('\n## ')[1:]
    if not sections:
        raise ValueError((path, 'no model sections'))
    for part in sections:
        match = re.match(r'([A-Z]+\d{2})\n\n\*\*(.+?)\*\* · ([OQX][0-9]{2}-\d{3}) · MSC2020 (.+)\n', part)
        if not match:
            raise ValueError((path, part[:80]))
        key, title, row, tags = match.groups()
        if (key in records or models.get(key) != row or model_titles.get(row, title) != title
                or not path.name.startswith(f'{registers[row[0]]}_{row[1:3]}_')):
            raise ValueError((key, row, 'duplicate or mismatched model'))
        values = tags.split()
        if len(set(values)) != len(values) or not set(values) <= codes:
            raise ValueError((key, tags, set(values) - codes))
        check_fields(key, part)
        if row.startswith('X'):
            evidence = re.findall(r'^\*\*Evidence\.\*\* (.+)$', part, re.M)
            if len(evidence) != 1 or not re.match(re.escape(supplemental[key][1]) + r'\. \S', evidence[0]):
                raise ValueError((key, 'missing or inconsistent supplemental evidence'))
        if row.startswith('Q11-'):
            evidence = re.findall(r'^\*\*Evidence\.\*\* (.+)$', part, re.M)
            if len(evidence) != 1 or not re.match(re.escape(absolute_components[key][1]) + r'\. \S', evidence[0]):
                raise ValueError((key, 'missing or inconsistent absolute candidate evidence'))
        if row.startswith('Q10-'):
            spectra = re.findall(r'^\*\*Spectrum\.\*\* (.+)$', part, re.M)
            if len(spectra) != 1 or not re.match(re.escape(spectral_models[key][1]) + r'\. \S', spectra[0]):
                raise ValueError((key, 'missing or inconsistent spectral comparison'))
        if row.startswith('Q09-'):
            criteria = re.findall(r'^\*\*Criterion\.\*\* (.+)$', part, re.M)
            if len(criteria) != 1 or not re.match(re.escape(factors[key][1]) + r'\. \S', criteria[0]):
                raise ValueError((key, 'missing or inconsistent factor criterion'))
        if row.startswith('Q08-'):
            scopes = re.findall(r'^\*\*Scope\.\*\* (.+)$', part, re.M)
            if len(scopes) != 1 or not re.match(re.escape(physics[key][1]) + r'\. \S', scopes[0]):
                raise ValueError((key, 'missing or inconsistent physics scope'))
        if row.startswith('Q07-'):
            bridges = re.findall(r'^\*\*Bridge\.\*\* (.+)$', part, re.M)
            if len(bridges) != 1 or not re.match(re.escape(incarnations[key][1]) + r'\. \S', bridges[0]):
                raise ValueError((key, 'missing or inconsistent incarnation bridge status'))
        if row.startswith('Q06-'):
            statuses = re.findall(r'^\*\*Comparison\.\*\* (Construction|Theorem|Proposal)\. \S', part, re.M)
            if len(statuses) != 1 or (statuses[0] == 'Proposal') != (row == 'Q06-021'):
                raise ValueError((key, 'missing or inconsistent Langlands comparison status'))
        if row.startswith('Q05-') and not re.search(r'^\*\*Probe\.\*\* \S', part, re.M):
            raise ValueError((key, 'missing probe or comparison rule'))
        if row.startswith('Q04-'):
            check_floor(key, part, values)
        if row.startswith(('Q03-', 'Q04-')) and not re.search(r'^\*\*Placement\.\*\* \S', part, re.M):
            raise ValueError((key, 'missing dimension placement rule'))
        if row.startswith('Q02-') and not re.search(r'^\*\*Condition\.\*\* \S', part, re.M):
            raise ValueError((key, 'missing differential condition assessment'))
        if row.startswith(('Q', 'X')) and not re.search(r'^\*\*Loss\.\*\* \S', part, re.M):
            raise ValueError((key, 'missing information-loss assessment'))
        if not re.search(r'^\*\*Check\.\*\* \S', part, re.M):
            raise ValueError((key, 'missing example'))
        parents = re.findall(r'\[(T\d+)\]\(([^)]+)\)', part)
        if not parents:
            raise ValueError((key, 'missing family'))
        for parent, target in parents:
            if parent not in family_names or not links[parent][0].startswith(f'[{parent}]({target}) '):
                raise ValueError((key, parent, target))
        records.add(key)
        model_keys.add(key)
        model_titles[row] = title
        used.update(values)
        assignments += len(values)
        for target_row in [row, *additional_rows.get(key, [])]:
            links[target_row].append(f'[{key}]({path.name}#{key.lower()}) {tags}')

        for target_row, code in floor_links.get(key, {}).items():
            if code not in values:
                raise ValueError((key, target_row, 'unrelated floor code'))
            links[target_row].append(f'[{key}]({path.name}#{key.lower()}) {code}')

if model_keys != models.keys():
    raise ValueError(('missing models', models.keys() - model_keys))

seen = set()
for line in ledger.splitlines():
    if not re.match(r'^\| [TOQX]\d', line):
        continue
    row = line.split('|')[1].strip()
    if row in seen:
        raise ValueError(row)
    if row in family_names and line.split('|')[2].strip().split(' — ')[0] != family_names[row]:
        raise ValueError((row, 'family title mismatch'))
    if row in model_titles and line.split('|')[2].strip() != model_titles[row]:
        raise ValueError((row, 'model title mismatch'))
    seen.add(row)
    if row in links:
        expected = '🔍 ' + ' · '.join(links[row])
        if line.split('|')[-3].strip() != expected:
            raise ValueError((row, expected))
    else:
        raise ValueError(('unlinked intake row', row))
if links.keys() - seen or len(seen) < 795:
    raise ValueError((links.keys() - seen, len(seen)))
print(f'{len(records)} records, {assignments} assignments, {len(used)} distinct MSC2020 codes')
print(f'{len(links)} of {len(seen)} intake rows linked, {len(seen)-len(links)} untouched')

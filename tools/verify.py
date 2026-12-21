"""Check the whole example-skills library.

Usage: python3 tools/verify.py [example-skills dir]
Exit status is non-zero if any check fails.
"""
import os, re, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import international

E = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'example-skills')
US = set('''ak al ar as az ca co ct dc de fl ga gu hi ia id il in ks ky la ma md me mi mn mo mp
            ms mt nc nd ne nh nj nm nv ny oh ok or pa pr ri sc sd tn tx ut va vi vt wa wi wv wy'''.split())
REQUIRED_DOCS = ['LICENSE.md', 'DISCLAIMER.md', 'BUILD-NOTES.md']
fails = []; warns = []

def fail(msg): fails.append(msg)

# Match opinion identifiers, including revisions and separately listed supplements.
# These are checks on navigation, not a claim that every record contains usable text.
HEADINGS = {
    'ct': r'CEAB (\d{4}-\d+) · ', 'ma': r'EC-COI-(\d{2}-\d+) · ',
    'mt': r'Montana AG (\d+-\d+) · ', 'nj': r'ACPE (\d+(?: Supplement)?) · ',
    'ca': r'CAL_(\d{4}-\d+)', 'dc': r'Opinion (\S+)',
    'hi': r'Formal Opinion No\. (.+)',
    'id': r'Formal Opinion (\d+)', 'in': r'Disciplinary Commission Opinion (#\S+)',
    'la': r'Opinion (\S+)', 'me': r'Opinion (#\d+)', 'mi': r'([A-Z]+-\d+)',
    'mn': r'Opinion No\. (\d+)', 'ne': r'Opinion (.+)',
    'nv': r'Document \d+: Opinion_(\d+)_(?!Summary\.pdf)',
    'ny': r'NYCLA Question (\d+) · ', 'or': r'OSB Formal Opinion (\d{4}-\d+)',
    'oh': r'Opinion (\S+)', 'ri': r'(General Informational Opinion No\. \d+)',
    'tn': r'Formal Ethics Opinion (.+)', 'tx': r'Opinion (\d+(?: Revised)?)',
    'wa': r'WSBA Advisory Op\. (\S+)',
}

# These editions keep the original Bar directory in opinions-index.md. Most
# supplemental texts belong to a different issuer. Do not compare their
# numbers to a private Bar series or count missing Bar numbers as opinions.
SEPARATE_SERIES = {
    'ak': ['2019-01', '2004-01'],
    'gu': ['20 Op. O.L.C. 326'],
    'ky': ['JE-98', 'JE-95'],
    'nh': ['Attorney General’s advice to Justice John Gage'],
    'nm': ['18-09', '18-02', '04-02'],
    'pa': ['Attorneys at Law'],
    'pr': ['Fiscals Not to Practice as Notaries', 'Notary—Moral Character',
           'Ethical Issues Raised by Assistant United States Attorneys’ Representation of Judges'],
    'sd': ['24-01'],
    'il': ['Cook County Board of Ethics'],
    'ar': ['Attorney General Opinion 89-E-19'],
    'co': ['2025-02', '2023-01', '2022-04'],
    'ks': ['Opinion 1997-15', 'Opinion 2001-03'],
    'ms': ['20-050-E', '23-027-E', '26-002-E'],
    'nd': ['95-L-154', '2001-L-37', '2002-L-10'],
    'ut': ['07-2', '96-1'],
    'wi': ['2017 ETH 01', '2010 GAB 01'],
}


def check_opinions(d, index, full):
    code = d[-2:]
    # Old U.S. snapshots may contain just the original Bar directory. An
    # explicit path to a current copy must still exercise all release checks.
    notes = Path(E, d, 'BUILD-NOTES.md')
    archived = (len(sys.argv) > 1 and notes.is_file()
                and 'Status: Complete by category' not in notes.read_text(encoding='utf-8'))
    # These four packages each include one role-specific advisory. Require
    # its identifier and issuer in both files, plus the applicable reuse notice.
    scoped = {
        'as': ('2014-008', 'www.lsc.gov', '## CONCLUSION'),
        'mp': ('2013-007', 'www.lsc.gov', '## 2013-007 ·'),
        'vi': ('77-31', 'www.justice.gov', '### Printed page 124'),
        'wy': ('2017-003', 'www.lsc.gov', '## AO-2017-003 ·'),
    }
    if code in scoped:
        label, issuer, marker = scoped[code]
        if archived and '## Coverage reconciliation' not in notes.read_text(encoding='utf-8'):
            return
        if marker not in full or any(label not in doc or issuer not in doc for doc in (index, full)):
            fail(f'{d}: check the indexed {label} source and opinion text')
        if issuer == 'www.lsc.gov':
            for doc in (full, Path(E, d, 'LICENSE.md').read_text(encoding='utf-8')):
                if ('creativecommons.org/licenses/by-sa/4.0/' not in doc
                        or 'www.lsc.gov/terms-use' not in doc
                        or not any(s in doc for s in ('CC BY-SA 4.0', 'Attribution-ShareAlike 4.0'))):
                    fail(f'{d}: missing separate LSC reproduction terms')
        return
    if code == 'az':
        rows = re.findall(r'^\| (\d{2}-\d{2}) \| \d{4} \|$', index, re.M)
        headers = re.findall(r'^## (.+)$', full, re.M)
        if len(rows) != 297 or len(set(rows)) != len(rows) or '**Index only.**' not in index:
            fail(f'{d}: expected 297 distinct historical State Bar identifiers')
        if archived and '**Index only.**' in full and not headers:
            return  # Archived index before the Attorney General supplement.
        if headers != ['County attorney advice · June 17, 1920'] or 'Yuma County.' not in full:
            fail(f'{d}: expected only the historical county attorney letter')
        return
    if code in SEPARATE_SERIES:
        if archived and not re.search(r'^## ', full, re.M):
            return  # An archived directory may predate the public series.
        labels = [h.split(' · ')[0] for h in re.findall(r'^## (.+)$', full, re.M)
                  if h != 'Opinion index']
        if labels != SEPARATE_SERIES[code]:
            fail(f'{d}: reconcile supplemental opinion headings {labels[:10]}')
        if code in {'ak', 'co', 'nd', 'nm', 'sd', 'ut'}:
            links = re.findall(r'^- \[([^\]]+) · [^\]]+\]\((https://[^)]+)\)', full, re.M)
            sources = re.findall(r'^\[Original publication\]\((https://[^)]+)\)', full, re.M)
            if links != list(zip(labels, sources)) or len(sources) != len(labels):
                fail(f'{d}: supplemental directory and original publication links differ')
        return
    if code == 'mo':
        headers = re.findall(r'^## Formal Opinion (\d+)$', full, re.M)
        if archived and not headers and '## Public authority supplement' not in index:
            return
        rows = re.findall(r'^\| (\d+) \| \[Issuer\]\((https://[^)]+)\)', index, re.M)
        sources = re.findall(r'^\[Committee publication\]\((https://[^)]+)\)', full, re.M)
        if (len(rows) != 13 or len(dict(rows)) != 13 or headers != ['115', *map(str, range(122, 129))]
                or sources != [dict(rows).get(number) for number in headers]):
            fail(f'{d}: selected Committee opinions do not match the issuer directory')
        return
    if code == 'nc':
        rows = re.findall(r'^\| \[(\d{4} FEO \d+)\]', index, re.M)
        headers = re.findall(r'^## (\d{4} FEO \d+)$', full, re.M)
        if not rows or len(set(rows)) != len(rows) or rows != headers:
            fail(f'{d}: North Carolina adopted opinion identifiers do not match')
        return
    # LEO numbers can recur after vacatur or revision. Match dated actions.
    if code == 'va':
        rows = re.findall(r'^\| (\d+) \| ([^|]+) \| [^|]+ \| Order text \|', index, re.M)
        headers = re.findall(r'^## LEO (\d+) · (.+)$', full, re.M)
        if not rows or len(rows) != len(set(rows)) or rows != headers:
            fail(f'{d}: Virginia order identifiers and dates do not match')
        return
    if code == 'ga':
        rows = set(re.findall(r'^\| (\d+-\d+) \|', index, re.M))
        headers = re.findall(r'^## FAO (\d+-\d+) · ', full, re.M)
        if not headers or len(set(headers)) != len(headers) or not rows.issuperset(headers):
            fail(f'{d}: Georgia court appendix identifiers do not match the Handbook')
        return
    if code == 'wv':
        rows = re.findall(r'^\| (WV-\d+) \|', index, re.M)
        if not rows or rows != re.findall(r'^### (WV-\d+) — ', full, re.M):
            fail(f'{d}: West Virginia OCR keys do not match the scan list')
        return
    if code not in HEADINGS:
        if re.search(r'^## .*\d', full, re.M):
            warns.append(f'{d}: review opinion identifiers manually (unknown format)')
        return
    # Washington archives and the D.C. Bar directory follow the main list.
    table = index.split('## Archived records')[0].split('## 2. D.C. Bar')[0]
    rows = [line for line in table.splitlines() if line.startswith('| ')][1:]
    indexed = []
    deleted = []
    for row in rows:
        if code == 'hi' and re.match(r'^\| (35|39|49) \| Deleted\b', row) and row.endswith('| Deleted |'):
            deleted.append(row.split('|')[1].strip())
            continue
        if ((code == 'oh' and '**Text not on file:' in row)
                or (code == 'ne' and ('| Not on file:' in row or '| No file linked' in row))
                or (code == 'dc' and '| NO:' in row)):
            continue
        indexed.append(row.split('|')[1].strip(' *'))
    sections = re.findall(r'^## ' + HEADINGS[code], full, re.M)
    if code == 'hi':
        if sorted(deleted) != ['35', '39', '49']:
            fail(f'{d}: reconcile deleted Board numbers {deleted}')
        # No. 44 has a parenthetical title. Ignore continuation-page captions.
        captions = re.findall(r'^FORMAL OPINION NOS?\. (\d+(?: and \d+)?)(?: \(.*\))?$', full, re.M)
        if captions != sections:
            fail(f'{d}: Board PDF captions differ from numbered sections')
    if not sections or not indexed:
        fail(f'{d}: empty or unrecognized opinion table or headings')
    for label, numbers in [('index', indexed), ('headings', sections)]:
        duplicates = [k for k, n in Counter(numbers).items() if n > 1]
        if duplicates:
            fail(f'{d}: duplicate {label} identifiers {duplicates[:10]}')
    extra = set(sections) - set(indexed)
    missing = set(indexed) - set(sections)
    if extra:
        fail(f'{d}: missing index entries {sorted(extra)[:10]}')
    # Historical Arizona imports included only a selection from the index.
    if missing and code != 'az':
        fail(f'{d}: missing opinion sections {sorted(missing)[:10]}')

dirs = sorted(d for d in os.listdir(E) if d.startswith('ethics-check-') and os.path.isdir(os.path.join(E, d)))
profiles = {p.stem: p for p in international.PROFILES.glob('*.md')}
codes = {d.removeprefix('ethics-check-') for d in dirs}
# Keep checks on historical U.S.-only archives usable. A repository checkout
# must include every international guide and its dated publication records.
expected = US.copy()
if len(sys.argv) == 1 or codes - US:
    if not profiles:
        fail('Missing international profiles')
    expected.update(profiles)
    links = {url for p in profiles.values() for url in international.LINK.findall(p.read_text(encoding='utf-8'))}
    log = international.source_log()
    if links != log.keys():
        fail(f'International sources and access records differ: {sorted(links ^ log.keys())}')
if expected != codes:
    fail(f'Missing {sorted(expected - codes)}, unexpected {sorted(codes - expected)}')
skills = [d for d in dirs if os.path.exists(os.path.join(E, d, 'SKILL.md'))]
stubs = [d for d in dirs if d not in skills]

for d in stubs:
    if d.removeprefix('ethics-check-') in profiles:
        fail(f'{d}: expected an international guide')
    files = sorted(os.listdir(os.path.join(E, d)))
    if files != ['STATUS.md']: fail(f'{d}: a stub must contain only STATUS.md, found {files}')

for d in skills:
    p = os.path.join(E, d)
    if os.path.exists(os.path.join(p, 'STATUS.md')): fail(f'{d}: built skill still has STATUS.md')
    s = open(os.path.join(p, 'SKILL.md')).read()
    m = re.match(r'(?s)^---\n(.*?)\n---\n', s)
    if not m: fail(f'{d}: no YAML frontmatter'); continue
    fm = m.group(1)
    nm = re.search(r'^name:\s*(\S+)', fm, re.M)
    if not nm or nm.group(1) != d: fail(f'{d}: frontmatter name does not match folder')
    dm = re.search(r'(?s)^description:\s*>?\s*\n?(.*?)(?=^\w+:|\Z)', fm, re.M)
    desc = ' '.join(l.strip() for l in dm.group(1).strip().split('\n')) if dm else ''
    if not desc: fail(f'{d}: empty description')
    if len(desc) >= 1024: fail(f'{d}: description is {len(desc)} characters (limit 1024)')
    for f in REQUIRED_DOCS:
        if not os.path.exists(os.path.join(p, f)): fail(f'{d}: missing {f}')
    ref = os.path.join(p, 'references')
    if not os.path.isdir(ref): fail(f'{d}: no references/ folder'); continue
    for name in set(re.findall(r'`(?:references/)?([a-z0-9\-]+\.md)`', s)):
        if not os.path.exists(os.path.join(ref, name)): fail(f'{d}: SKILL.md mentions {name}, which is not in references/')
    for root, _, fs in os.walk(p):
        for f in fs:
            fp = os.path.join(root, f)
            if os.path.getsize(fp) > 50 * 1024 * 1024: fail(f'{fp}: over 50 MB')
            if f.endswith('.md') and f not in ('LICENSE.md',):
                t = open(fp, errors='replace').read()
                if f == 'SKILL.md' and re.search(r'<[A-Z][A-Z_\-]{2,}>', t):
                    fail(f'{fp}: unresolved <PLACEHOLDER> token')
                if f == 'SKILL.md' and re.search(r'\bTODO\b|\bSTUB\b', t): fail(f'{fp}: TODO/STUB marker')
    code = d.removeprefix('ethics-check-')
    if code in profiles:
        folder = Path(p)
        try:
            international.check_guide(folder, s)
            license_text = (Path(E) / 'LICENSE.md').read_text(encoding='utf-8')
            for name, content in international.render(profiles[code], license_text, international.load_bundle(folder)).items():
                if (folder / name).read_text(encoding='utf-8') != content:
                    fail(f'{d}: {name} differs from the source guide build')
        except (OSError, ValueError) as error:
            fail(f'{d}: {error}')
        continue
    required = ['opinions-index.md', 'opinions-full.md', 'disciplinary-procedure.md']
    if d == 'ethics-check-nv':
        required += ['nrpc.md', 'scr.md', 'privilege.md', 'remote-practice.md', 'resources.md']
    else:
        required += ['rpc.md', 'admission-discipline.md']
    for name in required:
        path = os.path.join(ref, name)
        if not os.path.isfile(path) or not Path(path).read_text(encoding='utf-8').strip():
            fail(f'{d}: missing or empty reference {name}')
    idx = os.path.join(ref, 'opinions-index.md'); full = os.path.join(ref, 'opinions-full.md')
    if os.path.exists(idx) and os.path.exists(full):
        check_opinions(d, Path(idx).read_text(), Path(full).read_text())

print(f'{len(dirs)} folders: {len(skills)} skills (including {len(codes & profiles.keys())} international guides), {len(stubs)} stubs')
for w in warns: print('WARN', w)
for f in fails: print('FAIL', f)
print('OK' if not fails else f'{len(fails)} failure(s)')
sys.exit(1 if fails else 0)

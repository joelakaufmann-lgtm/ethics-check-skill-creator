"""Build North Dakota reference files from saved North Dakota Court System rule pages.
Usage: python3 -I tools/build_nd.py <src dir> <out references dir>
<src dir> holds, for each rule set S in ndrprofconduct, ndrlawyerdiscipl, ndstdsimposinglawyersanctions, admissiontopracticer:
idx_S.html (https://www.ndcourts.gov/legal-resources/rules/S), list_S.txt (the rule links on that page, in page order)
and S/NNN_<slug>.html (one page per rule, numbered in list order). Also sband_ethics.html and nd/<topic>.html. See BUILD-NOTES."""
import re, sys, os, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://www.ndcourts.gov/legal-resources/rules/'

def flat(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()

def ruleset(s_):
    """Return [(slug, heading, effective-date line or '', body text)] in index order; checks pages against the index list."""
    want = [l.strip().split('/')[-1] for l in open(f'{src}/list_{s_}.txt') if l.strip()]
    rows = []
    for f in sorted(glob.glob(f'{src}/{s_}/[0-9][0-9][0-9]_*.html')):
        slug = os.path.basename(f)[4:-5]
        s = open(f, errors='replace').read()
        a = re.search(r'(?s)<article class="rule content-item">(.*?)</article>', s).group(1)
        h = flat(re.search(r'(?s)<h1>(.*?)</h1>', a).group(1))
        e = re.search(r'(?s)<h4>(.*?)</h4>', a)
        b = html_to_text(a[a.find('</header>') + 9:])
        rows.append((slug, h, flat(e.group(1)) if e else '', b))
    got = [r[0] for r in rows]
    assert got == want, (s_, sorted(set(want) ^ set(got)))
    return rows

def num(h):
    m = re.match(r'^(?:RULE|Rule|STANDARD|Standard)\s+(\d+(?:\.\d+)?)', h)
    return m.group(1) if m else None

def render(rows, marker):
    o, n = [], 0
    for slug, h, e, b in rows:
        k = num(h)
        if k: o.append(f'## {marker} {k}'); n += 1
        else: o.append('## ' + (re.sub(r"[A-Za-z']+", lambda m: m.group(0).capitalize(), h) if h.isupper() else h))
        o += ['', h, '']
        if e: o += [e, '']
        o += [b, '']
    return '\n'.join(o), n

def latest(rows):
    ds = []
    for _, _, e, _ in rows:
        m = re.search(r'(\d+)/(\d+)/(\d{4})', e)
        if m: ds.append((int(m.group(3)), int(m.group(1)), int(m.group(2))))
    y, m_, d = max(ds); return f'{m_}/{d}/{y}'

def head(title, status, s_, name, extra):
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): {status} -->

**Source:** North Dakota Court System (State of North Dakota Courts), "{name}", {BASE}{s_}, retrieved {RET}, one page per rule, by scripted download. The site prints an "Effective Date" on each rule page; it is kept on the line after each heading. Converted from the rule pages to plain text, one paragraph per block; `##` markers added at each page heading; site navigation removed. Nothing reworded.

{extra}

---

"""

# ---------- rpc.md
r = ruleset('ndrprofconduct')
body, n = render(r, 'Rule')
short = [h for _, h, _, b in r if len(b) < 200]
ncom = sum(1 for _, _, _, b in r if re.search(r'(?m)^Comment', b))
print('rpc pages', len(r), 'rules', n, 'latest', latest(r), 'short', short, 'with Comment', ncom)
open(f'{out}/rpc.md', 'w').write(head('North Dakota Rules of Professional Conduct',
    f'ON FILE in full: Preamble, Scope and {n} rules, with the comments and reference notes the court publishes on each rule page.',
    'ndrprofconduct', 'North Dakota Rules of Professional Conduct',
    f'The latest effective date printed on any page in this copy is {latest(r)}. Every page listed on the index page was fetched ({len(r)} pages) and each rule heading matched to it.') + body)

# ---------- disciplinary-procedure.md
d = ruleset('ndrlawyerdiscipl'); s = ruleset('ndstdsimposinglawyersanctions')
bd, nd_ = render(d, 'Rule'); bs, ns = render(s, 'Standard')
print('discipline rules', nd_, 'of', len(d), 'latest', latest(d), '| standards pages', len(s), 'numbered', ns, 'latest', latest(s), [h for _, h, _, _ in s])
open(f'{out}/disciplinary-procedure.md', 'w').write(head('North Dakota Rules for Lawyer Discipline and Standards for Imposing Lawyer Sanctions',
    f'ON FILE in full: Rules for Lawyer Discipline ({nd_} rules) and Standards for Imposing Lawyer Sanctions ({len(s)} pages).',
    'ndrlawyerdiscipl', 'North Dakota Rules for Lawyer Discipline',
    f'Part 2 is the "North Dakota Standards for Imposing Lawyer Sanctions", {BASE}ndstdsimposinglawyersanctions, fetched the same way. Latest effective dates printed in this copy: Rules for Lawyer Discipline, {latest(d)}; Standards, {latest(s)}.')
    + '# Part 1: North Dakota Rules for Lawyer Discipline\n\n' + bd + '\n---\n\n# Part 2: North Dakota Standards for Imposing Lawyer Sanctions\n\n' + bs)

# ---------- admission-discipline.md
a = ruleset('admissiontopracticer')
ba, na = render(a, 'Admission Rule')
print('admission rules', na, 'of', len(a), 'latest', latest(a))
open(f'{out}/admission-discipline.md', 'w').write(head('North Dakota Admission to Practice Rules',
    f'ON FILE in full ({na} rules).', 'admissiontopracticer', 'Admission to Practice Rules',
    f'The latest effective date printed on any page in this copy is {latest(a)}. The `##` markers read "Admission Rule N"; the prefix is this file\'s, not the source\'s. **Not on file:** the Rules on Limited Practice of Law by Law Students, continuing legal education rules, the Code of Judicial Conduct, North Dakota Century Code provisions on attorneys, and case law. The court\'s rules list is at https://www.ndcourts.gov/legal-resources/rules .') + ba)

# ---------- factual PDF locators under each SBAND topic heading
parts = ('client-lawyer-relationship', 'counselor', 'advocate', 'transactions-with-others',
         'law-firms-and-associations', 'public-service', 'information-about-legal-services',
         'maintaining-the-integrity-of-the-profession')
topics = open(f'{src}/sband_ethics.html').read()
root = 'https://www.sband.org/for-lawyers/legal-resources/'
rows = []
for i, part in enumerate(parts, 1):
    assert f'href="{part}"' in topics
    page = open(f'{src}/nd/{part}.html').read()
    rule = None
    start = len(rows)
    for m in re.finditer(r'<h3\b[^>]*>(.*?)</h3>|<a\b[^>]*href="([^"]*?\.pdf)"[^>]*>(.*?)</a>', page, re.S | re.I):
        if m[1]:
            h = re.match(r'Rule (\d+\.\d+)', flat(m[1]))
            rule = h[1] if h else None
        else:
            url, number = html.unescape(m[2]), flat(m[3])
            assert rule and rule.startswith(f'{i}.') and re.fullmatch(r'\d{2,4}-\d+', number)
            assert url.startswith('https://member.sband.org/resource/') and ' ' not in url
            rows.append((rule, number, url, part))
    assert len(rows) - start == page.count('.pdf"') > 0
assert len(rows) == 359 and len({row[2] for row in rows}) == 226
table = '\n'.join(f'| [{rule}]({root}{part}) | {number} | <{url}> |' for rule, number, url, part in rows)
open(f'{out}/opinions-index.md', 'w').write(f"""# North Dakota ethics opinions by publisher rule heading

<!-- MATERIALS STATUS (2026-12-16): INDEX ONLY. 359 references to 226 distinct PDF URLs. -->

**Source.** State Bar Association of North Dakota, [Ethics and Opinions]({root}ethics-and-opinions). Each rule number links to one of eight public subject pages read December 16, 2026. These factual locators omit the Association's summaries and opinion text. SBAND reserves rights and no license for republication was found.

**Verification.** Use the rule as a search key. Older headings may differ from the current rules, including Rule 1.18. A single document can be cross-listed. The labels 15-02 and 2015-02 even share one URL. Conversely, 15-04, 11-06, 13-01, 14-01 and 05-05 each appear with more than one URL. These counts measure links, not distinct opinions. Verify identifiers, dates, text, amendments and withdrawals in the original files. Links were extracted from the listings and have not all been opened. Absence here does not rule out an opinion.

| SBAND rule heading | Listed identifier | Publisher PDF link |
|---|---|---|
{table}
""")
open(f'{out}/opinions-full.md', 'w').write("""# North Dakota ethics opinions

<!-- MATERIALS STATUS (2026-12-16): NOT BUNDLED. -->

See `opinions-index.md` for links organized by SBAND rule heading. No opinion text or summary is included. Check the source before making any assertion about a particular opinion.
""")

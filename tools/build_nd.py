"""Build North Dakota reference files from saved North Dakota Court System rule pages.
Usage: python3 -I tools/build_nd.py <src dir> <out references dir>
<src dir> holds, for each rule set S in ndrprofconduct, ndrlawyerdiscipl, ndstdsimposinglawyersanctions, admissiontopracticer:
idx_S.html (https://www.ndcourts.gov/legal-resources/rules/S), list_S.txt (the rule links on that page, in page order)
and S/NNN_<slug>.html (one page per rule, numbered in list order). See BUILD-NOTES."""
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

# ---------- opinions: pointer files only
open(f'{out}/opinions-index.md', 'w').write(f"""# North Dakota Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The State Bar Association of North Dakota (SBAND) has an "Ethics and Opinions" page at https://www.sband.org/for-lawyers/legal-resources/ethics-and-opinions , arranged under headings that follow the parts of the rules (I. Client-Lawyer Relationship through VIII. Maintaining the Integrity of the Profession). On {RET} the page delivered its lists only through an interactive "See More" control, so no list of opinions could be read by direct download. The site carries the notice "Copyright 2026 SBAND. All rights reserved."; its Terms and Conditions page is a set of community rules and grants no right to reuse the association's own material. For both reasons nothing was bundled.

Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and where to look.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# North Dakota Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

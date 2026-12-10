"""Build New Mexico reference files (rules only; opinions are a pointer).
Usage: python3 -I tools/build_nm.py <src dir> <out references dir>
<src dir> holds rs16.pdf, rs15.pdf, rs17.pdf, rs17A.pdf, rs17B.pdf: the rule-set PDFs served by
NMOneSource.com at https://nmonesource.com/nmos/nmra/en/<item>/1/document.do (see BUILD-NOTES).

The PDFs are the "Current New Mexico Rules Annotated". This script keeps the rule text, the
committee commentary and the bracketed history notes, and leaves out every block headed
"ANNOTATIONS" (the Compilation Commission's compiler's notes and case notes)."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://nmonesource.com/nmos/nmra/en'
SETS = {  # set: (item id, title as printed on the NMOneSource list, PDF creation date read with pdfinfo)
    '16': ('5699', 'Rule Set 16 - Rules of Professional Conduct', 'July 7, 2026'),
    '15': ('5693', 'Rule Set 15 - Rules Governing Admission to the Bar', 'December 31, 2025'),
    '17': ('5705', 'Rule Set 17 - Rules Governing Discipline', 'November 18, 2024'),
    '17A': ('5723', 'Rule Set 17A - Rules Governing the Client Protection Fund', 'December 6, 2021'),
    '17B': ('5749', 'Rule Set 17B - Rules Governing the Unauthorized Practice of Law', 'December 5, 2019'),
}
def pdftext(p): return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout

def key(num):
    a, b = num.split('-'); b = b.split('.')
    return (int(re.sub(r'\D', '', b[0])), re.sub(r'\d', '', b[0]), int(b[1]) if len(b) > 1 else 0)

def convert(s):
    """Return (markdown body, [rule numbers], annotation blocks dropped, tail lines dropped)."""
    lines = clean_pdftext(pdftext(f'{src}/rs{s}.pdf')).split('\n')
    head = re.compile(r'^(%s-\d{3}[A-Z]?(?:\.\d+)?)\. \S' % re.escape(s))
    stop = re.compile(r'^(ARTICLE \d+[A-Z]?\s*$|Preamble — |Preface\s*$)')
    o, found, skipping, dropped, tail = [], [], False, 0, 0
    for i, l in enumerate(lines):
        if re.match(r'^Table Of Corresponding Rules\s*$', l):   # compiler's table after the last rule
            tail = len(lines) - i; break
        m = head.match(l)
        if m and found and key(m.group(1)) <= key(found[-1]):
            m = None                                             # a wrapped citation, not a heading
        if m or stop.match(l): skipping = False
        if re.fullmatch(r'\s*ANNOTATIONS\s*', l):
            skipping = True; dropped += 1; continue
        if skipping: continue
        if m:
            o += ['', f'## Rule {m.group(1)} NMRA', '']; found.append(m.group(1))
        elif re.match(r'^ARTICLE \d', l): o.append('')
        o.append(l)
    body = re.sub(r'\n{4,}', '\n\n\n', '\n'.join(o)).strip('\n') + '\n'
    return body, found, dropped, tail

def source(s):
    item, title, made = SETS[s]
    return f'New Mexico Compilation Commission, NMOneSource.com, "Current New Mexico Rules Annotated", "{title}", {BASE}/item/{item}/index.do (PDF at {BASE}/{item}/1/document.do; file created {made}), retrieved {RET}'

METHOD = ('Text extracted with `pdftotext -layout`. Kept: rule text, committee commentary and the bracketed history notes. '
          'Left out: every block headed "ANNOTATIONS" (compiler\'s notes and case annotations written by the Compilation Commission, '
          'whose site carries an all-rights-reserved notice){extra}. `## Rule` markers added. Nothing reworded.')

res = {s: convert(s) for s in SETS}
for s, (b, f, d, t) in res.items():
    wd = [n for n in f if re.search(r'^## Rule %s NMRA\n\n%s\. (Withdrawn|Reserved|Recompiled|Repealed)' % (re.escape(n), re.escape(n)), b, re.M)]
    print(f'set {s}: {len(f)} rule headings ({len(wd)} withdrawn/reserved/recompiled/repealed), {d} annotation blocks dropped, {t} tail lines dropped, first {f[0]}, last {f[-1]}')
    assert 'ANNOTATIONS' not in b and f == sorted(f, key=key) and len(set(f)) == len(f)

b, f, d, t = res['16']
open(f'{out}/rpc.md', 'w').write(f"""# New Mexico Rules of Professional Conduct (Rule Set 16 NMRA)

<!-- MATERIALS STATUS ({RET}): ON FILE: all {len(f)} rule headings of Rule Set 16 (16-100 to 16-805 NMRA, some marked Withdrawn), preamble, scope and committee commentary. NOT on file: the publisher's annotations. -->

**Source:** {source('16')}. {METHOD.format(extra='')} The collection gives no single edition date; each rule ends with its own history note naming the Supreme Court order and effective date. Rules are cited in the form printed in the text, for example "Rule 16-107 NMRA".

Because the annotations are left out, a heading such as "16-202. Withdrawn." appears here without the compiler's note that explains the withdrawal; read the official page for that note.

---

""" + b)

b15, f15, _, _ = res['15']; ba, fa, _, _ = res['17A']; bb, fb, _, _ = res['17B']
open(f'{out}/admission-discipline.md', 'w').write(f"""# New Mexico Admission, Client Protection Fund and Unauthorized Practice Rules (Rule Sets 15, 17A and 17B NMRA)

<!-- MATERIALS STATUS ({RET}): ON FILE: Rule Set 15 ({len(f15)} rule headings), Rule Set 17A ({len(fa)}), Rule Set 17B ({len(fb)}). NOT on file: the publisher's annotations; Rule Sets 18 (continuing legal education), 19, 20 and 24; statutes. -->

**Sources:** (1) {source('15')}. (2) {source('17A')}. (3) {source('17B')}. {METHOD.format(extra='')}

Trust-account and registration rules are in Rule Set 17 (see `disciplinary-procedure.md`), not here.

---

# Part 1. Rule Set 15 - Rules Governing Admission to the Bar

""" + b15 + """
---

# Part 2. Rule Set 17A - Rules Governing the Client Protection Fund

""" + ba + """
---

# Part 3. Rule Set 17B - Rules Governing the Unauthorized Practice of Law

""" + bb)

b, f, d, t = res['17']
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# New Mexico Rules Governing Discipline (Rule Set 17 NMRA)

<!-- MATERIALS STATUS ({RET}): ON FILE: all {len(f)} rule headings of Rule Set 17 (17-101 to {f[-1]} NMRA) with the preface. NOT on file: the publisher's annotations and its "Table Of Corresponding Rules". -->

**Source:** {source('17')}. {METHOD.format(extra=', and the "Table Of Corresponding Rules" printed after the last rule')}

---

""" + b)

open(f'{out}/opinions-index.md', 'w').write(f"""# New Mexico Ethics Advisory Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics advisory opinion is listed or reproduced here. The State Bar of New Mexico links an "Ethics Advisory Committee" and its "Ethics Advisory Opinions" page from its home page: https://www.sbnm.org/Leadership/Committees/Ethics-Advisory-Committee/Ethics-Advisory-Opinions . On {RET} that page linked about 275 PDF files; they were not downloaded, listed or read.

Why a pointer only: the opinions are written by a State Bar committee, the site's footer reads "Copyright © 2026 by State Bar of New Mexico", and the site's "Terms Of Use" page (https://www.sbnm.org/Terms) returned no terms text to a plain request, so the reuse terms could not be read. The site's robots file does not block the opinion pages.

Do not state the number, date or holding of any New Mexico ethics opinion from memory. Tell the user that an advisory opinion may exist and must be read at the source. Advisory opinions are not rules of the Supreme Court; the bundled rules control.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# New Mexico Ethics Advisory Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is bundled. See `opinions-index.md` for where to look. Do not use this file as authority.
""")

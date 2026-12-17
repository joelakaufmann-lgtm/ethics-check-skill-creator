"""Build Alabama reference files from the Alabama Judicial System's per-rule PDFs.
Usage: python3 -I tools/build_al.py <src dir> <out references dir>
<src dir> holds the three index pages saved from https://judicial.alabama.gov/library/ (RulesBarConduct.html,
RulesBarDisProc.html, RulesBarAdmission.html), a pdf/ folder with every PDF those pages link under
/docs/library/rules/, and ops_1.html ... ops_8.html, the Alabama State Bar formal-opinions list pages (see BUILD-NOTES)."""
import re, sys, os, subprocess, html, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://judicial.alabama.gov'
def pdftext(p): return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout

def manifest(page):
    """(file name, label) for each rule PDF linked from an index page, in page order. Labels are the link text."""
    s = open(f'{src}/{page}.html', errors='replace').read()
    L = []
    for k, t in re.findall(r'<a[^>]*href="/docs/library/rules/([^"]*\.pdf)"[^>]*>(.*?)</a>', s, re.S):
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()
        k = html.unescape(k)
        if L and L[-1][0] == k: L[-1][1] += ' ' + t
        else: L.append([k, t])
    return L

def marker(label):
    m = re.match(r'^(Rule [\dIVX]+(?:\.\d+)?(?:\([A-Z]\))?)\.? ', label + ' ')
    if m: return m.group(1)
    m = re.match(r'^(Appendix [A-Z])\. ', label)
    if m: return m.group(1)
    if label.upper() == 'PREAMBLE': return 'Preamble'
    return label.rstrip('.')

def build(page):
    o, marks, missing = [], [], []
    for k, label in manifest(page):
        t = clean_pdftext(pdftext(f'{src}/pdf/{k}'))
        if len(t.strip()) < 50: missing.append(k)
        mk = marker(label)
        m = re.match(r'^Rule (.+)$', mk)
        if m:   # the PDF's own heading must carry the same rule number as the index label
            assert re.search(r'(?m)^\s*Rule ' + re.escape(m.group(1)) + r'\.?\s*$', t), (k, mk)
        marks.append(mk)
        o += ['', f'## {mk}', '', t.rstrip('\n'), '']
    assert not missing, missing
    assert len(set(marks)) == len(marks), 'duplicate marker'
    return '\n'.join(o), marks

def head(title, status, page, body):
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): {status} -->

**Source:** Alabama Judicial System, Supreme Court and State Law Library, "Rules of Court", {BASE}/library/{page}, retrieved {RET}. The page links one PDF per rule under {BASE}/docs/library/rules/ ; each was downloaded and its embedded text extracted with `pdftotext -layout`. The source carries no single edition date: each rule prints its own adoption and amendment notes in brackets, and those notes are kept. Each PDF's own title lines are kept; `##` markers added, in the order of the index page. Nothing reworded.

{body}

---
"""

# ---------- rpc.md
t, marks = build('RulesBarConduct')
rules = [m for m in marks if m.startswith('Rule ')]
print('rpc: documents', len(marks), 'rules', len(rules), 'other', [m for m in marks if not m.startswith('Rule ')])
open(f'{out}/rpc.md', 'w').write(head('Alabama Rules of Professional Conduct',
    f'ON FILE in full ({len(rules)} rule documents, Rule 1.1 through Rule 8.5, with comments; the preamble, scope and terminology; one form).', 'RulesBarConduct',
    f'The Preamble document also contains the Scope and Terminology sections. Rule 7.7 is printed as "[Rescinded.]". The index page lists no Rule 1.17 or Rule 1.18. The latest amendment notes seen in this set read "effective 1-1-2026" and, for Rule 1.15, "effective 2-15-2025".') + t)

# ---------- disciplinary-procedure.md
t, marks = build('RulesBarDisProc')
rules = [m for m in marks if m.startswith('Rule ')]
print('disproc: documents', len(marks), 'rules', len(rules), 'other', [m for m in marks if not m.startswith('Rule ')])
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Alabama Rules of Disciplinary Procedure',
    f'ON FILE in full ({len(rules)} rule documents, Rule 1 through Rule 36, the preamble and Appendix A).', 'RulesBarDisProc',
    'Rule 5.1 and Rule 8.1 are printed as "[Rescinded 9-12-2008, eff. 10-6-2008.]"; Rule 4.1 carries a reporter\'s note about its rescission. They are kept below as the source prints them.\n\n**Not on file:** the Alabama Standards for Imposing Lawyer Discipline (' + BASE + '/library/RulesBarStd), which include a section reproducing American Bar Association standards.') + t)

# ---------- admission-discipline.md
t, marks = build('RulesBarAdmission')
rules = [m for m in marks if m.startswith('Rule ')]
print('admission: documents', len(marks), 'rules', len(rules), 'other', [m for m in marks if not m.startswith('Rule ')])
open(f'{out}/admission-discipline.md', 'w').write(head('Rules Governing Admission to the Alabama State Bar',
    f'ON FILE in full ({len(rules)} rule documents, Rule I through Rule VIII, two application forms and the fee schedule). Other bar rules NOT on file.', 'RulesBarAdmission',
    'Rule VII is admission of foreign attorneys pro hac vice; Rule VIII is authorized house counsel. Trust accounts are governed by Rule 1.15 in `rpc.md`.\n\n**Pending change not in this text:** the court\'s Rule Changes page (' + BASE + '/rules/index) lists an "Order amending Rule III and Rule IV, Rules Governing Admission to the Alabama State Bar, effective January 1, 2027" (dated 04/30/2026). The text below does not show that amendment. For any question about Rule III or Rule IV on or after January 1, 2027, read the order at the source.\n\n**Not on file:** Rules for Mandatory Continuing Legal Education (' + BASE + '/library/RulesBarCLE), Alabama State Bar Client Security Fund Rules (' + BASE + '/library/RulesBarClientSecurity), Alabama State Bar Rules of Specialization, the legal internship rule, and Alabama Code provisions on attorneys.') + t)

# ---------- opinions-index.md (identifiers, titles and links only; no opinion text)
rows = []
pages = sorted(glob.glob(f'{src}/ops_*.html'), key=lambda p: int(re.search(r'ops_(\d+)', p).group(1)))
for p in pages:
    s = open(p, errors='replace').read()
    for b in s.split('class="formal__opinion"')[1:]:
        num = re.search(r'<strong>(.*?)</strong>', b, re.S)
        pdf = re.search(r'href="([^"]+\.pdf)"', b[:b.find('opinion__link')] if 'opinion__link' in b else b)
        lk = re.search(r'opinion__link">\s*<a href="([^"]+)">\s*<span class="h3">(.*?)</span>', b, re.S)
        assert num and lk, p
        cell = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip().replace('|', '/')
        rows.append((cell(num.group(1)), cell(lk.group(2)), lk.group(1), pdf.group(1) if pdf else ''))
stated = re.search(r'There are currently\s+(\d+)\s+Formal Opinions', re.sub(r'<[^>]+>', '', open(pages[0], errors='replace').read()))
print('opinions listed', len(rows), 'site states', stated.group(1) if stated else None, 'without number', sum(1 for r in rows if not r[0]), 'without pdf', sum(1 for r in rows if not r[3]))
assert stated and int(stated.group(1)) == len(rows)
LIST = 'https://www.alabar.org/office-of-general-counsel/formal-opinions/'
open(f'{out}/opinions-index.md', 'w').write(f"""# Alabama State Bar Formal Opinions: Index (identifiers and links only)

<!-- MATERIALS STATUS ({RET}): INDEX ONLY. {len(rows)} formal opinions listed by number and title with links. Formal texts are excluded. See ogc-letters.md for informal advice reproduced in court decisions. -->

**Source:** Alabama State Bar, Office of General Counsel, "Opinions", {LIST} (list pages 1 to {len(pages)}), retrieved {RET}. The page states "There are currently {len(rows)} Formal Opinions." Numbers, titles and addresses are copied from the list as shown, in the list's own order. The list gives no dates, issuing-body names or status notes (withdrawn, superseded, modified) apart from what a title itself says, so none are given here.

The formal opinion text is **not bundled**: the State Bar's site is marked "© 2026 Alabama State Bar, All Rights Reserved." and no terms permitting reuse were found. Read an opinion at its address before relying on it. Do not state a holding or a date from memory.

For informal advice on arbitrator selection (1999) and discharge of counsel (2017), read [the two Supreme Court decisions](ogc-letters.md). These are separate from this formal index. Check the adverse treatment of the 2017 supermajority clause.

| Number | Title as listed | Opinion page | PDF |
|---|---|---|---|
""" + '\n'.join(f'| {n} | {t} | {u} | {p} |' for n, t, u, p in rows) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Alabama State Bar Formal Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

Formal series text is not included. See [the informal letter supplement](ogc-letters.md) for two OGC replies reproduced within Alabama Supreme Court decisions.

The Alabama State Bar's site is marked "All Rights Reserved" and no terms permitting reuse were found. `opinions-index.md` lists the {len(rows)} formal opinions by number and title with their addresses at {LIST} . Read the original before relying on any formal opinion.
""")

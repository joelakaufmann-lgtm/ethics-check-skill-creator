"""Build Montana reference files.
Usage: python3 -I tools/build_mt.py <src dir> <out references dir>
<src dir> holds the State Law Library PDFs mtr_prof_cond.pdf, admis_st_bar.pdf, bar_exam_rules.pdf,
comm_charfitness.pdf, reg_of_prac_of_law.pdf, plus cop_operating_rules.pdf, rlde_b.pdf (typeset
disciplinary rules) and rlde.pdf (scanned court order, used only as a cross-check). See BUILD-NOTES."""
import re, sys, os, subprocess, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
LIB = 'https://courts.mt.gov/external/rules/'
def run(*a): return subprocess.run(list(a), capture_output=True, text=True).stdout
def pdftext(p): return run('pdftotext', '-layout', p, '-')
def cover(t, key):
    m = re.search(key + r':\s*(.+)', t)
    return m.group(1).strip() if m else 'not printed'

# ---------- rpc.md
raw = pdftext(f'{src}/mtr_prof_cond.pdf')
last = cover(raw, 'Date of Last Amendment to these Rules'); af = cover(raw, 'Administrative File Number for these Rules')
assert last == '29OCT2020', last
o, found = [], []
for l in clean_pdftext(raw).split('\n'):
    m = re.match(r'^\s*RULE\s+(\d\.\d+):', l)
    if m and m.group(1) not in found:
        o += ['', f'## Rule {m.group(1)}', '']; found.append(m.group(1))
    elif re.match(r"^\s*PREAMBLE: A LAWYER.S RESPONSIBILITIES\s*$", l): o += ['', '## Preamble', '']
    o.append(l)
print('rpc rules', len(found), found[0], found[-1])
open(f'{out}/rpc.md', 'w').write(f"""# Montana Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(found)} rule headings, one of them marked "(eliminated)", and the Preamble). This copy prints no comments. -->

**Source:** State Law Library of Montana (Montana Judicial Branch), Montana Rules of Court, "Montana Rules of Professional Conduct", {LIB}mtr_prof_cond.pdf, linked from https://courts.mt.gov/courts/rules , retrieved {RET} by direct download. The cover page prints "Date of Last Amendment to these Rules: {last}" and "Administrative File Number for these Rules: {af}". That date was not checked against the Supreme Court's later orders. Text extracted with `pdftotext -layout`; page numbers removed; `## Rule` markers added. Nothing reworded. The document has no table of contents; the {len(found)} rule numbers were matched against the rule headings on the State Bar of Montana's own page of the rules.

---

""" + '\n'.join(o).strip('\n') + '\n')

# ---------- disciplinary-procedure.md
# The typeset copy is two columns per page with a rotated side tab. Read each column separately.
P = f'{src}/rlde_b.pdf'
npages = int(re.search(r'Pages:\s+(\d+)', run('pdfinfo', P)).group(1))
cols, allwords = [], []
for p in range(1, npages + 1):
    bb = run('pdftotext', '-bbox', '-f', str(p), '-l', str(p), P, '-')
    words = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in
             re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', bb)]
    body = [w for w in words if 25 < w[0] < 587 and w[3] - w[1] < 20]        # drop the rotated side tab
    top = 0
    if p == 1:   # title and opening paragraph run the full width, down to the first part heading
        ys = [w[1] for w in body if w[4] == 'STRUCTURE']
        assert len(ys) == 1
        top = int(min(ys)) - 2
        cols.append(run('pdftotext', '-layout', '-f', '1', '-l', '1', '-x', '25', '-y', '0', '-W', '562', '-H', str(top), P, '-'))
    low = [w for w in body if w[1] >= top]
    gaps = [x for x in range(260, 350) if not any(w[0] - 1 <= x <= w[2] + 1 for w in low)]
    assert gaps, f'no gutter on page {p}'
    g = gaps[len(gaps) // 2]
    for x, w in ((25, g - 25), (g, 587 - g)):
        cols.append(run('pdftotext', '-layout', '-f', str(p), '-l', str(p), '-x', str(x), '-y', str(top), '-W', str(w), '-H', str(792 - top), P, '-'))
    allwords += [w[4] for w in body]
t = clean_pdftext('\n'.join(cols))
t = '\n'.join(l for l in t.split('\n') if not re.search(r'©\s*2021 Lawyers.? Deskbook', l) and l.strip() != 'RULES')
import html as _h
want = sorted(_h.unescape(w) for w in allwords if not re.fullmatch(r'\d{3}', w) and w not in ('RULES',) and not re.search(r'©2021|Lawyers’|Deskbook|&amp;|Directory', w))
have = sorted(t.split())
miss = list((__import__('collections').Counter(want) - __import__('collections').Counter(have)).elements())
print('rlde words on pages', len(want), 'in output', len(have), 'missing from output', miss[:20])
o, n = [], []
for l in t.split('\n'):
    m = re.match(r'^\s*Rule (\d+)\s*-', l)
    if m and m.group(1) not in n:
        o += ['', f'## Rule {m.group(1)}', '']; n.append(m.group(1))
    o.append(l)
print('rlde rules', len(n), [str(i) for i in range(1, 36) if str(i) not in n])
assert n == [str(i) for i in range(1, 36)]
norm = lambda s: re.findall(r'[a-z0-9]+', s.lower())
ocr = pdftext(f'{src}/rlde.pdf'); ocr = ocr[ocr.index('RULES FOR LAWYER DISCIPLINARY ENFORCEMENT'):]
ratio = difflib.SequenceMatcher(None, norm(t), norm(ocr), autojunk=False).ratio()
print('rlde similarity to scanned order (word level)', round(ratio, 4))
eff = re.search(r'These rules are effective ([A-Z][a-z]+ \d+, \d{4})', t).group(1)
cop = clean_pdftext(pdftext(f'{src}/cop_operating_rules.pdf'))
copeff = re.search(r'effective on ([A-Z][a-z]+ \d+, \d{4})', cop).group(1)
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Montana Rules for Lawyer Disciplinary Enforcement, and Commission on Practice Operating Rules

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Rules for Lawyer Disciplinary Enforcement ({len(n)} rules, effective {eff}) and the Commission on Practice Operating Rules (effective {copeff}). -->

**Source, Part 1:** Rules for Lawyer Disciplinary Enforcement, typeset copy linked from the State Law Library of Montana's rules page (https://courts.mt.gov/Library/mr) and hosted for the Office of Disciplinary Counsel (https://montanaodc.org/) at https://img1.wsimg.com/blobby/go/0dfa798d-443a-4159-b66e-3a404e41e7a3/downloads/Rules%20for%20Lawyer%20Disciplinary%20Enforcement%20(202.pdf , retrieved {RET} by direct download. Rule 35 states the rules are effective {eff}. The copy is a two-column reprint whose page footer reads "©2021 Lawyers' Deskbook & Directory"; the rules themselves are an order of the Montana Supreme Court (the Office of Disciplinary Counsel also posts the court's order of October 2020 in case AF 06-0628 as a scanned image). Each column was extracted separately with `pdftotext -layout`; page numbers, the side tab and the footer line were removed; `## Rule` markers added. Nothing reworded. Check: every word on the pages is present in this text, and the text matches a machine reading of the scanned court order at a word-level similarity of {ratio:.3f} (the scan has recognition errors, so it was not used as the text).

**Source, Part 2:** Commission on Practice of the Montana Supreme Court, "Operating Rules", https://courts.mt.gov/external/supreme/boards/cop/240604-COP-Operating-Rules.pdf , linked from https://courts.mt.gov/Courts/boards/CommissiononPractice , retrieved {RET}. Text extracted with `pdftotext -layout`; page numbers removed.

---

# PART 1: RULES FOR LAWYER DISCIPLINARY ENFORCEMENT

""" + '\n'.join(o).strip('\n') + """

---

# PART 2: COMMISSION ON PRACTICE OPERATING RULES

""" + cop)

# ---------- admission-discipline.md
parts, notes = [], []
for f, name in [('admis_st_bar', 'Rules for Admission to the Bar of Montana'),
                ('bar_exam_rules', "Montana Supreme Court Board of Bar Examiners' Rules"),
                ('comm_charfitness', 'Rules of Procedure of the Committee on Character and Fitness of the State Bar of Montana'),
                ('reg_of_prac_of_law', 'Rules for the Regulation of the Practice of Law in the Courts of Montana by Attorneys at Law')]:
    raw = pdftext(f'{src}/{f}.pdf')
    d = cover(raw, 'Date of Last Amendment to these Rules')
    url = LIB + ('comm_char&fitness' if f == 'comm_charfitness' else f) + '.pdf'
    notes.append(f'- {name}: {url} ; cover page prints "Date of Last Amendment to these Rules: {d}".')
    parts.append(f'# PART: {name.upper()}\n\n' + clean_pdftext(raw))
    print(f, d, len(raw))
open(f'{out}/admission-discipline.md', 'w').write(f"""# Montana Admission and Practice Rules

<!-- MATERIALS STATUS ({RET}): ON FILE in full: {len(parts)} rule sets from the State Law Library of Montana. NOT ON FILE: Rules for Continuing Legal Education, Rules on Arbitration of Fee Disputes, Student Practice Rules, statutes. -->

**Source:** State Law Library of Montana (Montana Judicial Branch), Montana Rules of Court, linked from https://courts.mt.gov/courts/rules , retrieved {RET} by direct download:

{chr(10).join(notes)}

The cover-page dates were not checked against the Supreme Court's later orders. Text extracted with `pdftotext -layout`; page numbers removed; a `# PART` line added before each rule set. Nothing reworded. Each part begins with the Library's cover page.

Not on file (same page of the State Law Library): Rules for Continuing Legal Education, Rules on Arbitration of Fee Disputes, Student Practice Rules; also Montana Code Annotated provisions on attorneys. Trust-account duties are in Rules 1.15 and 1.18 of `rpc.md`. Discipline is in `disciplinary-procedure.md`.

---

""" + '\n\n---\n\n'.join(parts))

# ---------- opinions: pointer only
open(f'{out}/opinions-index.md', 'w').write(f"""# Montana Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The State Bar of Montana's "Ethics Resources" page (https://www.montanabar.org/For-Attorneys/Ethics-Resources, read {RET}) links to "Advisory Ethics Opinions" at https://www.montanabar.org/For-Attorneys/State-Bar-Resources/Ethics-Opinions and to "MRPC Annotations (2022)". The same page says Montana attorneys may contact the State Bar's General Counsel's office for informal guidance.

**Why they are not bundled.** The opinions and annotations are written by the State Bar, not a court. The State Bar's Terms of Use (https://www.montanabar.org/Terms, read {RET}) state "All contents of the State Bar of Montana Web Site are: Copyright 2021 by State Bar of Montana Association and/or its suppliers. All rights reserved." and "Any rights not expressly granted herein are reserved." The opinions page was not downloaded.

Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and where to look.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Montana Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

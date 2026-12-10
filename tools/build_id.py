"""Build Idaho reference files.
Usage: python3 -I tools/build_id.py <src dir> <out references dir>
<src dir> holds IRPC-acc.pdf, IBCR-acc-1.pdf, bc_formal-opinions.html and fo/bc_fo_NNN.pdf (see BUILD-NOTES)."""
import re, sys, os, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
from build_id_twocol import pages
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://isb.idaho.gov/wp-content/uploads/'

# ---------- rpc.md
pg = pages(f'{src}/IRPC-acc.pdf')
toc = list(dict.fromkeys(re.findall(r'(?m)^RULE (\d\.\d+[A-Z]?)', pg[0][1])))
body = clean_pdftext('\n'.join(t for n, t in pg[1:]))
o, found = [], []
for l in body.split('\n'):
    m = re.match(r'^RULE (\d\.\d+[A-Z]?)[: ]', l)
    if m:
        assert m.group(1) not in found, m.group(1)
        o += ['', f'## Rule {m.group(1)}', '']; found.append(m.group(1))
    elif l.strip() == "PREAMBLE: A LAWYER'S": o += ['', '## Preamble', '']
    elif l.strip() == 'SCOPE' and '## Scope' not in o: o += ['', '## Scope', '']
    o.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)), 'order same', toc == found)
assert toc == found and '## Preamble' in o and '## Scope' in o
open(f'{out}/rpc.md', 'w').write(f"""# Idaho Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with the Commentary adopted by the Idaho Supreme Court. -->

**Source:** Idaho State Bar, "Idaho Rules of Professional Conduct", https://isb.idaho.gov/wp-content/uploads/IRPC-acc.pdf, linked from https://isb.idaho.gov/bar-counsel/irpc/ , which states "These rules are current as of March 9, 2026." Retrieved {RET}. The source is a two-column PDF; each column was extracted with `pdftotext -layout` and the columns put in reading order. Page numbers and the table of contents page removed; `## Preamble`, `## Scope` and `## Rule` markers added ({len(found)} rules, matching the source's table of contents). Line breaks are the source's. Nothing reworded.

The source prints each rule heading as "RULE 1.6: ..." and the comments under the heading "Commentary".

---

""" + '\n'.join(o).strip('\n') + '\n')

# ---------- Idaho Bar Commission Rules
pg = pages(f'{src}/IBCR-acc-1.pdf')
first = next(i for i, (n, t) in enumerate(pg) if re.search(r'(?m)^\s*RULE 101\. Jurisdiction\. Pursuant', t))
toc = list(dict.fromkeys(re.findall(r'(?m)^\s*RULE (\d{3,4})\.', '\n'.join(t for n, t in pg[:first]))))
body = clean_pdftext('\n'.join(t for n, t in pg[first:]))
secs, cur, found, dup = [], None, [], []
lines = body.split('\n')
for i, l in enumerate(lines):
    m = re.match(r'^\s*SECTION ([IVX]+)\s*$', l)
    if m:
        cur = [m.group(1), lines[i + 1].strip(), ['', f'## Section {m.group(1)}', '']]; secs.append(cur)
    m = re.match(r'^\s*RULE (\d{3,4})\. ', l)
    if m and cur:
        if m.group(1) in found: dup.append(m.group(1))     # the source prints some passages twice; see header
        else: cur[2] += ['', f'### Rule {m.group(1)}', '']; found.append(m.group(1))
    if cur: cur[2].append(l)
    else: assert not l.strip() or l.strip().startswith(('Idaho Bar Commission Rules', 'Governing Admission', 'As promulgated', 'and adopted')), l
print('ibcr sections', [(s[0], s[1]) for s in secs])
print('ibcr repeated headings', dup)
print('ibcr rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)))
assert [s[0] for s in secs] == 'I II III IV V VI VII VIII IX X XI XII XIII'.split()
SRC = f"""**Source:** Idaho State Bar, "Idaho Bar Commission Rules (Full Text)", https://isb.idaho.gov/wp-content/uploads/IBCR-acc-1.pdf, linked from https://isb.idaho.gov/bar-counsel/ibcr/ , retrieved {RET}. The page describes them as "Rules Governing Admission to Practice and Membership in the Idaho State Bar As promulgated by the Board of Commissioners of the Idaho State Bar and adopted by Order of the Supreme Court of the State of Idaho." No edition date is printed on the document or the page; the PDF file's own creation date is November 4, 2026. The source is a two-column PDF; each column was extracted with `pdftotext -layout` and the columns put in reading order. Page numbers and the table of contents removed; `## Section` and `### Rule` markers added. Line breaks are the source's. Nothing reworded."""
ODD = """**Oddity in the source.** At the end of Sections VI, VII and VIII the source PDF prints the same passage in both columns, so the text from Rule 614(a) through Rule 616, Rule 708 and Rules 808-809 appears twice. The repetition is kept as printed; only the first occurrence carries a `### Rule` marker."""
def nrules(ss): return sum(sum(1 for l in s[2] if l.startswith('### Rule ')) for s in ss)
adm = [s for s in secs if s[0] != 'V']; dis = [s for s in secs if s[0] == 'V']
open(f'{out}/admission-discipline.md', 'w').write(f"""# Idaho Bar Commission Rules: Admission, Licensing, MCLE, Trust Accounts and Other Sections (all sections except Section V)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Sections I-IV and VI-XIII ({nrules(adm)} rules). Section V is in disciplinary-procedure.md. -->

{SRC}

{ODD}

Sections in this file: {'; '.join(f'Section {s[0]}, {s[1]}' for s in adm)}.

---
""" + '\n'.join('\n'.join(s[2]) for s in adm).rstrip('\n') + '\n')
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Idaho Bar Commission Rules, Section V: Rules for Review of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Section V ({nrules(dis)} rules, 500 through 525). -->

{SRC}

---
""" + '\n'.join('\n'.join(s[2]) for s in dis).rstrip('\n') + '\n')

# ---------- formal opinions
t = open(f'{src}/bc_formal-opinions.html', errors='replace').read()
i = t.find('<table'); tb = t[i:t.find('</table>', i)]
def cell(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip().replace('|', '/')
rows = []
for r in re.findall(r'(?is)<tr.*?</tr>', tb)[1:]:
    c = re.findall(r'(?is)<td[^>]*>(.*?)</td>', r)
    u = re.search(r'href="([^"]+)"', c[2]).group(1)
    rows.append((int(cell(c[1])), cell(c[0]), cell(c[2]), cell(c[3]), u))
rows.sort()
assert [r[0] for r in rows] == list(range(1, 137))
idx, full, empty = [], [], []
for n, yr, desc, note, u in rows:
    f = f'{src}/fo/' + u.rsplit('/', 1)[1]
    txt = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout.replace('\f', '\n')
    txt = re.sub(r'\n{4,}', '\n\n\n', '\n'.join(l.rstrip() for l in txt.split('\n'))).strip('\n')
    if len(txt) < 300: empty.append(n)
    idx.append(f'| {n} | {yr} | {desc} | {note} | {u} |')
    full += ['', f'## Formal Opinion {n} ({yr})', '', f'List description: {desc}  ', f'List note: {note}  ', f'Source: {u}', '', txt, '']
print('opinions', len(rows), 'with little or no text', empty)
INTRO = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t[t.rfind('The Idaho State Bar Committee on Ethics', 0, i):i]))).strip()
END = 'still utilized to interpreting the current Rules.'
INTRO = INTRO[:INTRO.index(END) + len(END)]
assert '{' not in INTRO and len(INTRO) < 2500
assert INTRO.startswith('The Idaho State Bar Committee on Ethics and Professional Responsibility issued formal ethics opinions from 1944')
open(f'{out}/opinions-index.md', 'w').write(f"""# Idaho State Bar Formal Ethics Opinions: Index

<!-- MATERIALS STATUS ({RET}): ON FILE: all {len(rows)} formal opinions on the Idaho State Bar's list (Nos. 1-136, 1944-1999), with the list's Notes column. -->

**Source:** Idaho State Bar, "Formal Ethics Opinions of the Idaho State Bar", https://isb.idaho.gov/bar-counsel/formal-opinions/ , retrieved {RET}. Year, number, description and note are copied from the list on that page. The descriptions and notes are the Idaho State Bar's own shorthand, not holdings; read the opinion.

The page's own introduction, quoted in part (wording as published):

> {INTRO}

**Notes column.** Carry the note into any answer that uses the opinion. "N/A" is the list's entry where it gives no note. Notes such as "Obsolete", "Disavowed", "Superseded by #105" and "Overrules #48" are the publisher's status statements.

| No. | Year | Description (publisher's list) | Note (publisher's list) | Source PDF |
|---|---|---|---|---|
""" + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Idaho State Bar Formal Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): ON FILE: text of all {len(rows)} formal opinions (Nos. 1-136), taken from the text layer of the publisher's scanned PDFs. -->

**Source:** Idaho State Bar, https://isb.idaho.gov/bar-counsel/formal-opinions/ , one PDF per opinion ({BASE}bc_fo_NNN.pdf), retrieved {RET}. Extracted with `pdftotext -layout`.

**Caution: scanned originals.** The PDFs are scans of typewritten pages. The text below is the character-recognition layer embedded in the publisher's own files. It was not corrected, so it contains recognition errors (wrong letters, stray marks, broken spacing, and for example "Mayan attorney" for "May an attorney"). Use it to find and understand an opinion; before quoting, check the wording against the PDF linked under each heading. The list notes one opinion as "Page missing".

Most of these opinions predate the current Idaho Rules of Professional Conduct, and many are marked obsolete, disavowed, overruled or superseded on the publisher's list. The "List note" line under each heading carries that status; `opinions-index.md` has the full list.

---
""" + '\n'.join(full))

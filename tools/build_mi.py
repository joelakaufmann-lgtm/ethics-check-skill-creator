"""Build Michigan reference files.
Usage: python3 -I tools/build_mi.py <src dir> <out references dir>
<src dir> holds mi_rpc.pdf, ch9.htm, sbm_rules.pdf, ble_rules.pdf (see BUILD-NOTES)."""
import re, sys, os, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext, norm

src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
B = 'https://www.courts.michigan.gov/siteassets/rules-instructions-administrative-orders'

def pdftext(path):
    t = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout
    keep = []
    for l in t.split('\n'):   # drop the running page header/footer the court prints on every page
        if re.search(r'Updated with MSC order\(s\)\s*$', l) or re.match(r'^\s+effective on \d+/\d+/\d{4}\s*$', l) or re.match(r'^\s*(Last Updated|Updated) \d+/\d+/\d{4}\s*$', l):
            continue
        keep.append(l)
    return clean_pdftext('\n'.join(keep))

def toc_mark(t, pat, label):
    """Insert '## <label> N' before each body heading whose number and title appear in the table of contents."""
    lines = t.split('\n')
    toc = {}
    first_body = None
    for i, l in enumerate(lines):
        m = re.match(pat + r'\s*(.*?)\s*\.{3,}\s*\d*\s*$', l.strip())
        if m: toc[m.group(1)] = norm(m.group(2))[:25]; last_toc = i
    o, found = [], []
    for i, l in enumerate(lines):
        m = re.match(pat + r'\s*(.*)$', l) if i > last_toc else None
        if m and m.group(1) in toc and m.group(1) not in found and norm(m.group(2)).startswith(toc[m.group(1)][:15]):
            o += ['', f'## {label} {m.group(1)}', '']; found.append(m.group(1))
        o.append(l)
    return '\n'.join(o), found, sorted(set(toc) - set(found))

# ---------- rpc.md
t, found, miss = toc_mark(pdftext(f'{src}/mi_rpc.pdf'), r'Rule (\d\.\d+)\.', 'Rule')
print('mrpc rules', len(found), 'toc entries not matched', miss)
head = f"""# Michigan Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments. -->

**Source:** Michigan Supreme Court, "Michigan Rules of Professional Conduct", {B}/rules-of-professional-conduct/michigan-rules-of-professional-conduct.pdf, retrieved {RET}. Each page of the source is marked "Updated with MSC order(s) effective on 1/1/2026". Text extracted with `pdftotext -layout`; page numbers and that running page header removed; `## Rule` markers added ({len(found)} rules). Nothing reworded.

The comment to Rule 1.0 states that the Supreme Court authorized publication of the comments as an aid to the reader, and that the rules alone are the Court's authoritative statement. Cite as "MRPC".

---

"""
open(f'{out}/rpc.md', 'w').write(head + t)

# ---------- disciplinary-procedure.md (MCR chapter 9)
s = open(f'{src}/ch9.htm', errors='replace').read()
s = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', s)
s = re.sub(r'(?i)<br\s*/?>', '\n', s); s = re.sub(r'(?i)</(p|div|h\d|li|tr|td)>', '\n', s)
x = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('​', '').replace('\xa0', ' ')
raw = [l.strip() for l in x.split('\n')]
raw = [l for l in raw if l]
i0 = next(i for i, l in enumerate(raw) if l.startswith('Chapter 9. Professional Disciplinary Proceedings'))
raw = raw[i0:]
o, k, n9 = [], 0, 0
while k < len(raw):
    l = raw[k]
    if re.fullmatch(r'\(([A-Za-z]{1,4}|\d{1,2})\)', l) and k + 1 < len(raw):   # enumerator on its own line: rejoin with its text
        l = l + ' ' + raw[k + 1]; k += 1
    l = re.sub(r'^((?:\((?:[A-Za-z]{1,4}|\d{1,2})\))+)(?=\S)', r'\1 ', l)   # space after a leading subdivision label
    m = re.match(r'^Rule (9\.\d+)\b', l)
    if m: o += ['', f'## MCR {m.group(1)}', '']; n9 += 1
    elif re.match(r'^Subchapter 9\.\d+', l): o += ['', '']
    o.append(l); o.append(''); k += 1
upd = re.search(r'Chapter Updated with MSC Order\(s\) Effective on\s*([A-Z][a-z]+ \d+, \d{4})', ' '.join(raw[:6]))
upd = upd.group(1) if upd else 'the date shown at the top of the text'
dp = f"""# Michigan Court Rules, Chapter 9: Professional Disciplinary Proceedings

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({n9} rules). -->

**Source:** Michigan Supreme Court, Michigan Court Rules, Chapter 9, {B}/michigan-court-rules/michigan-court-rules-responsive-html5.zip/Michigan_Court_Rules/Court_Rules_Chapter_9/Court_Rules_Chapter_9.htm, retrieved {RET}. The page is marked as updated with orders effective on {upd}. Converted from the court's web page to plain text: each paragraph is kept as published, a subdivision letter or number is set at the start of its paragraph followed by a space, and `## MCR` markers are added. Indentation of subdivisions is not preserved; rely on the subdivision letters. Nothing reworded.

Subchapter 9.100 covers the Attorney Grievance Commission and the Attorney Discipline Board. The chapter also contains subchapters on the Judicial Tenure Commission and on interim administrators.

**Not on file:** the Attorney Discipline Board's own standards and the ABA Standards for Imposing Lawyer Sanctions as applied in Michigan.

---

""" + re.sub(r'\n{3,}', '\n\n', '\n'.join(o)) + '\n'
open(f'{out}/disciplinary-procedure.md', 'w').write(dp)
print('mcr ch9 rules', n9, 'updated', upd)

# ---------- admission-discipline.md
sb, f1, m1 = toc_mark(pdftext(f'{src}/sbm_rules.pdf'), r'Rule (\d+)\.', 'State Bar Rule')
bl = pdftext(f'{src}/ble_rules.pdf')
bo, nb = [], 0
for l in bl.split('\n'):
    m = re.match(r'^Rule (\d+[a-z]?)\b\.? ', l)
    if m: bo += ['', f'## BLE Rule {m.group(1)}', '']; nb += 1
    bo.append(l)
print('state bar rules', len(f1), m1, 'ble markers', nb)
ad = f"""# Michigan Admission and Bar Governance: Rules Concerning the State Bar of Michigan; Rules for the Board of Law Examiners

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Rules Concerning the State Bar of Michigan; Rules for the Board of Law Examiners. -->

**Sources:** Michigan Supreme Court. (1) "Rules Concerning the State Bar of Michigan", {B}/rules-concerning-the-state-bar/rules-concerning-the-state-bar-of-michigan.pdf, marked "Updated with MSC order(s) effective on 10/1/2026". (2) "Rules for the Board of Law Examiners", {B}/rules-for-the-board-of-law-examiners/rules-for-the-board-of-law-examiners.pdf, marked "Updated with MSC order(s) effective on 9/2/2026". Both retrieved {RET}. Text extracted with `pdftotext -layout`; page numbers and the running page header removed; `##` markers added. Nothing reworded.

State Bar Rule 15 covers admission to the bar, Rule 16 unauthorized practice, Rule 19 confidentiality of State Bar records, Rule 20 the Client Protection Fund, and Rule 21 interim administrator planning.

**Temporary admission.** Read Michigan Court Rule 8.126 in `temporary-admission.md`.

**Other sources.** Check separately the Revised Judicature Act provisions on attorneys (MCL 600.901 and following), and the Board of Law Examiners' policy statements.

---

# Part 1: Rules Concerning the State Bar of Michigan

""" + sb + "\n\n---\n\n# Part 2: Rules for the Board of Law Examiners\n\n" + '\n'.join(bo) + '\n'
open(f'{out}/admission-discipline.md', 'w').write(ad)

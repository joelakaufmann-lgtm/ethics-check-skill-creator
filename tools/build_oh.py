"""Build Ohio reference files.
Usage: python3 -I tools/build_oh.py <src dir> <out references dir>
<src dir> holds oh_rpc.pdf, oh_gov.pdf, status_rows.json, extra_ops.json and ops/*.pdf (see BUILD-NOTES)."""
import re, sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext

src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'

def pdftext(path):
    return subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout

# ---------- rpc.md
t = clean_pdftext(pdftext(f'{src}/oh_rpc.pdf'))
lines, n = [], 0
for l in t.split('\n'):
    m = re.match(r'^\s*RULE (\d\.\d+):? [A-Z]', l)
    if m:
        lines += ['', f'## Rule {m.group(1)}', '']; n += 1
    elif re.match(r'^\s*PREAMBLE: A LAWYER', l):
        lines += ['', '## Preamble and Scope', '']
    elif re.match(r'^\s*Form of Citation, Effective Date, Application\s*$', l):
        lines += ['', '## Form of Citation, Effective Date, Application', '']
    lines.append(l)
assert n == 59, n
head = f"""# Ohio Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments and the Court's comparison notes. -->

**Source:** Supreme Court of Ohio, "Ohio Rules of Professional Conduct (Effective February 1, 2007; as amended effective January 1, 2026)", https://www.supremecourt.ohio.gov/docs/LegalResources/Rules/ProfConduct/profConductRules.pdf, retrieved {RET}. Text extracted with `pdftotext -layout`; page numbers removed; `## Rule` markers added ({n} rules; Rule 2.2 is reserved and has no text). Nothing reworded.

Each rule is followed by its Comment, a "Comparison to former Ohio Code of Professional Responsibility" and a "Comparison to ABA Model Rules of Professional Conduct". Those comparison notes are part of the Court's publication. Cite as "Prof.Cond.R." (see the Form of Citation section at the end).

---

"""
open(f'{out}/rpc.md', 'w').write(head + '\n'.join(lines))
print('rpc rules', n)

# ---------- Gov.Bar R.
g = clean_pdftext(pdftext(f'{src}/oh_gov.pdf')).split('\n')
def find(pat, start=0):
    for i in range(start, len(g)):
        if re.match(pat, g[i]): return i
    raise SystemExit('not found: ' + pat)
toc_end = find(r'^RULE I\.\s+ADMISSION TO THE PRACTICE OF LAW')
iV = find(r'^RULE V\.\s+DISCIPLINARY PROCEDURE'); iVI = find(r'^RULE VI\.\s+REGISTRATION OF ATTORNEYS')
iApp = find(r'^\s+APPENDICES\s*$', iVI)
iA2 = find(r'^\s*APPENDIX II:\s+PROCEDURAL REGULATIONS OF THE BOARD OF', iApp)
iA3 = find(r'^\s*APPENDIX III:\s+RULES OF THE OHIO BOARD OF BAR EXAMINERS', iA2)
def mark(seg, in_rules=True):
    o = []
    for l in seg:
        m = re.match(r'^\s*RULE ([IVX]+)\.\s', l)
        a = re.match(r'^\s*APPENDIX ([IVX]+):', l)
        if m and in_rules: o += ['', f'## Gov.Bar R. {m.group(1)}', '']
        elif a: o += ['', f'## Gov.Bar R. Appendix {a.group(1)}', '']
        o.append(l)
    return '\n'.join(o)
SRC = f"**Source:** Supreme Court of Ohio, \"Supreme Court Rules for the Government of the Bar of Ohio\", https://www.supremecourt.ohio.gov/docs/LegalResources/Rules/govbar/govbar.pdf, retrieved {RET}. The latest amendment listed in Gov.Bar R. XX of this copy takes effect November 1, 2026. Text extracted with `pdftotext -layout`; page numbers removed; `##` markers added. Nothing reworded. Cite as \"Gov.Bar R.\""
dp = f"""# Ohio Disciplinary Procedure: Gov.Bar R. V and the Board's Procedural Regulations

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Gov.Bar R. V; Appendix II (Procedural Regulations of the Board of Professional Conduct). -->

{SRC}

Gov.Bar R. V covers the Board of Professional Conduct, the Office of Disciplinary Counsel, certified grievance committees, grievances and complaints, probable cause, hearings, aggravating and mitigating factors (Section 13), default and interim suspensions, consent to discipline, Supreme Court review, reciprocal discipline, duties of disbarred or suspended attorneys, and reinstatement.

---

""" + mark(g[iV:iVI]) + '\n\n' + mark(g[iA2:iA3], in_rules=False) + '\n'
open(f'{out}/disciplinary-procedure.md', 'w').write(dp)
ad = f"""# Ohio Admission, Registration, Unauthorized Practice, CLE and Related Rules: Gov.Bar R. I-IV, VI-XX and Appendices

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Gov.Bar R. I-IV and VI-XX; Appendices I and III onward. Gov.Bar R. V and Appendix II are in disciplinary-procedure.md. -->

{SRC}

Contents: I admission; II legal interns; III legal professional associations; IV professional responsibility; VI registration; VII unauthorized practice of law; VIII Lawyers' Fund for Client Protection; IX temporary certification; X continuing legal education; XI foreign legal consultants; XII pro hac vice admission; XV Commission on Professionalism; XVI lawyer referral and legal services plans; XX title and effective dates; then the appendices (CLE regulations, Board of Bar Examiners rules, Statement on Professionalism, and others).

**Not on file:** Ohio Revised Code provisions and the Supreme Court Rules of Practice.

---

""" + mark(g[toc_end:iV]) + '\n\n' + mark(g[iVI:iApp]) + '\n\n' + mark(g[iApp:iA2], in_rules=False) + '\n\n' + mark(g[iA3:], in_rules=False) + '\n'
open(f'{out}/admission-discipline.md', 'w').write(ad)
print('govbar markers', dp.count('\n## Gov.Bar'), ad.count('\n## Gov.Bar'))

# ---------- opinions
rows = json.load(open(f'{src}/status_rows.json'))
extra = json.load(open(f'{src}/extra_ops.json')) if os.path.exists(f'{src}/extra_ops.json') else []
rows += extra
def opnum(label):
    m = re.search(r'(\d{2})-(\d{1,3})', label); yy, k = int(m.group(1)), int(m.group(2))
    return (1900 + yy if yy >= 86 else 2000 + yy), k
full, idx, missing, notext = [], [], [], []
for r in rows:
    y, k = opnum(r['cells'][0]); num = f'{y}-{k:02d}'
    status = r['cells'][1] if len(r['cells']) > 1 else ''
    note = r['cells'][2] if len(r['cells']) > 2 else ''
    p = f"{src}/ops/{os.path.basename(r['url'])}"
    if not os.path.exists(p):
        missing.append(num)
        idx.append(f"| {num} | {y} | {status or '(not on status list)'} | {note.replace('|','/')} | **Text not on file:** the Board's link returned \"not found\" on {RET}. |")
        continue
    tx = clean_pdftext(pdftext(p))
    if len(tx.strip()) < 200: notext.append(num)
    flat = re.sub(r'\s+', ' ', tx)
    m = re.search(r'SYLLABUS:\s*(.*?)\s*(?:TO:|APPLICABLE RULES?:|QUESTIONS? PRESENTED:|OPINION:|This is an informal)', flat)
    syl = m.group(1) if m else ''
    if len(syl) > 400: syl = syl[:400].rsplit(' ', 1)[0] + ' ...'
    full.append(f"## Opinion {num}\n\n**Status per the Board's list:** {status or '(not listed)'}{(' — ' + note) if note else ''}\n\n**Source:** {r['url']}\n\n{tx}")
    idx.append(f"| {num} | {y} | {status or '(not on status list)'} | {note.replace('|','/')} | {syl.replace('|','/')} |")
RIGHTS = "Advisory opinions of the Ohio Board of Professional Conduct (earlier opinions carry its former name, the Board of Commissioners on Grievances and Discipline), a board of the Supreme Court of Ohio created by Gov.Bar R. V. Published at https://www.ohioadvop.org/. No terms restricting reuse were found on that site or on https://www.bpc.ohio.gov/ on " + RET + ", and neither robots file restricts the opinions."
ih = f"""# Ohio Board of Professional Conduct Advisory Opinions: Index

<!-- MATERIALS STATUS ({RET}): {len(idx)} opinions indexed; {len(full)} with full text in opinions-full.md; {len(missing)} without (marked in the Syllabus column). -->

{RIGHTS}

**How to use.** Find candidate opinions here, then read each in full in `opinions-full.md` (section `## Opinion YYYY-NN`). The Status and Status note columns are copied from the Board's "Advisory Opinion Status List" (stated there as updated through April 30, 2025); opinions issued later are marked "(not on status list)". The Syllabus column is the opinion's own syllabus, cut at about 400 characters where long; it is a finding aid, not a substitute for the opinion. Opinions are informal and nonbinding. **Always check status:** "Withdrawn" opinions no longer represent the Board's advice; "CPR Opinion" means the opinion applies the former Code of Professional Responsibility, superseded February 1, 2007. Confirm current status at https://www.ohioadvop.org/advisory-opinion-status/. The Board also publishes a subject index at https://www.ohioadvop.org/advisory-opinion-index/ (not reproduced).

| Opinion | Year | Status | Status note | Syllabus |
|---|---|---|---|---|
"""
open(f'{out}/opinions-index.md', 'w').write(ih + '\n'.join(idx) + '\n')
fh = f"""# Ohio Board of Professional Conduct Advisory Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): {len(full)} opinions on file, 1986 through 2026. -->

{RIGHTS}

Text extracted from each opinion's PDF with `pdftotext -layout`; page numbers removed; nothing reworded. Each section begins with the status shown on the Board's status list. Read the whole opinion before quoting it.

---

"""
open(f'{out}/opinions-full.md', 'w').write(fh + '\n\n---\n\n'.join(full) + '\n')
print('opinions', len(full), 'missing', missing[:10], len(missing), 'no text', notext[:20], len(notext))

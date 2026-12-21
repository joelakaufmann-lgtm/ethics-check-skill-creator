import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext, norm
SRC = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

# ---------- rpc.md ----------
t = open(f'{SRC}/tdrpc.txt').read().replace('\f', '\n').split('\n')
toc = []
for l in t[:110]:
    m = re.match(r'^(\d+\.\d{2})\s+(.*?)\s{2,}\d+\s*$', l)
    if m: toc.append((m.group(1), m.group(2)))
found = {}
for num, title in toc:
    for i in range(105, len(t)):
        n = norm(t[i])
        if n == norm('rule' + num + title) or (re.match(r'^\s*Rule ' + re.escape(num) + r'\b', t[i]) and norm(title)[:12] in n and len(t[i]) < 110):
            found[num] = i; break
    if num not in found:
        for i in range(105, len(t)):
            if norm(t[i]).startswith(norm(num + title)[:14]) and len(t[i]) < 110:
                found[num] = i; break
missing = [n for n, _ in toc if n not in found]
marks = {i: n for n, i in found.items()}
body_start = next(i for i, l in enumerate(t) if i > 100 and l.strip().startswith('Preamble: A Lawyer'))
out = []
for i in range(body_start, len(t)):
    if i in marks:
        out.append(''); out.append(f'## Rule {marks[i]}'); out.append('')
    out.append(t[i])
body = clean_pdftext('\n'.join(out))
head = f"""# Texas Disciplinary Rules of Professional Conduct (TDRPC)

**Source:** Supreme Court of Texas, official consolidated PDF, "Texas Disciplinary Rules of Professional Conduct (Effective March 7, 2025)", https://www.txcourts.gov/media/1459244/texas-disciplinary-rules-of-professional-conduct-pdf.pdf, retrieved 2026-12-09.

**Extraction:** embedded PDF text via `pdftotext -layout`. No OCR. Rule and comment text is verbatim; only page numbers and page breaks were removed. `## Rule N.NN` markers were inserted above each rule heading to aid navigation ({len(found)} of {len(toc)} rules in the table of contents were located; any rule without a marker is still present in the text).

**Numbering:** Texas uses two-digit rule numbers (Rule 1.01, 1.05, 1.06 ...). They do not line up with ABA Model Rule numbers. Several rules were renumbered effective October 1, 2024, so older opinions may cite former numbers. Confirm current text at the source for anything that matters.

---

"""
open(f'{OUT}/rpc.md', 'w').write(head + body)
print('rpc.md rules marked', len(found), 'of', len(toc), 'missing', missing)

# ---------- disciplinary-procedure.md ----------
t = open(f'{SRC}/trdp.txt').read().replace('\f', '\n').split('\n')
out = []
for l in t:
    m = re.match(r'^\s*(PART [IVX]+\. .+?)\s*$', l)
    if m: out += ['', '## ' + m.group(1), '']
    else: out.append(l)
head = """# Texas Rules of Disciplinary Procedure (TRDP)

**Source:** Supreme Court of Texas, official consolidated PDF, "Texas Rules of Disciplinary Procedure (Including Amendments Effective October 1, 2024)", https://www.txcourts.gov/media/1457737/trdp.pdf, retrieved 2026-12-09.

**Extraction:** embedded PDF text via `pdftotext -layout`. No OCR. Text is verbatim; only page numbers and page breaks were removed, and `## PART` markers were added.

Later amendments may exist. Confirm at the source.

---

"""
open(f'{OUT}/disciplinary-procedure.md', 'w').write(head + clean_pdftext('\n'.join(out)))

# ---------- admission-discipline.md ----------
t = open(f'{SRC}/ble_rules.txt').read()
head = """# Texas Admission and Bar-Governance Rules

## Materials status

| Material | Status |
|---|---|
| Rules Governing Admission to the Bar of Texas (Supreme Court of Texas; published by the Texas Board of Law Examiners) | **On file below, in full.** |
| State Bar Act, Tex. Gov't Code ch. 81 | [Chapter 81](state-bar-act.md) · Texas Legislature, December 20, 2026 capture. |
| State Bar Rules (Supreme Court of Texas), including MCLE (Art. XII) and IOLTA provisions | [Historical October 2021 compilation](state-bar-rules.md) and [later orders](amendment-orders.md). Check Article XI for client funds. |
| Trust-account rule | TDRPC Rule 1.15 (Safekeeping Property) is in `rpc.md`. |
| Advertising review | TDRPC Part VII is in `rpc.md`. |

Verify later legislation and orders before citing these sources. The September 18, 2026 rulebook reserves Rule 22. Check the proposal separately. Article XIV of the State Bar Rules was repealed by 26-9074. Check admission Rule 23 for military applicants.

---

## Rules Governing Admission to the Bar of Texas

**Source:** Texas Board of Law Examiners, rulebook PDF, https://ble.texas.gov/txrulebook, retrieved 2026-12-09. Embedded PDF text via `pdftotext -layout`; verbatim, page numbers removed.

"""
open(f'{OUT}/admission-discipline.md', 'w').write(head + clean_pdftext(t))
for f in ['rpc.md', 'disciplinary-procedure.md', 'admission-discipline.md']:
    print(f, os.path.getsize(f'{OUT}/{f}'))

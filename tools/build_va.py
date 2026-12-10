"""Build Virginia reference files (rules only).
Usage: python3 -I tools/build_va.py <src dir> <out references dir>
<src dir> holds va_rpc.pdf and va_p13.pdf (see BUILD-NOTES)."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
def pdftext(p): return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout

# ---------- rpc.md
raw = pdftext(f'{src}/va_rpc.pdf')
stamp = 'Effective July 27, 2026 (Rule 1.9)'
assert raw.count(stamp) > 50
t = clean_pdftext('\n'.join(l for l in raw.split('\n') if l.strip() != stamp))
lines = t.split('\n')
toc = [m.group(1) for l in lines for m in [re.match(r'^\s+(?:RULE|Rule) (\d\.\d+)\.? .*', l)] if m and ('....' in l or '…' in l or l.startswith('       '))]
toc = list(dict.fromkeys(toc))
o, found = [], []
for l in lines:
    m = re.match(r'^(?:RULE|Rule) (\d\.\d+)\.?\s+[A-Z]', l)
    if m and m.group(1) not in found:
        o += ['', f'## Rule {m.group(1)}', '']; found.append(m.group(1))
    elif re.match(r"^PREAMBLE: A LAWYER'S RESPONSIBILITIES\s*$", l): o += ['', '## Preamble', '']
    o.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)))
open(f'{out}/rpc.md', 'w').write(f"""# Virginia Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments and Virginia Code Comparison and Committee Commentary notes. -->

**Source:** Virginia State Bar, "Virginia Rules of Professional Conduct", dated July 27, 2026, https://www.vsb.org/common/Uploaded%20files/docs/rules-rpc-complete.pdf, retrieved {RET}. The rules are Part 6, Section II of the Rules of the Supreme Court of Virginia. Text extracted with `pdftotext -layout`; page numbers and the per-page stamp "{stamp}" removed; `## Rule` markers added ({len(found)} rules). Nothing reworded.

After the comments, most rules carry a "Virginia Code Comparison" and "Committee Commentary" published with the rules.

---

""" + '\n'.join(o))

# ---------- disciplinary-procedure.md
p = clean_pdftext(pdftext(f'{src}/va_p13.pdf')).split('\n')
last = {}
for i, l in enumerate(p):   # a heading's last occurrence is the body one; earlier ones are table-of-contents lines
    m = re.match(r'^\s*(13-\d+(?:\.\d+)?)\.\s+[A-Z]', l)
    if m and '....' not in l: last[m.group(1)] = i
at = {i: k for k, i in last.items()}
o, n = [], 0
for i, l in enumerate(p):
    if i in at:
        o += ['', f'## Paragraph {at[i]}', '']; n += 1
    o.append(l)
print('para 13 sections', n)
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Virginia Disciplinary Procedure: Rules of the Supreme Court of Virginia, Part 6, Section IV, Paragraph 13

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({n} subparagraphs). -->

**Source:** Virginia State Bar, "Rules of the Virginia Supreme Court, Part Six, Section IV, Paragraph 13, Effective – December 1, 2025", https://vsb.org/common/Uploaded%20files/docs/rules-para13.pdf, retrieved {RET}. Text extracted with `pdftotext -layout`; page numbers removed; `## Paragraph` markers added. Nothing reworded.

Paragraph 13 is the "Procedure for Disciplining, Suspending, and Disbarring Attorneys": definitions, district committees, bar counsel, processing of complaints, hearings, sanctions, reciprocal discipline, reinstatement and related matters.

---

""" + '\n'.join(o))

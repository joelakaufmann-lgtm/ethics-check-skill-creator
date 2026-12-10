"""Build Oregon reference files from the Oregon State Bar's rule PDFs.
Usage: python3 -I tools/build_or.py <src dir> <out references dir>
<src dir> holds orpc.pdf, RulesofProcedure.pdf, admissions.pdf and RulesofLicensure.pdf from
https://www.osbar.org/_docs/rulesregs/ (see BUILD-NOTES)."""
import re, sys, os, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://www.osbar.org/_docs/rulesregs/'

# ---------- two-column pages: rebuild reading order from word positions
def page_words(pdf, f, l):
    """{page: [(left, top, right, text)]} from `pdftotext -tsv`. Line-end hyphens stay as printed."""
    t = subprocess.run(['pdftotext', '-tsv', '-f', str(f), '-l', str(l), pdf, '-'], capture_output=True, text=True).stdout
    pages = {}
    for row in t.split('\n')[1:]:
        c = row.split('\t')
        if len(c) < 12 or c[0] != '5': continue
        x, y, w = float(c[6]), float(c[7]), float(c[8])
        pages.setdefault(int(c[1]), []).append((x, y, x + w, '\t'.join(c[11:])))
    return pages
def lines_of(words, tol=2.5):
    ls = []
    for w in sorted(words, key=lambda w: (w[1], w[0])):
        if ls and abs(w[1] - ls[-1][0]) <= tol: ls[-1][1].append(w)
        else: ls.append([w[1], [w]])
    return [(top, sorted(ws, key=lambda w: w[0])) for top, ws in ls]
def two_column_text(words, head, foot, mid, indent=5.0):
    """Left column, then right column, restarting after each line that runs across both columns.
    Words above `head` or below `foot` (points from the top; running header, footer) are dropped.
    A line indented more than `indent` points gets three leading spaces."""
    words = [w for w in words if head <= w[1] < foot]
    if not words: return []
    c = collections.Counter(round(w[0]) for w in words if mid[0] <= w[0] <= mid[1])
    g = min(x for x, n in c.items() if n >= 5)       # where the right column starts on this page (larger common values are indents)
    full = []
    for top, ws in lines_of(words):
        L = [w for w in ws if w[0] < g - 0.5]; R = [w for w in ws if w[0] >= g - 0.5]
        if any(w[0] < g - 2 and w[2] > g + 2 for w in ws) or (L and R and abs(R[0][0] - g) > 1 and R[0][0] - L[-1][2] < 6): full.append(top)
    isfull = lambda w: any(abs(w[1] - t) <= 2.5 for t in full)
    o = []
    def emit(ws):
        if not ws: return
        base = min(w[0] for w in ws)
        for top, lw in lines_of(ws): o.append(('   ' if lw[0][0] - base > indent else '') + ' '.join(w[3] for w in lw))
    body = [w for w in words if not isfull(w)]
    edges = [-1e9] + sorted(full) + [1e9]
    for i in range(len(edges) - 1):
        lo, hi = edges[i], edges[i + 1]
        if i > 0 and lo - edges[i - 1] > 2.5: o.append(' '.join(w[3] for w in sorted([w for w in words if abs(w[1] - lo) <= 2.5], key=lambda w: w[0])))
        seg = [w for w in body if lo < w[1] < hi]
        assert all(w[2] <= g + 1 for w in seg if w[0] < g - 0.5), 'a left-column word runs into the right column'
        emit([w for w in seg if w[0] < g - 0.5]); emit([w for w in seg if w[0] >= g - 0.5])
    assert collections.Counter(w[3] for w in words) == collections.Counter(t for l in o for t in l.split(' ') if t), 'words lost or repeated'
    return o

# ---------- rpc.md
LASTPAGE = 32                                        # pages 33 to 36 are the tables correlating the former Oregon Code with the rules
pw = page_words(f'{src}/orpc.pdf', 1, LASTPAGE)
STAMP = 'Oregon Rules of Professional Conduct (September 3, 2026)'
for p in pw: assert STAMP in ' '.join(w[3] for w in sorted([w for w in pw[p] if w[1] >= 740], key=lambda w: w[0])), ('footer', p)
toc = list(dict.fromkeys(m.group(1) for l in two_column_text(pw[1], 0, 740, (300, 340)) for m in [re.match(r'^\s*RULE (\d\.\d+(?:-\d)?) ', l)] if m))   # page 1 is the contents page
o, found = [], []
for p in sorted(pw):
    for l in two_column_text(pw[p], 0, 740, (300, 340)):
        m = re.match(r'^\s*RULE (\d\.\d+(?:-\d)?) ', l)
        if m and p > 1 and m.group(1) not in found:
            o += ['', f'## Rule {m.group(1)}', '']; found.append(m.group(1))
        o.append(l)
print('rpc rules', len(found), 'contents', len(toc), 'contents not found', [x for x in toc if x not in found], 'extra', [x for x in found if x not in toc])
assert found == toc, [(a, b) for a, b in zip(found, toc) if a != b]
open(f'{out}/rpc.md', 'w').write(f"""# Oregon Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(found)} rule headings, several of them printed as "[RESERVED]"). The source's closing correlation tables are left out. -->

**Source:** Oregon State Bar, "OREGON RULES OF PROFESSIONAL CONDUCT (as effective September 3, 2026)", {BASE}orpc.pdf, linked from https://www.osbar.org/rulesregs, retrieved {RET}. The source is printed in two columns. The text was rebuilt from the PDF's word positions (`pdftotext -tsv`), left column then right column, one output line per printed line, with line-end hyphens kept as printed; indented lines are shown with three leading spaces. The running footer "{STAMP} Page n" was removed and `## Rule` markers were added. Nothing reworded. On the contents page the entries follow the same left-column-then-right-column order.

**Left out:** pages 33 to 36 of the source, two tables that correlate the former Oregon Code of Professional Responsibility (DR numbers) with these rules; they did not extract reliably. Read them at the source.

The source prints no comments to the rules. After each rule it prints its amendment history, a "Defined Terms" list, and notes headed "Comparison to Oregon Code" and "Comparison to ABA Model Rule".

---

""" + '\n'.join(o) + '\n')

# ---------- single-column rule sets
def layout(name, footer):
    t = subprocess.run(['pdftotext', '-layout', f'{src}/{name}.pdf', '-'], capture_output=True, text=True).stdout.replace('﻿', '')
    keep = [l for l in t.replace('\f', '\n').split('\n') if not re.fullmatch(rf'\s*(\d+\s+)?{footer}(\s+\d+)?\s*', l) and not re.fullmatch(r'\s*[ivx]+\s*', l)]
    return clean_pdftext('\n'.join(keep)).split('\n')
def mark(lines, pat, label):
    """Contents entries are the heading-shaped lines up to the last dot-leader line; headings are matched after it, first occurrence of each number."""
    last = max(i for i, l in enumerate(lines) if '.....' in l)
    toc = list(dict.fromkeys(m.group(1) for l in lines[:last + 1] for m in [re.match(pat, l)] if m))
    o, found = [], []
    for i, l in enumerate(lines):
        m = re.match(pat, l)
        if m and i > last and m.group(1) in toc and m.group(1) not in found:
            o += ['', f'## {label} {m.group(1)}', '']; found.append(m.group(1))
        o.append(l)
    print(label, 'sections', len(found), 'contents', len(toc), 'contents not found', [x for x in toc if x not in found], 'out of order', found != [x for x in toc if x in found])
    return '\n'.join(o), found, toc

br, brf, brt = mark(layout('RulesofProcedure', 'OSB RULES OF PROCEDURE – JANUARY 1, 2026'), r'^\s*Rule (\d+\.\d+) [A-Z]', 'BR')
assert brf == brt
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Oregon State Bar Rules of Procedure (Bar Rules, "BR")

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(brf)} rules). -->

**Source:** Oregon State Bar, "OSB Rules of Procedure, January 1, 2026", {BASE}RulesofProcedure.pdf, linked from https://www.osbar.org/rulesregs as "Rules of Procedure (effective 1/1/2026)", retrieved {RET}. Text extracted with `pdftotext -layout`; the running footer "OSB RULES OF PROCEDURE – JANUARY 1, 2026" and page numbers were removed; `## BR` markers added at each rule heading ({len(brf)}, matching the table of contents). Nothing reworded.

BR 1.2 states that the rules "are adopted by the Board and approved by the Supreme Court pursuant to ORS 9.005(8) and ORS 9.542". BR 1.6 gives the citation form ("BR 1.1(1)"). The rules cover disciplinary counsel, the State Professional Responsibility Board, the Disciplinary Board, inquiries and complaints, formal proceedings, sanctions, reciprocal discipline, reinstatement after discipline and related matters.

---

""" + br)

rfa, rfaf, rfat = mark(layout('admissions', 'RULES FOR ADMISSION OF ATTORNEYS IN OREGON'), r'^\s*(\d+\.\d+) [A-Z]', 'RFA')
rl, rlf, rlt = mark(layout('RulesofLicensure', 'OSB RULES OF LICENSURE – JANUARY 1, 2026'), r'^\s*(\d+\.\d+) [A-Z\[]', 'RL')
open(f'{out}/admission-discipline.md', 'w').write(f"""# Oregon Rules for Admission of Attorneys (RFA) and Oregon State Bar Rules of Licensure (RL)

<!-- MATERIALS STATUS ({RET}): ON FILE in full (RFA, {len(rfaf)} rule headings; RL, {len(rlf)} rule headings). -->

**Source:** Oregon State Bar, https://www.osbar.org/rulesregs, retrieved {RET}. Part 1: "Rules for Admission of Attorneys, January 1, 2026", {BASE}admissions.pdf. Part 2: "OSB Rules of Licensure, January 1, 2026", {BASE}RulesofLicensure.pdf (listed as "Rules of Licensure (effective 1/1/2026)"). Text extracted with `pdftotext -layout`; running footers and page numbers removed; an invisible zero-width character found inside a few words of the source was removed; `## RFA` and `## RL` markers added at rule headings. Nothing reworded.

Part 1 covers the Board of Bar Examiners, applications, the bar examination, character and fitness, admission without examination and other special admissions, law student appearance and temporary practice. Cite as the rules direct: RFA 1.2 says "These rules may be cited as “RFA .”".

Part 2 covers licensure status, administrative suspension, fees, professional liability coverage, trust account (IOLTA) requirements, the New Lawyer Mentoring Program, minimum continuing legal education, reinstatement and resignation. RL 1.3 states that no amendment takes effect "until approved by the Supreme Court"; RL 1.4 gives the citation form ("RL 2.1(1)").

**Not on file:** the Oregon Rules of Professional Conduct for Licensed Paralegals, the Rules for Licensing Paralegals, the Oregon State Bar Bylaws and Policies, the Client Security Fund Rules, the Fee Dispute Resolution Rules, and the State Bar Act (ORS Chapter 9, https://www.oregonlegislature.gov/bills_laws/ors/ors009.html). All are linked from https://www.osbar.org/rulesregs. Disciplinary procedure is in `disciplinary-procedure.md`.

---

# Part 1: Rules for Admission of Attorneys (RFA)

{rfa}

---

# Part 2: Oregon State Bar Rules of Licensure (RL)

{rl}""")

# ---------- opinions: pointer only
open(f'{out}/opinions-index.md', 'w').write(f"""# Oregon Formal Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The Oregon State Bar publishes its formal ethics opinions on its site: https://www.osbar.org/ethics ("Find an Ethics Opinion", https://www.osbar.org/ethics/ethicsops.html, with a table of contents and a search page). The same page offers the collected "Oregon Formal Ethics Opinions" for purchase.

They are not bundled because the Oregon State Bar's Copyright Notice (https://www.osbar.org/copyright.html, read {RET}) reserves all rights and authorizes reproduction and distribution of the site's documents only "for informational purposes" and "for non-commercial purposes", with the copyright notice attached. That does not fit a library released under an open licence.

Rule 8.6 in `rpc.md` describes the weight of these opinions: the Board of Governors may issue formal written advisory opinions, the Legal Ethics Committee and General Counsel's Office may issue informal ones, and the Disciplinary Board and the Oregon Supreme Court may consider a lawyer's good faith effort to comply with an opinion. Read the rule text before relying on this summary.

Do not state the number, date or holding of any Oregon ethics opinion from memory. Tell the user an opinion may exist and must be read at the Oregon State Bar.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Oregon Formal Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any Oregon ethics opinion from memory.
""")

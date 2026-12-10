"""Build Connecticut reference files from the official Connecticut Practice Book PDF.
Usage: python3 -I tools/build_ct.py <src dir> <out references dir>
<src dir> holds PB.pdf from https://www.jud.ct.gov/Publications/PracticeBook/PB.pdf (see BUILD-NOTES)."""
import re, sys, os, subprocess, collections
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
PDF = f'{src}/PB.pdf'
URL = 'https://www.jud.ct.gov/Publications/PracticeBook/PB.pdf'
RPC_PAGES = (12, 76)       # PDF page numbers: Rules of Professional Conduct (printed pages 4 to 68)
CH2_PAGES = (125, 177)     # Superior Court - General Provisions, Chapter 2, Attorneys (printed pages 117 to 169)

# ---------- two-column pages: rebuild reading order from word positions
def page_words(f, l):
    """{page: [(left, top, right, text)]} from `pdftotext -tsv`. Line-end hyphens stay as printed."""
    t = subprocess.run(['pdftotext', '-tsv', '-f', str(f), '-l', str(l), PDF, '-'], capture_output=True, text=True).stdout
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
def two_column_text(words, head=60.0, foot=675.0, mid=(240, 310), indent=5.0):
    """Left column, then right column, restarting after each line that runs across both columns.
    Words above `head` or below `foot` (points from the top; running header, page number) are dropped.
    The right column's start is read from the page: the most common word start near the middle, plus a second start
    within 4 points of it where a section list and the text below it are set slightly differently.
    A line indented more than `indent` points gets three leading spaces."""
    words = [w for w in words if head <= w[1] < foot]
    if not words: return []
    c = collections.Counter(round(w[0]) for w in words if mid[0] <= w[0] <= mid[1])
    mode = c.most_common(1)[0][0]
    cands = [x for x, n in c.items() if x == mode or (abs(x - mode) <= 4 and n >= 5)]
    anchors = [(w[1], round(w[0])) for w in words if round(w[0]) in cands]
    G = lambda y: min(anchors, key=lambda a: abs(a[0] - y))[1]
    full = []
    for top, ws in lines_of(words):
        g = G(top)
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
        assert all(w[2] <= G(w[1]) + 1 for w in seg if w[0] < G(w[1]) - 0.5), 'a left-column word runs into the right column'
        emit([w for w in seg if w[0] < G(w[1]) - 0.5]); emit([w for w in seg if w[0] >= G(w[1]) - 0.5])
    assert collections.Counter(w[3] for w in words) == collections.Counter(t for l in o for t in l.split(' ') if t), 'words lost or repeated'
    return o
def header(words): return ' '.join(w[3] for w in sorted([w for w in words if w[1] < 60], key=lambda w: w[0]))

def build(pages, head_re, toc_re, label, expect_header, list_after):
    pw = page_words(*pages)
    lines = []
    for p in range(pages[0], pages[1] + 1):
        h = header(pw[p])
        assert (expect_header in h) or p == pages[0] or not h, (p, h)
        lines += two_column_text(pw[p])
    start = max(i for i, l in enumerate(lines) if l.strip() == list_after)        # the printed list of rules or sections follows this title line
    first = next(i for i, l in enumerate(lines) if i > start and re.match(head_re, l))
    title = {}
    for l in lines[start:first]:
        m = re.match(toc_re, l)
        if m: title.setdefault(m.group(1), l[m.end(1) + 1:].strip())
    toc = list(title)
    def heading(l):
        # a heading is the number followed by the title as listed (either may be cut short by a line break)
        m = re.match(head_re, l)
        if not m or m.group(1) not in title: return None
        rest, t = l[m.end(2):].strip().rstrip('-'), title[m.group(1)].rstrip('-')
        return m.group(1) if (t.startswith(rest) or rest.startswith(t)) else None
    o, found = [], []
    for i, l in enumerate(lines):
        m = heading(l) if i >= first else None
        if m and m not in found:
            o.append(('', f'## {label} {m}', '')); found.append(m)
        o.append((l,))
    print(label, 'headings', len(found), 'listed', len(toc), 'listed not found', [x for x in toc if x not in found])
    assert found == toc, [(a, b) for a, b in zip(found, toc) if a != b][:5]
    return [x for t in o for x in t], found

# ---------- rpc.md
# the source prints the heading of Rule 5.5 without the period after the number, so the period is optional here; build() requires the listed title in every heading
rpc, rules = build(RPC_PAGES, r'^Rule (\d\.\d+[A-Z]?)(\.?) [A-Z]', r'^\s*(\d\.\d+[A-Z]?)\. [A-Z]', 'Rule', 'RULES OF PROFESSIONAL CONDUCT', 'RULES OF PROFESSIONAL CONDUCT')
assert any('Preamble: A Lawyer’s Responsibilities' in l for l in rpc[:12])
METHOD = "The Practice Book is printed in two columns. The text was rebuilt from the PDF's word positions (`pdftotext -tsv`), left column then right column, one output line per printed line, with line-end hyphens kept as printed; indented lines are shown with three leading spaces. Running page headers and page numbers were removed. Nothing reworded."
EDITION = 'Official 2026 Connecticut Practice Book (Revision of 1998), published by The Commission on Official Legal Publications, "© 2026 by the Secretary of the State, State of Connecticut"'
open(f'{out}/rpc.md', 'w').write(f"""# Connecticut Rules of Professional Conduct (Connecticut Practice Book)

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(rules)} rule headings, with the Preamble, Scope and official Commentaries). -->

**Source:** {EDITION}, {URL} (linked from https://www.jud.ct.gov/pb.htm), printed pages 4 to 68, retrieved {RET}. The book's Explanatory Notes say the 2026 edition contains amendments published in the Connecticut Law Journals dated June 24, 2025, and August 12, 2025. {METHOD} `## Rule` markers added ({len(rules)}, matching the list of rules printed before Rule 1.0).

Each rule is followed by its history note and its official Commentary. Rule 2.2 is printed as repealed. Rules adopted after this edition (see the revision notices on https://www.jud.ct.gov/pb.htm) are not included.

---

""" + '\n'.join(rpc) + '\n')

# ---------- Chapter 2 (Attorneys)
ch2, secs = build(CH2_PAGES, r'^Sec\. (2-\d+[A-Z]?)(\.) ', r'^\s*(2-\d+[A-Z]?)\. ', 'Sec.', 'SUPERIOR COURT—GENERAL PROVISIONS', 'ATTORNEYS')
assert ch2[0].strip() == 'CHAPTER 2' and ch2[1].strip() == 'ATTORNEYS', ch2[:2]
cut = ch2.index('## Sec. 2-29')
adm, disc = ch2[:cut], ch2[cut:]
na = sum(1 for l in adm if l.startswith('## Sec.')); nd = sum(1 for l in disc if l.startswith('## Sec.'))
SRC2 = f"**Source:** {EDITION}, {URL} (linked from https://www.jud.ct.gov/pb.htm), Superior Court—General Provisions, Chapter 2 (Attorneys), printed pages 117 to 169, retrieved {RET}. {METHOD} `## Sec.` markers added (all {len(secs)} sections in the chapter's own list were matched to a heading)."
open(f'{out}/admission-discipline.md', 'w').write(f"""# Connecticut Practice Book Chapter 2 (Attorneys), Sections 2-1 through 2-28B: Admission, Registration, Continuing Legal Education, Advertising Filings

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({na} sections, some printed as repealed). -->

{SRC2}

This file holds the chapter's section list and Sections 2-1 through 2-28B: bar admission and the Bar Examining Committee, attorneys of other jurisdictions, authorized house counsel, appearing pro hac vice (Sec. 2-16), foreign legal consultants, notices by attorneys, clients' funds and attorney registration (Sec. 2-27), minimum continuing legal education (Sec. 2-27A), overdraft notification (Sec. 2-28), and attorney advertising filings and advisory opinions (Secs. 2-28A and 2-28B). Sections 2-29 through 2-83 (grievance procedure, discipline, inactive status, client security fund) are in `disciplinary-procedure.md`. The split into two files is this skill's; the Practice Book prints Chapter 2 as one chapter.

**Not on file:** the regulations of the Connecticut Bar Examining Committee, the rest of the Practice Book, and the General Statutes.

---

""" + '\n'.join(adm) + '\n')
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Connecticut Practice Book Chapter 2 (Attorneys), Sections 2-29 through 2-83: Grievance Procedure, Discipline, Inactive Status, Client Security Fund

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({nd} sections). -->

{SRC2}

This file holds Sections 2-29 through 2-83: grievance panels, the Statewide Grievance Committee, statewide bar counsel and disciplinary counsel, complaints and their review, sanctions, appeals, reciprocal discipline, discipline after conviction, interim suspension, the definition of the practice of law (Sec. 2-44A), presentments, reinstatement, resignation, retirement, inactive status, appointment of an attorney to protect clients' interests, the client security fund, and discipline by consent. Sections 2-1 through 2-28B and the chapter's section list are in `admission-discipline.md`.

**Later amendments not included:** a notice in the Connecticut Law Journal of June 23, 2026 (https://www.jud.ct.gov/legalresources/Docs/LJDocs/Misc/2026/26/pblj_8752.pdf, read {RET}) states that on June 11, 2026 the judges of the Superior Court adopted amendments that "become effective on January 1, 2027"; in Chapter 2 it lists Sections 2-36, 2-38 and 2-47. The text below is the 2026 edition and does not show those amendments. That notice lists no amendment to the Rules of Professional Conduct.

---

""" + '\n'.join(disc) + '\n')

# ---------- opinions: pointer only
open(f'{out}/opinions-index.md', 'w').write(f"""# Connecticut Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here.

| Body | What it issues | Where | Why not bundled |
|---|---|---|---|
| Connecticut Bar Association, Committee on Professional Ethics | "Informal Opinions" and, on occasion, "Formal Opinions" | https://www.ctbar.org/news/CBAPublications/informal-ethics-opinions (read {RET}; the page lists Informal Opinions by year) | Written by a bar association, not a court body; no terms-of-use page could be read (see BUILD-NOTES), and the site's robots file asks for 120 seconds between requests. |
| Statewide Grievance Committee (Practice Book Sec. 2-33) | Advisory opinions on attorney advertising under Practice Book Sec. 2-28B | Connecticut Judicial Branch, https://www.jud.ct.gov/ (exact page not confirmed in this build) | Not located and listed in this build. |

The Connecticut Bar Association's page describes the status of its opinions in these words: "The Formal and Informal Opinions are advisory opinions. Although the Connecticut Supreme Court has on occasion referred to them as well reasoned, the advisory opinions are not authoritative and are not binding on the Statewide Grievance Committee or the courts."

Practice Book Sec. 2-28B (in `admission-discipline.md`) sets out the advertising advisory opinion procedure; read it before describing that procedure.

Do not state the number, date or holding of any Connecticut ethics opinion from memory. Tell the user an opinion may exist and must be read at the source.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Connecticut Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any Connecticut ethics opinion from memory.
""")

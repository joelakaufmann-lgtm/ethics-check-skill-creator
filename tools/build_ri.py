"""Build Rhode Island reference files from PDFs published by the Rhode Island Judiciary (www.courts.ri.gov).
Usage: python3 -I tools/build_ri.py <src dir> <out references dir>
<src dir> holds, from https://www.courts.ri.gov/Courts/SupremeCourt/Documents/ :
  ri_Article5.pdf (Supreme-Rules-Article5.pdf)   ri_Article3.pdf   ri_Article2.pdf   ri_Article4-2.pdf
  ri_DisciplinaryBoard.pdf (Supreme-Rules-DisciplinaryBoard.pdf)  ri_eap_rules.pdf (Supreme-Rules-EthicsAdvisoryPanel.pdf)
and from https://www.courts.ri.gov/attorney-resources/Documents/ :
  ri_ethics_index.pdf (EthicsIndex.pdf)   ri_gio1.pdf ... ri_gio9.pdf (Ethics_General_Opinion<N>.pdf; there is no number 5)
See BUILD-NOTES."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
C = 'https://www.courts.ri.gov/Courts/SupremeCourt/Documents/'
A = 'https://www.courts.ri.gov/attorney-resources/Documents/'
def pdftext(n): return subprocess.run(['pdftotext', '-layout', f'{src}/{n}.pdf', '-'], capture_output=True, text=True).stdout

def load(n, stamp_re):
    """Text lines without page numbers and without the per-page revision stamp. Returns (lines, set of stamps seen)."""
    raw = pdftext(n).replace('\f', '\n')
    stamps = set(re.sub(r'\s+', ' ', m).strip() for m in re.findall(stamp_re, raw))
    ls = [l for l in raw.split('\n') if not re.fullmatch(r'\s*' + stamp_re + r'\s*', l)]
    return clean_pdftext('\n'.join(ls)).split('\n'), stamps

def mark(ls, pat, label):
    """Add '## <label> <number>' above rule headings. A number can also start a wrapped sentence, so for each number
    take the candidate that starts a paragraph (blank line before) if there is one, else the first candidate;
    numbers must rise through the document."""
    key = lambda s: tuple(int(x) for x in s.split('.'))
    cands = {}
    for i, l in enumerate(ls):
        m = re.match(pat, l)
        if m: cands.setdefault(m.group(1), []).append((0 if (i == 0 or not ls[i - 1].strip()) else 1, i))
    pick = {min(v)[1]: k for k, v in cands.items()}
    o, nums, last = [], [], ()
    for i, l in enumerate(ls):
        if i in pick and key(pick[i]) > last:
            last = key(pick[i]); nums.append(pick[i]); o += ['', f'## {label} {pick[i]}', '']
        o.append(l)
    return '\n'.join(o).strip('\n') + '\n', nums

# ---------- rpc.md (Article V)
ls, st = load('ri_Article5', r'Revised October 2023')
assert st == {'Revised October 2023'}, st
assert ls[0].strip() == 'ARTICLE V. RULES OF PROFESSIONAL CONDUCT'
t, nums = mark(ls, r'^\s*Rule (\d\.\d+)\.? [A-Z]', 'Rule')
exp = [f'1.{i}' for i in range(0, 20)] + [f'2.{i}' for i in range(1, 5)] + [f'3.{i}' for i in range(1, 10)] + [f'4.{i}' for i in range(1, 5)] + [f'5.{i}' for i in range(1, 8)] + [f'6.{i}' for i in range(1, 6)] + [f'7.{i}' for i in range(1, 6)] + [f'8.{i}' for i in range(1, 6)] + ['9.1', '9.2']
print('rpc rules', len(nums), 'missing from an unbroken sequence', [x for x in exp if x not in nums], 'extra', [x for x in nums if x not in exp])
assert nums == exp     # the PDF has no table of contents; the check is that the numbering runs without a gap
ncom = len(re.findall(r'(?m)^\s+COMMENTARY\s*$', t))
t = t.replace('\n               PREAMBLE: A LAWYER\'S RESPONSIBILITIES', '\n## Preamble\n\n               PREAMBLE: A LAWYER\'S RESPONSIBILITIES', 1)
assert '## Preamble' in t
open(f'{out}/rpc.md', 'w').write(f"""# Rhode Island Rules of Professional Conduct (Supreme Court Rules, Article V)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: preamble, scope and {len(nums)} rule headings (Rule 2.2 is marked "Deleted"), with the "COMMENTARY" sections. -->

**Source:** Rhode Island Judiciary, "Article V – Rules of Professional Conduct", {C}Supreme-Rules-Article5.pdf (linked from https://www.courts.ri.gov/Legal-Resources/Pages/Supreme-Court-Rules.aspx), retrieved {RET} by direct download. Every page of the document is stamped "Revised October 2023". Text extracted with `pdftotext -layout`; page numbers and that per-page stamp removed; `## Rule` markers added ({len(nums)} rules; {ncom} "COMMENTARY" headings). Nothing reworded. The document has no table of contents; the check made was that the rule numbers run 1.0 to 1.19, 2.1 to 2.4, 3.1 to 3.9, 4.1 to 4.4, 5.1 to 5.7, 6.1 to 6.5, 7.1 to 7.5, 8.1 to 8.5, 9.1 and 9.2 without a gap.

Rhode Island's own additions include Rule 1.19 (required bookkeeping records) and Rules 9.1 and 9.2 (the Ethics Advisory Panel). Material printed after Rule 9.2 in the source (including a client's statement of rights and responsibilities) is kept at the end.

Not checked: whether the Supreme Court has amended Article V since October 2023.

---

""" + t)

# ---------- disciplinary-procedure.md (Article III + Disciplinary Board rules)
l3, s3 = load('ri_Article3', r'Revised November 2023')
assert s3 == {'Revised November 2023'}
t3, n3 = mark(l3, r'^\s*Rule (\d+)\. [A-Z]', 'Article III, Rule')
lb, sb = load('ri_DisciplinaryBoard', r'Revised October 2023')
assert sb == {'Revised October 2023'}
tb, nb = mark(lb, r'^\s*SECTION (\d+)\. [A-Z]', 'Disciplinary Board Rules, Section')
print('art III rules', len(n3), n3, 'board sections', len(nb), nb)
assert n3 == [str(i) for i in range(1, len(n3) + 1)] and nb == [str(i) for i in range(1, len(nb) + 1)]
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Rhode Island Disciplinary Procedure for Attorneys (Supreme Court Rules, Article III) and Rules of Procedure of the Disciplinary Board

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Article III ({len(n3)} rules) and the Rules of Procedure of the Disciplinary Board ({len(nb)} sections). -->

**Source:** Rhode Island Judiciary, https://www.courts.ri.gov/Legal-Resources/Pages/Supreme-Court-Rules.aspx, retrieved {RET} by direct download.

| Part | Document | Address | Edition stamp on every page |
|---|---|---|---|
| 1 | Article III – Disciplinary Procedure for Attorneys | {C}Supreme-Rules-Article3.pdf | "Revised November 2023" |
| 2 | Rules of Procedure of the Disciplinary Board of the Supreme Court of Rhode Island | {C}Supreme-Rules-DisciplinaryBoard.pdf | "Revised October 2023" |

Text extracted with `pdftotext -layout`; page numbers and the per-page stamps removed; `##` markers added at rule and section headings. Nothing reworded. Not checked: later amendment orders.

---

# Part 1: Article III. Disciplinary Procedure for Attorneys

""" + t3 + '\n---\n\n# Part 2: Rules of Procedure of the Disciplinary Board of the Supreme Court of Rhode Island\n\n' + tb)

# ---------- admission-discipline.md (Article II + Article IV)
l2, s2 = load('ri_Article2', r'Revised January 6, 2026')
assert s2 == {'Revised January 6, 2026'}
t2, n2 = mark(l2, r'^\s*Rule (\d+)\. [A-Z]', 'Article II, Rule')
l4, s4 = load('ri_Article4-2', r'Revised March 1[16], 2026')
t4, n4 = mark(l4, r'^\s*Rule (\d+)\. [A-Z]', 'Article IV, Rule')
print('art II rules', len(n2), n2, 'art IV rules', len(n4), n4, 'art IV stamps', sorted(s4))
assert s4 == {'Revised March 11, 2026', 'Revised March 16, 2026'}
assert n2 == [str(i) for i in range(1, len(n2) + 1)] and n4 == [str(i) for i in range(1, len(n4) + 1)]
open(f'{out}/admission-discipline.md', 'w').write(f"""# Rhode Island Admission of Attorneys (Supreme Court Rules, Article II) and Periodic Registration of Attorneys (Article IV)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Article II ({len(n2)} rules) and Article IV ({len(n4)} rules). NOT ON FILE: Rhode Island General Laws, Supreme Court orders, the other Articles of the Supreme Court Rules. -->

**Source:** Rhode Island Judiciary, https://www.courts.ri.gov/Legal-Resources/Pages/Supreme-Court-Rules.aspx, retrieved {RET} by direct download.

| Part | Document | Address | Edition stamp |
|---|---|---|---|
| 1 | Article II – Admission of Attorneys and Others to Practice Law | {C}Supreme-Rules-Article2.pdf | every page "Revised January 6, 2026" |
| 2 | Article IV – Periodic Registration of Attorneys | {C}Supreme-Rules-Article4-2.pdf | pages stamped "Revised March 11, 2026" or "Revised March 16, 2026" |

Text extracted with `pdftotext -layout`; page numbers and the per-page stamps removed; `##` markers added at rule headings. Nothing reworded.

Article II's rule titles: 1 Admission on Examination; 2 Temporary Attorney Admission; 3 Filing a Petition for Admission to the Rhode Island Bar; 4 Character and Fitness Process; 5 Fees and Notice; 6 Board of Bar Examiners; 7 Examinations; 8 Oath Taken by Attorneys; 9 Nonresident Attorneys - In-house Counsel - Senior Law Students; 10 Professional Service Corporations, Limited Liability Partnerships, and Limited Liability Companies; 11 Nonprofit entities; 12 Law Clerks of Justices Not to Practice; 13 Court-Appointed Law-Clerk Advocate Program. Article IV's rule titles: 1 Periodic registration of attorneys; 2 Trust account overdraft notification; 3 Mandatory Continuing Legal Education. Disciplinary procedure is in `disciplinary-procedure.md`.

---

# Part 1: Article II. Admission of Attorneys and Others to Practice Law

""" + t2 + '\n---\n\n# Part 2: Article IV. Periodic Registration of Attorneys\n\n' + t4)

# ---------- opinions
le, se = load('ri_eap_rules', r'Revised June 2024')
assert se == {'Revised June 2024'}
te, ne = mark(le, r'^\s*Rule (\d+)\. [A-Z]', 'Panel Rule')
li, si = load('ri_ethics_index', r'Revised November 12, 2026\s+Page \d+ of \d+')
assert len(si) == 15, si
ti = '\n'.join(li).strip('\n') + '\n'
gio = []
for n in (1, 2, 3, 4, 6, 7, 8, 9):
    g = clean_pdftext(pdftext(f'ri_gio{n}'))
    head = re.sub(r'\s+', ' ', g[:500])
    m = re.search(r'GENERAL INFORMATIONAL OPINION NO\. (\d+) Issued ([A-Z][a-z]+ (?:\d{1,2}, )?\d{4})', head)
    assert m and int(m.group(1)) == n, (n, head[:200])
    gio.append((n, m.group(2), g))
print('panel rules', ne, 'general informational opinions', [(n, d) for n, d, _ in gio], 'index lines', len(li))
rows = '\n'.join(f'| General Informational Opinion No. {n} | {d} | {A}Ethics_General_Opinion{n}.pdf | Full text in `opinions-full.md` |' for n, d, _ in gio)
open(f'{out}/opinions-index.md', 'w').write(f"""# Rhode Island Supreme Court Ethics Advisory Panel: Opinion Finding Aids

<!-- MATERIALS STATUS ({RET}): ON FILE: the Panel's {len(gio)} General Informational Opinions (index here, full text in opinions-full.md); the court's Subject Index of Opinions (opinion numbers by topic, no text); the Rules of the Ethics Advisory Panel. NOT ON FILE: the text of the Panel's numbered opinions (for example 2024-01). -->

**Who issues these.** The Ethics Advisory Panel is a body of the Rhode Island Supreme Court. Rule 9.1 of the Rules of Professional Conduct (in `rpc.md`) establishes it, and its own rules are reproduced in Part 3 below. Rule 9.1 states the effect of acting in accordance with a Panel opinion, and Panel Rule 5 is titled "Effect of advisory opinion"; read both before describing an opinion's weight.

**What is here.**

1. Part 1: a table of the General Informational Opinions listed on https://www.courts.ri.gov/attorney-resources/Pages/EthicsAdvisoryGeneralOpinions.aspx ({len(gio)} opinions; the page lists no Number 5). Their full text is in `opinions-full.md`.
2. Part 2: the court's "Subject Index of Opinions", {A}EthicsIndex.pdf, every page stamped "Revised November 12, 2026". It lists opinion numbers under topics. It gives no dates, titles or holdings.
3. Part 3: the "Rules of the Rhode Island Supreme Court Ethics Advisory Panel", {C}Supreme-Rules-EthicsAdvisoryPanel.pdf, every page stamped "Revised June 2024".

All retrieved {RET} by direct download; text extracted with `pdftotext -layout`; page numbers and per-page stamps removed. Nothing reworded.

**What is not here, and why.** The text of the Panel's numbered opinions is not bundled. The court publishes them through a search page, https://www.courts.ri.gov/Pages/ood.aspx (filter "Ethics Advisory Panel"), which is drawn by script and returned no list to a plain download, so the set could not be listed or fetched in this build. No terms-of-use page was found on the court's site; the issuer is a court body, so the gap is practical, not a rights restriction. To use a numbered opinion, find its number in Part 2, open it at the court's search page, and read it. Do not state the date or holding of a numbered opinion from memory.

---

# Part 1: General Informational Opinions

| Opinion | Issued | Address | On file |
|---|---|---|---|
{rows}

---

# Part 2: Subject Index of Opinions (court's index, revised November 12, 2026)

""" + ti + '\n---\n\n# Part 3: Rules of the Rhode Island Supreme Court Ethics Advisory Panel (revised June 2024)\n\n' + te)

open(f'{out}/opinions-full.md', 'w').write(f"""# Rhode Island Supreme Court Ethics Advisory Panel: General Informational Opinions (Full Text)

<!-- MATERIALS STATUS ({RET}): ON FILE: the {len(gio)} General Informational Opinions the court lists (Nos. 1 to 4 and 6 to 9). The Panel's numbered opinions are not on file; see opinions-index.md. -->

**Source:** Rhode Island Judiciary, https://www.courts.ri.gov/attorney-resources/Pages/EthicsAdvisoryGeneralOpinions.aspx, each opinion a PDF at {A}Ethics_General_Opinion<N>.pdf, retrieved {RET} by direct download. Text extracted with `pdftotext -layout`; page numbers removed; one `##` marker added per opinion. Nothing reworded. The older opinions quote rules as they stood when the opinion was issued; compare the current text in `rpc.md`.

---

""" + '\n\n---\n\n'.join(f'## General Informational Opinion No. {n} (Issued {d})\n\n{g}' for n, d, g in gio))

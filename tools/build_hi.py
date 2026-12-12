"""Build Hawaii rule reference files from the Judiciary's PDFs.
Usage: python3 -I tools/build_hi.py <src dir> <out references dir> [YYYY-MM-DD]
<src dir> holds hrpcond_ada.pdf (Exhibit A, Hawaiʻi Rules of Professional Conduct), rsch_ada.pdf (Rules of the
Supreme Court of the State of Hawaiʻi) and rdb_ada.pdf (Exhibit A-2, Rules of the Disciplinary Board), saved by
hand in a browser from https://www.courts.state.hi.us/legal_references/rules/rulesOfCourt .
The Judiciary site's Terms of Use forbid scripted access, so do not fetch these files with a script (see BUILD-NOTES).
Formal opinions are built separately by build_hi_opinions.py."""
import re, sys, os
from datetime import date
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
from build_id_twocol import pages
src, out = sys.argv[1], sys.argv[2]
RET = date.fromisoformat(sys.argv[3] if len(sys.argv) > 3 else
                         (Path(src) / 'retrieved.txt').read_text().strip()).isoformat()
PAGE = 'https://www.courts.state.hi.us/legal_references/rules/rulesOfCourt'
METHOD = "The source is a two-column PDF; each column was extracted with `pdftotext -layout` and the columns put in reading order. Running headers, page numbers and the per-page \"(Release: mm/yy)\" footers removed, and the table of contents left out. Line breaks are the source's. Nothing reworded."

def okina(s): return s.replace('Hawai#i', 'Hawaiʻi').replace('HAWAI#I', 'HAWAIʻI').replace('Hawai#I', 'HawaiʻI')
def strip_running(text, title, tag):
    keep = []
    page = tag + r'(?:--|–|—)\d+[A-Z]?'
    for l in text.split('\n'):
        s = re.sub(r'\s+', ' ', l).strip()
        if s in {'(This page intentionally left blank.)', 'This page intentionally left blank.'}: continue
        if re.fullmatch(r'(\[?Next [Pp]age( is)? )?' + page + r'\.?\]?|\(Release: \d\d/\d\d\)|[ivxl]+', s): continue
        if re.fullmatch(r'(\(Release: \d\d/\d\d\) ?(' + page + r'|[ivxl]+)|(' + page + r'|[ivxl]+) ?\(Release: \d\d/\d\d\))', s): continue
        if re.fullmatch(r'((Rule ?[\d.]+[A-Z]?|Form \d+|Preamble|Scope) )?' + title + r'( (Rule ?[\d.]+[A-Z]?|Form \d+|Preamble|Scope|Appendix of Forms))?', s): continue
        keep.append(l)
    return clean_pdftext('\n'.join(keep))
def releases(pg): return sorted(set(re.findall(r'\(Release: (\d\d/\d\d)\)', '\n'.join(t for n, t in pg))), key=lambda r: (r[3:], r[:2]))

# ---------- rpc.md
pg = [(n, okina(t)) for n, t in pages(f'{src}/hrpcond_ada.pdf')]
first = next(i for i, (n, t) in enumerate(pg) if "PREAMBLE: A LAWYER'S" in t and 'Table of Contents' not in t)
cover = re.sub(r'\s+', ' ', pg[0][1])
toc = list(dict.fromkeys(re.findall(r'(?m)^\s*Rule (\d\.\d+)\.', '\n'.join(t for n, t in pg[:first]))))
body = strip_running('\n'.join(t for n, t in pg[first:]), 'HAWAIʻI RULES OF PROFESSIONAL CONDUCT', 'HRPC')
o, found = [], []
for l in body.split('\n'):
    m = re.match(r'^\s*Rule ?(\d\.\d+)\.\s+[A-Z]', l)      # some headings are letter-spaced in the source
    if m and len(found) < len(toc) and m.group(1) == toc[len(found)]: o += ['', f'## Rule {m.group(1)}', '']; found.append(m.group(1))
    elif re.match(r"^\s*PREAMBLE: A LAWYER'S\s*$", l): o += ['', '## Preamble', '']
    elif re.match(r'^\s*SCOPE\s*$', l) and '## Scope' not in o: o += ['', '## Scope', '']
    o.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)), 'order same', toc == found, 'releases', releases(pg))
assert toc == found and len(found) == 57 and '## Preamble' in o and '## Scope' in o
open(f'{out}/rpc.md', 'w').write(f"""# Hawaiʻi Rules of Professional Conduct (Exhibit A to the Rules of the Supreme Court of the State of Hawaiʻi)

<!-- MATERIALS STATUS ({RET}): All {len(found)} numbered rules in this PDF, plus Preamble, Scope and committee comments. Verify later orders. -->

**Source:** Hawaiʻi State Judiciary, "Exhibit A: Hawaiʻi Rules of Professional Conduct" (PDF), listed at {PAGE} , saved {RET}. The cover reads: "{cover}". Latest per-page release mark in the file: {releases(pg)[-1]}. {METHOD} The font's "#" for the ʻokina in "Hawaiʻi" was restored. `## Preamble`, `## Scope` and `## Rule` markers added ({len(found)} rules, matching the source's table of contents).

The cover states that the comments and commentary are provided by the rules committee for interpretive assistance and are not binding on the courts.

---

""" + '\n'.join(o).strip('\n') + '\n')

# ---------- Rules of the Supreme Court
pg = pages(f'{src}/rsch_ada.pdf')
first = next(i for i, (n, t) in enumerate(pg) if re.search(r'(?m)^\s*Rule 1\.\s+ADMISSION TO THE BAR\.', t))
cover = re.sub(r'\s+', ' ', pg[0][1])
toctext = '\n'.join(t for n, t in pg[:first])
toc = list(dict.fromkeys(re.findall(r'(?m)^\s*Rule (\d+(?:\.\d+)?)\.', toctext)))
body = strip_running('\n'.join(t for n, t in pg[first:]), 'RULES OF THE SUPREME COURT', 'RSCH')
rules, cur, found = [], None, []
for l in body.split('\n'):
    m = re.match(r'^\s*Rule ?(\d+(?:\.\d+)?)\.\s+[A-Z]', l)
    if m and len(found) < len(toc) and m.group(1) == toc[len(found)]:
        cur = [m.group(1), ['', f'## Rule {m.group(1)}', ''], []]; rules.append(cur); found.append(m.group(1))
    else:
        m = re.match(r'^\s*(\d+)\.(\d+[A-Z]?)\.\s+[A-Z]', l)
        if m and cur and m.group(1) == cur[0] and m.group(2) not in cur[2]:
            cur[1] += ['', f'### {m.group(1)}.{m.group(2)}', '']; cur[2].append(m.group(2))
    if cur: cur[1].append(l)
print('rsch rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)), 'releases', releases(pg))
print('rsch subsections', {r[0]: len(r[2]) for r in rules if r[2]})
assert toc == found and len(found) == 26
SRC = f"""**Source:** Hawaiʻi State Judiciary, "Rules of the Supreme Court" (PDF), listed at {PAGE} , saved {RET}. The cover reads: "{cover}". Latest per-page release mark in the file: {releases(pg)[-1]}. {METHOD} `## Rule` markers added for the {len(found)} numbered rules and `### n.n` markers for their numbered sections."""
adm = [r for r in rules if r[0] != '2']; dis = [r for r in rules if r[0] == '2']
assert len(dis) == 1 and len(dis[0][2]) == 27
# Keep the date label with the first version of Rule 15, including in searches by heading.
prior = next(r[1] for r in adm if r[0] == '14')
disclosure = next(r[1] for r in adm if r[0] == '15')
label = next(i for i, line in enumerate(prior) if line.strip() == 'Rule 15')
disclosure[3:3] = prior[label:]
del prior[label:]
open(f'{out}/admission-discipline.md', 'w').write(f"""# Rules of the Supreme Court of the State of Hawaiʻi (all rules except Rule 2)

<!-- MATERIALS STATUS ({RET}): {len(adm)} numbered rules from the supplied edition and Appendix of Forms. Rule 2 is in disciplinary-procedure.md. Separate trust accounting rules, examiner procedures and later orders are absent. -->

{SRC}

For lawyers start with Rules 1 (admission), 10 (client protection), 11 (trust accounts), 17 (State Bar) and 22 (continuing education). Check separate Rules Governing Trust Accounting and Board of Bar Examiners procedures before advising. Read forms in the original.

**Edition warning.** The PDF contains repeated and overlapping versions of Rule 15 on judicial financial disclosure. Preserve the printed date labels. Consult the Judiciary for the separate July 2026 Rule 15 order and later changes before using that rule.

---
""" + '\n'.join('\n'.join(r[1]) for r in adm).rstrip('\n') + '\n')

pg2 = pages(f'{src}/rdb_ada.pdf')
first = next(i for i, (n, t) in enumerate(pg2) if re.search(r'(?m)^\s*Rule 1\.\s+TITLE; CITATION\.', t) and 'Table of Contents' not in t)
cover2 = re.sub(r'\s+', ' ', pg2[0][1])
toc2 = list(dict.fromkeys(re.findall(r'(?m)^\s*R(?:ULE|ule) (\d+)\.', '\n'.join(t for n, t in pg2[:first]))))
body2 = strip_running('\n'.join(t for n, t in pg2[first:]), 'RULES OF THE DISCIPLINARY BOARD', 'RDB')
o2, found2 = [], []
for l in body2.split('\n'):
    m = re.match(r'^\s*Rule ?(\d+)\.\s+[A-Z]', l)
    if m and len(found2) < len(toc2) and m.group(1) == toc2[len(found2)]: o2 += ['', f'### DB Rule {m.group(1)}', '']; found2.append(m.group(1))
    o2.append(l)
print('rdb rules', len(found2), 'toc', len(toc2), 'toc not found', sorted(set(toc2) - set(found2)), 'extra', sorted(set(found2) - set(toc2)), 'releases', releases(pg2))
assert toc2 == found2 and len(found2) == 33
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Hawaiʻi Disciplinary Procedure: Rule 2 of the Rules of the Supreme Court, and the Rules of the Disciplinary Board (Exhibit A-2)

<!-- MATERIALS STATUS ({RET}): RSCH Rule 2 ({len(dis[0][2])} numbered sections) and the Rules of the Disciplinary Board ({len(found2)} rules) from the supplied PDFs. Verify effective dates against orders. -->

{SRC}

**Second source:** Hawaiʻi State Judiciary, "Exhibit A-2: Rules of the Disciplinary Board of the Hawaiʻi Supreme Court" (PDF), same page, saved {RET}. The cover reads: "{cover2}". Latest per-page release mark in the file: {releases(pg2)[-1]}. Same method; `### DB Rule` markers added.

**Date checks.** The Board rules cover says January 1, 2023. Rules 8 and 22 carry later notes stating October 23, 2025. The Board’s [order in DB No. 25-8001](https://dbhawaii.org/wp-content/uploads/250712-Order-Amending-DB-Rules-22-and-8b.pdf) gives June 26, 2025 for Rules 8(b) and 22. RSCH 2.8 prints July 21, 2026 where nearby sections give July 1. Check the controlling orders before relying on these dates.

---

# Part 1. Rules of the Supreme Court, Rule 2
""" + '\n'.join(dis[0][1]).rstrip('\n') + """

---

# Part 2. Rules of the Disciplinary Board of the Hawaiʻi Supreme Court
""" + '\n'.join(o2).rstrip('\n') + '\n')

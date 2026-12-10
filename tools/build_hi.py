"""Build Hawaii rule reference files from the Judiciary's PDFs.
Usage: python3 -I tools/build_hi.py <src dir> <out references dir>
<src dir> holds hrpcond_ada.pdf (Exhibit A, Hawaiʻi Rules of Professional Conduct), rsch_ada.pdf (Rules of the
Supreme Court of the State of Hawaiʻi) and rdb_ada.pdf (Exhibit A-2, Rules of the Disciplinary Board), saved by
hand in a browser from https://www.courts.state.hi.us/legal_references/rules/rulesOfCourt .
The Judiciary site's Terms of Use forbid scripted access, so do not fetch these files with a script (see BUILD-NOTES).
Formal opinions are built separately by build_hi_opinions.py."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
from build_id_twocol import pages
src, out = sys.argv[1], sys.argv[2]
RET = sys.argv[3] if len(sys.argv) > 3 else 'DATE-NOT-GIVEN'    # date the files were saved
PAGE = 'https://www.courts.state.hi.us/legal_references/rules/rulesOfCourt'
METHOD = "The source is a two-column PDF; each column was extracted with `pdftotext -layout` and the columns put in reading order. Running headers, page numbers and the per-page \"(Release: mm/yy)\" footers removed, and the table of contents left out. Line breaks are the source's. Nothing reworded."

def okina(s): return s.replace('Hawai#i', 'Hawaiʻi').replace('HAWAI#I', 'HAWAIʻI').replace('Hawai#I', 'HawaiʻI')
def strip_running(text, title, tag):
    keep = []
    for l in text.split('\n'):
        s = re.sub(r'\s+', ' ', l).strip()
        if re.fullmatch(r'(\[?Next [Pp]age( is)? )?' + tag + r'--\d+\.?\]?|\(Release: \d\d/\d\d\)|[ivxl]+', s): continue
        if re.fullmatch(r'(\(Release: \d\d/\d\d\) ?(' + tag + r'--\d+|[ivxl]+)|(' + tag + r'--\d+|[ivxl]+) ?\(Release: \d\d/\d\d\))', s): continue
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
assert toc == found and '## Preamble' in o and '## Scope' in o
open(f'{out}/rpc.md', 'w').write(f"""# Hawaiʻi Rules of Professional Conduct (Exhibit A to the Rules of the Supreme Court of the State of Hawaiʻi)

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with the comments. -->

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
assert toc == found
SRC = f"""**Source:** Hawaiʻi State Judiciary, "Rules of the Supreme Court" (PDF), listed at {PAGE} , saved {RET}. The cover reads: "{cover}". Latest per-page release mark in the file: {releases(pg)[-1]}. {METHOD} `## Rule` markers added for the {len(found)} numbered rules and `### n.n` markers for their numbered sections."""
adm = [r for r in rules if r[0] != '2']; dis = [r for r in rules if r[0] == '2']
open(f'{out}/admission-discipline.md', 'w').write(f"""# Rules of the Supreme Court of the State of Hawaiʻi (all rules except Rule 2)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: {len(adm)} rules (Rule 1 admission to the bar; Rule 10 Lawyers' Fund for Client Protection; Rule 11 interest-bearing trust accounts; Rule 17 the Hawaiʻi State Bar; Rule 22 mandatory continuing legal education; and the others), with the Appendix of Forms as extracted. Rule 2 is in disciplinary-procedure.md. -->

{SRC}

Several rules in this set concern judges and court administration rather than lawyers (for example Rules 4, 5, 8, 9, 12, 15 and 19). Forms at the end are reproduced as extracted and may be hard to read.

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
assert toc2 == found2 and len(found2) > 20
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Hawaiʻi Disciplinary Procedure: Rule 2 of the Rules of the Supreme Court, and the Rules of the Disciplinary Board (Exhibit A-2)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: RSCH Rule 2 ({len(dis[0][2])} numbered sections) and the Rules of the Disciplinary Board ({len(found2)} rules). -->

{SRC}

**Second source:** Hawaiʻi State Judiciary, "Exhibit A-2: Rules of the Disciplinary Board of the Hawaiʻi Supreme Court" (PDF), same page, saved {RET}. The cover reads: "{cover2}". Latest per-page release mark in the file: {releases(pg2)[-1]}. Same method; `### DB Rule` markers added.

---

# Part 1. Rules of the Supreme Court, Rule 2
""" + '\n'.join(dis[0][1]).rstrip('\n') + """

---

# Part 2. Rules of the Disciplinary Board of the Hawaiʻi Supreme Court
""" + '\n'.join(o2).rstrip('\n') + '\n')

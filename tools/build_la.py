"""Build Louisiana reference files.
Usage: python3 -I tools/build_la.py <src dir> <out references dir>
<src dir> holds la_rpc.pdf, court-20261216/, lsba_eth.html and ops/*.pdf (see BUILD-NOTES)."""
import re, sys, os, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
from build_south import build_court, DIGESTS
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
def pdftext(p): return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout

# ---------- rpc.md
raw = pdftext(f'{src}/la_rpc.pdf')
stamp = re.compile(r'^With amendments through May 10, 2023\.\s+[ivxlc\d]+\s*$')
assert sum(1 for l in raw.split('\n') if stamp.match(l)) > 50
lines = clean_pdftext('\n'.join(l for l in raw.replace('\f', '\n').split('\n') if not stamp.match(l))).split('\n')
body = next(i for i, l in enumerate(lines) if re.match(r'^Rule 1\.0\.\s+Terminology\s*$', l))
toc = list(dict.fromkeys(m.group(1) for l in lines[:body] for m in [re.match(r'^\s*Rule (\d\.\d+)\.', l)] if m))
o, found = lines[:body], []
for l in lines[body:]:
    m = re.match(r'^Rule (\d\.\d+)\.\s+\S', l)
    if m and m.group(1) not in found:
        o += ['', f'## Rule {m.group(1)}', '']; found.append(m.group(1))
    o.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)))
assert found == toc
open(f'{out}/rpc.md', 'w').write(f"""# Louisiana Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(found)} rule headings, black-letter text; this publication carries no comments). -->

**Source:** Louisiana Attorney Disciplinary Board, "Louisiana Rules of Professional Conduct, With amendments through May 10, 2023", https://www.ladb.org/docs/Publication/ROPC/ROPC.pdf, retrieved {RET} by direct download. The Board is the publisher named on the title page; its site linked this file as the current rules on the retrieval date. Text extracted with `pdftotext -layout`; page numbers and the per-page footer "With amendments through May 10, 2023." removed; `## Rule` markers added. Nothing reworded.

**Currency caution.** A fresh download from the Board on December 16, 2026 matched the PDF used here (SHA-256 {DIGESTS["la_rpc.pdf"]}). The printed edition still ends May 10, 2023. Check for intervening orders at https://www.lasc.org/Supreme_Court_Rules before relying on a rule.

This publication contains the rules only. It prints no comments. The IOLTA rules appear inside Rule 1.15.

---

""" + '\n'.join(o) + '\n')

build_court('la', src, out)

# ---------- opinions
s = open(f'{src}/lsba_eth.html', errors='replace').read()
items = re.findall(r'(?is)<li class="list-group-item">\s*(<a href="[^"]*/documents/Ethics/[^"]+\.pdf".*?)</li>', s)
def flat(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x)).replace('\xa0', ' ')).strip()
RIGHTS = f"Public opinions of the Louisiana State Bar Association Rules of Professional Conduct Committee, listed at https://www.lsba.org/Members/EthicsAdvisory.aspx . Read on {RET}: that page, the Association's Disclaimers page (https://www.lsba.org/NewsAndPublications/Disclaimers.aspx) and the notice printed in the opinions. None restricts reuse; the site has no robots file and no terms-of-use page was found. The Association's notice says: \"Public opinions are those which the Committee has published—specifically designated thereon as “PUBLIC”—and may be cited\", and that the Committee's opinions \"are not binding on any person or tribunal, including—but not limited to—the Office of Disciplinary Counsel and the Louisiana Attorney Disciplinary Board.\""
idx, full = [], []
for it in items:
    href = re.search(r'href="([^"]+)"', it).group(1); fn = href.split('/')[-1]
    url = 'https://www.lsba.org/documents/Ethics/' + fn
    parts = [flat(p) for p in re.split(r'(?i)<br\s*/?>', it)]; parts = [p for p in parts if p]
    m = re.match(r'^(\d\d-LSBA-RPCC-\d+) PUBLIC Opinion \(([\d/]+)\)$', parts[0]); assert m, parts
    num, date = m.groups(); title = parts[1]; rules = '; '.join(parts[2:])
    tx = clean_pdftext(pdftext(f'{src}/ops/{fn}')); assert len(tx) > 3000, fn
    idx.append(f"| {num} | {date} | {title.replace('|', '/')} | {rules.replace('|', '/')} | {url} |")
    full.append(f"## Opinion {num}\n\n**Listed as:** {parts[0]}. {title}\n\n**Source:** {url}\n\n{tx}")
print('opinions', len(full))
assert len(full) == 22
open(f'{out}/opinions-index.md', 'w').write(f"""# Louisiana State Bar Association Public Ethics Opinions: Index

<!-- MATERIALS STATUS ({RET}): {len(idx)} public opinions indexed, all with full text in opinions-full.md. -->

{RIGHTS}

**How to use.** Find candidate opinions here, then read each in full in `opinions-full.md` (section `## Opinion NN-LSBA-RPCC-NNN`). The number, date, title and rules columns are copied from the Association's list; where the list gives no rules for an opinion the column is empty. The list gives no status (withdrawn, superseded) for any opinion. The Association's page states: "The Louisiana Rules of Professional Conduct are amended periodically. Lawyers should consult the most current version of the rules when reviewing the opinions." Several opinions predate later rule amendments. The Association gives this citation form: "LSBA-RPCC PUBLIC Opinion 05-RPCC-001 (04/04/2005)". The heading printed on an opinion may write its number differently from the list.

The Association's Ethics Advisory Service also issues private opinions, which are not published and are not on file.

| Opinion (as listed) | Date | Title | Rules (as listed) | Source |
|---|---|---|---|---|
""" + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Louisiana State Bar Association Public Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): {len(full)} public opinions on file, 2005 through 2021. -->

{RIGHTS}

Text extracted from each opinion's PDF with `pdftotext -layout`; page numbers removed; nothing reworded. Footnotes appear where the PDF places them, at the foot of each page. Read the whole opinion before quoting it.

---

""" + '\n\n---\n\n'.join(full) + '\n')

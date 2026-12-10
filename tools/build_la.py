"""Build Louisiana reference files.
Usage: python3 -I tools/build_la.py <src dir> <out references dir>
<src dir> holds la_rpc.pdf, la_phv.pdf, lsba_eth.html and ops/*.pdf (see BUILD-NOTES)."""
import re, sys, os, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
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

**Currency caution.** The edition date printed on the source is May 10, 2023. Whether the Supreme Court of Louisiana has amended the rules since then was not confirmed in this build: the Court's own rules pages (https://www.lasc.org/Supreme_Court_Rules) could not be read by direct download. Confirm the current text there before relying on a rule.

This publication contains the rules only. It prints no comments. The IOLTA rules appear inside Rule 1.15.

---

""" + '\n'.join(o) + '\n')

# ---------- admission-discipline.md (pro hac vice section only)
phv = clean_pdftext(pdftext(f'{src}/la_phv.pdf'))
assert 'Section 13. Pro Hac Vice Admission' in phv
open(f'{out}/admission-discipline.md', 'w').write(f"""# Louisiana Admission Rules: Supreme Court Rule XVII, Section 13 (Pro Hac Vice Admission) only

<!-- MATERIALS STATUS ({RET}): PARTLY ON FILE. Only Rule XVII, Section 13 (pro hac vice) is on file. The rest of Rule XVII and all other admission, registration, MCLE and trust-account rules are NOT ON FILE. -->

**Source:** Louisiana Attorney Disciplinary Board, "Pro Hac Vice - Rule", https://www.ladb.org/docs/Publication/PHV-Rule-07012015.pdf, retrieved {RET} by direct download. The file is headed "Louisiana Supreme Court Rule XVII, Admission to the Bar of the State of Louisiana, Section 13. Pro Hac Vice Admission". Text extracted with `pdftotext -layout`; page numbers removed. Nothing reworded.

**Currency caution.** The file name carries the date 07012015 and the file was created in June 2015. Whether Section 13 has been amended since was not confirmed in this build. Treat this copy as a starting point and confirm the current text at https://www.lasc.org/Supreme_Court_Rules?p=RuleXVII .

**Not on file.** Do not quote or characterize these from memory:

| Source | Where |
|---|---|
| Supreme Court Rule XVII (admission to the bar), other than Section 13 | https://www.lasc.org/Supreme_Court_Rules?p=RuleXVII ; Louisiana Supreme Court Committee on Bar Admissions, https://www.lascba.org/ |
| Other Supreme Court rules on the bar (registration, continuing legal education and others; rule numbers not confirmed in this build) | https://www.lasc.org/Supreme_Court_Rules |
| Louisiana Revised Statutes on attorneys (the pro hac vice rule cites Louisiana Revised Statute 37:214) | https://www.legis.la.gov/ |

Disciplinary procedure (Supreme Court Rule XIX) is not on file either; see `disciplinary-procedure.md`. Trust-account and IOLTA provisions are in Rule 1.15 in `rpc.md`.

---

""" + phv)

# ---------- disciplinary-procedure.md (status note)
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Louisiana Disciplinary Procedure: Supreme Court Rule XIX

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

Nothing in this category is on file. Do not quote or characterize Rule XIX from memory.

The Supreme Court of Louisiana publishes Rule XIX on its own site, which serves the rule text only through scripts and could not be read by direct download on {RET}. The Louisiana Attorney Disciplinary Board's publications page (https://www.ladb.org/Resources/Publications.aspx) links to these addresses:

| Source | Where |
|---|---|
| Rule XIX | https://www.lasc.org/Supreme_Court_Rules?p=RuleXIX |
| Appendix A (Procedural Rules for the Disciplinary Board) | https://www.lasc.org/Supreme_Court_Rules?p=RuleXIXAppendixA |
| Appendix B (Procedural Rules for Hearing Committees) | https://www.lasc.org/Supreme_Court_Rules?p=RuleXIXAppendixB |
| Appendix C (Procedural Rules for Probation Monitors) | https://www.lasc.org/Supreme_Court_Rules?p=RuleXIXAppendixC |
| Appendix D (guidelines on permanent disbarment) | https://www.lasc.org/Supreme_Court_Rules?p=RuleXIXAppendixD |
| Appendix E (Trust Account Disclosure and Overdraft Notification Authorization Form) | https://www.lasc.org/Supreme_Court_Rules?p=RuleXIXAppendixE |
| An order of the Court amending Appendix A, Rule 9(e) (file created October 2026; not reproduced) | https://www.ladb.org/docs/RuleXIXAppxARule9e.pdf |
| Louisiana Attorney Disciplinary Board, "Formal Hearing Practice Guide" (the Board's own guide, not a rule; not reproduced) | https://www.ladb.org/docs/Publication/PracticeGuide.pdf |
""")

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

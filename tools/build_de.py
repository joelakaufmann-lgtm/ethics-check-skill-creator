"""Build Delaware reference files from PDFs published by the Delaware Judiciary (courts.delaware.gov).
Usage: python3 -I tools/build_de.py <src dir> <out references dir>
<src dir> holds (https://courts.delaware.gov/forms/download.aspx?id=NNN):
  de_rpc.pdf (160568)  de_disc.pdf (160798)  de_supr.pdf (174928)  de_bbe.pdf (182618)
  de_cle.pdf (160618)  de_fund.pdf (32698)   de_upl.pdf (160788)   de_principles.pdf (39428)
  dsba_ethics_index.html (https://www.dsba.org/publications/ethics-opinions-index/)
See BUILD-NOTES."""
import re, sys, os, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
D = 'https://courts.delaware.gov/forms/download.aspx?id='
def pdftext(n): return subprocess.run(['pdftotext', '-layout', f'{src}/{n}.pdf', '-'], capture_output=True, text=True).stdout
def pdftitle(n):
    i = subprocess.run(['pdfinfo', f'{src}/{n}.pdf'], capture_output=True, text=True).stdout
    m = re.search(r'(?m)^Title:\s*(.*)$', i); return m.group(1).strip() if m else ''

# ---------- rpc.md
raw = pdftext('de_rpc')
title = pdftitle('de_rpc')
assert 'as amended through 11-18-25' in title, title
lines = clean_pdftext(raw).split('\n')
body0 = next(i for i, l in enumerate(lines) if l.startswith("Del. Rules of Prof'l Conduct"))
toc = [m.group(1) for l in lines[:body0] for m in [re.match(r'^\s*(\d\.\d+A?)\.\s?\S', l)] if m]
NAV = re.compile(r'^\s*(«|•)\s.*»\s*$')
o, found, skip, nskip, nlines = [], [], False, 0, 0
for l in lines[body0:]:
    if re.match(r'^\s*INDEX TO THE DELAWARE LAWYERS’ RULES OF\s*$', l): break
    if NAV.match(l): skip = False; continue            # the PDF's previous/next navigation line
    if re.match(r'^\s+FORMS\s*$', l): skip = False
    if re.match(r'^\s+NOTES TO DECISIONS\s*$', l): skip = True; nskip += 1
    if skip: nlines += 1; continue
    m = re.match(r"^Del\. Rules of Prof'l Conduct (Rule (\d\.\d+A?)|Preamble: A)\s*$", l)
    if m:
        if m.group(2): o += ['', f'## Rule {m.group(2)}', '']; found.append(m.group(2))
        else: o += ['', '## Preamble', '']
    o.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)), 'case-note blocks omitted', nskip, 'lines', nlines)
assert toc == found and len(found) == len(set(found))
body = '\n'.join(o)
assert 'NOTES TO DECISIONS' not in body and 'effective Nov. 20, 2025' in body
ncom = len(re.findall(r'(?m)^\s+COMMENT\s*$', body))
open(f'{out}/rpc.md', 'w').write(f"""# The Delaware Lawyers' Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full: preamble and {len(found)} rule headings (two marked deleted), with comments. The case annotations ("Notes to Decisions") and the subject index printed in the source are NOT reproduced. -->

**Source:** Delaware Judiciary, "Delaware Lawyers' Rules of Professional Conduct with comments", {D}160568 (linked from https://courts.delaware.gov/rules/), retrieved {RET} by direct download. The document prints no edition date; the file's embedded title is "{title}", and the latest history note in the text is "effective Nov. 20, 2025" (Rule 1.15). Text extracted with `pdftotext -layout`; page breaks and the file's previous/next navigation lines removed; `## Rule` markers added ({len(found)} rules). Nothing reworded.

**Left out on purpose:** the source prints a "NOTES TO DECISIONS" block of case annotations after {nskip} of the rules, and a subject index at the end. The document does not say who wrote the annotations, so they are not reproduced here ({nlines} lines omitted in all). Everything else is kept: rule text, history notes in parentheses, "COMMENT" sections ({ncom}), and the short "Cross references" and "Revisor's note" lines. Read case law at the source and verify it before citing.

The source heads each rule with the line "Del. Rules of Prof'l Conduct Rule 1.0"; that line is kept under each marker.

---

""" + body.strip('\n') + '\n')

# ---------- helpers for the plain rule sets
def ruleset(n):
    """Return (text with ## markers, list of rule numbers). Headings are 'Rule N. Title' at the left margin.
    A heading is accepted when its number is higher than the last one and either the line before is blank
    or the number is the next one (this rejects sentences that wrap onto a line starting 'Rule 62. ...')."""
    ls = clean_pdftext(pdftext(n)).split('\n')
    o, nums, last = [], [], 0
    for i, l in enumerate(ls):
        m = re.match(r'^Rule (\d+(?:\.\d+)?)\. (?!Form )\S', l)
        if not m:   # one heading in the CLE rules is run onto the end of the previous paragraph in the PDF text
            m2 = re.search(r'\.Rule (\d+)\. [A-Z]', l)
            m = m2 if m2 and float(m2.group(1)) == last + 1 else None
        if m and float(m.group(1)) > last and (i == 0 or not ls[i - 1].strip() or float(m.group(1)) <= last + 1):
            last = float(m.group(1)); nums.append(m.group(1)); o += ['', f'## Rule {m.group(1)}', '']
        o.append(l)
    return '\n'.join(o).strip('\n') + '\n', nums

# ---------- disciplinary-procedure.md
t, nums = ruleset('de_disc')
print('disc rules', len(nums), nums)
assert [n for n in nums if '.' not in n] == [str(i) for i in range(1, 29)] and [n for n in nums if '.' in n] == ['22.1']
assert 'Effective March 9, 2000, as amended through October 8, 2025' in t
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Delaware Lawyers' Rules of Disciplinary Procedure

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(nums)} rules: 1 to 28 and 22.1). -->

**Source:** Delaware Judiciary, "Delaware Lawyers' Rules of Disciplinary Procedure", {D}160798 (linked from https://courts.delaware.gov/rules/), retrieved {RET} by direct download. The document is headed "Effective March 9, 2000, as amended through October 8, 2025". Text extracted with `pdftotext -layout`; page numbers removed; `## Rule` markers added. Nothing reworded.

Covers the Board on Professional Responsibility, the Preliminary Review Committee (PRC), the Office of Disciplinary Counsel (ODC), grounds for discipline, sanctions, procedure, interim suspension, reciprocal discipline, disability, reinstatement, notice to clients and receivers. The "History" notes after each rule are part of the source.

**Not on file:** the Supreme Court's amendment orders, and disciplinary decisions.

---

""" + t)

# ---------- admission-discipline.md
sraw = pdftext('de_supr')
stitle = pdftitle('de_supr')
sl = [l for l in sraw.replace('\f', '\n').split('\n') if not re.fullmatch(r'\s*RULES OF THE SUPREME COURT OF THE STATE OF DELAWARE\s*', l) and not re.fullmatch(r'Page \d+', l.strip())]
a = next(i for i, l in enumerate(sl) if re.fullmatch(r'\s*PART V\. ATTORNEYS\s*', l))
b = next(i for i, l in enumerate(sl) if re.match(r'^\s*PART VI\. ', l))
po, pnums, last = [], [], 0
for l in sl[a:b]:
    m = re.match(r'^Rule (\d+(?:\.\d+)?)\. (?!Form )\S', l)
    if m and float(m.group(1)) > last:
        last = float(m.group(1)); pnums.append(m.group(1)); po += ['', f'## Supreme Court Rule {m.group(1)}', '']
    po.append(l.rstrip())
partv = re.sub(r'\n{4,}', '\n\n\n', '\n'.join(po)).strip('\n') + '\n'
print('supr part V rules', len(pnums), pnums)
assert pnums[0] == '51' and pnums[-1] == '74' and '71' in pnums
parts = [('de_bbe', '182618', 'Rules of the Board of Bar Examiners of the State of Delaware'),
         ('de_cle', '160618', 'The Delaware Rules for Continuing Legal Education'),
         ('de_fund', '32698', 'Rules of the Trustees of the Lawyers’ Fund for Client Protection of the Supreme Court of Delaware'),
         ('de_upl', '160788', 'Rules of the Unauthorized Practice of Law Subcommittee of the Board on Professional Responsibility')]
bodies, rows = [], []
for k, (n, idn, name) in enumerate(parts, start=2):
    t, nums = ruleset(n)
    assert re.sub(r'\s+', ' ', name) in re.sub(r'\s+', ' ', t[:600]), name
    print(n, len(nums), nums)
    bodies.append(f'\n---\n\n# Part {k}: {name}\n\n' + t)
    rows.append((k, name, idn, len(nums), pdftitle(n)))
pr = clean_pdftext(pdftext('de_principles'))
assert 'Principles of Professionalism for Delaware' in pr[:200]
bodies.append('\n---\n\n# Part 6: Principles of Professionalism for Delaware Lawyers\n\n' + pr)
bbe_t = bodies[0]
assert '(As amended through September 12, 2023)' in bbe_t and 'Revised, effective Sept. 12, 2017.' in bodies[3]
def tnote(x): return f'embedded file title "{x}"' if x else 'no embedded file title'
open(f'{out}/admission-discipline.md', 'w').write(f"""# Delaware Admission, Bar Membership, CLE, Client Protection and Unauthorized Practice Rules

<!-- MATERIALS STATUS ({RET}): ON FILE: Supreme Court Rules, Part V (Rules {pnums[0]} to {pnums[-1]}, {len(pnums)} rule headings); Board of Bar Examiners Rules; Rules for Continuing Legal Education; Lawyers' Fund for Client Protection Rules; Unauthorized Practice of Law Subcommittee Rules; Principles of Professionalism. NOT ON FILE: the rest of the Supreme Court Rules, Delaware Code provisions, the Supreme Court's amendment orders. -->

**Source:** Delaware Judiciary, https://courts.delaware.gov/rules/ and https://courts.delaware.gov/bbe/rules.aspx, each file retrieved {RET} by direct download. Text extracted with `pdftotext -layout`; page numbers and running page headers removed; `##` markers added at rule headings. Nothing reworded.

| Part | Document | Address | Edition information found |
|---|---|---|---|
| 1 | Rules of the Supreme Court of the State of Delaware, Part V "Attorneys" only (Rules {pnums[0]} to {pnums[-1]}) | {D}174928 | no date printed in the document; embedded file title "{stitle}" |
| 2 | {parts[0][2]} | {D}182618 | printed "(As amended through September 12, 2023)" |
| 3 | {parts[1][2]} | {D}160618 | no date printed at the head; {tnote(rows[1][4])} |
| 4 | {parts[2][2]} | {D}32698 | no date printed at the head; {tnote(rows[2][4])} |
| 5 | {parts[3][2]} | {D}160788 | printed "Revised, effective Sept. 12, 2017." |
| 6 | Principles of Professionalism for Delaware Lawyers | {D}39428 | the text says the Principles were adopted "effective November 1, 2003" |

Part 1 covers the Board of Bar Examiners and admission (Rules 51 to 54), limited permission to practice (Rules 55 to 55.3), legal interns (Rule 56), Rule 57 and 57.1 representation, Rule 58, professional ethics and the Board on Professional Responsibility and Office of Disciplinary Counsel (Rules 61 to 64), IOLTA (Rule 65), the Lawyers' Fund (Rule 66), professional organizations (Rule 67), categories of Bar membership and annual registration (Rule 69), continuing legal education (Rule 70), admission pro hac vice (Rules 71 and 72) and the Lawyers' Assistance Program (Rule 74). The forms printed with Rules 55.3 and 56 are kept under those rules.

The disciplinary procedure rules are in `disciplinary-procedure.md`.

---

# Part 1: Rules of the Supreme Court of the State of Delaware, Part V (Attorneys)

""" + partv + ''.join(bodies))

# ---------- opinions (pointer with an identifier list only)
s = open(f'{src}/dsba_ethics_index.html', errors='replace').read()
main = re.search(r'(?is)<main.*?</main>', s).group(0)
ops = []
for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', main):
    m = re.search(r'(?is)Opinion\s*<a[^>]+href="([^"]+\.pdf)"[^>]*>\s*(\d{4}-\d+)\s*</a>(.*)', p)
    if m:
        rest = html.unescape(re.sub(r'<[^>]+>', '', m.group(3))).replace('\xa0', ' ')
        rest = re.sub(r'\s+', ' ', rest).strip().lstrip(':;').strip()
        ops.append((m.group(2), rest.replace('|', '/'), m.group(1)))
ids = [x[0] for x in ops]
plain = set(re.findall(r'(?m)^Opinion (\d{4}-\d+)', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)</p>', '\n', main)))))
print('dsba opinions linked', len(ops), 'unique', len(set(ids)), 'named in text', len(plain), 'named but not linked', sorted(plain - set(ids)))
assert len(ops) > 70
note = 'NOTE: The committee did not issue any Ethics Opinions for 2002, 2005, and from 2012-2020.'
assert note.replace('NOTE: ', '') in re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', main)))
def rules_only(r):
    """Some paragraphs run the summary on after the rule list. Keep the rule list only; never the summary."""
    return r if 0 < len(r) <= 90 else 'see the index page'
# the page usually prints each heading twice, once as its own paragraph; take the shortest paragraph text for each number
short = {}
for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', main):
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', p)).replace('\xa0', ' ')).strip()
    m = re.match(r'^Opinion (\d{4}-\d+)\s*[:;]?\s*(.*)$', t)
    if m and m.group(2) and (m.group(1) not in short or len(m.group(2)) < len(short[m.group(1)])): short[m.group(1)] = m.group(2).replace('|', '/')
ops = [(i, short.get(i, r), u) for i, r, u in ops]
rowsmd = '\n'.join(f'| {i} | {rules_only(r)} | {u} |' for i, r, u in ops)
rowsmd += ''.join(f'\n| {i} | see the index page | no link on the index page |' for i in sorted(plain - set(ids), reverse=True))
nrows = len(ops) + len(plain - set(ids))
open(f'{out}/opinions-index.md', 'w').write(f"""# Delaware State Bar Association Committee on Professional Ethics: Opinion List (identifiers and links only)

<!-- MATERIALS STATUS ({RET}): IDENTIFIER LIST ONLY. {nrows} opinions listed by number ({len(ops)} with the publisher's link). No opinion text and no summaries are bundled. -->

**Source:** Delaware State Bar Association, "Ethics Index", https://www.dsba.org/publications/ethics-opinions-index/, retrieved {RET}. The page states: "The Committee has compiled an Index of Ethics Opinions from 1978-2011 to facilitate your research. {note}"

**Who issues these.** The Committee on Professional Ethics is a standing committee of the Delaware State Bar Association. The Association's committee page (https://www.dsba.org/sections-committees/standing-committees/professional-ethics/) states: "The DSBA Ethics Committee is NOT an arm of the Supreme Court of Delaware". The opinions are bar-association guidance, not court authority.

**Why only a list.** The Association's site carries the notice "Copyright © 2025 Delaware State Bar Association, All Rights Reserved" and no statement permitting reuse, and the opinion files sit on a separate host whose robots file could not be read (it answered 403). So no opinion file was downloaded. The table gives the opinion number, the rule references as the index page prints them after the number (where they could be separated from the summary; otherwise "see the index page"), and the link the index page gives. The page's one-paragraph summaries are not copied. Older entries cite the former Code of Professional Responsibility (DR and EC numbers). Open the opinion at the link and read it before relying on it. The links were not tested.

**Other guidance.** The Office of Disciplinary Counsel, an arm of the Supreme Court, gives informal, non-binding guidance by telephone or email on a lawyer's contemplated, prospective conduct (https://courts.delaware.gov/odc/ethics.aspx). It does not publish opinions there.

Do not state the holding of any opinion from memory.

| Opinion | Rules as listed by the publisher | Publisher's link |
|---|---|---|
{rowsmd}
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Delaware State Bar Association · full texts

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file for the Bar series. See [JEAC 2004-2 and 2026-1](public-advisories.md) for the separate public judicial opinions on leaving a firm. `opinions-index.md` lists the Delaware State Bar Association Committee on Professional Ethics opinions by number with links. Do not quote or characterize any opinion from memory.
""")

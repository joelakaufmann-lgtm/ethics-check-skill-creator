"""Build District of Columbia reference files (partial: admission and unauthorized-practice rules, and the
court committee's Rule 49 opinions; the Rules of Professional Conduct and D.C. Bar Rule XI are incomplete).
Usage: python3 -I tools/build_dc.py <src dir> <out references dir>
<src dir> holds, as saved through a browser from www.dccourts.gov on 2026-12-10 (see BUILD-NOTES):
  pdf/      the court's PDFs of D.C. App. R. 46, 46-A, 46-B, 48 and 49
  ops/      the PDFs linked from the Committee on Unauthorized Practice of Law page
  cupl_list.txt    the link labels and addresses on that page ("label || address", page order)
  orders/M-223-05.Pdf    historical order used by this builder
  orders_list.txt  rows of the Court of Appeals Orders and Notices list that name the Rules of Professional
                   Conduct, Rule XI or the Rules Governing the Bar ("label date || address", list order)"""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-10'
SITE = 'https://www.dccourts.gov'
RULES_PAGE = SITE + '/court-of-appeals/court-of-appeals-resources/rules-of-the-dc-court-of-appeals'
CUPL_PAGE = SITE + '/court-of-appeals/dc-bar-admissions/committee-on-unauthorized-practice-of-law'
ORDERS_PAGE = SITE + '/court-of-appeals/court-of-appeals-orders-and-notices'
DISC_PAGE = SITE + '/court-of-appeals/dc-bar-admissions/attorney-discipline'
BAR_RPC = 'https://www.dcbar.org/for-lawyers/legal-ethics/rules-of-professional-conduct'
BAR_XI = 'https://www.dcbar.org/about/who-we-are/rules-and-bylaws/rules-governing-the-district-of-columbia-bar/rule-xi-disciplinary-proceedings'

def pdftext(p):
    return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout
def pdfmeta(p, key):
    for l in subprocess.run(['pdfinfo', p], capture_output=True, text=True).stdout.split('\n'):
        if l.startswith(key + ':'): return l.split(':', 1)[1].strip()
    return ''
def day(s):   # pdfinfo date 'Tue Apr  7 09:24:59 2026 PDT' -> 'Apr 7, 2026'
    m = re.match(r'\w+ (\w+)\s+(\d+) [\d:]+ (\d{4})', s)
    return f'{m.group(1)} {m.group(2)}, {m.group(3)}' if m else 'not recorded'
def pairs(fn):
    rows = []
    for l in open(f'{src}/{fn}'):
        l = l.rstrip('\n')
        if l: a, b = l.rsplit(' || ', 1); rows.append((a, b))
    return rows

# ---------- admission-discipline.md : D.C. App. R. 46, 46-A, 46-B, 48, 49
RULES = [('46', '46. Admission to the Bar_0.pdf', 'Rule 46. Admission to the Bar.'),
         ('46-A', 'DCCA Rule 46-A.pdf', 'Rule 46-A. Admission to the Bar Based on COVID-19 Emergency Examination Waiver.'),
         ('46-B', '46B. Temporary Admission to the Bar for Military Spouse Attorneys.pdf', 'Rule 46-B. Temporary Admission to the Bar for Military Spouse Attorneys.'),
         ('48', '48. Legal Assistance by Law Students.pdf', 'Rule 48. Legal Assistance by Law Students.'),
         ('49', 'DCCA Rule 49.pdf', 'Rule 49. Unauthorized Practice of Law.')]
o, meta = [], []
for num, fn, heading in RULES:
    p = f'{src}/pdf/{fn}'
    t = clean_pdftext(pdftext(p))
    lines = t.split('\n')
    assert lines[0].strip() == heading, (num, lines[0])
    meta.append((num, fn, pdfmeta(p, 'Pages'), day(pdfmeta(p, 'ModDate') or pdfmeta(p, 'CreationDate')), len(t)))
    o += ['', f'## Rule {num}', '']
    if num == '49':
        i = [k for k, l in enumerate(lines) if l.strip() == 'COMMENTARY']
        assert len(i) == 1, i
        secs = [m.group(1) for l in lines[:i[0]] for m in [re.match(r'^\(([a-e])\) [A-Z][A-Z .]+', l)] if m]
        assert secs == list('abcde'), secs
        c0 = next(k for k, l in enumerate(lines) if l.startswith('(c) ACTIVITIES')); d0 = next(k for k, l in enumerate(lines) if l.startswith('(d) THE COMMITTEE'))
        exc = [int(m.group(1)) for l in lines[c0:d0] for m in [re.match(r"^\s{0,3}\((\d+)\) [A-Z][a-zA-Z ,;.’'-]+\.( |$)", l)] if m]
        assert exc == list(range(1, 15)), exc     # items (c)(1)-(14)
        com = [l.strip() for l in lines[i[0]:] if re.match(r'^Commentary to Rule 49\(', l)]
        print('rule 49 sections', secs, 'items (c)(1)-(14) found; commentary headings', len(com))
        o += lines[:i[0]] + ['', '## Rule 49 Commentary', ''] + lines[i[0]:]
    else:
        o += lines
print('rules', [(m[0], m[2], m[3], m[4]) for m in meta])
src_rows = '\n'.join(f'| Rule {n} | {SITE}/sites/default/files/rules-court-of-appeals/{fn.replace(" ", "%20")} | {pg} | {d} | {c:,} |' for n, fn, pg, d, c in meta)
open(f'{out}/admission-discipline.md', 'w').write(f"""# District of Columbia Court of Appeals Rules on Admission and Unauthorized Practice (D.C. App. R. 46, 46-A, 46-B, 48, 49)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: D.C. App. R. 46, 46-A, 46-B, 48 and 49 (Rule 49 with its Commentary). For historical amendments to conduct rules and disciplinary procedure, see conduct-orders.md and rule-xi-2008.md. -->

**Source:** District of Columbia Courts, "Rules of the DC Court of Appeals", {RULES_PAGE} (page marked "Last Updated : 02/04/2026"), one PDF per rule, saved through a browser on {RET}. The PDFs print no edition or effective date; the table gives the date inside each file's properties, which is when the file was made and not an effective date. Amendment orders were not compared against this text. Text extracted with `pdftotext -layout`; bare page numbers removed; `## Rule` markers added, and one `## Rule 49 Commentary` marker where the source has the heading "COMMENTARY". Nothing reworded.

| Rule | Address | Pages | Date in file properties | Characters |
|---|---|---|---|---|
{src_rows}

Rule 46 is admission to the Bar. Rule 46-A is admission based on the COVID-19 emergency examination waiver. Rule 46-B is temporary admission for military spouse attorneys. Rule 48 is legal assistance by law students. Rule 49 is unauthorized practice of law, with the permitted activities in Rule 49(c) (items (1) through (14) in this copy, the last being Community Justice Worker Programs; Rule 49(a)(2) itself still reads "Rules 49(c)(1)-(13)"), the Committee on Unauthorized Practice of Law in Rule 49(d), proceedings before the court in Rule 49(e), and the Commentary.

---
""" + '\n'.join(o))

# ---------- opinions: Committee on Unauthorized Practice of Law (a committee of the court)
links = pairs('cupl_list.txt')
ops = [(l, u) for l, u in links if l.startswith('Opinion ') or l.startswith('Advisory Letter')]
assert len(ops) == 25, len(ops)
idx, full, n_text = [], [], 0
for label, url in ops:
    fn = url.rsplit('/', 1)[1]
    p = f'{src}/ops/{fn}'
    assert os.path.exists(p), fn
    m = re.match(r'^Opinion (\d+-\d+): (.*)$', label)
    num, title = (m.group(1), m.group(2)) if m else ('Advisory Letter', label)
    t = clean_pdftext(pdftext(p))
    pages = pdfmeta(p, 'Pages')
    if len(t.strip()) < 500:      # scanned image, no text layer
        idx.append(f'| {num} | {title} | See upl-scans.md | NO: separate OCR in upl-scans.md ({pages} pages) | {url} |')
        continue
    if m:
        a, b = num.split('-')
        assert re.search(rf'(?i)opinions?\s+{a}\s*-\s*{b}', t[:600]), (num, t[:200])   # the file is the opinion the link says it is
    d = re.search(r'Issued ([A-Z][a-z]+ \d{1,2}, \d{4})', t[:1500])
    n_text += 1
    idx.append(f'| {num} | {title} | {d.group(1) if d else "see the text"} | yes ({pages} pages, {len(t):,} characters) | {url} |')
    full += ['', f'## Opinion {num}', '', f'**Listed as:** {label}', f'**Address:** {url}', '', t]
print('cupl opinions listed', len(ops), 'bundled with text', n_text, 'scanned', len(ops) - n_text)
open(f'{out}/opinions-index.md', 'w').write(f"""# District of Columbia Opinions Index

<!-- MATERIALS STATUS ({RET}): INDEXED: the 24 opinions and one advisory letter of the D.C. Court of Appeals Committee on Unauthorized Practice of Law ({n_text} bundled in full, {len(ops) - n_text} scanned with separate OCR). NOT INDEXED AND NOT BUNDLED: every D.C. Bar Legal Ethics Committee opinion. -->

## 1. Committee on Unauthorized Practice of Law (Rule 49 opinions)

A “NO” in the table means the PDF lacked embedded text. For those rows see [unverified OCR and issue dates](upl-scans.md). Check original scans before relying on any passage.

**Source:** District of Columbia Courts, "Committee on Unauthorized Practice of Law", {CUPL_PAGE} (page marked "Last Updated : 02/09/2026"), read on {RET}. Numbers, titles and addresses are the page's own link labels. The "Issued" column is the date printed in the opinion's heading where the text has one. The page gives no status (withdrawn, superseded) for any opinion.

**These opinions interpret Rule 49 as it read when each was issued.** Rule 49 has been amended since; several opinions quote earlier wording and earlier subsection numbers. Read the current rule and Commentary in `admission-discipline.md` first, and compare before relying on an opinion.

| No. | Title | Issued | Full text in `opinions-full.md` | Address |
|---|---|---|---|---|
{chr(10).join(idx)}

## 2. D.C. Bar Legal Ethics Committee opinions (interpreting the Rules of Professional Conduct)

**None are indexed or bundled.** The D.C. Bar publishes them on its own site, whose Terms & Conditions (https://www.dcbar.org/terms-conditions, read 2026-12-09) limit use to personal, noncommercial viewing and bar copying or inclusion in another work without the D.C. Bar's written consent. Nothing was taken from that site. Addresses only:

| What | Where |
|---|---|
| Legal Ethics Opinions 210 to present | https://www.dcbar.org/for-lawyers/legal-ethics/ethics-opinions-210-present |
| Legal Ethics Opinions 2 to 209 | https://www.dcbar.org/for-lawyers/legal-ethics/legal-ethics-opinions-2-209 |

Do not state the number, date or holding of any Legal Ethics Committee opinion from memory. Tell the user an opinion may exist and where to look.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# District of Columbia Court of Appeals Committee on Unauthorized Practice of Law: Opinions, Full Text

<!-- MATERIALS STATUS ({RET}): ON FILE: {n_text} of the 24 Rule 49 opinions listed by the court (those whose PDF has a text layer). See upl-scans.md for unverified OCR of Opinions 14-04 through 20-08 and the advisory letter. D.C. Bar Legal Ethics Committee opinions remain external. -->

**Source:** District of Columbia Courts, {CUPL_PAGE}, PDFs saved through a browser on {RET}. The Committee is appointed by the court under D.C. App. R. 49(d). Text extracted with `pdftotext -layout`; bare page numbers removed; one `## Opinion` marker, the page's link label and the address added before each opinion. Nothing reworded; line spacing is as extracted.

**Caution:** each opinion speaks as of its date and quotes Rule 49 as it then read. The current Rule 49 and Commentary are in `admission-discipline.md`. See `opinions-index.md` for the full list, including the opinions that are not on file.

---
""" + '\n'.join(full) + '\n')

# ---------- rpc.md and disciplinary-procedure.md : status notes with the court's own order list
orders = pairs('orders_list.txt')
assert len(orders) == 25, len(orders)
def otable(rows):
    r = []
    for label, url in rows:
        m = re.match(r'^(.*) ([A-Z][a-z]{2} \d{2}, \d{4})$', label)
        r.append(f'| {m.group(2)} | {m.group(1)} | {url} |')
    return '\n'.join(r)
is_rpc = lambda l: re.search(r'Pro\w*\.? ?Cond|Professional [Cc]onduct|IOLTA', l)
rpc_rows = [x for x in orders if is_rpc(x[0])]
bar_rows = [x for x in orders if not is_rpc(x[0])]
print('orders listed: conduct rules', len(rpc_rows), 'bar rules / Rule XI', len(bar_rows))
m223 = clean_pdftext(pdftext(f'{src}/orders/M-223-05.Pdf'))
assert 'effective date of the Rules as amended is February 1,' in m223
open(f'{out}/rpc.md', 'w').write(f"""# District of Columbia Rules of Professional Conduct: current compilation external

<!-- MATERIALS STATUS ({RET}): Current compilation external. See conduct-orders.md for historical excerpts. This file holds only pointers and the court's list of its own orders about the rules. -->

**See [selected 2025 orders](conduct-orders.md) for historical research only.** Do not quote, paraphrase or characterize any D.C. conduct rule or comment from memory, and do not substitute the ABA Model Rules. For any conduct-rule question, tell the user the rule text must be read at the official source below.

## Why

The D.C. Court of Appeals adopts the rules, but the compiled current text with comments is published on the D.C. Bar's site, whose Terms & Conditions (https://www.dcbar.org/terms-conditions, read 2026-12-09) do not allow copying into another work without the D.C. Bar's written consent. The court's own site ({SITE}, read {RET}) does not carry a compiled copy. It carries the orders listed below, which amend single rules at different dates. They do not give a consolidated current text.

## Where the rules are published

| What | Where |
|---|---|
| D.C. Rules of Professional Conduct, with comments | {BAR_RPC} |
| Court of Appeals orders adopting and amending the rules | {ORDERS_PAGE} |

## Court of Appeals orders about the Rules of Professional Conduct

**Source:** District of Columbia Courts, "Court of Appeals Orders and Notices", {ORDERS_PAGE}, all 37 list pages (367 rows) read on {RET}; the rows below are those whose label names the Rules of Professional Conduct or the IOLTA rules. Labels and dates are the list's own. The list reaches back to 2001 and is not a complete amendment history. Except as noted below, the orders themselves were not read.

| Date on list | Label on list | Address |
|---|---|---|
{otable(rpc_rows)}

The separate historical supplement includes clean attachments from the first two of these orders and a link to the correction. Reviewed sources include the order of Apr 08, 2025 (54 pages; its first page has no text layer; it attaches red-line and clean versions of Rules 1.1, 1.6, 4.4, 5.3 and 3.8), the order of May 14, 2025 (9 pages; first page has no text layer; it states "The amendments will go into effect September 15, 2025") and the order of Jul 21, 2025 (2 pages; first page has no text layer).

The 2006 order is one page and is reproduced here in full, as extracted with `pdftotext -layout`:

```
{m223.rstrip()}
```
""")
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# District of Columbia Disciplinary Procedure (D.C. Bar Rule XI): current compilation external

<!-- MATERIALS STATUS ({RET}): Current compilation external. For historical amendments see rule-xi-2008.md. This file holds only pointers and the court's list of its own orders. -->

**Consult the current D.C. Bar Rule XI ("Disciplinary Proceedings") at the official source.** Do not quote or characterize it from memory. Unauthorized-practice enforcement under D.C. App. R. 49(d) and (e) is on file in `admission-discipline.md`; that is a different procedure.

## What the court's site says

The court's "Attorney Discipline" page ({DISC_PAGE}, marked "Last Updated : 02/04/2026", read {RET}) reads: "In the exercise of its inherent jurisdiction over members of the legal profession, the Court established the District of Columbia Bar and the Board on Professional Responsibility. The Court has the power to promulgate the rules regarding attorney discipline and to impose discipline upon attorneys. The Board on Professional Responsibility is the disciplinary arm of the Court, which administers the attorney discipline system and supports the adjudication of disciplinary cases."

That page links, for the rules, to the D.C. Bar's site. The D.C. Bar's Terms & Conditions (https://www.dcbar.org/terms-conditions, read 2026-12-09) do not allow copying into another work without its written consent, so nothing was taken from it.

## Where the rules are published

| What | Where |
|---|---|
| Rule XI, Disciplinary Proceedings (current text) | {BAR_XI} |
| Court of Appeals orders amending the Rules Governing the Bar | {ORDERS_PAGE} |

## Court of Appeals orders about Rule XI and the Rules Governing the Bar

**Source:** District of Columbia Courts, "Court of Appeals Orders and Notices", {ORDERS_PAGE}, all 37 list pages (367 rows) read on {RET}; the rows below are those whose label names Rule XI, the D.C. Bar Rules or the Rules Governing the Bar. Labels and dates are the list's own. The list reaches back to 2001 and is not a complete amendment history. The orders themselves were not read, except the one noted below.

| Date on list | Label on list | Address |
|---|---|---|
{otable(bar_rows)}

See [M-230-07, historical amendments](rule-xi-2008.md). The 2008 PDF omits unchanged provisions. Later orders in the table amend Rule XI.
""")

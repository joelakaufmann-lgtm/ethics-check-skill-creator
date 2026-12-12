"""Build West Virginia reference files.
Usage: python3 -I tools/build_wv.py <src dir> <out references dir>
<src dir> holds rpc.html, rldp.html, admission.html, odc_Legal-Ethics-Opinion.html (see BUILD-NOTES)."""
import re, sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
def read(n): return open(f'{src}/{n}', errors='replace').read()
def main_of(t):
    m = re.search(r'(?is)<main.*?</main>', t)
    return m.group(0) if m else re.search(r'(?is)<body.*</body>', t).group(0)

# ---------- rpc.md (court page; every rule heading is an <h5 id="ruleN.N">)
raw = main_of(read('rpc.html'))
ids = re.findall(r'<h5 id="rule([0-9.]+)"', raw)
raw = re.sub(r'<h5 id="rule([0-9.]+)"[^>]*>', lambda m: f'<p>@@RULE {m.group(1)}@@</p><h5>', raw)
t = html_to_text(raw)
i = t.index('WEST VIRGINIA RULES OF PROFESSIONAL CONDUCT')
t = t[i:]
o, found = [], []
for l in t.split('\n'):
    m = re.fullmatch(r'@@RULE ([0-9.]+)@@', l)
    if m:
        o += [f'## Rule {m.group(1)}']; found.append(m.group(1)); continue
    if l.strip() == 'Back to the Top': continue          # site navigation
    if l.startswith("Preamble: A Lawyer") and '##PRE' not in o:
        if 'seenpre' in globals(): o += ['## Preamble', '']
        seenpre = True                                   # first occurrence is the table of contents
    o.append(l)
t = '\n'.join(o)
toc = re.findall(r'(?m)^Rule (\d\.\d+) ', t[:t.index('## Preamble')])
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)), 'dupes', len(found) - len(set(found)))
assert found == ids and len(found) == len(set(found))
open(f'{out}/rpc.md', 'w').write(f"""# West Virginia Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments ({len(found)} rule headings; Rule 2.2 is marked deleted). -->

**Source:** Supreme Court of Appeals of West Virginia, West Virginia Judiciary site, "West Virginia Rules of Professional Conduct", https://www.courtswv.gov/legal-community/court-rules/west-virginia-rules-professional-conduct, retrieved {RET} by direct download of the web page. The page prints no edition date; it states that comprehensive amendments were approved by order of September 29, 2014, effective January 1, 2015, and individual rules carry their own amendment notes where the page gives them. The court's "Recent Rules Orders" page, read the same day, listed no order amending these rules. The court's terms of use say copies of rules on the site "are not the official versions"; verify against the official printed rules before relying on a quotation. HTML converted to text; the "Back to the Top" link removed; `## Rule` markers added. Nothing reworded.

---

""" + t.strip() + '\n')

# ---------- disciplinary-procedure.md (Office of Lawyer Disciplinary Counsel page)
t = html_to_text(main_of(read('rldp.html')))
a = t.index('Rules of Lawyer Disciplinary Procedure\n'); b = t.index('\nFollow Us On')
o, n = [], []
for l in t[a:b].split('\n'):
    m = re.match(r'^Rule (\d+(?:\.\d+)?)\.? [A-Z]', l)
    if m and len(l) < 120 and m.group(1) not in n:
        o += [f'## Rule {m.group(1)}', '']; n.append(m.group(1))
    o.append(l)
print('rldp rules', len(n), n[:3], n[-3:])
dp = len(n)
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# West Virginia Rules of Lawyer Disciplinary Procedure

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({dp} rule headings). -->

**Source:** Office of Lawyer Disciplinary Counsel, "Rules of Lawyer Disciplinary Procedure", https://wvodc.org/lawyer-disciplinary-procedure, retrieved {RET} by direct download of the web page. The West Virginia Judiciary's court-rules page links to this page for these rules. The page prints no edition date; rules carry their own amendment notes, the latest seen being "Amended by Order entered December 16, 2024". HTML converted to text; site navigation and footer removed; `## Rule` markers added. Nothing reworded.

---

""" + '\n'.join(o).strip() + '\n')

# ---------- admission-discipline.md (court page)
t = html_to_text(main_of(read('admission.html')))
t = t[t.index('RULES FOR ADMISSION TO THE PRACTICE OF LAW'):]
lines = t.split('\n')
toc = [m.group(1) for l in lines for m in [re.match(r'^Rule (\d+\.\d+)\. ', l)] if m]
half = len(toc) // 2
assert toc[:half] == toc[half:], 'table of contents and body headings differ'
seen, o, n = {}, [], 0
for l in lines:
    m = re.match(r'^Rule (\d+\.\d+)\. ', l)
    if m:
        seen[m.group(1)] = seen.get(m.group(1), 0) + 1
        if seen[m.group(1)] == 2:
            o += [f'## Rule {m.group(1)}', '']; n += 1
    o.append(l)
print('admission rules', n, 'toc', half)
open(f'{out}/admission-discipline.md', 'w').write(f"""# West Virginia Rules for Admission to the Practice of Law

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({n} rules). NOT ON FILE: State Bar Bylaws and Administrative Rules, Standards of Professional Conduct, statutes. -->

**Source:** Supreme Court of Appeals of West Virginia, West Virginia Judiciary site, "Rules for Admission to the Practice of Law", https://www.courtswv.gov/legal-community/rules-for-admission, retrieved {RET} by direct download of the web page. The page prints no edition date; rules carry their own amendment notes. HTML converted to text; `## Rule` markers added at the body headings. Nothing reworded.

Not on file: the West Virginia State Bar Bylaws and Administrative Rules (the court's Recent Rules Orders page lists amendments to both in 2026), the Standards of Professional Conduct (https://wvodc.org/Standards-of-Professional-Conduct), the Rules of the West Virginia Judicial and Lawyer Assistance Program, and West Virginia Code provisions on attorneys. Do not quote them from memory. Lawyer discipline is in `disciplinary-procedure.md`.

---

""" + '\n'.join(o).strip() + '\n')

# ---------- opinions (index only; the published PDFs are image scans without a text layer)
t = read('odc_Legal-Ethics-Opinion.html')
rows = []
for m in re.finditer(r'href="([^"]+)"[^>]*>(.*?)</a>', t, re.S):
    u = html.unescape(m.group(1))
    s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(2)))).strip()
    if 'storage.googleapis.com' in u or 'drive.google.com' in u:
        rows.append((s, u))
assert len(rows) == len(set(rows))
tab = '\n'.join(f"| {s.replace('|', '/')} | {u} |" for s, u in rows)
print('opinion rows', len(rows))
open(f'{out}/opinions-index.md', 'w').write(f"""# West Virginia Legal Ethics Opinions: Index

<!-- MATERIALS STATUS ({RET}): INDEX ONLY. {len(rows)} entries copied from the official list; no opinion text is bundled. -->

**Source:** Office of Lawyer Disciplinary Counsel, "Legal Ethics Opinions" (chronological list), https://wvodc.org/Legal-Ethics-Opinion, retrieved {RET}. Each row below is one link on that page: the link text exactly as printed (identifier and title) and the address it points to. The list is in the page's own order, newest first. A subject-matter arrangement is at https://wvodc.org/legal-ethics-opinion-by-subject-matter (not reproduced).

**Why no full text.** All {len(rows) - 1} PDF files on the list were downloaded; every one is an image scan with no text layer, so no verbatim text could be extracted. One entry (L.E.O. 2009-02) links to a file-sharing page and was not fetched. Read an opinion at its address before relying on it.

**Status information.** The only status information on the list is what the entry titles themselves say (for example an entry for a 2012 Lawyer Disciplinary Board order that vacates prior opinions, and entries marked eliminated, withdrawn or "no opinion issued"). Which earlier opinions the 2012 order vacated is stated only in that order, which is not on file. Treat any opinion as possibly vacated or superseded until checked. Rule 2.16 of the Rules of Lawyer Disciplinary Procedure (`disciplinary-procedure.md`) governs formal advisory opinions; Rule 2.15 governs informal advice.

Do not state the holding or date of any opinion from memory. The titles below are the publisher's labels, not summaries of holdings.

| Entry as printed on the official list | Address |
|---|---|
{tab}
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# West Virginia Legal Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. The Office of Lawyer Disciplinary Counsel publishes the opinions as scanned images without a text layer, so verbatim text could not be extracted in this build. See `opinions-index.md` for the official list and addresses. Do not quote or characterize any opinion from memory.
""")

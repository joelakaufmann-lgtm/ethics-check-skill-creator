"""Build Indiana reference files from saved pages of the Indiana Rules of Court site (rules.incourts.gov).
Usage: python3 -I tools/build_in.py <src dir> <out references dir>
<src dir> holds the pages saved as <set>__<rule>__current.htm and <set>__default.htm (see BUILD-NOTES)."""
import re, sys, os, html
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://rules.incourts.gov/Content/'

def main_part(fn):
    s = open(f'{src}/{fn}', errors='replace').read()
    i = s.find('id="mc-main-content"'); assert i > 0, fn
    return s[s.find('>', i) + 1:]

def to_text(b):
    """Page body to text: one paragraph per block, indent classes kept as leading spaces, table cells joined with ' | '. No rewording."""
    b = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', b)
    b = re.sub(r'(?is)<p class="ruleset">.*?</p>', '', b)                 # the rule set's name, repeated on every page
    b = re.sub(r'(?is)<div class="downloads">.*?</div>', '', b)
    b = re.sub(r'(?i)<p class="indent(\d)"[^>]*>', lambda m: '\n@@IND%s@@' % m.group(1), b)
    b = re.sub(r'(?i)<br\s*/?>', '\n', b)
    b = re.sub(r'(?i)</t[dh]>', ' | ', b)
    b = re.sub(r'(?i)<(?:p|h[1-6]|tr|li|div|table)\b[^>]*>', '\n', b)
    b = re.sub(r'(?i)</(?:p|h[1-6]|tr|li|div|table)>', '\n', b)
    t = html.unescape(re.sub(r'<[^>]+>', '', b)).replace('\xa0', ' ')
    o = []
    for l in t.split('\n'):
        k = re.match(r'^@@IND(\d)@@', l); ind = int(k.group(1)) if k else 0
        l = re.sub(r'[ \t\r]+', ' ', re.sub(r'@@IND\d@@', '', l)).strip()
        l = re.sub(r'^\|\s*', '', l) if l.startswith('| ') else l
        if l: o += ['  ' * ind + l, '']
    return '\n'.join(o).strip()

def toc(setname):
    b = main_part(f'{setname}__default.htm')
    note = re.search(r'(?is)<p class="rulenote">(.*?)</p>', b)
    note = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?i)<br\s*/?>', '; ', note.group(1))))).strip() if note else ''
    links = [(h, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()) for h, x in re.findall(r'(?is)<a href="([^"]+/current\.htm)"[^>]*>(.*?)</a>', b)]
    return note, links

def build(setname, links, mark):
    o, n = [], 0
    for href, title in links:
        fn = f"{setname}__{href.replace('/', '__')}"
        b = main_part(fn)
        h1 = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.search(r'(?is)<h1[^>]*>(.*?)</h1>', b).group(1)))).strip()
        assert re.sub(r'\W+', '', h1.lower()) == re.sub(r'\W+', '', title.lower()) or title.lower().startswith('use of non'), (h1, title)
        o += ['', f'## {mark(h1)}', '', to_text(b), '', f'[Page address: {BASE}{setname}/{href}]', '']; n += 1
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(o)).strip() + '\n', n

def rule_mark(prefix):
    def f(h1):
        m = re.match(r'^Rule (\d+\.\d+|\d+)\b', h1)
        return f'{prefix}Rule {m.group(1)}' if m else h1
    return f

SITE = 'The site\'s home page states: "The rules published here are current as of August 1, 2026."'
METHOD = 'Each rule is a separate page on the site; the pages were saved one at a time and converted to plain text, one paragraph per block, with the page\'s indent levels kept as leading spaces and table cells joined with " | ". `##` markers were added at each rule; the "Effective ..." line under each heading is the page\'s own; the "[Page address: ...]" line was added. Nothing reworded.'

# ---------- rpc.md
note, links = toc('prof-conduct')
b = main_part('prof-conduct__default.htm')
last = re.search(r'(?is)<h2><a href="(rule9-0/current\.htm)"[^>]*>(.*?)</a>', b)
if last and last.group(1) not in [h for h, _ in links]: links.append((last.group(1), re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', last.group(2))).strip()))
links = list(dict.fromkeys(links))
t, n = build('prof-conduct', links, rule_mark(''))
nr = len(re.findall(r'^## Rule \d', t, re.M))
open(f'{out}/rpc.md', 'w').write(f"""# Indiana Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments ({n} pages: Preamble, Scope, {nr} rules, and the page titled "Use Of Non-Lawyer Assistants", Guidelines 9.1 and following). -->

**Source:** Indiana Supreme Court, Indiana Rules of Court, "Indiana Rules of Professional Conduct", {BASE}prof-conduct/default.htm, retrieved {RET} by scripted download. The contents page reads: "{note}". {SITE} {METHOD}

---

""" + t)
print('rpc pages', n, 'rules', nr, note)

# ---------- admission and discipline
note, links = toc('admission-discipline')
links = list(dict.fromkeys(links))
r23 = [l for l in links if l[0].startswith('rule23/')]
sec = [(f'rule23/{h}', x) for h, x in re.findall(r'(?is)<a href="(section\d/current\.htm)"[^>]*>(.*?)</a>', main_part('admission-discipline__rule23__current.htm'))]
sec = list(dict.fromkeys((h, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()) for h, x in sec))
def m23(h1):
    return 'Admission and Discipline Rule 23' if h1.startswith('Rule 23.') else 'Admission and Discipline Rule 23, Part ' + h1
t23, n23 = build('admission-discipline', r23 + sec, m23)
ns = len(re.findall(r'(?m)^Section \d+\. ', t23.split('## Admission and Discipline Rule 23, Part', 1)[1]))
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Indiana Disciplinary Procedure: Admission and Discipline Rule 23, Disciplinary Commission and Proceedings

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Rule 23, its table of contents page and its five parts (I Overview; II The Disciplinary Commission and Bar Associations; III Specific Procedures; IV General Provisions; V Trust Accounts). -->

**Source:** Indiana Supreme Court, Indiana Rules of Court, "Indiana Rules for Admission to the Bar and the Discipline of Attorneys", Rule 23, {BASE}admission-discipline/rule23/current.htm and its five part pages, retrieved {RET} by scripted download. The rule set's contents page reads: "{note}". {SITE} {METHOD}

Part V of Rule 23 holds the trust account provisions (including IOLTA and overdraft reporting); read it together with Rule 1.15 in `rpc.md`.

---

""" + t23)
rest = [l for l in links if not l[0].startswith('rule23/')]
ta, na = build('admission-discipline', rest, rule_mark('Admission and Discipline '))
open(f'{out}/admission-discipline.md', 'w').write(f"""# Indiana Rules for Admission to the Bar and the Discipline of Attorneys (other than Rule 23)

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({na} pages): Rules 1 through 22 and 24 through 31, the Mandatory Continuing Legal Education guidelines page and the Judges and Lawyers Assistance Program guidelines page. Rule 23 is in disciplinary-procedure.md. -->

**Source:** Indiana Supreme Court, Indiana Rules of Court, "Indiana Rules for Admission to the Bar and the Discipline of Attorneys", {BASE}admission-discipline/default.htm, retrieved {RET} by scripted download. The contents page reads: "{note}". {SITE} {METHOD}

**Not on file:** Indiana Code provisions, and the Indiana Rules of Trial Procedure and other rule sets.

---

""" + ta)
print('rule 23 pages', n23, 'sections', ns, '| other pages', na, note)

# ---------- opinions (Indiana Supreme Court Disciplinary Commission advisory opinions)
import subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
lp = open(f'{src}/adv_ops.html', errors='replace').read()
intro = re.search(r'These nonbinding advisory opinions.*?attributable to the Indiana Supreme Court\.', html.unescape(re.sub(r'<[^>]+>', '', lp)), re.S).group(0)
intro = re.sub(r'\s+', ' ', intro)
rows = [(h, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()) for h, x in re.findall(r'(?is)<a\b[^>]*href="(/courts/ojar/files/dc-opn-[^"]+\.pdf)"[^>]*>(.*?)</a>', lp)]
full, idx = [], []
for href, title in rows:
    m = re.match(r'^Opinion #(\d+-\d+)\s*-\s*(.*?)\s*\(([A-Z][a-z]+ \d{1,2}, \d{4})\)$', title); assert m, title
    num, subj, date = m.groups()
    tx = clean_pdftext(subprocess.run(['pdftotext', '-layout', f'{src}/ops/{os.path.basename(href)}', '-'], capture_output=True, text=True).stdout)
    assert len(tx) > 2000 and re.search(r'OPINION\s+#' + num, tx), num
    url = 'https://www.in.gov' + href
    full.append(f'## Disciplinary Commission Opinion #{num}\n\n**Listed as:** {title}\n\n**Source:** {url}\n\n{tx}')
    idx.append(f'| #{num} | {date} | {subj} | {url} |')
RIGHTS = f'Advisory opinions of the Indiana Supreme Court Disciplinary Commission, listed at https://www.in.gov/courts/ojar/attorney-resources/opinions (retrieved {RET}). The list page states: "{intro}" The Commission is an agency of the Indiana Supreme Court. No notice restricting reuse of the opinions was found on the list page or in the opinions.'
open(f'{out}/opinions-index.md', 'w').write(f"""# Indiana Disciplinary Commission Advisory Opinions: Index

<!-- MATERIALS STATUS ({RET}): {len(idx)} opinions indexed, all with full text in opinions-full.md. Indiana State Bar Association opinions are NOT on file. -->

{RIGHTS}

**How to use.** Find candidates here, then read each in full in `opinions-full.md` (section `## Disciplinary Commission Opinion #N-YY`). Number, date and subject are copied from the Commission's list. The list shows no withdrawn or superseded markings. These opinions are nonbinding.

**Not on file:** opinions of the Indiana State Bar Association Legal Ethics Committee, a separate series from a voluntary bar association. Its site (https://www.inbar.org/) was not read in this build, so its terms are unknown; do not state the number or holding of any such opinion from memory. Judicial ethics advisory opinions (listed separately on the courts site) are also not on file.

| Opinion | Date | Subject as listed | Address |
|---|---|---|---|
""" + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Indiana Disciplinary Commission Advisory Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): {len(full)} opinions on file, 2018 through 2025. -->

{RIGHTS}

Text extracted from each opinion's PDF with `pdftotext -layout`; bare page numbers removed; nothing reworded. Footnotes appear where the page layout puts them. Read the whole opinion before quoting it.

---

""" + '\n\n---\n\n'.join(full) + '\n')
print('opinions', len(full))

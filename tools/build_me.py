"""Build Maine reference files.
Usage: python3 -I tools/build_me.py <src dir> <out references dir>
<src dir> holds, from https://www.courts.maine.gov/rules/text/ :
  me_rpc_plus.pdf (mr_prof_conduct_plus_2023-09-28.pdf)   me_bar_plus.pdf (m_bar_r_plus_2025-07-14.pdf)
  me_admiss.pdf (m_bar_admiss_r_only_2025-03-15.pdf)
and from https://www.mebaroverseers.org/attorney_services/ :
  bbo_ethics_opinions.html (ethics_opinions.html, the list page)   ops/<id>.html (opinion.html?id=<id>, one per list row)
See BUILD-NOTES."""
import re, sys, os, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext, html_to_text
from maine_archive import restore
from pathlib import Path
import json
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
T = 'https://www.courts.maine.gov/rules/text/'
B = 'https://www.mebaroverseers.org/attorney_services/'
def pdftext(n): return subprocess.run(['pdftotext', '-layout', f'{src}/{n}.pdf', '-'], capture_output=True, text=True).stdout
def lines_of(n):
    t = clean_pdftext(pdftext(n))
    return [l for l in t.split('\n') if not re.fullmatch(r'\s*[ivxl]+\s*', l)]      # roman page numbers of the front matter

# ---------- rpc.md
ls = lines_of('me_rpc_plus')
assert 'Last reviewed and edited September 28, 2023' in ls[0] and 'Including amendments effective September 28, 2023' in ls[1]
PAT = re.compile(r'^\s*RULE (\d\.\d+(?:-?[A-Z])?)\s+\S')
body0 = next(i for i, l in enumerate(ls) if re.fullmatch(r'\s*Preamble from the Maine Task Force on Ethics\s*', l))
toc = list(dict.fromkeys(m.group(1) for l in ls[:body0] for m in [PAT.match(l)] if m))
o, found = [], []
for i, l in enumerate(ls):
    m = PAT.match(l) if i > body0 else None
    if i == body0: o += ['', '## Preamble', '']
    if m and m.group(1) not in found:
        found.append(m.group(1)); o += ['', f'## Rule {m.group(1)}', '']
    o.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'in text but not in toc', sorted(set(found) - set(toc)))
assert set(toc) <= set(found) and set(found) - set(toc) == {'1.17A'}
body = '\n'.join(o)
assert '[Abrogated and Replaced by Rule 1.17A, effective September 1, 2015.]' in body
open(f'{out}/rpc.md', 'w').write(f"""# Maine Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full: preamble and {len(found)} rule headings, with comments, reporter's notes and advisory notes. -->

**Source:** State of Maine Judicial Branch, "Maine Rules of Professional Conduct [With Comments, Reporter's Notes, and Advisory Notes.]", {T}mr_prof_conduct_plus_2023-09-28.pdf (linked from https://www.courts.maine.gov/rules/index.html as "Rules complete with advisory notes"), retrieved {RET} by direct download. The document is headed "Last reviewed and edited September 28, 2023" and "Including amendments effective September 28, 2023". Text extracted with `pdftotext -layout`; page numbers removed; `## Rule` markers added ({len(found)} headings). Nothing reworded.

The document itself explains that the Preamble, comments and reporter's notes "are not part of the rules adopted by the Court". Rule 1.17 is printed as "[Abrogated and Replaced by Rule 1.17A, effective September 1, 2015.]" with its former comment; Rule 1.17A follows it (the document's table of contents lists 1.17 only). Rule 2.2 is "[RESERVED IN THE MODEL RULES]". Rule 7.2-A is Maine's "Aspirational Goals for Lawyer Advertising".

Checked on {RET}: the court's rules page listed no amendment order to these rules among its "Recent rule amendments" (2025 Me. Rules 01 to 08 and 2026 Me. Rules 01 to 04 concern other rule sets, by their file names). Not checked: any order not shown in that list.

---

""" + body.strip('\n') + '\n')

# ---------- disciplinary-procedure.md (Maine Bar Rules)
lb = lines_of('me_bar_plus')
assert 'Last reviewed and edited July 14, 2025' in lb[0] and 'Includes amendments effective July 10, 2025' in lb[1]
BP = re.compile(r'^\s*RULE (\d+)\. [A-Z“]')
o, nb = [], []
for l in lb:
    m = BP.match(l)
    if m and m.group(1) not in nb: nb.append(m.group(1)); o += ['', f'## Maine Bar Rule {m.group(1)}', '']
    o.append(l)
print('bar rules', len(nb), nb)
assert nb == [str(i) for i in range(1, 34)]
barbody = '\n'.join(o).strip('\n') + '\n'
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Maine Bar Rules (attorney regulation and disciplinary procedure)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Maine Bar Rules 1 to 33 with reporter's notes and advisory notes. -->

**Source:** State of Maine Judicial Branch, "Maine Bar Rules with Reporter's Notes", {T}m_bar_r_plus_2025-07-14.pdf (linked from https://www.courts.maine.gov/rules/index.html as "Rules complete with advisory notes"), retrieved {RET} by direct download. The document is headed "Last reviewed and edited July 14, 2025" and "Includes amendments effective July 10, 2025". Text extracted with `pdftotext -layout`; page numbers removed; `## Maine Bar Rule` markers added at the {len(nb)} rule headings in the body (the table of contents at the front is kept as printed). Nothing reworded.

The Maine Bar Rules are one set. Besides disciplinary procedure (Rule 9 Grievance Commission; Rules 10 to 33 jurisdiction, procedure, sanctions, reciprocal discipline, reinstatement, receivers) they hold the rules on the Board of Overseers of the Bar and Bar Counsel (Rules 1 to 3), registration (Rule 4), continuing legal education (Rule 5), trust accounts (Rule 6), the Fee Arbitration Commission (Rule 7) and the Professional Ethics Commission (Rule 8). Bar admission is in `admission-discipline.md`.

---

""" + barbody)

# ---------- admission-discipline.md (Maine Bar Admission Rules)
la = lines_of('me_admiss')
assert 'Last reviewed and edited March 10, 2025' in la[0] and 'Includes amendments effective March 15, 2025' in la[1]
AP = re.compile(r'^\s*RULE (\d+[A-C]?)\. [A-Z]')
o, na = [], []
for l in la:
    m = AP.match(l)
    if m and m.group(1) not in na: na.append(m.group(1)); o += ['', f'## Maine Bar Admission Rule {m.group(1)}', '']
    o.append(l)
tocA = list(dict.fromkeys(m.group(1) for l in la for m in [re.match(r'^\s*Rule (\d+[A-C]?)\. [A-Z]', l)] if m))
print('admission rules', len(na), na, 'toc', len(tocA), 'toc not found', sorted(set(tocA) - set(na)), 'extra', sorted(set(na) - set(tocA)))
assert set(tocA) <= set(na)
open(f'{out}/admission-discipline.md', 'w').write(f"""# Maine Bar Admission Rules

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(na)} rule headings). NOT ON FILE: Maine statutes on attorneys (Title 4 M.R.S.), Board regulations. -->

**Source:** State of Maine Judicial Branch, "Maine Bar Admission Rules", {T}m_bar_admiss_r_only_2025-03-15.pdf (linked from https://www.courts.maine.gov/rules/index.html), retrieved {RET} by direct download. The document is headed "Last reviewed and edited March 10, 2025" and "Includes amendments effective March 15, 2025". Text extracted with `pdftotext -layout`; page numbers removed; `## Maine Bar Admission Rule` markers added at the rule headings in the body (the "Table of Rules" at the front is kept as printed). Nothing reworded.

Registration, continuing legal education, trust accounts and discipline are in the Maine Bar Rules, `disciplinary-procedure.md`. The court's rules page also publishes the Rules for the Lawyers' Fund for Client Protection ({T}mrlfcp_2019-04-24.pdf) and the Rules for the Maine Assistance Program for Lawyers and Judges ({T}mr_map_2025-04-11.pdf). See the separate December 17 supplements on [client protection](client-protection.md) and [lawyer assistance](assistance.md).

---

""" + '\n'.join(o).strip('\n') + '\n')

# ---------- opinions
def rd(p):
    b = open(p, 'rb').read()
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('cp1252', errors='replace')
def cell(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x)).replace('\xa0', ' ')).strip().replace('|', '/')
def status(title):   # the publisher puts "Vacated by Opinion #N (date)" or "Vacating Opinion #N" on a second line of some titles
    m = re.search(r'(Vacated by Opinion #\d+ \([\d/]+\)|Vacating Opinion #\d+)', title)
    return m.group(1) if m else ''
lst = rd(f'{src}/bbo_ethics_opinions.html')
tbl = lst[lst.index('<table class="tbstriped">'):lst.index('</table>', lst.index('<table class="tbstriped">'))]
rows = []
for tr in re.findall(r'(?is)<tr>(.*?)</tr>', tbl):
    tds = re.findall(r'(?is)<td>(.*?)</td>', tr)
    if len(tds) != 3: continue
    m = re.search(r'opinion\.html\?id=(\d+)">(.*?)</a>', tds[0], re.S)
    num = re.match(r'#(\d+)[.:]', cell(m.group(2)))
    rows.append(dict(id=m.group(1), n=int(num.group(1)), title=cell(m.group(2)), date=cell(tds[1]), enduring=cell(tds[2])))
assert [r['n'] for r in rows] == list(range(1, len(rows) + 1)), 'list numbering is not 1..N'
marks = json.loads(Path(__file__).with_name('maine-marks.json').read_text(encoding='utf-8'))
secs, short, mism, qm = [], [], [], 0
for r in rows:
    s = rd(f"{src}/ops/{r['id']}.html")
    a = s.index('<!-- InstanceBeginEditable name="maincontent2" -->'); b = s.index('<!-- InstanceEndEditable -->', a)
    main = s[a:b]
    h1 = cell(re.search(r'(?is)<h1>(.*?)</h1>', main).group(1))
    if re.sub(r'\s+', '', h1) != re.sub(r'\s+', '', 'Opinion ' + r['title']): mism.append((r['n'], h1))
    r['h1'] = h1
    assert 'Issued by the Professional Ethics Commission' in main, r['n']
    d = re.search(r'Date Issued:\s*([^<]*)<', main)
    if not d or cell(d.group(1)) != r['date']: mism.append((r['n'], 'date', d and d.group(1)))
    k = main.rfind('<h2>Enduring Ethics Opinion</h2>')
    text, tail = main[:k], main[k:]
    text = text[text.index('</h1>') + 5:]
    text = re.sub(r'(?is)<h2>\s*Issued by the Professional Ethics Commission\s*</h2>', '', text, count=1)
    text = re.sub(r'(?is)<sup>\s*(.*?)\s*</sup>', r'[\1]', text)          # footnote marks: <sup>1</sup> becomes [1]
    text = re.sub(r'(?i)<hr\s*/?>', '\n\n', text)
    body = html_to_text(text)
    body = restore(r['n'], body, marks)
    end = cell(re.sub(r'(?is)<h2>.*?</h2>', '', tail))
    if len(body) < 300:      # the page carries a heading and date but no opinion text
        short.append(r['n']); r['empty'] = True
        body += '\n\n[The Board\'s page for this opinion carries no text below the date. Read the [archive and research notes](opinion-221.md) for the recovered March 2020 text. Verify later treatment before reliance.]'
    qm += len(re.findall(r'\w\?\w', body))
    secs.append(f"## Opinion #{r['n']} ({r['date']})\n\n{r['h1']}\n\nIssued by the Professional Ethics Commission\n\n{body}\n" + (f"\nEnduring Ethics Opinion note on the opinion page: {end}\n" if end else ''))
print('opinions', len(rows), 'sections', len(secs), 'title/date mismatches', mism, 'short bodies', short, 'letter?letter marks', qm)
assert short == [221], short
NOTE = 'The information on this website is intended to assist members of the bar and the public. If there is any conflict with the content on this website and the Maine Bar Rules or the Maine Rules of Professional Conduct (Rules), then the rules prevail.'
assert NOTE in re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', lst)))
nend = sum(1 for r in rows if r['enduring'])
nvac = sum(1 for r in rows if status(r['title']).startswith('Vacated'))
assert nvac >= 5
tblmd = '\n'.join(f"| #{r['n']} | {re.sub(r'^#\d+[.:]\s*', '', r['title'])} | {r['date']} | {status(r['title'])} | {r['enduring']}{'(live page has no opinion text, see opinion-221.md)' if r.get('empty') else ''} | {B}opinion.html?id={r['id']} |" for r in rows)
CAUTION = f"""**Edition check.** The 2026-12-09 pages have missing or damaged punctuation. On December 17 we restored 1,746 punctuation marks in 186 bodies where the [2020](https://web.archive.org/web/20201112003625/https://www.mebaroverseers.org/attorney_services/opinion.html) and [2022](https://web.archive.org/web/20221011052935/https://mebaroverseers.org/attorney_services/opinion.html) Board collections agreed at the same letter or digit position. Titles and index labels are unchanged. Other damage remains, including lost section signs and ambiguous question marks. Verify quotations and citations in the original.

**Recovered sources.** Read the [Opinion 221 research guide](opinion-221.md) and the [attachment table](opinion-updates.md). Both link to archived texts. The attachments include joint reviews and opinion copies. Their labels alone do not establish later treatment."""
open(f'{out}/opinions-index.md', 'w').write(f"""# Maine Professional Ethics Commission Opinions: Index

<!-- MATERIALS STATUS ({RET}): ON FILE: {len(rows) - len(short)} of the {len(rows)} opinions on the Board's list (#1 to #{rows[-1]['n']}); full text in opinions-full.md. Opinion #221 is available via a verified archive. See opinion-updates.md for the {nend} labeled rows and the unlabeled #226 link. -->

**Source:** Board of Overseers of the Bar, "Ethics Opinions", {B}ethics_opinions.html, retrieved {RET} by direct download. Each opinion page is headed "Issued by the Professional Ethics Commission". The Commission is established by Maine Bar Rule 8 (see `disciplinary-procedure.md`), a rule of the Supreme Judicial Court; read Rule 8 for the Commission's function and the weight of its opinions.

**Status information the publisher gives.** (1) The titles of some opinions carry a note such as "Vacated by Opinion #203 (04/13/2011)" or "Vacating Opinion #121"; {nvac} opinions are marked "Vacated by" in this list. The note is left in the title and repeated in the "Status note" column. Do not rely on an opinion marked vacated. (2) The list has a third column, "Enduring Ethics Opinion". The list page says that in 2010 the Professional Ethics Commission began "reviewing previously published opinions and informing members of the bar and their continued relevancy". Where a row has an entry in that column it is copied below; compare that label with the linked archive before relying on it. In particular, the June #85 label in row #61 differs from the publication linked in the April #85 row. Other titles describe themselves as revising or updating an earlier opinion (for example #42 and #228); those words are in the title only. Opinions #1 to about #197 were issued under the former Code of Professional Responsibility (Maine Bar Rule 3), which the Maine Rules of Professional Conduct replaced effective August 1, 2009; the opinion texts cite the old rule numbers.

{CAUTION}

The site's footer states: "{NOTE}"

| Opinion | Title (as listed) | Date Issued | Status note in the title | Enduring Ethics Opinion column | Address |
|---|---|---|---|---|---|
{tblmd}
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Maine Professional Ethics Commission Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): ON FILE: {len(secs) - len(short)} opinions (#1 to #{rows[-1]['n']} except #221, whose page carries no text), with the documented punctuation restorations. -->

**Source:** Board of Overseers of the Bar, {B}opinion.html?id=<id> (one page per opinion; the address of each is in `opinions-index.md`), retrieved {RET} by direct download, one request at a time. Converted from each page to plain text, one paragraph per block; site navigation and footer removed; one `##` marker added per opinion; superscript footnote marks are shown in square brackets, for example [1]. See the edition check below for punctuation changes.

{CAUTION}

Check `opinions-index.md` for the "Status note" and "Enduring Ethics Opinion" columns before relying on an opinion; some opinions are marked "Vacated by" a later one.

---

""" + '\n---\n\n'.join(secs))

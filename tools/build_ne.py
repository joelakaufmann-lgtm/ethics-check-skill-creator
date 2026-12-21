"""Build Nebraska reference files.
Usage: python3 -I tools/build_ne.py <src dir> <out references dir>

<src dir> holds, from https://nebraskajudicial.gov (see BUILD-NOTES):
  export_article-<n>_<node>.html  the site's printer-friendly "book export" of Chapter 3, Articles 1, 3, 5, 9, 10, 12
  leo_p0.html .. leo_p14.html     the 15 list pages of "Lawyer Ethics Opinions"
  ops/list.tsv, ops/NNN.pdf       one PDF per list row (row number, opinion number, year, PDF path)
"""
import re, sys, os, glob, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext, html_to_text
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
SITE = 'https://nebraskajudicial.gov'
CH3 = SITE + '/supreme-court-rules/chapter-3-attorneys-and-practice-law'
ART = {  # article: (node id of the export, page slug, title as printed)
    '5': ('8800', 'article-5-nebraska-rules-professional-conduct', 'Article 5: Nebraska Rules of Professional Conduct.'),
    '3': ('8748', 'article-3-discipline-procedures-lawyers', 'Article 3: Discipline Procedures for Lawyers.'),
    '1': ('8711', 'article-1-admission-rules-practice-law', 'Article 1: Admission Rules for the Practice of Law.'),
    '9': ('8896', 'article-9-trust-fund-requirements-lawyers', 'Article 9: Trust Fund Requirements for Lawyers.'),
    '10': ('8904', 'article-10-unauthorized-practice-law', 'Article 10: Unauthorized Practice of Law.'),
    '12': ('8928', 'article-12-registration-house-counsel', 'Article 12: Registration of In-House Counsel.'),
}

def article(n):
    """Return (markdown body, [section numbers], [all node titles]) for one article export."""
    node, slug, title = ART[n]
    t = open(f'{src}/export_article-{n}_{node}.html').read()
    parts = re.split(r'<h1 class="book-heading">', t)[1:]
    o, secs, titles = [], [], []
    for i, p in enumerate(parts):
        h, rest = p.split('</h1>', 1)
        ttl = re.sub(r'\s+', ' ', html_to_text(h))
        rest = re.sub(r'(?s)<h2 class="node-title-default">.*?</h2>', '', rest, count=1)   # the title printed a second time
        body = html_to_text(rest)
        titles.append(ttl)
        if i == 0: assert ttl == title, (ttl, title)
        m = re.match(r'§ (3-\d+(?:\.\d+)?)\.', ttl)
        if m: secs.append(m.group(1)); o += ['', f'## § {m.group(1)}', '']
        else: o += ['', f'## {ttl}', '']
        o += [ttl, '']
        if body: o += [body, '']
    assert len(set(secs)) == len(secs)
    return '\n'.join(o).strip('\n') + '\n', secs, titles

def src_line(n):
    node, slug, title = ART[n]
    retrieved = '2026-12-20' if n == '3' else RET
    return f'Nebraska Judicial Branch, Nebraska Supreme Court Rules, Chapter 3: Attorneys and the Practice of Law, "{title}", {CH3}/{slug} (printer-friendly version {SITE}/book/export/html/{node}), retrieved {retrieved}'

METHOD = ('Converted from the page markup to plain text: tags and navigation removed, the duplicate copy of each section title removed, '
          '`##` markers added. Nothing reworded. Links inside the text are dropped but their words are kept. No edition date is printed for the article as a whole; '
          'amended sections end with their own amendment notes.')

# ---------- rpc.md
b, secs, titles = article('5')
# completeness: every group heading "§§ 3-50x.a to 3-50x.b" must be followed by exactly that run of sections
groups = [re.match(r'§§ 3-(\d+)\.(\d+) to 3-(\d+)\.(\d+)', x) for x in titles]
want = ['3-501.0'] + [f'3-{g.group(1)}.{k}' for g in groups if g for k in range(int(g.group(2)), int(g.group(4)) + 1)]
print('rpc sections', len(secs), 'expected from group headings', len(want), 'missing', sorted(set(want) - set(secs)), 'extra', sorted(set(secs) - set(want)))
assert secs == want
open(f'{out}/rpc.md', 'w').write(f"""# Nebraska Rules of Professional Conduct (Neb. Ct. R. of Prof. Cond. §§ 3-501.0 to 3-508.5)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: revisor's note, preamble, scope and {len(secs)} sections with comments (one section is marked Reserved). -->

**Source:** {src_line('5')}. {METHOD}

The site prints the black-letter rule in bold and the comments after the word "COMMENT"; bold is not carried into this file, so the rule text is everything before "COMMENT" in each section. Sections are cited as the site prints them, for example "§ 3-501.7"; cross-references inside the text keep the original form ("Rule 1.7"), as the revisor's note below explains.

---

""" + b)

# ---------- disciplinary-procedure.md
b, s3, _ = article('3')
print('article 3 sections', len(s3), s3[0], s3[-1])
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Nebraska Discipline Procedures for Lawyers (Neb. Ct. R. §§ {s3[0]} to {s3[-1]})

<!-- MATERIALS STATUS (2026-12-20): ON FILE in full: preface, definitions and {len(s3)} sections. -->

**Source:** {src_line('3')}. {METHOD} One table in the source (when pleadings become public record) is flattened to one cell per paragraph.

---

""" + b)

# ---------- admission-discipline.md
arts = {n: article(n) for n in ('1', '9', '10', '12')}
for n in arts: print('article', n, 'sections', len(arts[n][1]), arts[n][1][0], arts[n][1][-1])
open(f'{out}/admission-discipline.md', 'w').write(f"""# Nebraska Admission, Trust Fund, Unauthorized Practice and In-House Counsel Rules (Neb. Ct. R., Chapter 3, Articles 1, 9, 10 and 12)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Article 1 ({len(arts['1'][1])} sections), Article 9 ({len(arts['9'][1])}), Article 10 ({len(arts['10'][1])}), Article 12 ({len(arts['12'][1])}). NOT on file: Articles 2, 4 (mandatory continuing legal education), 6, 7, 8 (State Bar Association) and 11 (succession planning); statutes. -->

**Sources:** (1) {src_line('1')}. (2) {src_line('9')}. (3) {src_line('10')}. (4) {src_line('12')}. {METHOD} One table in Article 1 (commissioner terms by judicial district) is flattened to one cell per paragraph.

---

# Part 1. Article 1: Admission Rules for the Practice of Law

""" + arts['1'][0] + """
---

# Part 2. Article 9: Trust Fund Requirements for Lawyers

""" + arts['9'][0] + """
---

# Part 3. Article 10: Unauthorized Practice of Law

""" + arts['10'][0] + """
---

# Part 4. Article 12: Registration of In-House Counsel

""" + arts['12'][0])

# ---------- opinions
LIST = SITE + '/administration/professional-ethics/attorney-discipline-ethics/lawyer-ethics-opinions'
rows = []
for p in range(15):
    t = open(f'{src}/leo_p{p}.html').read()
    for r in t.split('<div class="views-row">')[1:]:
        num = html.unescape(re.search(r'views-field-title">.*?field-content">(.*?)</span>', r, re.S).group(1)).strip()
        yr = re.search(r'views-field-field-year">.*?field-content">(.*?)</span>', r, re.S).group(1).strip()
        q = re.search(r'(?s)views-field-body">.*?<div class="formatter_suite-text extra-container"[^>]*>(.*?)</div>\s*<div class="formatter_suite-text-collapse-button"', r)
        q = re.sub(r'\s+', ' ', html_to_text(q.group(1))).strip() if q else ''
        pdf = re.search(r'href="(/sites/default/files/opinions/[^"]+)"', r)
        rows.append([num, yr, q, pdf.group(1) if pdf else None])
tsv = [l.rstrip('\n').split('\t') for l in open(f'{src}/ops/list.tsv')]
assert len(tsv) == len(rows) and all(a[1] == b[0] and a[3] == str(b[3]) for a, b in zip(tsv, rows))
seen, full, idx, n_text, n_scan, n_nopdf = {}, [], [], 0, 0, 0
for i, (num, yr, q, pdf) in enumerate(rows):
    seen[num] = seen.get(num, 0) + 1
    label = num if seen[num] == 1 else f'{num} ({pdf.rsplit("/", 1)[1]})'
    if pdf is None:
        note = 'No file linked on the list page'; n_nopdf += 1
    else:
        raw = subprocess.run(['pdftotext', '-layout', f'{src}/ops/{i:03d}.pdf', '-'], capture_output=True, text=True).stdout
        txt = clean_pdftext(raw)
        if len(re.sub(r'\s', '', txt)) < 200:
            note = 'Not on file: the PDF is a scanned image without a text layer'; n_scan += 1
        else:
            assert not re.search(r'^#', txt, re.M)
            note = 'On file'; n_text += 1
            full += ['', f'## Opinion {label}', '', f'Source: {SITE}{pdf} (listed as Number {num}, Year {yr})', '', txt.strip('\n'), '', '---']
    qq = (q[:400].rsplit(' ', 1)[0] + ' ...') if len(q) > 400 else q
    link = f'{SITE}{pdf}' if pdf else ''
    idx.append(f'| {label} | {yr} | {note} | {qq.replace("|", "/")} | {link} |')
print('opinion rows', len(rows), 'text', n_text, 'scanned', n_scan, 'no file', n_nopdf, 'repeated numbers', [k for k, v in seen.items() if v > 1])
WHO = ('Opinions of the Lawyers\' Advisory Committee, whose members the list page describes as "attorneys appointed by the Nebraska Supreme Court". '
       f'Published by the Nebraska Judicial Branch at {LIST} (15 list pages), retrieved {RET}. The court site carries the notice "© 2026 Nebraska Judicial Branch"; '
       'no terms of use restricting reuse were found on it, and its robots file does not restrict the opinion pages or files.')
open(f'{out}/opinions-index.md', 'w').write(f"""# Nebraska Ethics Advisory Opinions for Lawyers: Index

<!-- MATERIALS STATUS ({RET}): {len(rows)} list rows indexed; {n_text} with full text in opinions-full.md; {n_scan} scanned PDFs without a text layer and {n_nopdf} rows with no file are indexed only. -->

{WHO}

**How to use.** Find candidate opinions here, then read each in full in `opinions-full.md` (section `## Opinion NN-N`). The "Question presented" column is the text the list page shows for the row, cut at about 400 characters where long; it is a finding aid, not a substitute for the opinion. Rows are in the site's order, newest first. Two numbers appear twice on the list, each time with a different file; the second row carries the file name.

**December 20, 2026 correction.** Both PDFs labeled 81-1 address nonprofit membership. The publisher’s foreclosure summary is preserved below for identification only. Do not cite it as a holding of either PDF. See the [comparison](../BUILD-NOTES.md#december-20-2026-source-review).

**Currency warning printed on the list page:** "Please note that the Lawyer's Rules of Professional Conduct was revised effective September 1, 2005. Opinions before the revision have not necessarily been revised to fit the current Rules." The site gives no per-opinion status (withdrawn, superseded), so none is recorded here. Opinions are advisory.

| Opinion | Year | Text | Question presented (as listed) | File |
|---|---|---|---|---|
""" + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Nebraska Ethics Advisory Opinions for Lawyers: Full Text

<!-- MATERIALS STATUS ({RET}): {n_text} opinions in full text. {n_scan + n_nopdf} listed opinions are not here (see the Text column of opinions-index.md). -->

{WHO}

Text extracted from each PDF with `pdftotext -layout`; bare page-number lines removed; `## Opinion` markers and a source line added. Nothing reworded. Many opinions predate the Rules of Professional Conduct; see the currency warning in `opinions-index.md`.

---
""" + '\n'.join(full) + '\n')

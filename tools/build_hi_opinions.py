"""Build Hawaii formal-opinion reference files.
Usage: python3 -I tools/build_hi_opinions.py <src dir> <out references dir>
<src dir> holds db_fo.html (https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/) and fo/<name>.pdf, the PDFs it links."""
import re, sys, os, subprocess, html
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
PAGE = 'https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/'
t = open(f'{src}/db_fo.html', errors='replace').read()
a = t.index('The following formal opinions are currently in effect'); b = t.index('INFORMAL OPINIONS', a)
def txt(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
INTRO = txt(t[t.rindex('Formal written opinions are issued only by the Disciplinary Board', 0, a):a]) + ' The following formal opinions are currently in effect:'
NOTE = txt(t[t.rindex('[1]', a, b):b])
assert NOTE.startswith('[1] RSCH Rule 2.4'), NOTE
assert '{' not in INTRO and len(INTRO) < 1200, INTRO
rows = []
for item in re.split(r'(?i)<br\s*/?>|</p>|(?=Number \d+(?: and \d+)?:)', t[a:b]):
    m = re.search(r'Number ([0-9]+(?: and [0-9]+)?):\s*(.*)', item, re.S)
    if not m: continue
    u = re.search(r'href="([^"]+)"', item)
    u = u.group(1) if u else ''
    if u.startswith('/'): u = 'https://dbhawaii.org' + u
    rows.append((m.group(1), txt(m.group(2)).split(' [1] RSCH')[0].strip(), u))
idx, full, n, scans = [], [], 0, []
for num, title, u in rows:
    if not u: idx.append(f'| {num} | {title.replace("|", "/")} | none: no document linked | |'); continue
    f = f'{src}/fo/' + u.rsplit('/', 1)[1]
    p = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout.replace('\f', '\n')
    if len(p.strip()) < 100:                    # scanned image without a text layer: listed, not transcribed
        scans.append(num); idx.append(f'| {num} | {title.replace("|", "/")} | NOT ON FILE: the PDF is a scanned image with no text layer; read it at the source | {u} |'); continue
    idx.append(f'| {num} | {title.replace("|", "/")} | on file in opinions-full.md | {u} |')
    p = p.replace('Hawai#i', 'Hawaiʻi').replace('HAWAI#I', 'HAWAIʻI')
    ls = [l.rstrip() for l in p.split('\n')]
    k = next(i for i, l in enumerate(ls) if re.match(r'^\s*FORMAL OPINION', l))     # drop the letterhead above the caption
    body = re.sub(r'\n{4,}', '\n\n\n', '\n'.join(ls[k:])).strip('\n')
    assert len(body) > 400, (num, len(body))
    full += ['', f'## Formal Opinion No. {num}', '', f'List entry: Number {num}: {title}  ', f'Source: {u}', '', body, '']; n += 1
print('list entries', len(rows), 'text on file', n, 'image-only', scans, 'no document', [r[0] for r in rows if not r[2]])
open(f'{out}/opinions-index.md', 'w').write(f"""# Disciplinary Board of the Hawaiʻi Supreme Court: Formal Opinions in Effect (Index)

<!-- MATERIALS STATUS ({RET}): ON FILE: the {len(rows)} entries on the Disciplinary Board's list of formal opinions in effect. Text of {n} documents is in opinions-full.md. NOT ON FILE: text of Nos. {', '.join(scans)} (image-only PDFs) . -->

**Source:** Disciplinary Board of the Hawaiʻi Supreme Court, "Legal Ethics Advice for Hawai`i Lawyers", {PAGE} , retrieved {RET}. Numbers, titles and the notes in parentheses or after the colon are copied from that page.

The page introduces the list as follows (quoted):

> {INTRO}

Its footnote reads: "{NOTE}"

The list shows only opinions "currently in effect". The page does not explain the numbers that are absent from the list; do not infer anything about them. Entries marked "Deleted" have no document.

| Number | Title and note (publisher's list) | Text in this skill | Source PDF |
|---|---|---|---|
""" + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Disciplinary Board of the Hawaiʻi Supreme Court: Formal Opinions in Effect (Full Text)

<!-- MATERIALS STATUS ({RET}): ON FILE: full text of {n} of the {n + len(scans)} formal-opinion documents linked from the Disciplinary Board's list (one document covers Nos. 18 and 22). NOT ON FILE: Nos. {', '.join(scans)}, whose PDFs are scanned images with no text layer. -->

**Source:** PDFs linked from {PAGE} , retrieved {RET}. Extracted with `pdftotext -layout`. The letterhead above each caption (address and names of board officers and members) was removed; the font's "#" for the ʻokina in "Hawaiʻi" was restored. Nothing reworded. Line breaks and spacing are the source's, so quoted rule text set beside its citation appears in two columns.

**Not on file:** Formal Opinions Nos. {', '.join(scans)}. Their PDFs are scanned images without a text layer, and no character recognition was run. They are in effect according to the list; read them at the addresses in `opinions-index.md`. Informal oral opinions of the Office of Disciplinary Counsel are not here.

---
""" + '\n'.join(full))

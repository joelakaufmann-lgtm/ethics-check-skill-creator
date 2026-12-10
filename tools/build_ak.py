"""Build Alaska reference files from the Alaska Court System's rule PDFs.
Usage: python3 -I tools/build_ak.py <src dir> <out references dir>
<src dir> holds prof.pdf (https://courts.alaska.gov/rules/docs/prof.pdf) and bar.pdf (https://courts.alaska.gov/rules/docs/bar.pdf).
The PDFs are set in two columns. Each page is read as a left half and then a right half (pdftotext -layout with a crop box),
except pages where a word crosses the middle (the tables of contents), which are read full width. See BUILD-NOTES."""
import re, sys, subprocess
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
MID, TOP, H = 308, 50, 685   # points: column boundary; crop that drops the running header (y 34) and the page number (y 741)

def run(*a): return subprocess.run(a, capture_output=True, text=True).stdout

def pages(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', run('pdfinfo', pdf)).group(1))
    bb = run('pdftotext', '-bbox', pdf, '-').split('<page ')[1:]
    def t(p, x, w): return run('pdftotext', '-layout', '-f', str(p), '-l', str(p), '-x', str(x), '-y', str(TOP), '-W', str(w), '-H', str(H), pdf, '-').replace('\f', '')
    o, full, nwords = [], [], 0
    for p in range(1, n + 1):
        ws = re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">', bb[p - 1])
        body = [w for w in ws if TOP < float(w[1]) < TOP + H]
        nwords += len(body)
        if any(float(w[0]) < MID < float(w[2]) for w in body): o.append(t(p, 0, 612)); full.append(p)
        else: o.append(t(p, 0, MID) + '\n' + t(p, MID, 612 - MID))
    return o, full, n, nwords

def tidy(t):
    # the PDFs carry stray outline tags such as "0B", "2B" beside some headings; they are not printed text
    t, k = re.subn(r'(?m)^(\s*)\d{1,3}B(?:\s{2,}|$)', r'\1', t)
    t = '\n'.join(l.rstrip() for l in t.split('\n'))
    return re.sub(r'\n{4,}', '\n\n\n', t).strip('\n') + '\n', k

def mark(lines, start, toc, pat, label='Rule'):
    """Insert '## Rule N' before the heading of each rule in table-of-contents order. Returns (lines, found, missing)."""
    cand = {}
    for i in range(start, len(lines)):
        m = re.match(pat, lines[i])
        if m and (i == 0 or not lines[i - 1].strip()): cand.setdefault(m.group(1), []).append(i)
    at, pos, missing = {}, start - 1, []
    for k in toc:
        nxt = [i for i in cand.get(k, []) if i > pos]
        if nxt: at[nxt[0]] = k; pos = nxt[0]
        else: missing.append(k)
    o = []
    for i, l in enumerate(lines):
        if i in at: o += ['', f'## {label} {at[i]}', '']
        o.append(l)
    return o, at, missing

def head(title, status, name, url, pdf, extra):
    info = run('pdfinfo', pdf)
    made = re.search(r'ModDate:\s+\w+ (\w+)\s+(\d+) [\d:]+ (\d{4})', info)
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): {status} -->

**Source:** Alaska Court System, Court Rules page (https://courts.alaska.gov/rules/index.htm), "{name}", {url}, retrieved {RET} by direct download. The PDF prints no edition date; its file date is {made.group(1)} {made.group(2)}, {made.group(3)}, and the Court Rules page describes these files as the "Complete unannotated Alaska Rules of Court", "Including any currently effective, recent rule changes adopted after the print edition's publication deadline." Each rule ends with its own history note of Supreme Court Orders (SCO) and effective dates. Text extracted with `pdftotext -layout`, each page's left column then its right column; running headers and page numbers cropped off; stray outline tags (such as "0B") beside a few headings removed; `##` markers added. Line breaks and end-of-line hyphens are as printed. Nothing reworded.

{extra}

---

"""

# ---------- rpc.md
pg, full, n, nw = pages(f'{src}/prof.pdf')
t, k = tidy('\n'.join(pg))
assert not re.search(r'(?m)^\s*ALASKA COURT RULES\s*$', '\n'.join(pg[2:])), 'running header left in body'
lines = t.split('\n')
b0 = next(i for i, l in enumerate(lines) if re.match(r'^\s*PREAMBLE: A LAWYER’S RESPONSIBILITIES\s*$', l) and i > 20)
toc = [m.group(1) for l in lines[:b0] for m in [re.match(r'^\s*(\d\.\d+)\s+\S', l)] if m]
lines, at, missing = mark(lines, b0, toc, r'^\s{0,4}Rule (\d\.\d+)\.\s+\S')
o = []
seen_scope = False
for l in lines:
    if re.match(r'^\s*PREAMBLE: A LAWYER’S RESPONSIBILITIES\s*$', l) and '## Preamble' not in o and any(x.startswith('8.5') or '9.1' in x for x in o[-12:]):
        o += ['', '## Preamble', '']
    if re.match(r'^\s*SCOPE\s*$', l) and '## Preamble' in o and not seen_scope:
        o += ['', '## Scope', '']; seen_scope = True
    o.append(l)
words = len(re.findall(r'\S+', '\n'.join(pg)))
print('rpc pages', n, 'full-width pages', full, 'toc', len(toc), 'found', len(at), 'missing', missing, 'tags removed', k, 'pdf words', nw, 'text words', words,
      'preamble/scope markers', '## Preamble' in o, seen_scope)
assert not missing and len(toc) == len(set(toc))
deleted = [x for x in toc if re.search(rf'(?m)^\s*Rule {re.escape(x)}\.\s+\[Deleted', t)]
NR = len(at)
open(f'{out}/rpc.md', 'w').write(head('Alaska Rules of Professional Conduct',
    f'ON FILE in full: Preamble, Scope and {NR} rule headings ({len(deleted)} marked deleted), with the Comment and Alaska Comment sections printed with the rules.',
    'Professional Conduct', 'https://courts.alaska.gov/rules/docs/prof.pdf', f'{src}/prof.pdf',
    f'All {len(toc)} rule numbers in the PDF\'s table of contents were matched to a heading in the text. Rule 9.1 holds the definitions. Marked deleted in the source: {", ".join("Rule " + x for x in deleted) or "none"}.') + '\n'.join(o))

# ---------- Alaska Bar Rules
pg, full, n, nw = pages(f'{src}/bar.pdf')
t, k = tidy('\n'.join(pg))
lines = t.split('\n')
parts = [i for i, l in enumerate(lines) if re.match(r'^\s*PART I\. ADMISSIONS\s*$', l)]
assert len(parts) == 2
b0 = parts[1]
toc = [m.group(1) for l in lines[:b0] for m in [re.match(r'^\s{0,3}(\d+(?:\.\d+)?)\s+[A-Z\[]', l)] if m]
# two headings (Rules 11.1 and 43.5) are printed without the period after the number
lines, at, missing = mark(lines, b0, toc, r'^\s{0,4}Rule (\d+(?:\.\d+)?)\.?\s+\S')
print('bar pages', n, 'full-width pages', full, 'toc', len(toc), 'found', len(at), 'missing', missing, 'tags removed', k, 'dupe toc', len(toc) - len(set(toc)))
assert not missing
ix = lambda pat, a=0: next(i for i, l in enumerate(lines) if i > a and re.match(pat, l))
body = ix(r'^\s*PART I\. ADMISSIONS\s*$', ix(r'^\s*PART I\. ADMISSIONS\s*$'))
p2 = ix(r'^\s*PART II\.\s+RULES OF DISCIPLINARY', body)
p3 = ix(r'^\s*PART III\.\s+RULES OF ATTORNEY FEE', p2)
def back(i):   # a "## Rule" marker never sits between a part heading and the text before it
    while i > 0 and not lines[i - 1].strip(): i -= 1
    return i
p2, p3 = back(p2), back(p3)
cnt = lambda a, b: sum(1 for l in lines[a:b] if l.startswith('## Rule '))
n1, n2, n3 = cnt(body, p2), cnt(p2, p3), cnt(p3, len(lines))
print('part I rules', n1, 'part II rules', n2, 'parts III on', n3, 'SCO 2054 present', 'SCO 2054' in t)
partnames = [re.sub(r'\s+', ' ', l).strip() for l in lines[p3:] if re.match(r'^\s*PART [IVX]+\.', l)]
assert partnames == ['PART III. RULES OF ATTORNEY FEE DISPUTE', 'PART IV.', 'PART V. LAWYERS’ FUND FOR'], partnames
BARSRC = ('Bar Rules', 'https://courts.alaska.gov/rules/docs/bar.pdf', f'{src}/bar.pdf')
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Alaska Bar Rules, Part II: Rules of Disciplinary Enforcement',
    f'ON FILE in full ({n2} rule headings).', *BARSRC,
    'This file is Part II of the Alaska Bar Rules (A. Misconduct, B. Disability, C. Miscellaneous). Parts I and III onward are in `admission-discipline.md`. The Court Rules page lists under "Recent Rule Changes": "Bar Rules Rules 2, 3, 4, and 5 - amended by SCO 2054, effective October 21, 2026"; the text here carries SCO 2054 in its history notes.')
    + '\n'.join(lines[p2:p3]).strip('\n') + '\n')
open(f'{out}/admission-discipline.md', 'w').write(head('Alaska Bar Rules, Part I (Admissions) and Parts III and Following',
    f'ON FILE in full: Part I ({n1} rule headings) and Parts III to the end ({n3} rule headings), with the table of contents of all the Bar Rules.', *BARSRC,
    'The PDF\'s table of contents for all parts comes first, then Part I (Admissions), then Part III (Rules of Attorney Fee Dispute Resolution, Rules 34 to 42), Part IV (Rules 43 to 44.1), Part V (Lawyers’ Fund for Client Protection, Rules 45 to 60) and Part VI (Rules 61 onward). Parts IV and VI carry no title in the source, and the heading "PART VI." is printed only in the table of contents. Part II (Rules of Disciplinary Enforcement) is in `disciplinary-procedure.md`. The Court Rules page lists under "Recent Rule Changes": "Bar Rules Rules 2, 3, 4, and 5 - amended by SCO 2054, effective October 21, 2026"; the text here carries SCO 2054 in its history notes. **Not on file:** the Bylaws of the Alaska Bar Association, Alaska Statutes on attorneys, the Code of Judicial Conduct, and case law.')
    + '\n'.join(lines[:p2]).strip('\n') + '\n\n---\n\n' + '\n'.join(lines[p3:]).strip('\n') + '\n')

# ---------- opinions: index of numbers, status notes and links only (no titles, no text)
import html as _html
s = open(f'{src}/bar_ops_chron.html', errors='replace').read()
i = s.find('Opinion Number'); j = s.find('</div>', i)
rows, noparen = [], []
for u, num, rest in re.findall(r'(?s)<a\s+href=["\']?(https://alaskabar\.org/wp-content/uploads/[^"\'\s>]+\.pdf)["\']?\s*>\s*([^<]+?)\s*</a>(.*?)</p>', s[i:]):
    num = _html.unescape(num).strip().rstrip('…').strip()   # one entry (2025-2) has the ellipsis inside the link
    if not re.fullmatch(r'\d{2,4}-\d+[A-Za-z]?', num.strip()): continue
    txt = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', rest))).strip()
    notes = []
    while True:   # peel the parenthetical notes off the end of the entry: adoption date, "Modified By", "See", and the like
        m = re.search(r'\s*\(([^()]*)\)\.?$', txt)
        if not m: break
        notes.insert(0, m.group(1).strip()); txt = txt[:m.start()]
    if not notes: noparen.append(num)
    rows.append((num.strip(), '; '.join(notes), u))
nums = [r[0] for r in rows]
print('opinion entries', len(rows), 'distinct', len(set(nums)), 'entries with no note in parentheses', noparen, 'first', nums[:2], 'last', nums[-2:])
OPS = ('Alaska Bar Association, "Adopted Ethics Opinions: Chronological", https://alaskabar.org/ethics-discipline/ethics-opinions/adopted-ethics-opinions-chronological/ , '
       f'retrieved {RET}. The Bar\'s Ethics Opinions page says: "the ethics committee researches and writes opinions on the ethical considerations of the practice of law" and the listed opinions '
       '"have been adopted by the Board of Governors." The Bar\'s pages carry the notice "© 2025 Alaska Bar Association. All Rights Reserved."; no terms of use granting reuse were found, '
       'so opinion text and the Bar\'s opinion titles are not reproduced.')
open(f'{out}/opinions-index.md', 'w').write(f"""# Alaska Bar Association Ethics Opinions: Index (numbers, status notes and links only)

<!-- MATERIALS STATUS ({RET}): INDEX ONLY. {len(rows)} entries from the Bar's chronological list. Opinion text and titles NOT bundled. -->

**Source:** {OPS}

**How to use this file**

1. The "Notes" column carries the parenthetical notes the Bar prints after each entry (adoption date and, where given, notes such as "Modified By", "See", "Withdrawn" or "Superseded"). Read them before relying on an opinion; an older opinion may apply the former Code of Professional Responsibility.
2. There are no titles or topics here. The Bar's own topical index is at https://alaskabar.org/ethics-discipline/ethics-opinions/adopted-ethics-opinions-topical/ .
3. Before citing or characterizing any opinion, open its official PDF and read it in full. Never describe an Alaska ethics opinion from memory.

| Opinion | Notes printed by the Bar | Official PDF |
|---|---|---|
""" + '\n'.join(f'| {a} | {b} | {c} |' for a, b, c in rows) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Alaska Bar Association Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. The Alaska Bar Association's site carries the notice "© 2025 Alaska Bar Association. All Rights Reserved." and no terms granting reuse were found, so the opinions are not reproduced. Numbers, the Bar's status notes and the address of each official PDF are in `opinions-index.md`. Do not quote or characterize an opinion from memory; read it at the source.
""")

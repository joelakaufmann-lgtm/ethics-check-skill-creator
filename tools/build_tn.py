"""Build Tennessee reference files.
Usage: python3 -I tools/build_tn.py <src dir> <out references dir>
<src dir> holds tn_rule8_connector.json (Tenn. Sup. Ct. R. 8 as returned by the research connector, passages in
document order), tbpr_feo.html (the Board's Formal Ethics Opinions list page) and ops/NNN.html (one saved page per
opinion, numbered in list order). See BUILD-NOTES."""
import re, sys, os, json, html
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
OFFICIAL = 'https://www.tncourts.gov/courts/supreme-court/rules/supreme-court-rules/rule-8-rules-professional-conduct'

# ---------- rpc.md (through the connector)
d = json.load(open(f'{src}/tn_rule8_connector.json'))
ch = d['chunks']
assert [i for i, _ in ch] == list(range(1, len(ch) + 1)) and len(ch) == d['reading']['total_chunks'], 'passages missing'
full = ''
for i, t in ch:      # a passage that starts in lower case continues the previous sentence; otherwise start a new line
    full += ('' if not full else (' ' if t[:1].islower() else '\n')) + t
assert d['url'] == OFFICIAL
# put each rule heading on its own line (some arrive in the middle of a line), then mark it
full = re.sub(r'(?<=[^\n]) (RULE \d\.\d+:? ?[A-Z\[])', r'\n\1', full)
lines, found = [], []
for l in full.split('\n'):
    m = re.match(r'^RULE (\d\.\d+):?(?: [A-Z\[]|$)', l)
    if m and m.group(1) not in found:
        lines += ['', f'## RPC {m.group(1)}', '']; found.append(m.group(1))
    elif l.startswith("PREAMBLE: A LAWYER'S RESPONSIBILITIES"): lines += ['', '## Preamble', '']
    elif l.strip() == 'SCOPE' or l.endswith('\nSCOPE'): lines += ['', '## Scope', '']
    lines.append(l)
body = '\n'.join(lines)
body = body.replace('\nSCOPE\n[15]', '\n\n## Scope\n\nSCOPE\n[15]') if '## Scope' not in body else body
amend = re.search(r'Amended by order filed and effective ([A-Z][a-z]+ \d+, \d{4})\]\s*$', full)
last_amend = amend.group(1) if amend else 'not found'
print('rpc rules', len(found), found[0], found[-1], 'last amendment note', last_amend, 'chars', len(full))
open(f'{out}/rpc.md', 'w').write(f"""# Tennessee Rules of Professional Conduct (Tenn. Sup. Ct. R. 8)

<!-- MATERIALS STATUS ({RET}): ON FILE with comments ({len(found)} rule headings, RPC {found[0]} through RPC {found[-1]}), BUT obtained through a legal research connector, NOT from the official page, and NOT compared against the official page. Confirm any quoted text at the official address before relying on it. -->

**Source:** Tennessee Supreme Court Rule 8, Rules of Professional Conduct. The official page is {OFFICIAL} (Tennessee Administrative Office of the Courts). That site answered scripted requests with a script challenge on {RET}, so the text below was read through the Descrybe legal research connector (its record for "Tenn. Sup. Ct. R. 8", which names the official page above as its source), in document order, all {len(ch)} passages, on {RET}. **It was not compared against the official page.** The connector's copy ends with a history note whose last entry is "Amended by order filed and effective {last_amend}"; whether the Court has amended Rule 8 since then was not checked, and no edition date beyond that note is known.

How the text was assembled: the connector returns the rule as numbered passages. They are joined here in order; a passage that begins in lower case is joined to the one before with a space, any other with a line break. Each "RULE n.n:" heading was put on its own line and a `## RPC n.n` marker added before it. Nothing else was changed, so line breaks do not always match the official page (for example, "See" sometimes stands alone on a line where the official page uses italics). The connector's text has no "CHAPTER 8" heading before RULE 8.1; whether the official page has one was not checked.

The rule's own citation form, from Scope paragraph [24]: "Tenn. Sup. Ct. R. 8, RPC ____."

---

""" + body + '\n')

# ---------- status notes for categories not on file
open(f'{out}/admission-discipline.md', 'w').write(f"""# Tennessee Admission, Registration and Related Rules

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

Nothing in this category is on file. Do not quote or characterize these sources from memory.

| Source | Where |
|---|---|
| Rules of the Supreme Court of Tennessee (admission, licensing, continuing legal education and other rules; rule numbers not confirmed in this build) | Tennessee Administrative Office of the Courts, http://tncourts.gov/courts/supreme-court/rules/supreme-court-rules (the address the Board of Professional Responsibility gives on its Rules page, https://www.tbpr.org/rules). The site answered scripted requests with a script challenge on {RET}; it needs a browser. |
| Registration notices | The Board's site, https://www.tbpr.org/ , carried a notice on {RET} that a Tennessee Supreme Court order filed December 4, 2026 amended Tennessee Supreme Court Rule 9, Sections 10 and 27, for the 2027 registration cycle. The order itself is not on file. |
""")
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Tennessee Disciplinary Procedure

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

The disciplinary enforcement rule is not on file. Do not quote or characterize it from memory. The Board of Professional Responsibility's site refers to it as Tennessee Supreme Court Rule 9 (for example, its disclaimer page cites "Tennessee Court Rule 9, Section 32" for the confidentiality of private reprimands and private admonitions, and a site notice dated in December 2026 refers to an order amending "Tennessee Supreme Court Rule 9, Sections 10 and 27").

| Source | Where |
|---|---|
| Tennessee Supreme Court Rule 9 | Tennessee Administrative Office of the Courts, http://tncourts.gov/courts/supreme-court/rules/supreme-court-rules . The site answered scripted requests with a script challenge on {RET}; it needs a browser. |
| Board of Professional Responsibility of the Supreme Court of Tennessee | https://www.tbpr.org/ |
""")

# ---------- opinions (Board of Professional Responsibility of the Supreme Court of Tennessee)
lp = open(f'{src}/tbpr_feo.html', errors='replace').read()
lp = lp[lp.find('<main'):lp.find('</main>')]
listed = [(h, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()) for h, x in re.findall(r'(?is)<a\b[^>]*href="(/ethic_opinions/[^"]+)"[^>]*>(.*?)</a>', lp)]
def to_text(b):
    b = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', b)
    b = re.sub(r'(?is)<img\b[^>]*>', '', b)
    b = re.sub(r'(?i)<br\s*/?>', '\n', b)
    b = re.sub(r'(?i)<li\b[^>]*>', '\n- ', b)
    b = re.sub(r'(?i)</t[dh]>', ' | ', b)
    b = re.sub(r'(?i)<(?:p|div|h[1-6]|tr|blockquote|ol|ul|table|hr)\b[^>]*>|</(?:p|div|h[1-6]|li|tr|blockquote|ol|ul|table)>', '\n', b)
    t = html.unescape(re.sub(r'<[^>]+>', '', b)).replace('\xa0', ' ')
    o = [re.sub(r'[ \t\r]+', ' ', l).strip() for l in t.split('\n')]
    return re.sub(r'\n{2,}', '\n\n', '\n\n'.join(l for l in o if l)).strip()
def number(title, href):
    m = re.search(r'(\d{2,4})-[Ff]-(\d+)\s*(\([a-z]\))?', title)
    n = f'{m.group(1)}-F-{m.group(2)}{m.group(3) or ""}' if m else title
    if 'supplemental' in href.lower(): n += ' (supplemental)'
    return n
def status(title):
    m = re.search(r'\*?(Withdrawn[^*]*|Vacated)\*', title)
    return m.group(1).strip() if m else ''
full_o, idx, short, seen = [], [], [], {}
for k, (href, title) in enumerate(listed, 1):
    s = open(f'{src}/ops/{k:03d}.html', errors='replace').read()
    a = s.find('<!-- ethic_opinions/show'); a = s.find('</nav>', a) + 6; e = s.find('</main>', a)
    assert a > 6 and e > a, href
    tx = to_text(s[a:e])
    num = number(title, href); seen[num] = seen.get(num, 0) + 1
    label = num if seen[num] == 1 else f'{num} (list entry {seen[num]})'
    st = status(title)
    if len(tx) < 400: short.append(label)
    yr = re.match(r'(\d{2,4})-', num); y = yr.group(1) if yr else ''
    y = ('19' + y) if len(y) == 2 else y
    url = 'https://www.tbpr.org' + href
    full_o.append(f"## Formal Ethics Opinion {label}\n\n**Listed by the Board as:** {title}\n\n**Status shown on the Board's list:** {st or 'none shown'}\n\n**Source:** {url}\n\n{tx}")
    idx.append(f"| {label} | {y} | {st} | {title.replace('|', '/')} | {url} |")
nv = sum(1 for r in idx if '| Vacated |' in r or 'Withdrawn' in r.split('|')[3])
RIGHTS = f"Formal Ethics Opinions of the Board of Professional Responsibility of the Supreme Court of Tennessee, published at https://www.tbpr.org/for-legal-professionals/formal-ethics-opinions . The Board is a body of the Tennessee Supreme Court. Its site carries the line \"© 2026 Board of Professional Responsibility of the Supreme Court of Tennessee\" and a privacy policy and disclaimer; neither restricts reuse of the opinions, no terms of use page was found, and the robots file does not restrict the opinion pages (read {RET})."
open(f'{out}/opinions-index.md', 'w').write(f"""# Tennessee Formal Ethics Opinions: Index

<!-- MATERIALS STATUS ({RET}): {len(idx)} list entries indexed, all with text in opinions-full.md; {nv} are marked Vacated or Withdrawn on the Board's list. -->

{RIGHTS}

**How to use.** Find candidates here, then read each in full in `opinions-full.md` (section `## Formal Ethics Opinion <number>`). The "Listed as" column is the entry exactly as the Board's list page prints it; the Status column repeats any "Vacated" or "Withdrawn" marking from that entry. **Always check status:** a vacated or withdrawn opinion no longer states the Board's position; its page may show only a notice or may still show the old text. The Year column is taken from the opinion number. Many opinions predate the current Rules of Professional Conduct (the bundled Rule 8 text says it was "replaced in its entirety by order filed September 29, 2010, effective January 1, 2011") and cite the earlier Code; check each against the current rule. Entries are in the order of the Board's list. The Board's informal ethics inquiries are not published as opinions and are not on file.

| Opinion | Year | Status | Listed as | Address |
|---|---|---|---|---|
""" + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Tennessee Formal Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): {len(full_o)} list entries on file, 1980 through 2025. -->

{RIGHTS}

Each opinion's page was saved on {RET} and converted to plain text, one paragraph per block; list items are shown with a leading hyphen (the pages' own list numbering is not reproduced); nothing reworded. Each section begins with the entry and status shown on the Board's list. Read the whole opinion, and its status, before quoting it.

---

""" + '\n\n---\n\n'.join(full_o) + '\n')
print('opinions', len(full_o), 'vacated/withdrawn', nv, 'short pages', short, 'dup numbers', [k for k, v in seen.items() if v > 1])

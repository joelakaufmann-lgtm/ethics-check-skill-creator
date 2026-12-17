"""Build Tennessee reference files.
Usage: python3 -I tools/build_tn.py <src dir> <out references dir>
<src dir> holds court-20261216/, tbpr_feo.html, and ops/NNN.html. See BUILD-NOTES."""
import re, sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_south import build_court

src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
build_court('tn', src, out)

VACATUR = ("**Court action.** Both entries for 2017-F-163 concern a vacated opinion. Do not rely on either "
           "as current guidance. See Tennessee Supreme Court, M2018-01932-SC-BAR-BP (August 23, 2019), "
           "https://docs.tbpr.org/pub/inre-petition-to-stay-the-effectiveness-of-formal-ethics-opn%202017-f-163.pdf")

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
    caution = VACATUR + "\n\n" if num == "2017-F-163" else ""
    full_o.append(f"## Formal Ethics Opinion {label}\n\n**Listed by the Board as:** {title}\n\n**Status shown on the Board's list:** {st or 'none shown'}\n\n**Source:** {url}\n\n{caution}{tx}")
    idx.append(f"| {label} | {y} | {st} | {title.replace('|', '/')} | {url} |")
nv = sum(1 for r in idx if '| Vacated |' in r or 'Withdrawn' in r.split('|')[3])
RIGHTS = f"Formal Ethics Opinions of the Board of Professional Responsibility of the Supreme Court of Tennessee, published at https://www.tbpr.org/for-legal-professionals/formal-ethics-opinions . The Board is a body of the Tennessee Supreme Court. Its site carries the line \"© 2026 Board of Professional Responsibility of the Supreme Court of Tennessee\" and a privacy policy and disclaimer; neither restricts reuse of the opinions, no terms of use page was found, and the robots file does not restrict the opinion pages (read {RET})."
open(f'{out}/opinions-index.md', 'w').write(f"""# Tennessee Formal Ethics Opinions: Index

<!-- MATERIALS STATUS ({RET}): {len(idx)} list entries indexed, all with text in opinions-full.md; {nv} are marked Vacated or Withdrawn on the Board's list. -->

{RIGHTS}

{VACATUR}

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

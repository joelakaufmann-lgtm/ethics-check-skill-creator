"""Build Missouri reference files from text read through a legal research connector (Descrybe).
Usage: python3 -I tools/build_mo.py <src dir> <out references dir>
<src dir> holds one text file per connector record of Supreme Court Rule 4 (4-1.7.txt, 4-preamble.txt, group-4-3.txt,
group-4-8.1-to-4-9.1.txt; a 'group-' file is a heading record and is printed before the first rule of its part).
Each file starts with '@@' lines (citation, url = the connector's stated source address, version_id, title,
effective_date, total_chunks, pages, char_count, optional note) followed by '@@chunk <n>' and that passage's text as
the connector returned it, in document order. Nothing is fetched from the Missouri Courts site: its robots file
states that automated collection from Missouri judicial websites is prohibited. See BUILD-NOTES."""
import re, sys, os, glob
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-10'                                  # date of the last retrieval; used in the status lines
RET_TEXT = '2026-12-09 (Preamble and Rules 4-1.0 through 4-1.8) and 2026-12-10 (all other records)'
OFFICIAL = 'https://www.courts.mo.gov/page.jsp?id=46'

def load(f):
    d, chunks, cur = {'file': os.path.basename(f)}, [], None
    for line in open(f, encoding='utf-8').read().split('\n'):
        m = re.match(r'@@chunk (\d+)\s*$', line)
        if m: cur = []; chunks.append((int(m.group(1)), cur)); continue
        m = re.match(r'@@(\w+):\s*(.*)$', line)
        if m and cur is None: d[m.group(1)] = m.group(2).strip(); continue
        if cur is not None: cur.append(line)
    d['chunks'] = [re.sub(r'\n+\Z', '', '\n'.join(c)) for _, c in chunks]
    # the connector reports the passage count and a character count (passages plus a two-character separator between each)
    assert [n for n, _ in chunks] == list(range(1, len(chunks) + 1)), f'{f}: passages out of order'
    assert len(chunks) == int(d['total_chunks']), f'{f}: passages missing'
    counts = [int(x) for x in re.findall(r'\d+', d['char_count'])]
    got = sum(len(c) for c in d['chunks']) + 2 * (len(chunks) - 1)
    d['count_ok'] = got == counts[0]
    d['count_note'] = f"{d['file']}: {got} characters saved, connector reported {d['char_count']}"
    assert d['url'].startswith('https://www.courts.mo.gov/'), f'{f}: unexpected source address'
    return d

def key(d):
    """Document order: preamble, then part, then rule number read as the rules print it (4-1.145 sits after 4-1.14)."""
    c = d['citation'].split('R. ')[-1]
    if 'preamble' in c: return (0, 0, 0, 0)
    m = re.match(r'4-(\d+)(?:\.(\d+))?', c)
    if not m: return (99, 0, 0, 0)                     # appendix or other record: after the rules
    part, sub = int(m.group(1)), m.group(2)
    # a heading record ("4-3", or the range "4-8.1 to 4-9.1") goes before the first rule of its part
    if sub is None or d.get('file', '').startswith('group-'): return (part, -1, 0, 0)
    return (part, int(sub[:2]) if len(sub) > 2 else int(sub), int(sub[2:]) if len(sub) > 2 else 0, 0)

TAIL = re.compile(r'\n*(?:^First adopted:[^\n]*\n?|^Most recently effective:[^\n]*\n?|^Rule family:[^\n]*\n?)+', re.M)
def body(d):
    """Join the passages in order with a blank line (the connector's character count shows a two-character separator
    between passages). The connector's own closing lines (First adopted, Most recently effective, Rule family,
    Official linked materials) are taken out of the text and reported separately."""
    t = '\n\n'.join(d['chunks'])
    i = t.find('Official linked materials:')
    if i >= 0: t = t[:i]
    fa = re.search(r'^First adopted:\s*(.*)$', t, re.M); me = re.search(r'^Most recently effective:\s*(.*)$', t, re.M)
    fam = re.search(r'^Rule family:\s*(.*)$', t, re.M)
    t = TAIL.sub('\n', t)
    head, _, rest = t.strip().partition('\n')
    return head.strip(), re.sub(r'\n{3,}', '\n\n', rest).strip(), (fa.group(1).strip() if fa else ''), (me.group(1).strip() if me else ''), (fam.group(1).strip() if fam else '')

docs = sorted((load(f) for f in glob.glob(os.path.join(src, '*.txt'))), key=key)
o, n, dates, notes, have = [], 0, [], [], set()
for d in docs:
    head, text, fa, me, fam = body(d)
    c = d['citation'].split('R. ')[-1]
    if not d['count_ok']: notes.append(d['count_note'])
    if d.get('note'): notes.append(f"{d['file']}: {d['note']}")
    if d['file'].startswith('group-'):
        o += ['', f'# {head}', '']; continue
    mark = 'Rule 4 Preamble' if 'preamble' in c else f'Rule {c}'
    have.add(c)
    o += ['', f'## {mark}', '', head, '',
          f"[Connector data: First adopted: {fa or 'not shown'}; Most recently effective: {me or 'not shown'}; stated source address: {d['url']}]", '', text, '']
    n += 1
    if me: dates.append(me)
t4 = re.sub(r'\n{3,}', '\n\n', '\n'.join(o)).strip() + '\n'

MON = 'January February March April May June July August September October November December'.split()
def latest(ds):
    def k(s):
        m = re.match(r'(\w+) (\d+), (\d{4})', s); return (int(m.group(3)), MON.index(m.group(1)), int(m.group(2))) if m else (0, 0, 0)
    return max(ds, key=k) if ds else 'not shown'

# completeness: no table of contents came with the connector text, so check every rule number the text itself cites
cited = set(re.findall(r'\b4-\d\.\d{1,3}\b', ' '.join('\n'.join(d['chunks']) for d in docs)))
# records the connector showed in search results (or named in a linked-materials list); all must be on file.
# The next number after the last rule of each part was also searched and returned no record (4-3.10, 4-4.5, 4-5.8,
# 4-6.7, 4-7.7, 4-8.6, 4-9.2); 4-1.19 and 4-2.5 were not tried.
SEEN = ['4-1.9', '4-1.13', '4-1.145', '4-1.155', '4-1.22', '4-2.1', '4-2.2', '4-4.4', '4-5.7', '4-8.4', '4-8.5', '4-9.1']
skey = lambda c: key({'citation': 'R. ' + c})
uncovered = sorted((cited | set(SEEN)) - have, key=skey)
nums = sorted((c for c in have if re.match(r'4-\d', c)), key=skey)
parts = sorted({int(c.split('-')[1].split('.')[0]) for c in nums})
def span(p):
    ns = [c for c in nums if c.startswith(f'4-{p}.')]
    return ns[0] if len(ns) == 1 else f'{ns[0]} to {ns[-1]}'
SPANS = '; '.join(span(p) for p in parts)
RESERVED = [d['citation'].split('R. ')[-1] for d in docs if 'RESERVED' in d.get('title', '').upper()]
GROUPS = [d['citation'].split('R. ')[-1] for d in docs if d['file'].startswith('group-')]

COMPLETE = f"""**Completeness: believed complete as the connector holds it; NOT confirmed complete.** {n} rule records are below: the Preamble and rules {SPANS}{' (' + ', '.join(RESERVED) + ' is shown as reserved)' if RESERVED else ''}. Rule numbers do not run without gaps (4-1.145, 4-1.155 and 4-1.22 are separate rules; nothing between 4-1.18 and 4-1.22 is on file). Every rule number that the text on file cites is on file. For parts 4-3 to 4-9 the next number after the last rule on file was searched in the connector and returned no record; 4-1.19 and 4-2.5 were not tried. **No official table of contents was obtained**, so a rule the connector does not hold would not show up here. Heading records came back for {', '.join('"' + g + '"' for g in GROUPS)} only; the other parts have no heading line below."""
MISSING = '' if not uncovered else f"""
**INCOMPLETE. Rules NOT on file.** These rule numbers are named in the text on file or were shown by the connector, and are **not** on file: {', '.join(uncovered)}. Other rules may exist that are not named here; no table of contents was obtained. Do not quote or describe any rule that is not below; send the user to {OFFICIAL}.
"""
open(f'{out}/rpc.md', 'w', encoding='utf-8').write(f"""# Missouri Rules of Professional Conduct (Supreme Court Rule 4)

<!-- MATERIALS STATUS ({RET}): {'ON FILE IN PART' if uncovered else 'ON FILE'} through the Descrybe research connector, with comments ({n} records: preamble and rules {nums[0]} through {nums[-1]}). {'INCOMPLETE: see the list of rules not on file. ' if uncovered else 'Believed complete as the connector holds it; not confirmed against an official table of contents. '}UNCONFIRMED: NOT compared against the official page. No amendment or effective-date check. -->

**Source: the Descrybe research connector. UNCONFIRMED. Confirm against the official text at {OFFICIAL} before relying on it.**
{MISSING}
{COMPLETE}

**Source detail:** obtained through the Descrybe legal research connector on {RET_TEXT}, one record per rule (citations "Mo. Sup. Ct. R. 4-1.0" and so on), each read in document order. The connector states a Missouri Courts page as the source of each record; that address is printed under each rule heading, and the connector's stated address for the rule set is https://www.courts.mo.gov/page.jsp?id=198902. **Nothing was taken from the Missouri Courts site itself (its robots file prohibits automated collection), and this text was NOT compared against the official page.** No amendment or effective-date check was made: the "Most recently effective" dates below are the connector's, the latest being {latest(dates)}, and whether the Court has amended any rule since was not checked. Apparent typing errors in the connector's text were kept as returned (for example "Rule 4-11(a)" in Rule 4-1.11 and "lanquage" in Rule 4-7.2). **Confirm at {OFFICIAL} before quoting.**

**How the text was assembled.** The connector returns each rule as numbered passages. They are joined in order with a blank line between passages, so a paragraph break may fall where the official page has none (a list's lead-in line and its first item, for example). The first line under each `## Rule` marker is the connector's heading line (number | title). The connector's closing lines ("First adopted", "Most recently effective", "Rule family") are shown in the "[Connector data: ...]" line, and its lists of "Official linked materials" (addresses on the Missouri Courts site) are left out. `##` markers added. Nothing reworded.

---

""" + t4)

def note(fn, text): open(f'{out}/{fn}', 'w', encoding='utf-8').write(text)

note('disciplinary-procedure.md', f"""# Missouri Disciplinary Procedure (Supreme Court Rule 5)

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

Nothing in this category is on file. Do not quote or characterize Rule 5 from memory.

The Supreme Court of Missouri publishes its rules on the Missouri Courts site, {OFFICIAL}. That site's robots file states that automated collection from Missouri judicial websites is prohibited, so the rule must be read there in a browser. The conduct rules on file refer to Rule 5 in places (search `rpc.md` for "Rule 5"); those references are pointers only.
""")
note('admission-discipline.md', f"""# Missouri Admission and Related Rules (Supreme Court Rule 8 and others)

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

Nothing in this category is on file: not Rule 8 (admission to the bar), and not the Court's other rules on enrollment, fees, practice by visiting lawyers or continuing legal education. Do not quote or characterize them from memory.

| Source | Where |
|---|---|
| Supreme Court Rules other than Rule 4 | Missouri Courts site, {OFFICIAL} (read in a browser; the site's robots file prohibits automated collection) |

The conduct rules on file name some of these rules (search `rpc.md` for "Rule 8", "Rule 8.105", "Rule 6.01", "Rule 9" and "Rule 15"); those references are pointers only. Trust-account rules (Rules 4-1.145, 4-1.15 and 4-1.155) are part of Rule 4 and are in `rpc.md`. Disciplinary procedure: see `disciplinary-procedure.md`.
""")
note('opinions-index.md', f"""# Missouri Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here, by number or otherwise. An earlier build attempt recorded that formal opinions and informal opinions are published at https://mo-legal-ethics.org/ (search pages https://mo-legal-ethics.org/formal-opinions-search/ and https://mo-legal-ethics.org/informal-opinions-search/) and that the site's pages carry an "All Rights Reserved" notice. Nothing was retrieved from that site in this build, and which body issues each series and what weight it has were not confirmed in this build.

Do not state the number, date or holding of any Missouri ethics opinion from memory. Tell the user an opinion may exist and where to look.
""")
note('opinions-full.md', f"""# Missouri Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any Missouri ethics opinion from memory.
""")
print('records', len(docs), 'rules', n, 'latest', latest(dates))
print('rule numbers:', ' '.join(nums))
print('cited in the text but not on file:', uncovered or 'none')
for x in notes: print('NOTE', x)

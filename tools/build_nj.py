"""Build New Jersey reference files (conduct rules only).
Usage: python3 -I tools/build_nj.py <src dir> <out references dir>

<src dir> holds one rpc_<number>.json per rule. Each file is the text a legal research
connector returned for that rule on the retrieval date, copied as returned: the
connector's version id, citation, stated source address, title, the counts from a
document-order read (total_chunks, char_count), and the passages ("chunks") in document
order. The official publisher refuses scripted access, so nothing here was downloaded
from it. See BUILD-NOTES.md in the skill folder.

The script only joins the passages of each rule with a blank line and adds `## RPC x.x`
markers. It does not reword, reflow or repair anything. It stops if a file's passage
count or length disagrees with the counts the connector reported.
"""
import glob, json, os, re, sys

src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
OFFICIAL = 'https://www.njcourts.gov/attorneys/rules-of-court'
num = lambda s: [int(x) for x in re.findall(r'\d+', s)]

rules = []
for f in sorted(glob.glob(os.path.join(src, 'rpc_*.json')), key=lambda p: num(os.path.basename(p))):
    d = json.load(open(f, encoding='utf-8'))
    chunks = [c['chunk_text'] if isinstance(c, dict) else c for c in d['chunks']]
    n = d['citation'].split()[1]
    assert os.path.basename(f) == f'rpc_{n}.json', f
    assert chunks[0].startswith(d['citation'] + '. '), (f, 'first passage does not start with the rule heading')
    assert len(chunks) == d['total_chunks'], (f, 'passage count differs from the connector count')
    base = sum(len(c) for c in chunks) + 2 * (len(chunks) - 1)   # passages joined by a blank line
    assert d['char_count'] in (base, base + 1), (f, 'length differs from the connector count', base, d['char_count'])
    assert d['url'].startswith(OFFICIAL + '?id=RPC%20' + n + '&'), (f, d['url'])
    assert 'Note' in chunks[-1], (f, 'last passage has no history note; the rule may be cut short')
    rules.append(dict(n=n, url=d['url'], title=d['title'], text='\n\n'.join(chunks)))

nums = [r['n'] for r in rules]
alltext = '\n'.join(r['text'] for r in rules)
cited = set(re.findall(r'RPCs? (\d\.\d+)', alltext)) | set(re.findall(r'RPC \d\.\d+(?:\([a-z]\))?(?:,| and| or) (\d\.\d+)', alltext))
missing_refs = sorted(cited - set(nums), key=num)
comments = [r['n'] for r in rules if re.search(r'Official Comment|Comment by Court', r['text'])]
reserved = [r['n'] for r in rules if '(Reserved)' in r['title']]
print('rpc rules', len(rules), 'chars', len(alltext), 'with comment', comments, 'reserved', reserved,
      'cited in the text but not on file', missing_refs)

body = []
for r in rules:
    body += [f"## RPC {r['n']}", '', f"<!-- connector's stated source address: {r['url']} -->", '', r['text'], '']
table = '\n'.join(f"| RPC {r['n']} | {r['title']} | {r['url']} |" for r in rules)

open(os.path.join(out, 'rpc.md'), 'w', encoding='utf-8').write(f"""# New Jersey Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE, {len(rules)} rule documents (RPC {nums[0]} through RPC {nums[-1]}), with the history notes and the Official Comments that came with them. TEXT OBTAINED THROUGH A RESEARCH CONNECTOR, NOT FROM THE OFFICIAL PAGE, AND NOT COMPARED AGAINST IT. -->

**Source:** The text below was obtained through the Descrybe legal research connector on {RET}, one document per rule. It was **not** downloaded from the official publisher: the New Jersey Judiciary's rules page, {OFFICIAL} , refuses scripted access (HTTP 403, bot wall). For each rule the connector states a source address on that page; the addresses are listed in the table below and repeated under each rule marker.

**Read this before relying on the text.**

- The text was **not compared against the official page**.
- **No effective-date check was run.** The connector's copy carries no edition date. The only dates are those in each rule's own history note.
- **Confirm the current wording at the njcourts.gov address before quoting any rule.**
- The connector returns each rule as a series of passages. They are reproduced exactly as returned, in document order, joined by a blank line; line breaks inside a passage are the connector's. `## RPC` markers and the address comments were added. Nothing was reworded, corrected or filled in, so oddities in the connector's copy remain (for example stray numbers in RPC 1.6 and RPC 1.15 that look like page numbers, and "advise" for "advice" in RPC 1.8(h)(2)).
- Each rule's passage count and length were checked against the counts the connector reported for the whole document; all {len(rules)} agree.
- New Jersey publishes Official Comments for some rules only. A rule below has a comment only if the connector's document had one ({len(comments)} rules: {', '.join('RPC ' + c for c in comments)}).

| Rule | Title | Connector's stated source address |
|---|---|---|
{table}

---

""" + '\n'.join(body))

# ---------- status-note files (nothing in these categories is on file)
refs = lambda pat: sorted(set(re.findall(pat, alltext)), key=num)
court_rules = refs(r'\bR\. ?(1:\d+[A-Z]?(?:-\d+[A-Z]?)?)') + refs(r'\bRules? (1:\d+[A-Z]?(?:-\d+[A-Z]?)?)')
court_rules = sorted(set(court_rules), key=lambda rule: (num(rule), rule))
print('court rules named in the RPC text', court_rules)
named = ', '.join('R. ' + c for c in court_rules)

# Build court rules and opinion texts separately with tools/build_nj_east33.py.

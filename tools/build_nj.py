"""Build New Jersey reference files (conduct rules only; the rest are status notes).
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

open(os.path.join(out, 'disciplinary-procedure.md'), 'w', encoding='utf-8').write(f"""# New Jersey Disciplinary Procedure

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

No disciplinary procedure rule is on file. Do not quote or characterize the discipline rules from memory.

The official publisher is the New Jersey Judiciary's rules page, {OFFICIAL} , which refuses scripted access (HTTP 403). The research connector used for `rpc.md` lists a court rule "R. 1:20", titled "Discipline of Members of the Bar", with the stated source address https://www.njcourts.gov/attorneys/rules-of-court?id=1%3A20&search=discipline-of-members-of-the-bar&section=Part%201 . Its text was not retrieved in this build: the rule set is long and was left out to keep within the request budget. The sections of that rule, their numbering and their current wording were not confirmed.

The bundled conduct rules refer to it in two places a reader may need: RPC 5.5(c) requires an out-of-state lawyer to "comply with R. 1:20-1(b) and (c)", and RPC 8.5 states the reach of New Jersey's disciplinary authority. Read both in `rpc.md`, then read the discipline rules at the official address.
""")

open(os.path.join(out, 'admission-discipline.md'), 'w', encoding='utf-8').write(f"""# New Jersey Admission, Practice and Related Court Rules

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

Nothing in this category is on file. Do not quote or characterize these rules from memory.

| Source | Where |
|---|---|
| New Jersey court rules, Part 1 (the connector's addresses place the conduct rules and the court rules named below under "Part 1") | New Jersey Judiciary, {OFFICIAL} (refuses scripted access; open it in a browser) |

The bundled conduct rules name these court rules without reproducing them: {named}. That list comes from a search of the text in `rpc.md`; it is not a list of every relevant court rule, and what each rule provides was not confirmed in this build. RPC 1.15(d) calls R. 1:21-6 "Recordkeeping".

Disciplinary procedure: see `disciplinary-procedure.md` (also not on file).
""")

open(os.path.join(out, 'opinions-index.md'), 'w', encoding='utf-8').write(f"""# New Jersey Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The issuing bodies, their names, the numbering of their opinions and where the opinions are published were **not confirmed in this build**, because the New Jersey Judiciary's site, https://www.njcourts.gov/ , refuses scripted access (HTTP 403). Start there in a browser, or use the `research-assistant` skill.

What the bundled rule text itself shows, and no more:

- RPC 7.1(b) and RPC 7.3(b)(5)(iv) name a "Committee on Attorney Advertising"; RPC 7.1(b) refers to "Rule 1:19A-3(d)".
- The Court's comment under RPC 1.11 cites "In re ACPE Opinion 705", 192 N.J. 46 (2007). The opinion itself is not on file.

Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and must be read at the source.
""")

open(os.path.join(out, 'opinions-full.md'), 'w', encoding='utf-8').write(f"""# New Jersey Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

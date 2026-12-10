"""Build Kentucky reference files from text read through a legal research connector.
Usage: python3 -I tools/build_ky.py <src dir> <out references dir>
<src dir> holds one JSON file per rule, saved from the connector's document-order reading of that rule:
  3.130_<n.n>.json  Rules of Professional Conduct, SCR 3.130(n.n)
  scr_<n.nnn>.json  other rules in SCR 3 (discipline, reinstatement)
Each file: citation, title, url (the connector's stated source address), version_id, total_chunks, char_count,
chunks (the passages in order, exactly as returned). See BUILD-NOTES."""
import re, sys, os, json, glob
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'                                   # the day the official site refused scripted requests; first connector run
RET2 = '2026-12-10'                                  # second connector run: SCR 3.130(8.4) and (8.5) read, (1.15) searched again
READ = f'{RET} (all records except SCR 3.130(8.4) and (8.5)) and {RET2} (SCR 3.130(8.4) and (8.5))'
OFFICIAL = 'https://govt.westlaw.com/kyrules/Index'

def load(pattern):
    docs = []
    for f in glob.glob(os.path.join(src, pattern)):
        d = json.load(open(f)); ch = d['chunks']
        # the connector reports the passage count and a character count: the passages plus one separator between
        # each, with a blank line inside a passage counted as one character (seen on every record with one)
        assert len(ch) == d['total_chunks'], f'{f}: passages missing'
        assert sum(len(c) - c.count('\n\n') for c in ch) + len(ch) - 1 == d['char_count'], f'{f}: character count differs from the connector'
        assert d['url'].startswith('https://govt.westlaw.com/kyrules/Document/'), f'{f}: unexpected source address'
        docs.append(d)
    return docs

def body(d):
    """Join the passages in order: one that begins with a lower-case letter continues the previous sentence and is
    joined with a space; any other starts a new line. Then every line break becomes a paragraph break."""
    t = ''
    for c in d['chunks']: t += ('' if not t else (' ' if c[:1].islower() else '\n')) + c
    return re.sub(r'\n+', '\n\n', t.strip())

def section(d, marker):
    return f"## {marker}\n\n**{d['citation']}. {d['title']}**\n\nConnector's stated source address: {d['url']}\n\n{body(d)}\n"

# ---------- rpc.md
rpc = load('3.130_*.json')
def key(d):
    m = re.fullmatch(r'SCR 3\.130\((\d+)\.(\d+)\)', d['citation'])
    return (int(m.group(1)), int(m.group(2)), len(m.group(2))) if m else (0, 0, 0)
rpc.sort(key=key)
cites = [d['citation'] for d in rpc]
# What the retrieval run did not get (see BUILD-NOTES). Only numbers that are still absent from <src dir> are listed.
have = {c[len('SCR 3.130('):-1] for c in cites if '(' in c}
NOT_RETURNED = [n for n in ('1.15', '2.2') if n not in have]          # searched for by citation; the connector returned no such record
NOT_READ = [n for n in ('8.4',) if n not in have]                     # read on the second run; listed only if the file is absent
NOT_TRIED = [n for n in ('8.5',) if n not in have]                    # read on the second run; listed only if the file is absent
PROBED_ABSENT = ['2.5', '3.10', '4.7', '7.05', '7.30']                # one-past-the-end and gap probes that returned no record
WHY = {'1.15': f'searched for on {RET} (three searches) and again on {RET2} (two searches); the connector returned no such record (on {RET2} it returned SCR 3.830 and SCR 3.130(1.19) instead). Other rules on file refer to client trust accounts, so a safekeeping-property rule very likely exists officially, but **nothing about safekeeping of client property or trust accounts can be answered from this file**',
       '2.2': f'searched for by citation on {RET}; the connector returned no such record, so it is either not held by the connector or not a rule number Kentucky uses'}
missing = [f'SCR 3.130({n}): {WHY[n]}' for n in NOT_RETURNED]
if NOT_READ: missing.append('SCR 3.130(' + '), ('.join(NOT_READ) + ') (the connector holds a record, but it was not read)')
if NOT_TRIED: missing.append('SCR 3.130(' + '), ('.join(NOT_TRIED) + ') (not read)')
MISSING = '; '.join(missing) if missing else 'none known'
n_rules = len(have)
assert len(set(cites)) == len(cites), 'duplicate rule'
print('rpc rules', len(rpc), cites[0], cites[-1], 'passages', sum(d['total_chunks'] for d in rpc), 'chars', sum(d['char_count'] for d in rpc))
print(' '.join(c[len('SCR 3.130'):] or '(plain)' for c in cites))
open(f'{out}/rpc.md', 'w').write(f"""# Kentucky Rules of Professional Conduct (Supreme Court Rule 3.130)

<!-- MATERIALS STATUS ({RET2}): ON FILE: rule text of {n_rules} rules (SCR 3.130(1.0) through {cites[-1]}, with gaps) plus the Preamble and Scope, WITHOUT the Supreme Court Commentary, history notes or effective dates, obtained through the Descrybe legal research connector, NOT from the official page, and UNCONFIRMED: NOT compared against the official page. No effective-date check was run. MISSING OR UNCONFIRMED: {'SCR 3.130(' + '), ('.join(NOT_RETURNED + NOT_READ + NOT_TRIED) + ')' if missing else 'none known'}; other 7.x numbers may exist. Confirm at {OFFICIAL} before quoting. -->

**Source:** Kentucky Supreme Court Rule 3.130, Kentucky Rules of Professional Conduct. The official publication that the Kentucky Court of Justice and the Kentucky Bar Association link to is {OFFICIAL} (hosted by Thomson Reuters). That site refused scripted requests on {RET} (HTTP 403 with a script challenge), so the text below was obtained through the Descrybe legal research connector on {READ}. The connector holds one record per rule, cited "SCR 3.130(n.n)"; each record was read in document order, every passage, and each section below gives the source address the connector states for that record (a page under https://govt.westlaw.com/kyrules/Document/). **The text was not compared against the official page. No effective-date check was run:** the connector gave no effective or amendment date for these records, and Supreme Court orders amending SCR 3.130 were not checked. Confirm at {OFFICIAL} before quoting.

**What is and is not here.** The connector held black-letter rule text only: no Supreme Court Commentary, no history notes and no effective dates. None of those is on file. (The Scope below says "The Comment accompanying each Rule explains and illustrates the meaning and purpose of the Rule", so comments exist officially.) The list of rules was built from the connector's search results and cross-references, not from the official table of contents.

**Rules on file ({n_rules}, plus the Preamble and Scope record cited "SCR 3.130"):** {', '.join(sorted(have, key=lambda n: [int(x) for x in n.split('.')] + [len(n)]))}.

**Missing or unconfirmed:**

- {(chr(10) + '- ').join(missing) if missing else 'none known'}
- 7.x series: the records found are 7.01, 7.02, 7.03, 7.04, 7.10, 7.15, 7.20, 7.40, 7.50 and 7.60. Searches by citation for 7.05 and 7.30 returned no record. Other 7.x numbers may exist and not be on file.
- Searches by citation for {', '.join(PROBED_ABSENT[:3])} returned no record. No search was made past 1.19, 5.7, 6.5 or 8.5.

Do not state the content of a rule that is not on file. Read it at {OFFICIAL}.

How the text was assembled: the connector returns each rule as numbered passages. They are joined here in order; a passage that begins with a lower-case letter is joined to the one before with a space, any other with a line break; each line break is shown as a paragraph break. A `## SCR 3.130(n.n)` marker, the record's citation and title, and its source address were added before each rule. Nothing else was changed, and nothing was filled in.

---

""" + '\n'.join(section(d, d['citation'] if key(d) != (0, 0, 0) else d['citation'] + ' ' + d['title']) for d in rpc))

# ---------- disciplinary-procedure.md
disc = load('scr_*.json')
def dkey(d): return [int(x) for x in re.findall(r'\d+', d['citation'])]
disc.sort(key=dkey)
print('discipline rules', len(disc), ' '.join(d['citation'] for d in disc))
if disc:
    open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Kentucky Disciplinary Procedure: Selected Rules from Supreme Court Rule 3 (SCR 3)

<!-- MATERIALS STATUS ({RET}): PARTIAL: {len(disc)} selected rules of SCR 3 are on file, obtained through a legal research connector, NOT from the official page, and NOT compared against the official page. No effective-date check was run. Other rules of SCR 3 are NOT on file. Confirm at {OFFICIAL} before quoting. -->

**Source:** Rules of the Supreme Court of Kentucky, SCR 3 (Kentucky Bar Association; practice of law; discipline). Official publication: {OFFICIAL}, which refused scripted requests on {RET}. The rules below were obtained through the Descrybe legal research connector on {RET}, one record per rule, each read in document order, every passage; each section gives the source address the connector states for that record. **The text was not compared against the official page. No effective-date check was run.** Confirm at {OFFICIAL} before quoting.

**This is a selection, not the whole of SCR 3.** Rules on file: {', '.join(d['citation'] for d in disc)}. A cross-reference in the text below to a rule that is not in that list points to a rule that is not on file; read it at the official address. Do not describe a rule that is not on file from memory.

How the text was assembled: as in `rpc.md`. A `## SCR n.nnn` marker, the record's citation and title, and its source address were added before each rule. Nothing else was changed.

---

""" + '\n'.join(section(d, d['citation']) for d in disc))
else:
    open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Kentucky Disciplinary Procedure

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

Nothing in this category is on file. The discipline rules are in SCR 3 of the Rules of the Supreme Court of Kentucky, published at {OFFICIAL} (refused scripted requests on {RET}; needs a browser). Do not quote or characterize them from memory.
""")

# ---------- status notes for categories not on file
open(f'{out}/admission-discipline.md', 'w').write(f"""# Kentucky Admission, Membership and Related Rules

<!-- MATERIALS STATUS ({RET}): NOT ON FILE. -->

Nothing in this category is on file. Do not quote or characterize these sources from memory.

| Source | Where |
|---|---|
| Rules of the Supreme Court of Kentucky (SCR): admission to the bar, bar membership and dues, continuing legal education, client protection and other rules (rule numbers not confirmed in this build) | {OFFICIAL} , the address the Kentucky Court of Justice (https://www.kycourts.gov/Courts/Supreme-Court/Pages/default.aspx) and the Kentucky Bar Association (https://kybar.org/For-Members/Rules-Ethics-Information) link to. It refused scripted requests on {RET} (HTTP 403 with a script challenge); it needs a browser. |

The selected discipline rules that are on file are in `disciplinary-procedure.md`. Rule text in `rpc.md` and `disciplinary-procedure.md` cites other SCR rules by number; treat those as pointers only.
""")
open(f'{out}/opinions-index.md', 'w').write(f"""# Kentucky Bar Association Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The Kentucky Bar Association lists its ethics opinions at https://kybar.org/For-Members/Rules-Ethics-Information/Ethics-Opinions . The Association's terms page (https://kybar.org/Terms) read on {RET}, states "All contents of the Kentucky Bar Association Web Site are: Copyright 2022 by My Website and/or its suppliers. All rights reserved.", so opinion text was not copied and no opinion list was made.

Do not state the number, date or holding of any Kentucky ethics opinion from memory. Tell the user an opinion may exist and where to look.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Kentucky Bar Association Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

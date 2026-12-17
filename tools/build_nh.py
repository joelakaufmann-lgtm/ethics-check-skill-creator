"""Build New Hampshire reference files from text read through a browser on 2026-12-10.
Usage: python3 -I tools/build_nh.py <src dir> <out references dir>
<src dir> holds rpc/b*.txt and r50/b*.txt: framed chunks copied out of the browser tab, each
'#<index>\\n^<first 8 hex of the chunk's SHA-256>|<text, non-ASCII as \\uXXXX>|$'. This script checks every
chunk hash and the whole-text SHA-256 the page computed, then writes the reference files. See BUILD-NOTES."""
import re, sys, glob, hashlib
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-10'
RPC_URL = 'https://www.courts.nh.gov/new-hampshire-rules-professional-conduct'
SCT_URL = 'https://www.courts.nh.gov/rules-supreme-court-state-new-hampshire'
WHOLE = {'rpc': (115, 'd50062e254254d679063a7775c1de32a29729c72efc2c78fa70bedd0357e15d0'),
         'r50': (23, '7bc005d82c63a08fb9b89f04331b1fecfa57c9f2dc52e82bcd3113632ea59110')}

def joined(name):
    n, sha = WHOLE[name]
    fr = {}
    for f in sorted(glob.glob(f'{src}/{name}/b*.txt')):
        for m in re.finditer(r'(?s)#(\d+)\n\^([0-9a-f]{8})\|(.*?)\|\$', open(f, encoding='utf-8').read()):
            t = re.sub(r'\\u([0-9a-f]{4})', lambda x: chr(int(x.group(1), 16)), m.group(3))
            assert hashlib.sha256(t.encode()).hexdigest()[:8] == m.group(2), (f, m.group(1))
            fr[int(m.group(1))] = t
    assert sorted(fr) == list(range(n)), name
    t = ''.join(fr[i] for i in range(n))
    assert hashlib.sha256(t.encode()).hexdigest() == sha, name
    return t

def pages(t, tag):
    """[(heading, [lines])] for each '<tag>PAGE heading ... <tag>END' block."""
    r = []
    for m in re.finditer(r'(?ms)^%sPAGE (.*?)\n(.*?)^%sEND[^\n]*\n' % (tag, tag), t):
        r.append((m.group(1), m.group(2).split('\n')[:-1]))
    return r

def para(lines):
    return '\n\n'.join(lines)

# ---------- rpc.md
t = joined('rpc')
pg = pages(t, '@@')
o, nrules, cut = [], 0, []
for h, lines in pg:
    if 'Ethics Committee Comment' in lines:      # bar-authored comment printed inside the rule block: left out
        lines = lines[:lines.index('Ethics Committee Comment')]; cut.append(h)
    m = re.match(r'Rule (\d+\.\d+[A-Z]?)\.', h)
    if m: o.append(f'## Rule {m.group(1)}'); nrules += 1
    else: o.append('## Statement of Purpose')
    o += ['', h, '', para(lines), '']
body = '\n'.join(o)
assert 'Ethics Committee Comment\n' not in body and len(pg) == 63 and nrules == 62, (len(pg), nrules)
print('rpc: pages', len(pg), 'rules', nrules, 'chars in', len(t), 'bar comment cut from', cut)
open(f'{out}/rpc.md', 'w', encoding='utf-8').write(f"""# New Hampshire Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE: Statement of Purpose and the text of {nrules} rules (Rule 1.0 to Rule 8.5), with the court's own comments where the page prints one. NOT ON FILE: the Ethics Committee Comments and the ABA comments printed after each rule on the court's page. -->

**Source:** New Hampshire Judicial Branch, "New Hampshire Rules of Professional Conduct", {RPC_URL}, read {RET} through a web browser (the site refuses scripted requests). The page prints no edition or effective date for the rule set. The court's "Court Rules" page says: "This is not an official publication of the court rules." Each rule's text was taken from the page's own rule block, with spacing normalized (non-breaking spaces to spaces, runs of spaces collapsed, blank lines dropped), one paragraph per block; `##` markers added at each heading. Nothing reworded.

**Left out on purpose.** After most rules the court's page prints an "Ethics Committee Comment", written by the Ethics Committee of the New Hampshire Bar Association, and an ABA comment to the corresponding Model Rule. The Statement of Purpose below says these comments "are intended to be interpretive, not mandatory." They are not court-authored, so they are not reproduced here; read them on the court's page. Comments the page labels "New Hampshire Supreme Court Comment" (Rules 6.5 and 8.4) and the "Comment" and "Comment – 2025 Amendments" printed with Rule 1.7 are kept. Rule 3.6's Ethics Committee Comment sits inside the rule block on the page and was cut at its heading.

---

""" + body)

# ---------- admission-discipline.md (trust-account rules on file; admission rules in the supplement)
t5 = joined('r50')
p5 = pages(t5, '##')
o = []
for h, lines in p5:
    m = re.match(r'Rule (50(?:-A)?)\.', h)
    o += [f'## Supreme Court Rule {m.group(1)}' if m else '## Appendix to Supreme Court Rule 50-A', '', h, '', para(lines), '']
assert len(p5) == 3
print('rule 50/50-A: pages', len(p5), 'chars in', len(t5))
open(f'{out}/admission-discipline.md', 'w', encoding='utf-8').write(f"""# New Hampshire Supreme Court Rules on Trust Accounts (Rules 50 and 50-A)

<!-- MATERIALS STATUS ({RET}): ON FILE: Supreme Court Rule 50 (Trust Accounts) and Rule 50-A (Trust Accounting Certification Requirement). For admission use the separate court rule supplement. -->

**Source:** New Hampshire Judicial Branch, "Rules of The Supreme Court of the State of New Hampshire", {SCT_URL}, read {RET} through a web browser. The page prints no edition date for the rule set. The court's "Court Rules" page says: "This is not an official publication of the court rules." Spacing normalized as in `rpc.md`; `##` markers added (the words "Supreme Court" in the markers are this file's). Nothing reworded.

**Related rules.** See [court-rules.md](court-rules.md) for unconfirmed copies of Rules 42 and 42A through 42E. Other entries in the table are external. Do not quote or characterize them from memory; read them at {SCT_URL} .

| Rule (heading as printed on the court's page) |
|---|
| Rule 35. Appearances in Court By Eligible Paraprofessionals |
| Rule 36. Appearances in Courts by Eligible Law Students and Graduates. |
| Rule 42. Admission To The Bar; Board of Bar Examiners; Character And Fitness Committee |
| Rule 42A. Non-payment Of Court Fees and Bar Dues by an Attorney or Foreign Legal Consultant. |
| Rule 42B. Character and Fitness Standards. |
| Rule 42C. Temporary Practice by Foreign Lawyers. |
| Rule 42D. Licensing and Practice of Foreign Legal Consultants. |
| Rule 42E. Attorney's Oaths; Duty to Update Information |
| Rule 53. New Hampshire Minimum Continuing Legal Education Requirement. |
| Rule 55. Public Protection Fund. |
| Rule 58. New Hampshire Lawyers Assistance Program. |

---

""" + '\n'.join(o))

# ---------- disciplinary-procedure.md: status note
open(f'{out}/disciplinary-procedure.md', 'w', encoding='utf-8').write(f"""# New Hampshire Attorney Discipline Rules

<!-- MATERIALS STATUS ({RET}): See December 16 supplement court-rules.md. -->

Read the [unconfirmed copies of Rules 37 and 37A](court-rules.md), then compare the current rules and orders before applying a procedure or deadline. Do not quote or characterize these rules from memory.

| Source (heading as printed on the court's page) | Where |
|---|---|
| Rule 37. ATTORNEY DISCIPLINE SYSTEM | Rules of The Supreme Court of the State of New Hampshire, {SCT_URL} |
| Rule 37A. RULES AND PROCEDURES OF ATTORNEY DISCIPLINE SYSTEM | same page |

The court's site refuses scripted requests, so these rules must be read in a browser. Rules 50 and 50-A, which are on file in `admission-discipline.md`, name the Attorney Discipline Office and the Professional Conduct Committee; the rules that govern those bodies are the two listed above.
""")

# ---------- opinions: pointer files only
open(f'{out}/opinions-index.md', 'w', encoding='utf-8').write(f"""# New Hampshire Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): No Bar opinion texts bundled. -->

See [the December 16, 2026 locator list](opinion-locators.md) for 162 candidate links selected by URL pattern. The New Hampshire Bar Association (NHBA) Ethics Committee publishes its opinions, Practical Ethics Articles and Ethics Corner articles on the bar's site:

| What | Where |
|---|---|
| Ethics Opinions Search Engine (search by rule, keyword or subject; links to opinions older than 2008 by decade) | https://www.nhbar.org/ethics-opinions2/ |
| Professionalism and Ethics resources | https://www.nhbar.org/resources/professionalism-and-ethics/ |
| How to obtain answers from the Ethics Committee | https://www.nhbar.org/resources/ethics/obtain-answers/ |
| Notice About Ethics Materials | https://www.nhbar.org/a-note-about-ethics-materials/ |

The bar's pages carry the notice "© New Hampshire Bar Association"; no terms-of-use page granting reuse was found on {RET}, so nothing was bundled. The bar's own notice says its opinions and articles "are meant to be informative and are not binding upon the Court, the New Hampshire Supreme Court’s Professional Conduct Committee, or the Attorney Discipline Office", and that many were published under prior versions of the rules.

Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and where to look.
""")
open(f'{out}/opinions-full.md', 'w', encoding='utf-8').write(f"""# New Hampshire Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

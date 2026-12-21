"""Build Utah reference files from saved "view all" chapter pages of the Supreme Court Rules of Professional Practice.
Usage: python3 -I tools/build_ut.py <src dir> <out references dir>
<src dir> holds ch01.html, ch03.html, ch04.html (https://legacy.utcourts.gov/rules/viewall.php?type=SCRP&chapter=NN)
scrp.html (the index page, https://legacy.utcourts.gov/rules/scrp.php)
and r3-1.0.html (https://legacy.utcourts.gov/rules/view.php?type=scrp&rule=3-1.0). Also ut15.pdf and bar_ops.html. See BUILD-NOTES."""
import re, sys, os, hashlib, html, subprocess
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
U = 'https://legacy.utcourts.gov/rules/viewall.php?type=SCRP&chapter={c}'

def chapter(c):
    """Return a list of (heading, effective date or '', body text) in page order."""
    s = open(f'{src}/ch{c}.html', errors='replace').read()
    parts = re.split(r'(?=<div class="col-xs-12 gray">)', s)[1:]
    rules = []
    for p in parts:
        h = html_to_text(re.search(r'(?s)<h5>(.*?)</h5>', p).group(1))
        h = re.sub(r'\s+', ' ', h)
        e = re.search(r'Effective:\s*([\d/]+)', p)
        i = p.find('<div class="col-xs-12 bottomline">')
        b = p[i:]
        for stop in ('<p class="spacer">', '<footer', '<!-- START: FOOTER'):
            j = b.find(stop)
            if j > 0: b = b[:j]
        rules.append((h, e.group(1) if e else '', html_to_text(b)))
    return rules

def key(h):
    m = re.match(r'^Rule (\d-\d+(?:\.\d+)?[A-Z]?)[. ]', h + ' ')
    return m.group(1) if m else None

def render(rules):
    o = []
    for h, e, b in rules:
        k = key(h)
        o += [f'## Rule {k}' if k else f'## {h.rstrip(".")}', '', h, '']
        if e: o += [f'Effective: {e}', '']
        o += [b, '']
    return '\n'.join(o)

def latest(rules):
    ds = [tuple(int(x) for x in (e.split('/')[2], e.split('/')[0], e.split('/')[1])) for _, e, _ in rules if e]
    y, m, d = max(ds); return f'{m}/{d}/{y}'

def head(title, status, c, what, extra):
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): {status} -->

**Source:** Utah State Courts, Supreme Court Rules of Professional Practice, {what}, {U.format(c=c)}, retrieved 2026-12-20 by direct download. The page states "Only currently active rules are being displayed. Renumbered, repealed, reserved, and superseded rules are not shown." The site prints an "Effective" date for each rule; it is kept on the line after each heading. Converted from the page to plain text, one paragraph per block; `##` markers added at each rule heading; the site's "Rule printed on ..." notice removed. Nothing reworded.

{extra}

---

"""

# Court supplement published with the signed order. Check the exact
# captured fragment rather than masking later changes to the HTML.
def repair_fee_rule(text):
    fragment = """Rule 3-5.8. Fee sharing between lawyers

Effective: 11/1/2026

(a) Fee sharing is only permissible if:

(1) no lawyer receives any part of the fee until the fee is payable by the client in the matter;

(2) the fee sharing does not result in an increase of the total legal fee; and

(3) the client agrees to the arrangement, including the share each lawyer will receive, and the agreement is confirmed in writing.

(b) A lawyer’s portion of a fee must be reasonable relative to the total fee that ultimately may be earned. The factors to be considered in determining the reasonableness of a shared fee include the factors listed in"""
    if text.count(fragment) != 1:
        raise ValueError('Reconcile the chapter and signed order for Rule 3-5.8')
    return text.replace(fragment, """**Court supplement · December 16, 2026.** The chapter webpage ends mid-sentence in paragraph (b). Use the court’s [clean text](https://legacy.utcourts.gov/utc/rules-approved/wp-content/uploads/sites/4/2026/10/RPC-Rule-5.8-CLEAN-11.01.2026.pdf) below. The companion [signed order](https://legacy.utcourts.gov/utc/rules-approved/wp-content/uploads/sites/4/2026/10/RPC-Rules-1.0-1.4-1.5-5.4-new-rule-5.8-and-8.4-effective-11-1-26-signed.pdf) follows the comments. Check later changes and distinguish the comments from the operative provisions.

Rule 5.8. Fee sharing between lawyers.

(a) Fee sharing is only permissible if:

(1) no lawyer receives any part of the fee until the fee is payable by the client in the matter;

(2) the fee sharing does not result in an increase of the total legal fee; and

(3) the client agrees to the arrangement, including the share each lawyer will receive, and the agreement is confirmed in writing.

(b) A lawyer’s portion of a fee must be reasonable relative to the total fee that ultimately may be earned. The factors to be considered in determining the reasonableness of a shared fee include the factors listed in Rule 1.5 and the amount of work the lawyer anticipated versus the amount of work the lawyer actually performed.

Comment

[1] A lawyer should only refer a matter to another lawyer whom the referring lawyer reasonably believes is competent to handle the matter diligently. See Rules 1.1 and 1.3.

[2] Fee sharing with nonlawyers is permitted only in accordance with Rule 5.4 and Supreme Court Standing Order No. 15.

[3] In the case of a contingent fee matter, no lawyer may receive any portion of the fee until at least one of the lawyers is entitled to receive the contingent fee, which may be at the conclusion of the matter.

[4] Paragraph (a)(2) prohibits a lawyer with a fee sharing arrangement from charging a client a higher fee, or from seeking payment of greater costs, than the lawyer charges other clients where the fee is not shared. For the definitions of “informed consent,” “confirmed in writing,” “lawyer,” and “legal fee,” see Rule 1.0.

[5] A fee sharing arrangement may be appropriate when a lawyer or law firm replaces prior counsel in a matter.

[6] This rule is not part of the ABA Model Rules.

Effective date: November 1, 2026

### Order adopting the amendments

IN THE SUPREME COURT OF THE STATE OF UTAH

----oo0oo----

In re: proposed amendments to Rule 1.0. Terminology, Rule 1.4. Communication, Rule 1.5. Fees, Rule 5.4. Professional independence of a lawyer, Rule 8.4. Misconduct and proposed new Rule 5.8. Fee sharing between lawyers, of the RULES OF PROFESSIONAL CONDUCT, of the SUPREME COURT RULES OF PROFESSIONAL PRACTICE.

-----

ORDER

IT IS HEREBY ORDERED that the proposed amendments to Rule 1.0. Terminology, Rule 1.4. Communication, Rule 1.5. Fees, Rule 5.4. Professional independence of a lawyer, Rule 8.4. Misconduct and proposed new Rule 5.8. Fee sharing between lawyers, of the RULES OF PROFESSIONAL CONDUCT, of the SUPREME COURT RULES OF PROFESSIONAL PRACTICE are adopted and promulgated effective November 1, 2026.

FOR THE COURT:

July 31, 2026 Date Jill M. Pohlman Associate Chief Justice""")


# ---------- rpc.md (Chapter 3)
r3 = chapter('03')
idx = open(f'{src}/scrp.html', errors='replace').read()
want = set(re.findall(r'view\.php\?type=scrp&(?:amp;)?rule=3-([\d.]+)"', idx))
norm = lambda x: x.split('.')[0] + '.' + str(int(x.split('.')[1]))
want = {norm(x) for x in want}
got = {key(h)[2:] for h, _, _ in r3 if key(h)}
print('rpc rules', len(got), 'index', len(want), 'index not found', sorted(want - got), 'extra', sorted(got - want))
print(sorted(got ^ want)); assert want <= got and all(len(b) > 100 for _, _, b in r3)
assert 'This rule was previously UCJA Rule 13-1.0. Terminology.' in open(f'{src}/r3-1.0.html', errors='replace').read()
ncom = sum(1 for _, _, b in r3 if re.search(r'(?m)^Comment', b))
open(f'{out}/rpc.md', 'w').write(head('Utah Rules of Professional Conduct (Supreme Court Rules of Professional Practice, Chapter 3)',
    f'ON FILE in full: preamble and {len(got)} rules, with comments.', '03', 'Chapter 3 (Rules of Professional Conduct)',
    f'The site numbers these rules with the chapter prefix, for example "Rule 3-1.7" (the index page lists the same rule as "Rule 1.7"). The latest effective date printed on any rule in this copy is {latest(r3)}. There are no rules numbered 2.2, 7.2, 7.3, 7.4 or 7.5 in the active set shown by the site. Rule 3-7.6 appears in this chapter view but not on the index page. The single-rule page for Rule 3-1.0 (https://legacy.utcourts.gov/rules/view.php?type=scrp&rule=3-1.0) carries the note "This rule was previously UCJA Rule 13-1.0. Terminology."; older authorities use that numbering.') + repair_fee_rule(render(r3)))

# ---------- disciplinary-procedure.md (Chapter 1, Article 5)
r1 = chapter('01')
d = [r for r in r1 if key(r[0]) and key(r[0]).startswith('1-5')]
dwant = set(re.findall(r'view\.php\?type=scrp&(?:amp;)?rule=(1-5\d\d)"', idx))
print('discipline rules', len(d), 'index', len(dwant), sorted(dwant ^ {key(h) for h, _, _ in d}))
assert dwant == {key(h) for h, _, _ in d}
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Utah Lawyer Discipline and Disability Rules (Supreme Court Rules of Professional Practice, Chapter 1, Rules 1-501 to 1-591)',
    f'ON FILE in full ({len(d)} rules).', '01', 'Chapter 1, rules numbered 1-501 through 1-591',
    f'Covers the Office of Professional Conduct (OPC), the Ethics and Discipline Committee and its screening panels, proceedings, actions in district court, diversion, grounds for discipline, interim and reciprocal discipline, sanctions and presumptive sanctions, and reinstatement. The latest effective date printed on any rule in this copy is {latest(d)}.') + render(d))

# ---------- admission-discipline.md (Chapter 4, plus Chapter 1 Articles 6 and 7)
r4 = chapter('04')
m6 = [r for r in r1 if key(r[0]) and key(r[0]).startswith('1-6')]
m7 = [r for r in r1 if key(r[0]) and key(r[0]).startswith('1-7')]
w4 = set(re.findall(r'view\.php\?type=scrp&(?:amp;)?rule=(4-\d+[A-Z]?)"', idx))
g4 = {key(h) for h, _, _ in r4}
print('ch4 rules', len(r4), 'index', len(w4), sorted(w4 ^ g4), 'mcle', len(m6), 'innovation', len(m7))
open(f'{out}/admission-discipline.md', 'w').write(head('Utah Rules Governing the Utah State Bar, MCLE and Legal Services Innovation (Supreme Court Rules of Professional Practice, Chapter 4; Chapter 1, Rules 1-601 to 1-705)',
    f'ON FILE in full: Chapter 4 ({len(r4)} rules); Chapter 1 rules 1-601 to 1-619 ({len(m6)}) and 1-701 to 1-705 ({len(m7)}).', '04', 'Chapter 4 (Rules Governing the Utah State Bar)',
    f'Part 1 is Chapter 4: bar organization and licensing, the Standards of Professionalism and Civility (Rule 4-301), admission rules (4-700 series), authorization to practice law and special admissions including pro hac vice (4-800 series), the Fund for Client Protection (4-900 series), IOLTA (Rule 4-1001) and fee dispute resolution (4-1100 series). Parts 2 and 3 are from Chapter 1 ({U.format(c="01")}): mandatory continuing legal education and the Legal Services Innovation rules. Latest effective dates printed in this copy: Chapter 4, {latest(r4)}; rules 1-601 to 1-619, {latest(m6)}; rules 1-701 to 1-705, {latest(m7)}.\n\n**Not on file:** Chapter 1 rules 1-101 to 1-401 (committees, senior judges, judicial civility, appellate roster), Chapter 2 (Code of Judicial Conduct), Chapter 5 (Licensed Paralegal Practitioners), Supreme Court standing orders other than No. 15 (Part 4 below), and Utah Code provisions.')
    + '# Part 1: Chapter 4, Rules Governing the Utah State Bar\n\n' + render(r4) + '\n---\n\n# Part 2: Chapter 1, Rules 1-601 to 1-619 (continuing legal education)\n\n' + render(m6)
    + '\n---\n\n# Part 3: Chapter 1, Rules 1-701 to 1-705 (Legal Services Innovation)\n\n' + render(m7))
print('comments in', ncom, 'of', len(r3))

# ---------- Standing Order No. 15, court text with PDF page markers
pdf = Path(src) / 'ut15.pdf'
sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
assert sha == 'a9c09bd9bea79048c259fdc0d69247b00c159122a1841f8e9042d366d42461e3'
pages = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], text=True).rstrip().split('\f')
assert len(pages) == 17 and all(p.strip() for p in pages)
with open(f'{out}/admission-discipline.md', 'a') as f:
    f.write(f"""
---

# Part 4: Utah Supreme Court Standing Order No. 15

**Source.** [Utah Supreme Court](https://legacy.utcourts.gov/rules/urapdocs/15.pdf), retrieved December 16, 2026. SHA-256 `{sha}`. The court's [standing orders list](https://legacy.utcourts.gov/rules/urap-scso.php) links this version. Effective August 14, 2020, amended June 3, 2021 and September 21, 2022. See the conditional expiration language on PDF p. 1. Verify amendments, extensions and the terms of any individual authorization before applying it. Earlier numbering in this document is preserved. Text extracted with Poppler. Check symbols, spacing and quotations against the PDF.
""")
    for n, page in enumerate(pages, 1):
        f.write(f'\n### Standing Order No. 15 · PDF p. {n}\n\n')
        f.write('\n'.join(line.rstrip() for line in page.splitlines()).strip() + '\n')

# ---------- factual first-page metadata only
bar = (Path(src) / 'bar_ops.html').read_text()
records = []
for url, body in re.findall(r'data-url="([^"]+\.pdf)"(.*?)</section>', bar, re.S):
    label = re.sub(r'\s+', ' ', re.sub(r'<[^>]*>', ' ', html.unescape(body)))
    match = re.search(r'Ethics Opinion (\d+-\d+) Issued ([A-Z][a-z]+ \d+, \d{4})', label)
    assert match and url.startswith('https://www.utahbar.org/wp-content/uploads/')
    records.append((match[1], match[2], url))
assert len(records) == len(set(r[0] for r in records)) == 15
table = '\n'.join(f'| {number} | {date} | <{url}> |' for number, date, url in records)
open(f'{out}/opinions-index.md', 'w').write(f"""# Utah State Bar ethics advisory opinions

<!-- MATERIALS STATUS ({RET}): PARTIAL INDEX ONLY. 15 first-page links. -->

**Source.** Utah State Bar [opinion directory](https://www.utahbar.org/ethics-opinions/), captured at https://www.utahbar.org/ethicsopinions/ on {RET}. Only the first page of 18 is represented. Publication rights are unclear under the [Bar's terms](https://www.utahbar.org/about/terms-of-service/). No summaries or opinion text are reproduced.

**Before relying on an opinion.** Under Rule 1-522 in `disciplinary-procedure.md`, check whether the conduct complied and whether the opinion had been withdrawn at the time of conduct. Distinguish the limit on OPC prosecution from a court's independent interpretation. Search the entire live directory and check the PDF, dates, amendments, withdrawals and later rules. The linked filenames for 2025-02, 2022-05 and 2021-01 flag caution language, withdrawal of 99-03 and amendment respectively. Treat those as leads only. Preserve the publisher's identifier format and distinguish the listed issue date from later updates.

| Listed identifier | Listed issue date | Publisher PDF link |
|---|---|---|
{table}
""")
open(f'{out}/opinions-full.md', 'w').write("""# Utah State Bar Ethics Advisory Opinions: Full Text

<!-- MATERIALS STATUS (2026-12-16): NOT BUNDLED. -->

See `opinions-index.md` for a partial list of direct links. Verify the source, operative version and status before characterizing any opinion.
""")

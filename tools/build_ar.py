"""Build Arkansas reference files from the court-rule PDFs on the Arkansas Judiciary's rules site.
Usage: python3 -I tools/build_ar.py <src dir> <out references dir>
<src dir> holds doc<N>.pdf and item<N>.html for N in 1868 1883 1887 1888 1881 1873 (see BUILD-NOTES)."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
SITE = 'https://opinions.arcourts.gov/ark/cr/en/nav_date.do'
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX', 'XX']

def load(n):
    t = clean_pdftext(subprocess.run(['pdftotext', '-layout', f'{src}/doc{n}.pdf', '-'], capture_output=True, text=True).stdout)
    h = re.sub(r'<[^>]+>', ' ', open(f'{src}/item{n}.html', errors='replace').read())
    cur = re.search(r'Rule Current To\s+(\d\d/\d\d/\d{4})', h).group(1)
    return t.split('\n'), cur
def url(n): return f'https://opinions.arcourts.gov/ark/cr/en/item/{n}/index.do'
def srcp(n, name, cur, extra=''):
    return (f"**Source:** Arkansas Judiciary, Court Rules collection ({SITE}), \"{name}\", {url(n)} (PDF at https://opinions.arcourts.gov/ark/cr/en/{n}/1/document.do), retrieved {RET} by direct download. "
            f"The site's item page shows \"Rule Current To {cur}\". {extra}Text extracted with `pdftotext -layout`; page numbers removed; `##` markers added. Nothing reworded.")

def seq_mark(lines, pat, label, order=None):
    """Mark headings that match pat and come in sequence (next expected number only)."""
    o, found = [], []
    for l in lines:
        m = re.match(pat, l)
        if m:
            k = m.group(1)
            nxt = order[len(found)] if order else str(len(found) + 1)
            if k == nxt: found.append(k); o += ['', f'## {label} {k}', '']
        o.append(l)
    return '\n'.join(o).strip('\n') + '\n', found

# ---------- rpc.md
L, cur = load(1868)
o, found, prev_blank = [], [], True
key = lambda s: tuple(int(x) for x in s.split('.'))
for l in L:
    m = re.match(r'^Rule (\d\.\d+)\.? [A-Z]', l)
    if m and prev_blank and (not found or key(m.group(1)) > key(found[-1])):
        found.append(m.group(1)); o += ['', f'## Rule {m.group(1)}', '']
    elif re.match(r'^Preamble: A Lawyer.s Responsibilities\.?\s*$', l): o += ['', '## Preamble', '']
    elif re.match(r'^Scope\s*$', l) and '## Scope' not in o: o += ['', '## Scope', '']
    o.append(l); prev_blank = not l.strip()
gaps = []
for a, b in zip(found, found[1:]):
    ka, kb = key(a), key(b)
    if not (kb == (ka[0], ka[1] + 1) or (kb[0] == ka[0] + 1 and kb[1] in (0, 1))): gaps.append(f'{a} -> {b}')
print('rpc headings', len(found), 'first', found[0], 'last', found[-1], 'breaks in numbering', gaps)
open(f'{out}/rpc.md', 'w').write(f"""# Arkansas Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments ({len(found)} rule headings, Rule {found[0]} to Rule {found[-1]}). -->

{srcp(1868, '[Current] Arkansas Rules of Professional Conduct', cur, 'The text nonetheless includes the amendments adopted by the per curiam of December 11, 2025 (2025 Ark. 221): Preamble paragraph [22] and the Rule 5.3 heading and text as amended were compared against that per curiam on ' + RET + '. ')}

The source PDF has no table of contents, so completeness was checked by the run of rule numbers: {('the only break in the sequence is ' + ', '.join(gaps) + ' (no Rule 2.2 heading appears in the source)') if gaps else 'no break in the sequence'}. Each rule is followed by its Comment and, where the source prints one, a "HISTORY" note.

---

""" + '\n'.join(o).strip('\n') + '\n')

# ---------- disciplinary-procedure.md
L, cur = load(1883)
t, f = seq_mark(L, r'^SECTION (\d+)\.', 'Section')
print('procedures sections', len(f))
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Procedures of the Arkansas Supreme Court Regulating Professional Conduct of Attorneys at Law

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(f)} sections, Section {f[0]} to Section {f[-1]}). -->

{srcp(1883, 'Procedures of the Arkansas Supreme Court Regulating Professional Conduct of Attorneys at Law', cur)}

The Procedures cover the Supreme Court Committee on Professional Conduct and its panels, the Office of Professional Conduct, confidentiality, complaint procedure, hearings, disbarment proceedings, reciprocal discipline, interim suspension, sanctions and the factors considered in imposing them, surrender of license, duties of sanctioned attorneys, reinstatement and readmission, and trust account overdraft notification (Section 28).

---

""" + t)

# ---------- admission-discipline.md
parts, notes = [], []
L, cur = load(1887); t, f = seq_mark(L, r'^(?:Rule|RULE) ([IVX]+)\.? ', 'Rule', ROMAN); print('admission rules', len(f), f[-1])
parts.append(f'# Part 1: Rules Governing Admission to the Bar\n\n{srcp(1887, "Rules Governing Admission to the Bar", cur, "The document itself is headed CURRENT THROUGH JUNE 11, 2026. ")}\n\n{t}'); notes.append(f'Rules Governing Admission to the Bar ({len(f)} rules, Rule {f[0]} to Rule {f[-1]}; site date {cur})')
L, cur = load(1888); t, f = seq_mark(L, r'^Rule (\d+)\. ', 'MCLE Rule'); print('mcle rules', len(f))
parts.append(f'# Part 2: Rules for Minimum Continuing Legal Education\n\n{srcp(1888, "Rules for Minimum Continuing Legal Education", cur, "The court list of amendments shows a proposal of October 16, 2025 (2025 Ark. 160) to amend Rules 3 and 5, with a comment period ending December 31, 2025; whether it was adopted was not checked. ")}\n\n{t}'); notes.append(f'Rules for Minimum Continuing Legal Education ({len(f)} rules; site date {cur})')
L, cur = load(1881); t, f = seq_mark(L, r'^\((\d+)\) [A-Z]', 'UPL Committee Rule, paragraph'); print('upl paragraphs', len(f))
parts.append(f'# Part 3: Rules of Court Creating Committee on the Unauthorized Practice of Law\n\n{srcp(1881, "Rules of Court Creating Committee on the Unauthorized Practice of Law", cur)}\n\n{t}'); notes.append(f'Rules of Court Creating Committee on the Unauthorized Practice of Law ({len(f)} numbered paragraphs; site date {cur})')
L, cur = load(1873); t, f = seq_mark(L, r'^Rule (\d+)\. ', 'Client Security Fund Rule'); print('csf rules', len(f))
parts.append(f'# Part 4: Rules of the Client Security Fund Committee\n\n{srcp(1873, "Rules of the Client Security Fund Committee", cur)}\n\n{t}'); notes.append(f'Rules of the Client Security Fund Committee ({len(f)} rules; site date {cur})')
open(f'{out}/admission-discipline.md', 'w').write(f"""# Arkansas Admission, Continuing Legal Education, Unauthorized Practice and Client Security Fund Rules

<!-- MATERIALS STATUS ({RET}): ON FILE in full: {'; '.join(notes)}. NOT ON FILE: Regulations of the Arkansas Continuing Legal Education Board; Rules of the Arkansas Judges and Lawyer Assistance Program; administrative orders. -->

Four rule sets from the Arkansas Judiciary's Court Rules collection, {SITE}, each with its own Source paragraph below. Practice by comity and pro hac vice appearance are in Rule XIV of the admission rules.

**Not on file:** the Regulations of the Arkansas Continuing Legal Education Board, the Rules of the Arkansas Judges and Lawyer Assistance Program (JLAP), the Arkansas Supreme Court's administrative orders (including Administrative Order No. 25, which Preamble paragraph [22] of the conduct rules mentions), the Arkansas Code, and case law. The rule sets are listed at {SITE}; administrative orders at https://opinions.arcourts.gov/ark/ao/en/nav_date.do .

---

""" + '\n---\n\n'.join(parts))

# ---------- opinions (pointer)
open(f'{out}/opinions-index.md', 'w').write(f"""# Arkansas Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

See `advisory-leads.md` for the December 16 follow-up with three verified links. The historical search below predates that discovery. Association texts remain external.

**What was checked on {RET}.**

- The Arkansas Judiciary's Office of Professional Conduct page, https://arcourts.gov/professional-conduct , links the conduct rules, the Procedures, and attorney-disciplinary decisions (https://arcourts.gov/professional-conduct/opinions). Those are decisions in disciplinary cases, not advisory opinions; none are bundled. No advisory-opinion collection for lawyers was found on the court site.
- The Arkansas Bar Association's site, https://www.arkbar.com/ : its home page and its member-benefits page do not link a public collection of ethics opinions. The site carries the notice "© 2025 Arkansas Bar Association. All rights reserved." and a privacy policy; no terms of use were found. The Association is a bar association, not a court body or state agency. Whether it issues ethics opinions, under what name, and who may read them was **not confirmed in this build**.

With no public official list and an all-rights-reserved notice on the bar's site, no Bar text was bundled. Do not state the number, date or holding of any Arkansas ethics opinion from memory. Tell the user an opinion may exist and where it would have to be obtained.

## Public authority supplement

Historical Attorney General advice on a lawyer-legislator’s financial interest, adopted by the Ethics Commission. See [selected texts](opinions-full.md) and the [scope and source record](../BUILD-NOTES.md). For votes affecting a firm client, distinguish disclosure from abstention and check loyalty and confidentiality separately.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Arkansas Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any Arkansas ethics opinion from memory.
""")

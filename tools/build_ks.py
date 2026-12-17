"""Build Kansas reference files from the Kansas Supreme Court's annual rule book PDF.
Usage: python3 -I tools/build_ks.py <src dir> <out references dir>
<src dir> holds rulebook2026.pdf (see BUILD-NOTES)."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
URL = 'https://www.kscourts.gov/KSCourts/media/KsCourts/Rules/2026-RuleBook.pdf'

raw = subprocess.run(['pdftotext', '-layout', f'{src}/rulebook2026.pdf', '-'], capture_output=True, text=True).stdout
assert '2026 Edition' in raw and 'amendments through January 1, 2026' in re.sub(r'\s+', ' ', raw.replace('-\n', ''))
# drop each page's running header (first line) and the bracketed page number some pages carry at the foot
pages = []
for pg in raw.split('\f'):
    ls = pg.split('\n')
    nz = [i for i, l in enumerate(ls) if l.strip()]
    if nz:
        f, la = nz[0], nz[-1]
        if re.match(r'^\s*\d{1,3}\s+RULES ADOPTED BY THE SUPREME COURT\s*$', ls[f]) or re.match(r'^\s*[A-Z][A-Z ,]+\s{3,}\d{1,3}\s*$', ls[f]): ls[f] = ''
        if re.match(r'^\s*\(\d{1,3}\)\s*$', ls[la]): ls[la] = ''
    pages.append('\n'.join(ls))
L = '\n'.join(pages).split('\n')

def last(pat, lo=0):
    hit = [i for i in range(lo, len(L)) if re.match(pat, L[i])]
    assert hit, pat
    return hit[-1]
def first(pat, lo):
    for i in range(lo, len(L)):
        if re.match(pat, L[i]): return i
    raise SystemExit('not found: ' + pat)

iDisc = last(r'^\s*RULES RELATING TO DISCIPLINE OF ATTORNEYS\s*$')
i240 = first(r'^\s+Rule 240\s*$', iDisc); i241 = first(r'^\s+Rule 241\s*$', i240)
iRep = first(r'^\s*RULES RELATING TO THE STATE BOARD OF\s*$', i241)
iAdm = last(r'^\s*RULES RELATING TO ADMISSION OF ATTORNEYS\s*$')
iCle = first(r'^\s*RULES RELATING TO CONTINUING LEGAL\s*$', iAdm)
iEnd = first(r'^\s*RULES RELATING TO DISPUTE RESOLUTION\s*$', iCle)
tocEnd = first(r'^\s*PREFATORY RULE\s*$', 0)
TOC = L[:tocEnd]
t0 = next(i for i, l in enumerate(TOC) if re.match(r'^\s*RULES RELATING TO DISCIPLINE OF ATTORNEYS\s*$', l))
t1 = next(i for i, l in enumerate(TOC) if re.match(r'^\s*RULES RELATING TO THE STATE BOARD OF', l))
t2 = next(i for i, l in enumerate(TOC) if re.match(r'^\s*RULES RELATING TO ADMISSION OF ATTORNEYS\s*$', l))
t3 = next(i for i, l in enumerate(TOC) if re.match(r'^\s*RULES RELATING TO DISPUTE RESOLUTION\s*$', l))
toc_rules = [m.group(1) for l in TOC[t0:t1] + TOC[t2:t3] for m in [re.match(r'^\s*(\d{3}[A-Z]?)\s{2,}\S', l)] if m]
toc_krpc = [m.group(1) for l in TOC[t0:t1] for m in [re.match(r'^\s+(\d\.\d+)\s{2,}\S', l)] if m]

def mark(seg):
    o, found = [], []
    for l in seg:
        m = re.match(r'^\s+Rule (\d{3}[A-Z]?)\s*$', l)
        if m and m.group(1) not in found:
            found.append(m.group(1)); o += ['', f'## Rule {m.group(1)}', '']
        elif re.match(r'^\s*INTERNAL OPERATING RULES OF THE KANSAS BOARD\s*$', l):
            o += ['', '## Internal Operating Rules of the Kansas Board for Discipline of Attorneys', '']
        o.append(l)
    return clean_pdftext('\n'.join(o)), found
def mark_krpc(seg):
    o, found = [], []
    for l in seg:
        m = re.match(r'^\s*RULE (\d\.\d+) [A-Z]', l)
        if m and m.group(1) not in found:
            found.append(m.group(1)); o += ['', f'## KRPC {m.group(1)}', '']
        elif re.match(r'^\s*PREAMBLE: A LAWYER.S RESPONSIBILITIES\s*$', l): o += ['', '## Preamble', '']
        elif re.match(r'^\s*SCOPE\s*$', l) and 'Scope' not in found: found.append('Scope'); o += ['', '## Scope', '']
        o.append(l)
    return clean_pdftext('\n'.join(o)), [f for f in found if f != 'Scope']

SRC = (f"**Source:** Kansas Supreme Court, \"Reports of Rules Adopted by the Supreme Court of the State of Kansas\", 2026 Edition (Official Reporter), {URL}, retrieved {RET} by direct download. "
       "The title page states: \"Rules include historical notes, supplemental Supreme Court orders and guidelines, and amendments through January 1, 2026.\" "
       "Text extracted with `pdftotext -layout`; the running header on each page and page numbers removed; `##` markers added. Nothing reworded. "
       "Words the book hyphenates at the end of a printed line are left as printed (for example \"representa-\" / \"tive\"), so search for a short distinctive phrase rather than a long one. "
       "The \"[History: ...]\" notes are the book's own. **Amendments made after January 1, 2026 are not reflected**; the court's rules pages at https://kscourts.gov/Rules-Orders/Rules refused scripted access on " + RET + ", so later orders were not checked.")

k, fk = mark_krpc(L[i240:i241])
print('KRPC headings', len(fk), 'contents', len(toc_krpc), 'contents not found', [x for x in toc_krpc if x not in fk], 'not in contents', [x for x in fk if x not in toc_krpc])
open(f'{out}/rpc.md', 'w').write(f"""# Kansas Rules of Professional Conduct (Kansas Supreme Court Rule 240)

<!-- MATERIALS STATUS ({RET}): ON FILE in full, with comments ({len(fk)} rules), as printed in the 2026 rule book (amendments through January 1, 2026). -->

{SRC}

The Prefatory Rule to Rule 240 says the rules "may be referred to and cited as KRPC 1.1, etc." Section markers below use that form (`## KRPC 1.7`). Each rule is followed by its history note and Comment.

---

""" + k)

d, fd = mark(L[iDisc:i240])
want = [r for r in toc_rules if r.startswith('2') and r not in ('240', '241')]
print('discipline rule headings', len(fd), 'contents', len(want), 'contents not found', [x for x in want if x not in fd], 'not in contents', [x for x in fd if x not in want])
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Kansas Rules Relating to Discipline of Attorneys (Kansas Supreme Court Rules 200 to 239)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: {len(fd)} rule headings (Rules {fd[0]} to {fd[-1]}) and the Internal Operating Rules of the Kansas Board for Discipline of Attorneys, as printed in the 2026 rule book (amendments through January 1, 2026). -->

{SRC}

Rule 200 states that the Rules Relating to Discipline of Attorneys are numbered 200 through 240 and that the Kansas Rules of Professional Conduct are designated as Rule 240. Rule 240 is in `rpc.md`. Rule 241 (Lawyers' Fund for Client Protection) is in `admission-discipline.md`.

---

""" + d)

f241, f1 = mark(L[i241:iRep]); adm, f2 = mark(L[iAdm:iCle]); cle, f3 = mark(L[iCle:iEnd])
want = [r for r in toc_rules if r[0] in '78']
got = f2 + f3
print('241', f1, 'admission', len(f2), 'cle', len(f3), 'contents', len(want), 'contents not found', [x for x in want if x not in got], 'not in contents', [x for x in got if x not in want])
open(f'{out}/admission-discipline.md', 'w').write(f"""# Kansas Admission, Continuing Legal Education and Client Protection Fund Rules (Kansas Supreme Court Rules 700 to 726, 800 to 812, and 241)

<!-- MATERIALS STATUS ({RET}): ON FILE in full: Rules Relating to Admission of Attorneys ({len(f2)} rule headings, {f2[0]} to {f2[-1]}); Rules Relating to Continuing Legal Education ({len(f3)}, {f3[0]} to {f3[-1]}); Rule 241. As printed in the 2026 rule book (amendments through January 1, 2026). -->

{SRC}

Part 1 is the Rules Relating to Admission of Attorneys. Part 2 is the Rules Relating to Continuing Legal Education. Part 3 is Rule 241, the Rule Relating to the Lawyers' Fund for Client Protection. Attorney registration is Rule 206, in `disciplinary-procedure.md`.

**Not on file:** the rest of the rule book (appellate, eCourt and district court rules, including any rule there on out-of-state attorneys appearing in a Kansas court), Kansas statutes, and case law.

---

# Part 1: Rules Relating to Admission of Attorneys

{adm}
---

# Part 2: Rules Relating to Continuing Legal Education

{cle}
---

# Part 3: Rule 241, Lawyers' Fund for Client Protection

{f241}""")

open(f'{out}/opinions-index.md', 'w').write("""# Kansas legal ethics opinions

**Index only.** Two Kansas Bar Association (KBA) opinions located December 16, 2026 in the court’s succession planning handbook. Open the linked pages to read the opinions. Court hosting does not establish permission to redistribute the Bar’s texts.

| KBA opinion | Issue | What to check |
| --- | --- | --- |
| [92-5, 1992](https://kscourts.gov/KSCourts/media/KsCourts/Attorney%20Discipline/Succession-Planning-Handbook-Rev-04-2025.pdf#page=95) | Copying a client file | Establish who wants the copies, payment in full, discharge and any pending action. Compare the historical rule with current KRPC 1.16(d). |
| [15-01, September 28, 2015](https://kscourts.gov/KSCourts/media/KsCourts/Attorney%20Discipline/Succession-Planning-Handbook-Rev-04-2025.pdf#page=99) | Retaining and destroying files | Identify original property, continuing needs and duties of confidentiality. Read KRPC 1.15 and 1.6 before choosing a retention period for the particular file. |

Treat the opinions as advisory. Check for later amendments or withdrawals with the [Kansas Bar Association](https://www.ksbar.org/). Distinguish the separate ABA opinion in the handbook from Kansas advice.

## Public authority supplement

Two historical local-government opinions on law-firm interests. The portal dates differ from the letters. See [selected texts](opinions-full.md) and the [scope and source record](../BUILD-NOTES.md). Identify the actual contracting party and the public role. Check professional conflict rules separately from participation and reporting.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Kansas Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any Kansas ethics opinion from memory.
""")

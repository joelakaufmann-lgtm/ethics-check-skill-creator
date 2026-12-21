import re, sys, os, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
SRC = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
t = subprocess.check_output(['pdftotext', '-layout', f'{SRC}/il_rules_full.pdf', '-'], encoding='utf-8').replace('\f', '\n').split('\n')
if not any(line.strip() == 'Current December 16, 2026' for line in t[:40]):
    raise ValueError('Check the December 16 Supreme Court Rules edition before rebuilding Illinois')
def find(pat, start=0):
    return next(i for i in range(start, len(t)) if re.match(pat, t[i]))
a7 = find(r'^\s*Article VII\. Rules on Admission'); a8 = find(r'^\s*Article VIII\. Illinois Rules of Professional Conduct'); a9 = find(r'^\s*Article IX\.')
pB = find(r'^\s*Part B\. Registration and Discipline', a7); pC = find(r'^\s*Part C\. Minimum Continuing', a7)
def seg(a, b, rule_pat, fmt):
    out = []; k = 0
    for l in t[a:b]:
        if re.fullmatch(r'\s*-\d+-\s*', l): continue
        m = re.match(rule_pat, l)
        if m: out += ['', fmt.format(m.group(1)), '']; k += 1
        out.append(l)
    return clean_pdftext('\n'.join(out)), k
PDF = "https://ilcourtsaudio.blob.core.windows.net/antilles-resources/resources/7ae8a196-2a43-4484-9666-43098da60282/S_Ct_Rules_full.pdf"
SRCLINE = f"**Source:** Illinois Supreme Court Rules, official compilation digitally signed by the Reporter of Decisions, \"Current December 16, 2026\", linked from https://www.illinoiscourts.gov/rules/supreme-court-rules ({PDF}), retrieved 2026-12-20."
EXTR = "**Extraction:** embedded PDF text via `pdftotext -layout`. No OCR. Rule text, comments and amendment histories are verbatim; only page numbers and page breaks were removed, and `## Rule` markers were added above each rule heading."
b, k = seg(a8, a9, r'^RULE (\d\.\d+[A-Z]?):', '## Rule {}')
open(f'{OUT}/rpc.md', 'w').write(f"""# Illinois Rules of Professional Conduct of 2010 (Illinois Supreme Court Rules, Article VIII)

{SRCLINE}

{EXTR}

The Illinois Rules follow ABA Model Rule numbering with Illinois-specific text and comments. Quote the Illinois text; do not assume it matches the Model Rule.

---

""" + b); print('rpc markers', k)
b, k = seg(pB, pC, r'^Rule (7\d\d)\. ', '## Rule {}')
open(f'{OUT}/disciplinary-procedure.md', 'w').write(f"""# Illinois Registration and Discipline of Attorneys (Illinois Supreme Court Rules, Article VII, Part B)

{SRCLINE}

{EXTR}

**Not on file:** the Rules of the Attorney Registration and Disciplinary Commission (ARDC Commission Rules), which supplement these Supreme Court Rules for Inquiry, Hearing and Review Board practice. Official text: https://www.iardc.org/Files/Rules_of_the_ARDC.pdf (linked from https://www.iardc.org/Home/Rules). Not bundled because the ARDC Website Terms of Use prohibit copying site material without written consent. Do not quote them from memory.

---

""" + b); print('discipline markers', k)
b1, k1 = seg(a7, pB, r'^Rule (7\d\d)\. ', '## Rule {}')
b2, k2 = seg(pC, a8, r'^Rule (7\d\d)\. ', '## Rule {}')
open(f'{OUT}/admission-discipline.md', 'w').write(f"""# Illinois Admission, MCLE and Professionalism Rules (Illinois Supreme Court Rules, Article VII, Parts A, C and D)

{SRCLINE}

{EXTR}

## Where things are

| Subject | Location |
|---|---|
| Admission to the bar, admission on motion, pro hac vice (Rule 707), house counsel (Rule 716), other limited licenses | Part A, below |
| Registration, the ARDC, discipline, client protection, trust-account overdraft and related duties (Rules 751-799) | `disciplinary-procedure.md` |
| Minimum Continuing Legal Education (Rules 790-797) | Part C, below |
| Commission on Professionalism | Part D, below |
| Client trust accounts and IOLTA | Rule 1.15 and following in `rpc.md` |

---

""" + b1 + '\n\n---\n\n' + b2); print('admission markers', k1 + k2)

s = open(f'{SRC}/isba_years.html', errors='replace').read()
nums = sorted(set(re.findall(r'/ethics/opinions/([0-9A-Za-z\-]+)"', s)))
def key(n):
    m = re.match(r'(\d{2})-?(\d+)', n)
    if not m: return (9999, n)
    y = int(m.group(1)); return (1900 + y if y >= 60 else 2000 + y, int(m.group(2)))
nums.sort(key=key)
rows = '\n'.join(f"| {n} | https://www.isba.org/ethics/opinions/{n} |" for n in nums)
open(f'{OUT}/opinions-index.md', 'w').write(f"""# Illinois Ethics Opinions — Index (identifiers and links only)

**Issuing body:** Illinois State Bar Association (ISBA) Standing Committee on Professional Conduct. ISBA is a voluntary bar association; its Professional Conduct Advisory Opinions are advisory and do not bind the Illinois Supreme Court or the ARDC.

**Materials status: opinion text, titles and subject tags are NOT bundled.** ISBA's website terms state that its materials are ISBA's copyrighted property and may not be reproduced, distributed, or used to create other publications or online services without ISBA's express written consent. This file therefore lists only each opinion's page identifier and address, as shown on ISBA's "Browse Ethics Opinions by Year" page on 2026-12-09 ({len(nums)} entries).

**How to use this file**

1. To find opinions on a subject or rule, use ISBA's own indexes: by subject https://www.isba.org/ethics/subjects, by rule https://www.isba.org/ethics/irpc, by year https://www.isba.org/ethics/years.
2. Before citing or characterizing any opinion, open its official page and read it in full. Never describe an ISBA opinion from memory.
3. Recent identifiers are the two-digit year followed by a two-digit sequence (for example `2501` is the first opinion of 2025, cited in the form "ISBA Op. 25-01"). Older opinions carry plain three-digit numbers. Confirm the citation form on the opinion itself.
4. The current Rules took effect January 1, 2010 (see the adoption notes in `rpc.md`). Opinions issued before then apply earlier rules or the earlier Code. Map them to the current 2010 Rules, and check the opinion's page for any note that it was affirmed, modified or withdrawn.

| Identifier | Official page |
|---|---|
{rows}

## County board member representing an accused person

[Attorney General 92-009](https://illinoisattorneygeneral.gov/dA/eb4e801c06/1992%2092-009%20GOVERNMENTAL%20ETHICS%20AND%20CONFLICT%20OF%20INTEREST%20County%20Board%20Member%20Lawyer%20Representing%20Criminal%20Defendant.pdf) · For county board members serving as defense counsel, compare page 8 with ISBA Opinion 91-4. The Attorney General questioned the assumption that the county is an adverse party. Identify actual parties and current material limitations under Rule 1.7. Both texts remain external. Check the affected decision maker, control over prosecution expenses, client consent and whether the lawyer could exercise independent judgment. Review the current rule before drawing an analogy.

## Cook County employee volunteering legal services

[Cook County Board of Ethics 13 A 0006](opinions-full.md) addresses the local ordinance only. Check whether compensation, court appearances or work after custody change the facts. Verify separate professional duties under the current Illinois rules.
""")
open(f'{OUT}/opinions-full.md', 'w').write("""# Illinois Ethics Opinions — Full Text

<!-- MATERIALS STATUS (skill build, 2026-12-09): NOT BUNDLED. -->

**No opinion text is bundled with this skill.** ISBA's website terms prohibit reproducing or redistributing its materials without express written permission, so this library does not reproduce the opinions.

Retrieve the full text of any opinion from its official page (addresses are in `opinions-index.md`) before citing it. Do not quote or paraphrase an ISBA opinion from memory.

If ISBA grants permission to redistribute, add each opinion here as a `## ISBA Op. YY-NN` section and add title, topic and rule columns to `opinions-index.md`.
""")
print('opinions indexed', len(nums), nums[:4], nums[-4:])
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(f'{OUT}/{f}'))

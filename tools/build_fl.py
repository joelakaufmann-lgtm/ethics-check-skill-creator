import re, sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
SRC = sys.argv[1]; OUT = sys.argv[2]; PROBE = sys.argv[3]
os.makedirs(OUT, exist_ok=True)
URL = {1:"2026/11/2027_04-OCT-Chapter-1-RRTFB.pdf",3:"2026/10/2027_04-OCT-Chapter-3-RRTFB-1.pdf",4:"2026/11/2027_04-OCT-Chapter-4-RRTFB.pdf",5:"2026/10/2027_04-OCT-Chapter-5-RRTFB-1.pdf",10:"2026/10/2027_04-OCT-Chapter-10-RRTFB-1.pdf",14:"2026/10/2027_04-OCT-Chapter-14-RRTFB-1.pdf",15:"2026/10/2027_04-OCT-Chapter-15-RRTFB-1.pdf",17:"2026/10/2027_04-OCT-Chapter-17-RRTFB-1.pdf"}
NAME = {1:"General",3:"Rules of Discipline",4:"Rules of Professional Conduct",5:"Rules Regulating Trust Accounts",10:"Rules Governing the Investigation and Prosecution of the Unlicensed Practice of Law",14:"Grievance Mediation and Fee Arbitration",15:"Review of Lawyer Advertisements and Solicitations",17:"Authorized House Counsel Rule"}
def chapter(n):
    t = open(f'{SRC}/ch{n}.txt').read().replace('\f', '\n').split('\n')
    out = []; marks = 0
    for l in t:
        if re.fullmatch(r'\s*RRTFB \w+ \d{1,2}, \d{4}\s*', l) or re.fullmatch(r'\s*Page \d+\s*', l):
            continue
        m = re.match(r'^\s*RULE (\d+-\d+\.\d+)\b', l)
        if m:
            out += ['', f'## Rule {m.group(1)}', '']; marks += 1
        out.append(l)
    return clean_pdftext('\n'.join(out)), marks
def src(n):
    return f"**Source:** The Florida Bar, Rules Regulating The Florida Bar, Chapter {n} ({NAME[n]}), edition dated October 22, 2026, https://www-media.floridabar.org/uploads/{URL[n]}, retrieved 2026-12-09."
EXTR = "**Extraction:** embedded PDF text via `pdftotext -layout`. No OCR. Rule and comment text is verbatim; page headers, footers and page numbers were removed, and `## Rule` markers were added above each rule heading."
b, k = chapter(4)
open(f'{OUT}/rpc.md','w').write(f"""# Florida Rules of Professional Conduct (Rules Regulating The Florida Bar, Chapter 4)

{src(4)}

{EXTR}

**Citation form:** Florida keeps the chapter prefix: `Rule 4-1.7`, never `Rule 1.7`. The Rules Regulating The Florida Bar are adopted by the Supreme Court of Florida. Confirm current text at https://www.floridabar.org/rules/rrtfb/ for anything that matters.

---

""" + b)
print('rpc.md markers', k)
b, k = chapter(3)
open(f'{OUT}/disciplinary-procedure.md','w').write(f"""# Florida Rules of Discipline (Rules Regulating The Florida Bar, Chapter 3)

{src(3)}

{EXTR}

Florida's Standards for Imposing Lawyer Sanctions are a separate publication and their text is **not bundled**. The document states that the Board of Governors of The Florida Bar adopted them as an amended version of the ABA Standards, and the Bar's site restricts copying, so only a locator is given here. Official page: https://www.floridabar.org/rules/sanctions/ (the PDF linked there on 2026-12-09 is dated May 15, 2025). Section headings, to help find the right standard: 1.1 STANDARDS FOR IMPOSING LAWYER SANCTIONS; 1.2 DEFINITIONS; 1.3 PURPOSE AND NATURE OF SANCTIONS; 2.1 SCOPE; 2.2 DISBARMENT, DISCIPLINARY REVOCATION, AND DISCIPLINARY RESIGNATION; 2.3 SUSPENSION; 2.4 EMERGENCY SUSPENSION; 2.5 PUBLIC REPRIMAND; 2.6 ADMONISHMENT; 2.7 PROBATION; 2.8 OTHER SANCTIONS AND REMEDIES; 2.9 RECIPROCAL DISCIPLINE; 3.1 GENERALLY; 3.2 AGGRAVATION; 3.3 MITIGATION; 3.4 FACTORS WHICH ARE NEITHER AGGRAVATING NOR MITIGATING; 4.1 FAILURE TO PRESERVE THE CLIENT’S PROPERTY; 4.2 FAILURE TO PRESERVE THE CLIENT’S CONFIDENCES; 4.3 FAILURE TO AVOID CONFLICTS OF INTEREST; 4.4 LACK OF DILIGENCE; 4.5 LACK OF COMPETENCE; 4.6 LACK OF CANDOR; 5.1 FAILURE TO MAINTAIN PERSONAL INTEGRITY; 5.2 FAILURE TO MAINTAIN THE PUBLIC TRUST; 6.1 FALSE STATEMENTS, FRAUD, AND MISREPRESENTATION; 6.2 ABUSE OF THE LEGAL PROCESS; 6.3 IMPROPER COMMUNICATIONS WITH INDIVIDUALS IN THE LEGAL SYSTEM; 7.1 DECEPTIVE CONDUCT OR STATEMENTS AND UNREASONABLE OR IMPROPER FEES; 8.1 VIOLATION OF COURT ORDER OR ENGAGING IN SUBSEQUENT SAME OR SIMILAR MISCONDUCT; 9.1 DEFINITIONS; 9.2 COMMUNICATIONS ABOUT A LAWYER’S SERVICES; 9.3 DIRECT MAIL COMMUNICATIONS; 9.4 SOLICITATION VIOLATIONS; 9.5 FORFEITURE OF FEES; 9.6 MITIGATION AND AGGRAVATION. Read the standard on the official page before citing it; do not state its content from memory.

---

""" + b)
print('disciplinary-procedure.md markers', k)
parts = [f"""# Florida Bar Membership, Trust Accounts, UPL, Fee Arbitration, Advertising Review, House Counsel

Selected chapters of the Rules Regulating The Florida Bar, edition dated October 22, 2026.

## Materials status

| Material | Status |
|---|---|
| Chapter 1 (General: membership, good standing, MCLE-related provisions) | **On file below.** |
| Chapter 5 (Rules Regulating Trust Accounts, including IOTA) | **On file below.** |
| Chapter 10 (Unlicensed Practice of Law) | **On file below.** |
| Chapter 14 (Grievance Mediation and Fee Arbitration) | **On file below.** |
| Chapter 15 (Review of Lawyer Advertisements and Solicitations) | **On file below.** |
| Chapter 17 (Authorized House Counsel Rule) | **On file below.** |
| Chapters 2, 6-9, 11-13, 16, 18-21 (bylaws, certification, clients' security fund, referral services, legal services plans, and others) | **Not on file.** https://www.floridabar.org/rules/rrtfb/ |
| Rules of the Supreme Court Relating to Admissions to the Bar (Florida Board of Bar Examiners) | [October 2026 compilation and December transition](court-admission.md) |
| Pro hac vice (Fla. R. Gen. Prac. & Jud. Admin. 2.510) | **Not on file.** |

Florida calls its program **IOTA** (Interest on Trust Accounts). Trust-account duties are split between Rule 4-1.15 (in `rpc.md`) and Chapter 5 (below); read both.

Do not quote any material marked "Not on file" from memory.

{EXTR}
"""]
for n in [1, 5, 10, 14, 15, 17]:
    b, k = chapter(n)
    parts.append(f"\n---\n\n# Chapter {n}. {NAME[n]}\n\n{src(n)}\n\n" + b)
    print('chapter', n, 'markers', k)
open(f'{OUT}/admission-discipline.md','w').write(''.join(parts))

# ---------- opinions: numbers and links only ----------
s = open(f'{PROBE}/fl_ops.out', errors='replace').read()
rows = []; seen = set()
for m in re.finditer(r'<a[^>]+href="(https://www\.floridabar\.org/etopinions/[^"]+)"[^>]*>(.*?)</a>', s, re.S):
    label = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(2))).strip())
    if m.group(1) in seen or not label: continue
    seen.add(m.group(1)); rows.append((label, m.group(1)))
def year(label):
    m = re.search(r'(\d{2})-', label)
    if not m: return ''
    y = int(m.group(1)); return str(1900 + y if y >= 50 else 2000 + y)
lines = [f"| {l} | {year(l)} | {u} |" for l, u in rows]
open(f'{OUT}/opinions-index.md','w').write(f"""# Florida Ethics Opinions — Index (numbers and links only)

**Issuing body:** The Florida Bar Professional Ethics Committee (and, for some opinions, the Board of Governors). Opinions are advisory only.

**Professional Ethics Committee and Board series: links only.** For the separate court-approved Standing Committee on Unlicensed Practice of Law texts see [court advisories](court-advisories.md). The Florida Bar's website states that its content may not be copied or redistributed without the Bar's permission, except as copyright law allows. This index therefore lists only each opinion's number and the address of its official page, taken from the Bar's "Ethics Opinions by Number" list (https://www.floridabar.org/ethics/etopinions/) on 2026-12-09. It contains {len(rows)} entries.

**How to use this file**

1. There are no topic tags here, because none were taken from the Bar's site. To find opinions on a subject, use the Bar's own subject index and search at https://www.floridabar.org/ethics/etopinions/.
2. Before citing or characterizing any opinion, open its official page and read it in full. Never describe a Florida ethics opinion from memory.
3. Opinions are numbered `YY-N` (year, then sequence). Older opinions apply the former Code of Professional Responsibility or earlier Canons rather than the current rules; check each opinion's date and map it to the current Chapter 4 rule before relying on it. Labels ending in "rec", "rev", "sup" or "reconsideration" are the Bar's own labels for reconsidered, revised or supplemented opinions.
4. Check each opinion's page for withdrawal or modification notes.

| Opinion | Year (from number) | Official page |
|---|---|---|
""" + '\n'.join(lines) + '\n')
open(f'{OUT}/opinions-full.md','w').write(f"""# Florida Ethics Opinions — Full Text

<!-- MATERIALS STATUS (skill build, 2026-12-09): NOT BUNDLED. -->

**Professional Ethics Committee and Board of Governors series only.** The three separate [court-approved UPL advisory opinions](court-advisories.md) are in a different series. The Florida Bar's website terms restrict copying and redistribution of its content without permission, so this library does not reproduce the opinions.

Retrieve the full text of any opinion from its official page (addresses are in `opinions-index.md`) before citing it. Do not quote or paraphrase a Florida ethics opinion from memory.

If The Florida Bar grants permission to redistribute, or you are building a private copy for your own use under your own copyright analysis, add each opinion here as a `## Opinion YY-N` section and add topic and rule columns to `opinions-index.md`.
""")
print('opinions indexed', len(rows))
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(f'{OUT}/{f}'))

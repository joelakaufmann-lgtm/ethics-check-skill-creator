"""Build South Dakota reference files.
Usage: python3 -I tools/build_sd.py <src dir> <out references dir>
<src dir> holds api_16-16.json, api_16-17.json, api_16-18.json, api_16-18-A.json, api_16-19.json:
the South Dakota Legislature's own JSON for each chapter (see BUILD-NOTES)."""
import re, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
API = 'https://sdlegislature.gov/api/Statutes/Statute/'
def load(n):
    d = json.load(open(f'{src}/api_{n}.json'))
    return d, html_to_text(re.sub(r'(?is)<head>.*?</head>', '', d['Html']))

# ---------- rpc.md: Appendix to Chapter 16-18
d, a = load('16-18-A')
assert d['Type'] == 'Appendix' and d['CatchLine'] == 'SOUTH DAKOTA RULES OF PROFESSIONAL CONDUCT'
_, ch18 = load('16-18')
# The appendix record repeats the chapter's sections and then the appendix again; keep the first copy only.
cut = a.index('\n16-18-1. ')
app = a[:cut].strip()
tail = ch18[ch18.index('APPENDIX TO CHAPTER 16-18'):].strip()
assert app == tail, 'appendix record and chapter record disagree'
assert a.count(app) == 2
lines = app.split('\n')
toc = [m.group(1) for l in lines for m in [re.match(r'^(\d\.\d+)\. \S', l)] if m]
o, found = [], []
for l in lines:
    m = re.match(r'^Rule (\d\.\d+)\.\s*\S', l)
    if m and m.group(1) not in found and len(l) < 160:
        o += [f'## Rule {m.group(1)}', '']; found.append(m.group(1))
    elif l.strip() == "PREAMBLE: A LAWYER'S RESPONSIBILITIES": o += ['## Preamble', '']
    elif l.strip() == 'SCOPE': o += ['## Scope', '']
    o.append(l)
print('rpc rules', len(found), 'toc', len(toc), 'toc not found', sorted(set(toc) - set(found)), 'extra', sorted(set(found) - set(toc)))
srcs = re.findall(r'eff\. ([A-Z][a-z]+\.? \d+, \d{4})', app)
open(f'{out}/rpc.md', 'w').write(f"""# South Dakota Rules of Professional Conduct (Appendix to SDCL Chapter 16-18)

<!-- MATERIALS STATUS ({RET}): ON FILE in full as the Legislature publishes it ({len(found)} rule headings, Preamble and Scope). The published appendix prints no comments. -->

**Source:** South Dakota Legislature, Codified Laws, "APPENDIX TO CHAPTER 16-18, SOUTH DAKOTA RULES OF PROFESSIONAL CONDUCT", https://sdlegislature.gov/Statutes/16-18-A (text taken from the site's own data address {API}16-18-A), retrieved {RET} by direct download. The State Bar of South Dakota's site links to this publication for the rules. The page prints no edition date; the "Source:" notes printed under individual rules give each rule's history. HTML converted to text; the copy of the chapter that the record repeats after the appendix was dropped (the appendix text was checked to be identical in the chapter record); `##` markers added. Nothing reworded.

The rule text is printed as "Rule 1.1." and so on inside the appendix to chapter 16-18 of the South Dakota Codified Laws; keep that form. The Preamble and Scope refer to Comments, but this publication prints none.

---

""" + '\n'.join(o).strip() + '\n')

# ---------- chapter helper
def chapter(n, t):
    """Add a ## marker at each body section heading ("16-19-20. Catchline")."""
    o, got = [], []
    for l in t.split('\n'):
        m = re.match(rf'^({re.escape(n)}-[0-9]+(?:\.[0-9]+)?)\. \S', l)
        if m and m.group(1) not in got:
            o += [f'## SDCL {m.group(1)}', '']; got.append(m.group(1))
        o.append(l)
    return '\n'.join(o).strip(), got

# ---------- disciplinary-procedure.md: chapter 16-19 with its appendix
d19, t19 = load('16-19')
body19, got19 = chapter('16-19', t19)
has_app19 = 'RULES OF PROCEDURE OF THE DISCIPLINARY BOARD' in t19
print('16-19 sections', len(got19), 'appendix included', has_app19)
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# South Dakota Discipline of Attorneys (SDCL Chapter 16-19)

<!-- MATERIALS STATUS ({RET}): ON FILE in full as the Legislature publishes it ({len(got19)} section headings{', with the appendix "Rules of Procedure of the Disciplinary Board of the State Bar of South Dakota"' if has_app19 else ''}). -->

**Source:** South Dakota Legislature, Codified Laws, "CHAPTER 16-19, DISCIPLINE OF ATTORNEYS", https://sdlegislature.gov/Statutes/16-19 (text taken from the site's own data address {API}16-19), retrieved {RET} by direct download. The page prints no edition date; "Source:" notes under each section give its history. HTML converted to text; `## SDCL` markers added at section headings. Nothing reworded. The chapter's table of contents comes first; transferred and repealed section numbers appear as the Legislature prints them.

---

""" + body19 + '\n')

# ---------- admission-discipline.md: chapters 16-16, 16-17 and the sections of 16-18
parts, counts = [], {}
for n, title in [('16-16', 'ADMISSION OF ATTORNEYS TO PRACTICE'), ('16-17', 'THE STATE BAR')]:
    dd, tt = load(n)
    assert dd['CatchLine'] == title
    b, got = chapter(n, tt); counts[n] = len(got)
    parts.append(f'# PART: SDCL CHAPTER {n}, {title}\n\nSource address: https://sdlegislature.gov/Statutes/{n}\n\n' + b)
sec18 = ch18[:ch18.index('APPENDIX TO CHAPTER 16-18')]
b, got = chapter('16-18', sec18); counts['16-18'] = len(got)
parts.append('# PART: SDCL CHAPTER 16-18, POWERS AND DUTIES OF ATTORNEYS (sections only; the appendix is in rpc.md)\n\nSource address: https://sdlegislature.gov/Statutes/16-18\n\n' + b)
print('sections', counts, 'bar examiner regs in 16-16:', 'REGULATIONS OF THE BOARD OF BAR EXAMINERS' in parts[0])
open(f'{out}/admission-discipline.md', 'w').write(f"""# South Dakota Admission, State Bar and Attorney Duties (SDCL Chapters 16-16, 16-17 and 16-18)

<!-- MATERIALS STATUS ({RET}): ON FILE in full as the Legislature publishes them: chapter 16-16 ({counts['16-16']} section headings, with its appendix), chapter 16-17 ({counts['16-17']}), chapter 16-18 sections ({counts['16-18']}). -->

**Source:** South Dakota Legislature, Codified Laws, chapters 16-16, 16-17 and 16-18, https://sdlegislature.gov/Statutes/16-16 , https://sdlegislature.gov/Statutes/16-17 , https://sdlegislature.gov/Statutes/16-18 (text taken from the site's own data addresses under {API}), retrieved {RET} by direct download. The pages print no edition date; "Source:" notes under each section give its history. HTML converted to text; `## SDCL` markers added at section headings and a `# PART` line before each chapter. Nothing reworded. Each chapter's table of contents comes first. Trust-account record sections are in chapter 16-18. Discipline is in `disciplinary-procedure.md`.

---

""" + '\n\n---\n\n'.join(parts) + '\n')

# ---------- opinions: pointer only
open(f'{out}/opinions-index.md', 'w').write(f"""# South Dakota Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The State Bar of South Dakota publishes ethics opinions at https://www.statebarofsouthdakota.com/ethics-opinions/ . On {RET} that page listed opinions by year and number in the form "2025-01", each with the rules it concerns; some entries link to a members' resource area.

**Why they are not bundled.** The opinions are written by the State Bar, not a court. The State Bar's Terms of Service (https://www.statebarofsouthdakota.com/terms-conditions/, read {RET}) say a user agrees "not to modify, rent, lease, loan, sell, distribute or create derivative works based on the Service", and not to access the Service "by any means other than through the interface that is provided", and the site carries the notice "All Rights Reserved". No opinion page was downloaded.

Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and where to look.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# South Dakota Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

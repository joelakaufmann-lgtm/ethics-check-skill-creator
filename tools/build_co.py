"""Build Colorado reference files.
Usage: python3 -I tools/build_co.py <src dir> <out references dir>
<src dir> holds (see BUILD-NOTES for addresses):
  crs2023-court-rules.pdf   Colorado Court Rules 2023, Colorado General Assembly, Office of Legislative Legal Services
  rc_YYYY_NN.pdf            Colorado Supreme Court rule-change orders adopted after that volume
  co_admission.pdf          Chapter 18 admission rules, Office of Attorney Regulation Counsel copy
The 2023 volume prints comments and annotations in two columns; `pdftotext -raw` reads them column by column.
Annotations (case notes and law-review lists) are left out; rule text, source notes, editor's notes and comments are kept."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext, norm
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
VOL = 'https://content.leg.colorado.gov/sites/default/files/images/olls/crs2023-court-rules.pdf'
LIST = 'https://www.coloradojudicial.gov/supreme-court/adopted-proposed-rule-changes'
def pdftext(p, mode='-layout'): return subprocess.run(['pdftotext', mode, p, '-'], capture_output=True, text=True).stdout

# ---------- the 2023 volume, in reading order, running heads removed
RUN = r'(?:Colorado Rules of Civil Procedure|Colorado Rules of Professional Conduct)'
HEAD = re.compile(r'^(?:\d{3,4} .{2,80} Rule [\dA-E.]+|Rule [\dA-E.]+ ' + RUN + r' \d{3,4}|\d{3,4}|\d{3,4} ' + RUN + '|' + RUN + r' \d{3,4}|\d{3,4} (?:Analysis by Rule|Scope|Preamble))$')
HEAD2 = re.compile(r'^\d{3,4} .{2,80} Rule [\dA-E.]+$')   # a long running title wraps onto a second line
vol = []
for pg in pdftext(f'{src}/crs2023-court-rules.pdf', '-raw').split('\f'):
    L = pg.rstrip('\n').split('\n')
    if L and HEAD.match(L[-1].strip()): L = L[:-1]
    elif len(L) > 1 and HEAD2.match(L[-2].strip()) and len(L[-1]) < 70: L = L[:-2]
    vol += [l.rstrip() for l in L]

def section(first_body_line, end_prefix, rule_re, parts_ok=True):
    """Cut one rule set out of the volume. Returns (front+analysis lines, body lines with markers, found numbers, toc numbers)."""
    i0 = vol.index(first_body_line)
    a = max(i for i in range(i0) if vol[i].strip() in ('ANALYSIS BY RULE', 'ANALYSIS BY SUBJECT') and i > i0 - 400)
    e = next(i for i in range(i0, len(vol)) if vol[i].startswith(end_prefix))
    f0 = next((i for i in range(a - 1, a - 40, -1) if vol[i].startswith('APPENDIX 1 TO CHAPTERS')), a)   # title page and editor's note
    toc_lines = vol[f0:i0]
    toc, title = [], {}
    for l in toc_lines:
        m = re.match(rule_re, l)
        if m and m.group(1) not in title:
            toc.append(m.group(1)); title[m.group(1)] = re.sub(r'[ .…]+\d*$', '', m.group(2))
    caps = [l.strip() for l in toc_lines if re.fullmatch(r"[A-Z][A-Z ,;:'’\-]{6,}", l.strip()) and 'ANALYSIS' not in l] if parts_ok else []
    parts = set(caps) | {a + ' ' + b for a, b in zip(caps, caps[1:])}     # a part name may wrap in the analysis
    o, found, skip = [], [], False
    for l in vol[i0:e]:
        m = re.match(rule_re, l)
        if m and m.group(1) in title and m.group(1) not in found and norm(m.group(2))[:12] == norm(title[m.group(1)])[:12]:
            skip = False; found.append(m.group(1)); o += ['', f'## Rule {m.group(1)}', '', l]
        elif l.strip() in parts:
            o += ['', l, '']; skip = True          # part heading; the law-review note under it is an annotation
        elif l.strip() == 'ANNOTATION': skip = True
        elif not skip: o.append(l)
    return toc_lines, o, found, toc

def comments_ok(body):
    """Comment paragraphs [1], [2], ... should rise by one inside each rule. Returns rules where they do not."""
    bad, cur, last, inc = [], None, 0, False
    for l in body:
        m = re.match(r'^## Rule (\S+)', l)
        if m: cur, last, inc = m.group(1), 0, False
        elif l.strip() == 'COMMENT': inc, last = True, 0
        elif inc:
            m = re.match(r'^\[(\d+)\w?\]', l)
            if m:
                n = int(m.group(1))
                if n not in (last, last + 1) and cur not in bad: bad.append(cur)
                last = n
    return bad

# ---------- rule-change orders: second half of each order is the clean text
def order(n, ok=r'\d(?:\.\d+[A-E]?)?'):
    t = clean_pdftext(pdftext(f'{src}/rc_{n[:4]}_{n[5:7]}.pdf'))
    L = t.split('\n')
    end = next(i for i, l in enumerate(L) if re.match(r'^\s*Amended and Adopted by the Court', l))
    adopted = re.sub(r'\s+', ' ', ' '.join(L[end:end + 3])).split('By the Court')[0].strip()
    keys = [(i, m.group(1)) for i, l in enumerate(L[:end]) for m in [re.match(r'^\s*Rule (\d+(?:\.\d+)?[A-E]?)\.? +[A-Z]', l)] if m and i > 3 and re.fullmatch(ok, m.group(1))]
    pre = [(i, 'P') for i, l in enumerate(L[:end]) if re.match(r'^\s*(?:PREAMBLE(?: AND SCOPE)?|Preamble)\s*$', l) and i > 3]
    keys = sorted(keys + pre)
    first = keys[0][1]
    again = [i for i, k in keys[1:] if k == first]
    half = again[len(again) // 2] if len(again) > 1 else again[0]   # a rule number recurs once in a plain order
    fix = lambda k: '1.0' if k == '1' else k     # Rule Change 2023(17) prints the Terminology rule as "Rule 1."
    nums = [fix(k) for i, k in keys if i >= half]
    redl = [fix(k) for i, k in keys if i < half]
    return dict(n=n, adopted=adopted, clean='\n'.join(L[half:end]).strip('\n'), nums=list(dict.fromkeys(nums)), balanced=(list(dict.fromkeys(redl)) == list(dict.fromkeys(nums))))

def orders_part(ns, what, ok=r'\d(?:\.\d+[A-E]?)?'):
    rows, blocks, touched = [], [], {}
    for n in ns:
        d = order(n, ok)
        print('order', n, 'rules', d['nums'], 'halves match', d['balanced'], '|', d['adopted'][:70])
        for k in d['nums']: touched.setdefault(k, []).append(n)
        rows.append(f"| Rule Change {n} | {', '.join('Preamble and Scope' if k == 'P' else k for k in d['nums'])} | {d['adopted']} |")
        blocks.append(f"## Rule Change {n}\n\n{d['adopted']}\n\nClean text from the order ({what}):\n\n{d['clean']}\n")
    return rows, blocks, touched

# ---------- rpc.md
RPC_RE = r'^Rule (\d\.\d+[A-E]?|9)\. ?(.*)$'
toc_lines, body, found, toc = section('PREAMBLE: A LAWYER’S RESPONSIBILITIES', 'INDEX TO APPENDIX 1', RPC_RE)
print('rpc rules', len(found), 'toc', len(toc), 'missing', [x for x in toc if x not in found], 'comment order doubtful', comments_ok(body))
RPC_ORDERS = ['2026(14)', '2026(02)', '2025(29)', '2025(19)', '2025(07)', '2024(18)', '2024(16)', '2024(06)', '2024(02)', '2023(17)']
rows, blocks, touched = orders_part(RPC_ORDERS, 'Colorado Rules of Professional Conduct')
body = [l + f"   [AMENDED AFTER THE 2023 VOLUME: see Rule Change {', '.join(touched[l[8:]])} in Part 1]" if l.startswith('## Rule ') and l[8:] in touched else l for l in body]
open(f'{out}/rpc.md', 'w').write(f"""# Colorado Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in two parts that must be read together: Part 1, ten Colorado Supreme Court rule-change orders adopted November 16, 2023 to September 10, 2026; Part 2, the rules and comments as printed in the 2023 official volume ({len(found)} rules). NOT a single consolidated current text. -->

**Source:** (Part 2) Colorado General Assembly, Office of Legislative Legal Services, "Colorado Court Rules 2023", Appendix 1 to Chapters 18 to 20 of the Colorado Rules of Civil Procedure, {VOL}, retrieved {RET}. Text extracted with `pdftotext -raw` (the volume prints comments in two columns); running heads and page numbers removed; print line breaks and end-of-line hyphens kept; `## Rule` markers added. **The volume's "ANNOTATION" blocks (case notes and law-review lists) and the law-review notes under part headings are left out.** Source notes, editor's notes and comments are kept. Nothing reworded. (Part 1) Colorado Supreme Court rule-change orders listed at {LIST}?status_rule_change=adopted, retrieved {RET}; each order prints a marked-up version and then a clean version, and only the clean version is reproduced, extracted with `pdftotext -layout`.

**How to read this file.** The court's current consolidated text is published by LexisNexis at an address that cannot be downloaded by script, so it is not bundled. For any rule, first check the table below. If the rule is listed, the Part 1 order text controls over Part 2 for the portions it prints; an order marks unchanged portions "[NO CHANGE]", and those remain as in Part 2 unless a later order changed them. Part 2 headings of affected rules carry an "AMENDED AFTER THE 2023 VOLUME" flag. Coverage of the join: the 2023 volume's own notes cite rule changes through Rule Change 2023(11) (adopted June 15, 2023); the adopted-orders list on the court's site begins at Rule Change 2023(12); every order on that list headed "Colorado Rules of Professional Conduct" (ten, from 2023(17) to 2026(14)) is in Part 1. The orders for the separate Colorado Licensed Legal Paraprofessional Rules of Professional Conduct are not on file.

| Order | Rules printed in the order | Adoption line |
|---|---|---|
{chr(10).join(rows)}

---

# Part 1: Rule-change orders after the 2023 volume (newest first)

""" + '\n'.join(blocks) + f"""
---

# Part 2: Colorado Rules of Professional Conduct as printed in Colorado Court Rules 2023

""" + '\n'.join(toc_lines) + '\n\n## Preamble and Scope\n\n' + re.sub(r'\n{4,}', '\n\n\n', '\n'.join(body)) + '\n')
RPC_N, RPC_TOUCHED = len(found), touched

# ---------- disciplinary-procedure.md: C.R.C.P. 241 to 244 from Chapter 20
D_RE = r'^(?:Rule|RULE) (24[1-4](?:\.\d+)?)\. ?(.*)$'
try:
    i0 = next(l for l in vol if re.match(r'^Rule 241\. ', l) and '...' not in l and vol.index(l) > 60000)
    toc_lines, body, found, toc = section(i0, 'Rule 250. Mandatory', D_RE, parts_ok=False)
    toc = [x for x in toc if re.match(r'24[1-4]', x)]
    print('discipline rules', len(found), 'toc', len(toc), 'missing', [x for x in toc if x not in found])
    D_ORDERS = ['2026(03)', '2025(27)', '2025(24)']
    rows, blocks, touched = orders_part(D_ORDERS, 'Chapter 20', r'24[1-4](?:\.\d+)?')
    body = [l + f"   [AMENDED AFTER THE 2023 VOLUME: see Rule Change {', '.join(touched[l[8:]])} in Part 1]" if l.startswith('## Rule ') and l[8:] in touched else l for l in body]
    open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Colorado Rules Governing Lawyer Discipline and Disability Proceedings (C.R.C.P. 241 to 244)

<!-- MATERIALS STATUS ({RET}): ON FILE in two parts that must be read together: Part 1, three rule-change orders adopted in 2025 and 2026; Part 2, C.R.C.P. 241 to 244 as printed in the 2023 official volume ({len(found)} rules). NOT a single consolidated current text. -->

**Source:** (Part 2) Colorado General Assembly, Office of Legislative Legal Services, "Colorado Court Rules 2023", Colorado Rules of Civil Procedure, Chapter 20, {VOL}, retrieved {RET}. Extracted with `pdftotext -raw`; running heads and page numbers removed; print line breaks and end-of-line hyphens kept; `## Rule` markers added. **"ANNOTATION" blocks are left out.** Nothing reworded. (Part 1) Colorado Supreme Court rule-change orders listed at {LIST}?status_rule_change=adopted, retrieved {RET}; clean version only, extracted with `pdftotext -layout`.

**How to read this file.** Same method as `rpc.md`: check the table first; Part 1 controls over Part 2 for what it prints. The Chapter 20 rules that follow C.R.C.P. 244 in the volume (C.R.C.P. 250 and later: continuing legal and judicial education, Attorneys' Fund for Client Protection, lawyer assistance programs) are **not on file**. Rule Change 2025(14) amended C.R.C.P. 255, which is not on file.

| Order | Rules printed in the order | Adoption line |
|---|---|---|
{chr(10).join(rows)}

---

# Part 1: Rule-change orders after the 2023 volume (newest first)

""" + '\n'.join(blocks) + "\n---\n\n# Part 2: C.R.C.P. 241 to 244 as printed in Colorado Court Rules 2023\n\n" + re.sub(r'\n{4,}', '\n\n\n', '\n'.join(body)) + '\n')
except StopIteration:
    print('discipline section not located')

# ---------- admission-discipline.md: Office of Attorney Regulation Counsel copy of Chapter 18
raw = pdftext(f'{src}/co_admission.pdf')
stamp = re.search(r'Updated through Rule Changes? [^\n]+', raw).group(0).strip()
t = clean_pdftext('\n'.join(l for l in raw.split('\n') if 'Updated through Rule Change' not in l and not re.search(r'Page\s*\|\s*\d+ of \d+', l)))
L = t.split('\n')
toc = list(dict.fromkeys(m.group(1) for l in L for m in [re.match(r'^\s*(?:Rule )?(20\d\.\d+)\s*[—–-].*\.{4,}', l)] if m))
o, found = [], []
for l in L:
    m = re.match(r'^\s*(?:RULE |Rule )?(20\d\.\d+)\s*[—–-]\s*[A-Z]{2}', l)
    if m and '....' not in l and m.group(1) in toc and m.group(1) not in found:
        found.append(m.group(1)); o += ['', f'## Rule {m.group(1)}', '']
    o.append(l)
print('admission rules', len(found), 'toc', len(toc), 'missing', [x for x in toc if x not in found], '|', stamp)
d = order('2026(15)', r'20\d\.\d+')
print('order 2026(15)', d['nums'], d['balanced'], d['adopted'])
open(f'{out}/admission-discipline.md', 'w').write(f"""# Colorado Rules Governing Admission to the Practice of Law (C.R.C.P. Chapter 18)

<!-- MATERIALS STATUS ({RET}): ON FILE: Chapter 18 as published by the Office of Attorney Regulation Counsel, updated through Rule Change 2026(04) ({len(found)} rules), plus Rule Change 2026(15) (Rule 203.6), which is later than that copy. -->

**Source:** Colorado Supreme Court Office of Attorney Regulation Counsel, "Chapter 18—Rules Governing Admission to the Practice of Law in Colorado", https://www.coloradolegalregulation.com/PDF/BLE/Colorado%20Rules%20of%20Admission%20March%202026.pdf, retrieved {RET}. Each page of the PDF is stamped "{stamp}" Text extracted with `pdftotext -layout`; the page stamp and page numbers removed; `## Rule` markers added. Nothing reworded. Rule Change 2026(15) is from the court's adopted-orders list, {LIST}?status_rule_change=adopted; clean version only.

**Later order.** {d['adopted']} It prints Rule {', '.join(d['nums'])} (supervised admission based on UBE score and qualifying service). Its clean text is in Part 1. **Part 2 has no Rule 203.6**: the Office of Attorney Regulation Counsel copy runs from Rule 203.5 to Rule 204.1, so Part 1 is the only text of that rule on file, and whether an earlier version existed was not confirmed in this build. No other admission order after 2026(04) appears on the court's list as of {RET}.

**Not on file:** Chapter 19 (unauthorized practice of law rules) and the Chapter 20 rules on continuing legal education, the Attorneys' Fund for Client Protection and lawyer assistance programs.

---

# Part 1: Rule Change 2026(15)

## Rule Change 2026(15)

{d['clean']}

---

# Part 2: Chapter 18 as updated through Rule Change 2026(04)

""" + '\n'.join(o))

# ---------- opinions: pointer files (Colorado Bar Association reserves reuse rights)
OP = 'https://www.cobar.org/ethicsopinions'
open(f'{out}/opinions-index.md', 'w').write(f"""# Colorado Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. Formal Ethics Opinions are issued by the Colorado Bar Association Ethics Committee and published by the Colorado Bar Association, a voluntary bar, at {OP} (page read {RET}). That page states that formal opinions "are issued for advisory purposes only and are not in any way binding on the Colorado Supreme Court, the Presiding Disciplinary Judge, the Attorney Regulation Committee, or the Office of Attorney Regulation Counsel and do not provide protection against disciplinary actions."

**Why they are not bundled.** The same page permits reproduction only by libraries, by legal practitioners "for their own use and the use of members and associates of the firm or office in which they practice", and for classroom teaching, and states: "All other copyright interests are expressly reserved". Redistribution in a skill is outside those permissions.

The page lists each opinion by number, subject and date and marks some as withdrawn or as carrying an addendum; check that status there. Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and where to look.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Colorado Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

NOT BUNDLED. The Colorado Bar Association reserves reuse rights in its Formal Ethics Opinions; see `opinions-index.md` for where they are published.
""")

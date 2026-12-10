"""Build Wisconsin reference files from the Supreme Court Rules (SCR) chapter PDFs.
Usage: python3 -I tools/build_wi.py <src dir> <out references dir>
<src dir> holds scr20a.pdf, scr20b.pdf, scr21.pdf, scr22.pdf, scr40.pdf, scr31.pdf, scr10.pdf, scr11.pdf,
scr12.pdf, scr13.pdf, scr23.pdf, each saved from the "Chapter" link on https://www.wicourts.gov/supreme/sc_rules.jsp
(see BUILD-NOTES)."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
PAGE = 'https://www.wicourts.gov/supreme/sc_rules.jsp'
DOC = 'https://www.wicourts.gov/sc/scrule/DisplayDocument.pdf?content=pdf&seqNo='
# chapter: (document number in the court's link, release date shown in the court's table, title in the court's table)
CH = {
    '20a': ('1121029', 'Jul 01, 2023', 'Chapter 20A - Rules of Professional Conduct for Attorneys (Preamble through 20:1.18)'),
    '20b': ('1121033', 'Jul 01, 2023', 'Chapter 20B - Rules of Professional Conduct for Attorneys (20:2.1 through 20:8.5)'),
    '21': ('1041506', 'Oct 30, 2025', 'Chapter 21 - Lawyer Regulation System'),
    '22': ('1041514', 'Oct 30, 2025', 'Chapter 22 - Procedures for the Lawyer Regulation System'),
    '40': ('1211924', 'Nov 24, 2026', 'Chapter 40 - Admission to the Bar'),
    '31': ('1121061', 'Jan 02, 2026', 'Chapter 31 - Continuing Legal Education'),
    '10': ('1121152', 'Dec 09, 2025', 'Chapter 10 - Regulation of State Bar'),
    '11': ('132534', 'Jan 02, 2015', 'Chapter 11 - Regulation of Members of the State Bar'),
    '12': ('469402', 'Jul 01, 2021', 'Chapter 12 - Client Protection'),
    '13': ('1120963', 'Jul 01, 2025', 'Chapter 13 - Interest on Trust Accounts Program and Public Interest Legal Services Fund'),
    '23': ('692090', 'Jul 19, 2012', 'Chapter 23 - Regulation of Unauthorized Practice of Law'),
}
def text(c): return clean_pdftext(subprocess.run(['pdftotext', '-layout', f'{src}/scr{c}.pdf', '-'], capture_output=True, text=True).stdout)
def srcline(c): return f'"{CH[c][2]}", release date shown by the court {CH[c][1]}, {DOC}{CH[c][0]}'

# ---------- rpc.md (SCR chapter 20, parts A and B)
def rpc_part(c):
    lines = text(c).split('\n')
    first = next(i for i, l in enumerate(lines) if re.match(r'^\s+SCR 20:\d\.\d+\s+[A-Z]', l))
    pre = next((i for i, l in enumerate(lines) if re.match(r"^\s*PREAMBLE: A LAWYER'S RESPONSIBILITIES\s*$", l)), first)
    index = [m.group(1) for l in lines[:min(first, pre)] for m in [re.match(r'^\s*(\d\.\d+) [A-Z]', l)] if m]
    o, found = [], []
    for i, l in enumerate(lines):
        m = re.match(r'^\s+SCR 20:(\d\.\d+)\s+[A-Z]', l)
        if m and i >= first and m.group(1) not in found:
            o += ['', f'## SCR 20:{m.group(1)}', '']; found.append(m.group(1))
        elif i == pre and pre < first: o += ['', '## Preamble and Scope', '']
        o.append(l)
    return '\n'.join(o), found, index
ta, fa, ia = rpc_part('20a'); tb, fb, ib = rpc_part('20b')
found, index = fa + fb, ia + ib
print('rpc rules', len(found), 'index entries', len(index), 'index not found', [x for x in index if x not in found], 'extra', [x for x in found if x not in index])
assert found == index, 'rule headings do not match the index'
open(f'{out}/rpc.md', 'w').write(f"""# Wisconsin Rules of Professional Conduct for Attorneys (SCR Chapter 20)

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(found)} rule headings, SCR 20:1.0 through SCR 20:8.5, with the comments and notes the court publishes with them). -->

**Source:** Wisconsin Supreme Court, Supreme Court Rules, current rules page {PAGE} (page marked "Updated: January 6, 2026"), retrieved {RET}. Two documents: {srcline('20a')}; and {srcline('20b')}. The documents carry no printed edition date; both PDF files were generated on May 19, 2026 according to their file properties, later than the release date the court's table shows. Text extracted with `pdftotext -layout`; page numbers removed; `## SCR 20:` markers added at each rule heading and a `## Preamble and Scope` marker added. Nothing reworded.

Cite as the text does: "SCR 20:1.7", "SCR 20:1.15(b)(1)". SCR 20:2.2 and SCR 20:3.10 are printed as "Omitted". Each rule is followed by the notes the court prints with it (Wisconsin Committee Comment, Wisconsin Comment, ABA Comment and similar, as labelled in the text).

---

# Part A: Preamble through SCR 20:1.18

{ta}

---

# Part B: SCR 20:2.1 through SCR 20:8.5

{tb}""")

# ---------- other chapters
def chapter(c):
    lines = text(c).split('\n')
    cand = {}
    for i, l in enumerate(lines):
        m = re.match(rf'^(\s*)SCR ({c}\.\d+)\.?\s+[A-Z\[]', l)
        if m: cand.setdefault(m.group(2), []).append((i, len(m.group(1))))
    at = {}
    for num, cs in cand.items():   # the heading is the first indented occurrence; a chapter's own list of sections is not indented
        ind = [i for i, n in cs if n >= 5]
        at[ind[0] if ind else cs[-1][0]] = num
    order = [at[i] for i in sorted(at)]
    o = []
    for i, l in enumerate(lines):
        if i in at: o += ['', f'## SCR {at[i]}', '']
        elif re.match(r'^\s+APPENDIX( [A-Z]-?\d?)?\s*$', l): o += ['', f'## SCR Chapter {c} {l.strip().title()}', '']
        o.append(l)
    print('chapter', c, 'sections', len(order), order[0], '...', order[-1])
    return '\n'.join(o), order
def part(c, n): return f'# SCR Chapter {c}\n\nSource document: {srcline(c)}. {n} section headings.\n\n'

t21, o21 = chapter('21'); t22, o22 = chapter('22')
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# Wisconsin Lawyer Regulation System: SCR Chapters 21 and 22

<!-- MATERIALS STATUS ({RET}): ON FILE in full (SCR chapter 21, {len(o21)} sections; SCR chapter 22, {len(o22)} sections). -->

**Source:** Wisconsin Supreme Court, Supreme Court Rules, current rules page {PAGE} (page marked "Updated: January 6, 2026"), retrieved {RET}: {srcline('21')}; and {srcline('22')}. The documents carry no printed edition date; both PDF files were generated on November 19, 2025 according to their file properties. Text extracted with `pdftotext -layout`; page numbers removed; `## SCR` markers added at each section heading. Nothing reworded.

SCR chapter 21 is titled "Lawyer Regulation System" (office of lawyer regulation, preliminary review committee, referees, board of administrative oversight). SCR chapter 22 is titled "Procedures for the Lawyer Regulation System" (grievances, investigation, complaints, referees, suspension, reciprocal discipline, reinstatement, medical incapacity).

---

{part('21', len(o21))}{t21}

---

{part('22', len(o22))}{t22}""")

parts, total, summ = [], 0, []
for c in ('40', '31', '10', '11', '12', '13', '23'):
    t, o = chapter(c); total += len(o)
    parts.append(part(c, len(o)) + t); summ.append(f'SCR chapter {c} ("{CH[c][2].split(" - ", 1)[1]}", {len(o)} sections)')
open(f'{out}/admission-discipline.md', 'w').write(f"""# Wisconsin Admission, Continuing Legal Education, State Bar, Client Protection and Unauthorized Practice Rules: SCR Chapters 40, 31, 10, 11, 12, 13 and 23

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({total} section headings across seven chapters). -->

**Source:** Wisconsin Supreme Court, Supreme Court Rules, current rules page {PAGE} (page marked "Updated: January 6, 2026"), retrieved {RET}. One document per chapter; the address and the release date the court's table shows are given at the head of each part. The documents carry no printed edition date. Text extracted with `pdftotext -layout`; page numbers removed; `## SCR` markers added at each section heading and at each appendix heading. Nothing reworded.

On file, in this order: {'; '.join(summ)}. SCR chapter 10 includes its appendix (the State Bar bylaws and related appendices) as the court publishes it.

**Not on file:** SCR chapter 30 (Board of Bar Examiners), the Board of Bar Examiners' own rules, SCR chapter 14, SCR chapter 50 (Practical Training of Law Students), Wisconsin statutes, and circuit court rules. Trust account rules are in SCR 20:1.15 (`rpc.md`). Lawyer discipline is in `disciplinary-procedure.md`.

---

""" + '\n\n---\n\n'.join(parts))

# ---------- opinions: pointer only
open(f'{out}/opinions-index.md', 'w').write(f"""# Wisconsin Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The State Bar of Wisconsin publishes ethics opinions and other ethics guidance for its members on its site (wisbar.org, "Ethics" section, which lists "Ethics Opinions", "Ethics FAQs", "Ethics Advice" and "Ethics Committee"; seen {RET}).

They are not bundled because the State Bar's Terms of Use (read {RET}) state that no part of the site and no content "may be copied, reproduced, republished, uploaded, posted, publicly displayed, encoded, translated, transmitted or distributed in any way" without the State Bar's "express prior written consent", and forbid automated access to the site. The Terms of Use also restrict linking to the site, so only the site name is given here.

The rule text in `rpc.md` itself mentions some ethics opinions in its notes; treat those as pointers only. Do not state the number, date or holding of any Wisconsin ethics opinion from memory. Tell the user an opinion may exist and must be read at the State Bar of Wisconsin.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Wisconsin Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any Wisconsin ethics opinion from memory.
""")

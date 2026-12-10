"""Build Mississippi reference files from the State of Mississippi Judiciary's rule PDFs.
Usage: python3 -I tools/build_ms.py <src dir> <out references dir>
<src dir> holds three PDFs saved through a browser from https://courts.ms.gov/research/rules/msrulesofcourt/ :
ms_rules_of_professional_conduct.pdf (rules_of_professional_conduct.pdf), ms_rules_of_discipline.pdf (rules_of_discipline.pdf)
and ms_rules_admission_msbar.pdf (rules_admission_msbar.pdf). See BUILD-NOTES."""
import re, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_pdftext
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-10'
BASE = 'https://courts.ms.gov/research/rules/msrulesofcourt/'
LIST = 'https://courts.ms.gov/research/rules/rules.php'

def run(*a): return subprocess.run(a, capture_output=True, text=True).stdout

def load(name):
    pdf = f'{src}/{name}'
    info = run('pdfinfo', pdf)
    n = int(re.search(r'Pages:\s+(\d+)', info).group(1))
    d = re.search(r'ModDate:\s+\w+ (\w+)\s+(\d+) [\d:]+ (\d{4})', info)
    raw = run('pdftotext', '-layout', pdf, '-')
    assert raw.count('\f') == n, (name, raw.count('\f'), n)
    # page numbers: arabic (handled by clean_pdftext) and the lower-case roman numerals of a table of contents
    raw = re.sub(r'(?m)^\s+[ivx]{1,4}\s*$', '', raw)
    return clean_pdftext(raw).split('\n'), n, f'{d.group(1)} {d.group(2)}, {d.group(3)}', len(re.findall(r'\S+', raw))

def mark(lines, start, pat, label):
    """Insert '## <label> N' before each heading line matching pat at or after line `start`. Returns (lines, keys in order)."""
    o, keys = [], []
    for i, l in enumerate(lines):
        m = re.match(pat, l) if i >= start else None
        if m:
            keys.append(m.group(1)); o += ['', f'## {label} {m.group(1)}', '']
        o.append(l)
    return o, keys

def head(title, status, name, file, n, made, extra):
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): {status} -->

**Source:** State of Mississippi Judiciary, "MS Rules of Court" page ({LIST}), "{name}", {BASE}{file}, {n} pages, saved {RET} through a web browser (the site refuses scripted requests). The PDF's file date is {made}. Text extracted with `pdftotext -layout`; page numbers removed; `##` markers added. Line breaks are as printed. Nothing reworded.

{extra}

---

"""

def first(lines, pat, after=0):
    return next(i for i, l in enumerate(lines) if i >= after and re.match(pat, l))

# ---------- rpc.md
L, n, made, words = load('ms_rules_of_professional_conduct.pdf')
b0 = first(L, r'^\s*PREAMBLE: A LAWYER\'S RESPONSIBILITIES\s*$')
toc = [m.group(1) for l in L[:b0] for m in [re.match(r'^(\d\.\d+)\s+\S', l)] if m]
L2, keys = mark(L, b0, r'^\s*RULE (\d\.\d+)\s+\S', 'Rule')
o, done = [], set()
for l in L2:
    for pat, mk in ((r'^\s*PREAMBLE: A LAWYER\'S RESPONSIBILITIES\s*$', 'Preamble'), (r'^\s*SCOPE\s*$', 'Scope'), (r'^\s*TERMINOLOGY\s*$', 'Terminology')):
        if mk not in done and re.match(pat, l) and (mk == 'Preamble' or 'Preamble' in done):
            o += ['', f'## {mk}', '']; done.add(mk)
    o.append(l)
text = '\n'.join(o)
ncom = len(re.findall(r'(?m)^\s*Comment\s*$', text)); ncode = len(re.findall(r'(?m)^\s*Code Comparison\s*$', text))
print('rpc: toc', len(toc), 'headings', len(keys), 'match', toc == keys, 'extra in body', [k for k in keys if k not in toc], 'missing', [k for k in toc if k not in keys],
      '| Comment lines', ncom, 'Code Comparison lines', ncode, '| words', words, 'chars', len(text), done)
assert done == {'Preamble', 'Scope', 'Terminology'}
assert [k for k in toc if k not in keys] == [] and len(keys) == len(set(keys))
extra = [k for k in keys if k not in toc]
open(f'{out}/rpc.md', 'w').write(head('Mississippi Rules of Professional Conduct',
    f'ON FILE in full: Preamble, Scope, Terminology and {len(keys)} rules (Rule {keys[0]} to Rule {keys[-1]}), with the Comment and Code Comparison printed after each rule.',
    'Mississippi Rules of Professional Conduct', 'rules_of_professional_conduct.pdf', n, made,
    f'The document is headed "Effective July 1, 1987". Bracketed amendment notes follow individual rules; the latest date in any of them is July 1, 2026 (Rule 8.5). The court\'s "Rule Amendments" page was not compared. The table of rules at the front lists {len(toc)} rules; the body has {len(keys)} rule headings' + (f' (Rule {", ".join(extra)} appears in the body but not in the table)' if extra else '') + '. Where a heading in the body is worded differently from the table, both are kept as printed.') + text)

# ---------- disciplinary-procedure.md
L, n, made, words = load('ms_rules_of_discipline.pdf')
b0 = first(L, r'^\s*GROUNDS FOR DISCIPLINE\s*$')
toc = [m.group(1) for l in L[:b0] for m in [re.match(r'^(\d+)\. \S', l)] if m]
L2, keys = mark(L, b0, r'^\s*RULE (\d+)\.\s+\S', 'Discipline Rule')
i = first(L2, r'^\s*GROUNDS FOR DISCIPLINE\s*$'); L2[i:i] = ['', '## Grounds for Discipline', '']
text = '\n'.join(L2)
print('discipline: toc', len(toc), 'headings', len(keys), 'match', toc == keys, '| words', words, 'chars', len(text))
assert toc == keys
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Rules of Discipline for the Mississippi State Bar',
    f'ON FILE in full: Grounds for Discipline and {len(keys)} rules (Rule {keys[0]} to Rule {keys[-1]}).',
    'Rules of Discipline for the Mississippi State Bar', 'rules_of_discipline.pdf', n, made,
    f'The document is headed "Effective January 1, 1984". The court\'s "Rule Amendments" page was not compared. Every rule in the table of rules was matched to a heading in the body ({len(keys)} of {len(toc)}). The `##` markers read "Discipline Rule N"; the prefix is this file\'s, not the source\'s.') + text)

# ---------- admission-discipline.md
L, n, made, words = load('ms_rules_admission_msbar.pdf')
b0 = first(L, r'^\s*RULE I\. DEFINITIONS AND INTERPRETATIONS\s*$')
toc = [m.group(1) for l in L[:b0] for m in [re.match(r'^([IVX]+)\. \S', l)] if m]
L2, keys = mark(L, b0, r'^\s*RULE ([IVX]+)\.\s+\S', 'Admission Rule')
text = '\n'.join(L2)
print('admission: toc', len(toc), 'headings', len(keys), 'match', toc == keys, '| words', words, 'chars', len(text))
assert toc == keys
open(f'{out}/admission-discipline.md', 'w').write(head('Rules Governing Admission to the Mississippi Bar',
    f'ON FILE in full: {len(keys)} rules (Rule {keys[0]} to Rule {keys[-1]}).',
    'Rules Governing Admission to the Mississippi Bar', 'rules_admission_msbar.pdf', n, made,
    f'The title page reads "Adopted November 1, 1979 Including Amendments Through May 30, 2019"; one bracketed note in the body reads "[Amended effective November 10, 2022.]". The court\'s "Rule Amendments" page was not compared. Every rule in the table of rules was matched to a heading in the body ({len(keys)} of {len(toc)}). The `##` markers read "Admission Rule N"; the prefix is this file\'s, not the source\'s. **Not on file** (each is listed on the same "MS Rules of Court" page): Mississippi Rules and Regulations for Mandatory Continuing Legal Education, Mississippi Law Student Limited Practice Rule, Rules of the Mississippi Lawyers and Judges Assistance Program, Code of Judicial Conduct; also the Mississippi Code and case law.') + text)

# ---------- opinions: pointer files only
open(f'{out}/opinions-index.md', 'w').write(f"""# Mississippi Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The Mississippi Bar's site is https://www.msbar.org/ . Its robots file (read 2026-12-09) disallows named AI agents, so this build did not open the site at all: no list of opinions was read, and the site's terms of use were not read. Nothing about the opinions (their name, numbering, issuing committee or status) is confirmed in this build.

Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and that it must be read at the source.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Mississippi Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

"""Build Massachusetts reference files from the Trial Court Law Libraries' compiled PDF of the
Rules and Orders of the Supreme Judicial Court.
Usage: python3 -I tools/build_ma.py <src dir> <out references dir>
<src dir> holds pdf/ma-sjc-rules-and-orders-20261210.pdf, saved in the browser on 2026-12-10 from
https://www.mass.gov/doc/massachusetts-supreme-judicial-court-rules-and-orders/download (see BUILD-NOTES).
Text is taken with `pdftotext -layout`; page breaks are removed; the fi/fl ligature glyphs are written as letters; `##` markers are added. Nothing is reworded."""
import re, sys, os, subprocess, hashlib
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-10'
PDF = f'{src}/pdf/ma-sjc-rules-and-orders-20261210.pdf'
SHA = '9fbdc423414039eae62c95bde5ad40fe38e4bf05eea62ff224d42c3ae4193d45'
ADDR = 'https://www.mass.gov/doc/massachusetts-supreme-judicial-court-rules-and-orders/download'
LAND = 'https://www.mass.gov/supreme-judicial-court-rules/supreme-judicial-court-rule-307-rules-of-professional-conduct'

assert hashlib.sha256(open(PDF, 'rb').read()).hexdigest() == SHA, 'PDF differs from the file saved on ' + RET
t = subprocess.run(['pdftotext', '-layout', PDF, '-'], capture_output=True, text=True).stdout
t = t.replace('\f', '')                      # each page ends "\n\f": dropping the form feed rejoins the lines
NLIG = t.count('\ufb01') + t.count('\ufb02')
t = t.replace('\ufb01', 'fi').replace('\ufb02', 'fl')   # the PDF font's single-glyph "fi" and "fl" ligatures, written out as letters so the text can be searched
lines = [l.rstrip() for l in t.split('\n')]
EDITION = re.sub(r'\s+', ' ', lines[2]).strip()
assert EDITION == 'Including rule amendments effective August 1, 2026', EDITION

# ---- split into S.J.C. rules: first line "N:NN Title" after the previous rule's heading
ORDER = ['2:23', '3:01', '3:02', '3:03', '3:04', '3:05', '3:06', '3:07', '3:08', '3:09', '3:10', '3:11', '3:12', '3:13',
         '3:14', '3:15', '3:16', '4:01', '4:02', '4:03', '4:04', '4:05', '4:06', '4:07', '4:08', '4:09']
pos, at = {}, 0
for n in ORDER:
    at = next(i for i in range(at + 1, len(lines)) if lines[i].startswith(n + ' '))
    pos[n] = at
end_all = next(i for i in range(pos['4:09'], len(lines)) if lines[i] == 'ORDERS OF THE SUPREME JUDICIAL COURT')

def block(n):
    """Lines of S.J.C. Rule n, up to the next rule heading (chapter headings between rules are dropped)."""
    k = ORDER.index(n)
    e = pos[ORDER[k + 1]] if k + 1 < len(ORDER) else end_all
    b = lines[pos[n]:e]
    for i, l in enumerate(b):
        if re.match(r'^CHAPTER (THREE|FOUR):', l): b = b[:i]; break
    while b and not b[-1]: b.pop()
    return b

def tidy(ls):
    return re.sub(r'\n{4,}', '\n\n\n', '\n'.join(ls)).strip('\n') + '\n'

def with_sections(n, b):
    """Add a marker before the rule heading and before each 'Section N. Title' line."""
    o, secs = [f'## S.J.C. Rule {n}', ''], []
    for l in b:
        m = re.match(r'^Section (\d+[A-Z]?)\.(?: \S|$)', l)
        if m and not re.match(r'^Section \d+[A-Z]?\. *$', l) or (m and n in ('4:04', '4:05', '4:06', '4:07', '4:08')):
            o += ['', f'## Rule {n}, Section {m.group(1)}', '']; secs.append(m.group(1))
        o.append(l)
    return o, secs

def head(title, status, extra):
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): {status} -->

**Source:** Massachusetts Trial Court Law Libraries, "Massachusetts Rules and Orders of the Supreme Judicial Court", cover line "{EDITION}", a PDF of 470 pages (PDF title: "Massachusetts Supreme Judicial Court Rules and Orders (Effective August 1, 2026)"; file dated July 8, 2026), offered under "Downloads" on {LAND} and served at {ADDR}. Saved through the browser on {RET} (4,693,959 bytes, SHA-256 {SHA}). Text extracted with `pdftotext -layout`; page breaks removed; `##` markers added. The PDF's single-character "fi" and "fl" ligature glyphs are written out as the two letters so that words can be searched; line breaks are as extracted. Nothing reworded. The compilation's own first page says the Law Libraries "make every effort to provide a current, accurate copy of the rules of court. However, this is not an official source for the rules", and names print sources to consult. Each rule ends with the "Rule History" the compilation prints.

{extra}

---

"""

# ---------- rpc.md : Rule 3:07 (and the one-line repealed Rule 3:08)
b = block('3:07')
WANT = ('1.0 1.1 1.2 1.3 1.4 1.5 1.6 1.7 1.8 1.9 1.10 1.11 1.12 1.13 1.14 1.15 1.15A 1.16 1.17 1.18 2.1 2.2 2.3 2.4 '
        '3.1 3.2 3.3 3.4 3.5 3.6 3.7 3.8 3.9 4.1 4.2 4.3 4.4 5.1 5.2 5.3 5.4 5.5 5.6 5.7 6.1 6.2 6.3 6.4 6.5 '
        '7.1 7.2 7.3 7.4 7.5 8.1 8.2 8.3 8.4 8.5').split()   # the table of contents on the Rule 3:07 web page, plus repealed 7.4 and 7.5
o, got, ncom = ['## S.J.C. Rule 3:07', ''], [], 0
for i, l in enumerate(b):
    m = re.match(r'^Rule (\d\.\d+A?): \S', l)
    if m: o += ['', f'## Rule {m.group(1)}', '']; got.append(m.group(1))
    elif l == 'Preamble: A Lawyer’s Responsibilities': o += ['', '## Preamble', '']
    elif l == 'Scope' and not got: o += ['', '## Scope', '']
    if l in ('Comment', 'Comments'): ncom += 1
    o.append(l)
assert got == WANT, (sorted(set(got) ^ set(WANT)), len(got))
b8 = block('3:08')
rpc = tidy(o) + '\n\n## S.J.C. Rule 3:08\n\n' + tidy(b8)
print('rpc: rules', len(got), 'Comment headings', ncom, 'chars', len(rpc))
open(f'{out}/rpc.md', 'w').write(head('Massachusetts Rules of Professional Conduct (S.J.C. Rule 3:07)',
    f'ON FILE in full: Preamble, Scope and {len(got)} rule headings (Rules 1.0 to 8.5, including Rule 1.15A; Rule 2.2 reserved; Rules 7.4 and 7.5 repealed), with the comments printed in the compilation.',
    f'All {len(got)} rule headings were matched against the table of contents on the Rule 3:07 web page (which omits the repealed Rules 7.4 and 7.5). The Rule 3:07 web page showed "Effective date: 06/01/2025" on {RET}. At the end of Rule 3:07 the compilation prints only the title line "IOLTA Guidelines (updated July 1, 2009)"; the guidelines themselves are **not on file**. Rule 3:08, which follows, is a one-line repealed rule.') + rpc)

# ---------- disciplinary-procedure.md : Rule 4:01 and Rule 2:23
o1, s1 = with_sections('4:01', block('4:01'))
assert s1 == [str(i) for i in range(1, 13)] + ['12A'] + [str(i) for i in range(13, 25)], s1
o2, _ = with_sections('2:23', block('2:23'))
dp = tidy(o1) + '\n\n' + tidy(o2)
print('discipline: 4:01 sections', len(s1), 'chars', len(dp))
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Massachusetts Bar Discipline: S.J.C. Rule 4:01 and Rule 2:23',
    f'ON FILE in full: S.J.C. Rule 4:01, Bar Discipline (Sections 1 to 24, including Section 12A), and S.J.C. Rule 2:23, Appeals in Bar Discipline Cases. NOT on file: the Rules of the Board of Bar Overseers.',
    'The `##` markers "Rule 4:01, Section N" are this file\'s; the source prints "Section N. Title". **Not on file:** the Rules of the Board of Bar Overseers (published by the Board at https://www.massbbo.org/s/rules ), which Rule 4:01 refers to, and any Board policies or decisions.') + dp)

# ---------- admission-discipline.md : Rules 3:01-3:06, 3:15, 3:16, 4:02-4:09
parts, info = [], []
for n in ['3:01', '3:02', '3:03', '3:04', '3:05', '3:06', '3:15', '3:16', '4:02', '4:03', '4:04', '4:05', '4:06', '4:07', '4:08', '4:09']:
    o, s = with_sections(n, block(n)); parts.append(tidy(o)); info.append((n, lines[pos[n]], len(s)))
ad = '\n\n'.join(parts)
for x in info: print('admission:', x)
print('admission chars', len(ad))
open(f'{out}/admission-discipline.md', 'w').write(head('Massachusetts Admission, Practice, Registration and Client-Protection Rules (S.J.C. Rules 3:01 to 3:06, 3:15, 3:16 and 4:02 to 4:09)',
    'ON FILE in full: S.J.C. Rules 3:01 (Attorneys), 3:02, 3:03, 3:04, 3:05, 3:06, 3:15, 3:16 (repealed), 4:02, 4:03, 4:04, 4:05, 4:06, 4:07, 4:08 and 4:09. NOT on file: Rules of the Board of Bar Examiners; other S.J.C. rules and orders.',
    'Sixteen rules, in the order of the compilation. Markers of the form "Rule N:NN, Section N" are this file\'s. **Not on file:** the Rules of the Board of Bar Examiners (referred to in Rule 3:01), S.J.C. Rules 3:09 to 3:14 (judicial conduct, assignment of counsel, clerks), Chapters One and Two of the S.J.C. rules other than Rule 2:23, the Orders of the Supreme Judicial Court printed at the end of the compilation, the General Laws, and case law.') + ad)

# ---------- opinions: pointer files only
open(f'{out}/opinions-index.md', 'w').write(f"""# Massachusetts Ethics Opinions: Where to Find Them

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. In this build no bar-association site was opened and no opinion list was read, so this file names no opinion and no committee from its own knowledge. The court's Rule 3:07 page links, under "Related", the Massachusetts Board of Bar Overseers ( https://www.massbbo.org/ ); that site is a script-only application and none of its content was read in this build. Voluntary bar associations in Massachusetts publish ethics opinions on their own sites; their terms of use were not read, so nothing from them is bundled.

Do not state the number, date or holding of any opinion from memory. Tell the user an opinion may exist and must be read at its publisher's site.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# Massachusetts Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

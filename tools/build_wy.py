"""Build Wyoming reference files from the rule PDFs published on the Wyoming Judicial Branch court-rules pages.
Usage: python3 -I tools/build_wy.py <src dir> <out references dir>
<src dir> holds rules-of-professional-conduct-for-attorneys-at-law.pdf, wyoming-rules-of-disciplinary-procedure.pdf,
rules-and-procedures-governing-admission-to-the-practice-of-law.pdf,
rules-governing-the-wyoming-state-bar-and-the-authorized-practice-of-law.pdf, contingent.pdf and rule10-2026.pdf (addresses in BUILD-NOTES).

The PDFs are typeset extracts of the Wyoming Court Rules volume. After many rules they print, in smaller type and
two columns, a "History:" note followed by case annotations, editor's notes and law-review references. This script
keeps the rule text, the comments and the History note, and LEAVES OUT the annotations (editorial notes, not
court-adopted text). Lines are read with `pdftotext -bbox-layout`, which gives each printed line with its position
and height, left column before right column."""
import re, sys, subprocess, html
from pathlib import Path
from hashlib import sha256
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
SMALL = 8.6      # line height (points) at or below which a line is in the small type of tables of contents, history notes and annotations
LIG = {'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}
PROOF = re.compile(r'^(Page: \d+|Job Path: \S+|Page: \d+ Job Path: \S+|0000 49961-27|WY -- PROOF|Date: \d\d/\d\d/\d\d|Time: [\d:]+|Date: \d\d/\d\d/\d\d Time: [\d:]+)$')   # printer's marks on the contingent-fee PDF

def read(pdf):
    """Return [(page, xMin, yMin, height, text)] for every printed line, in reading order."""
    x = subprocess.run(['pdftotext', '-bbox-layout', pdf, '-'], capture_output=True, text=True).stdout
    rows = []
    for p, pg in enumerate(x.split('<page ')[1:], 1):
        for xm, ym, xM, yM, inner in re.findall(r'(?s)<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', pg):
            t = html.unescape(' '.join(re.findall(r'<word [^>]*>(.*?)</word>', inner)))
            for a, b in LIG.items(): t = t.replace(a, b)
            if not PROOF.match(t.strip()): rows.append((p, float(xm), float(ym), float(yM) - float(ym), t))
    return rows

def convert(pdf, name):
    """Return (lines, flags, stats); flags[i] = (small type?, first kept line of its page?).
    Running headers, page numbers and annotations are dropped."""
    rows = read(pdf)
    base = min(r[1] for r in rows if r[3] > SMALL and len(r[4]) > 40)          # left margin of full-width text
    top = min(r[2] for r in rows if r[0] > 1)                                   # running-header position on pages after the first
    foot = {}
    for r in rows: foot[r[0]] = max(foot.get(r[0], 0), r[2])
    xs = [round(r[1], 1) for r in rows if r[3] <= SMALL and r[1] > base + 150]
    col2 = max(set(xs), key=xs.count) if xs else None                           # left edge of the right column: the commonest start position there
    o, fl, state, last, was_small = [], [], 'text', None, False
    st = dict(hist=0, dropped=0, firsts=[], small_kept=0, headers=0, late=[])
    def emit(t, small, newpage=False): o.append(t); fl.append((small, newpage))
    for p, x, y, h, t in rows:
        if p > 1 and y < top + 6: st['headers'] += 1; continue                  # running header: rule number, title, page number
        if re.fullmatch(r'\d{1,3}', t.strip()) and y == foot[p]: st['headers'] += 1; continue   # page number at the foot of a page
        small = h <= SMALL
        ind = x - (col2 if (small and col2 and x >= col2 - 1) else base)        # indent from this line's column edge
        if not small:
            state = 'text'
        elif t.startswith('History:'):
            state = 'hist'; st['hist'] += 1
            emit('', True); emit(t, True); last = (p, y); was_small = True; continue
        elif state == 'hist':
            if ind > 5 and not o[-1].startswith('History:'):                   # a new indented paragraph after the history note: annotations begin
                state = 'drop'; st['firsts'].append(t)
        elif state == 'text':
            if ind > 5 and re.search(r'\. — ', t):                              # an annotation paragraph with no history note before it
                state = 'drop'; st['firsts'].append(t)
            else:
                st['small_kept'] += 1                                           # other small type (tables of contents): kept
                if p > 2: st['late'].append((p, t))
        if state == 'drop': st['dropped'] += 1; continue
        if (not small and was_small) or (last and last[0] == p and y - last[1] > 15 and not small): emit('', small)
        emit(' ' * max(0, round(ind / 5)) + t, small, bool(last) and last[0] != p)
        last = (p, y); was_small = small
    lines, flags = [], []                                                       # collapse runs of blank lines
    for l, f in zip(o, fl):
        if l == '' and lines and lines[-1] == '': continue
        lines.append(l); flags.append(f)
    print(name, '| printed lines', len(rows), 'kept', len(lines), '| history notes', st['hist'], '| annotation lines left out', st['dropped'], '| small kept', st['small_kept'], '| header lines', st['headers'])
    odd = [f for f in st['firsts'] if '—' not in f]
    if odd: print('   first lines of left-out blocks that carry no dash (review):', odd)
    if st['late']: print('   small-type lines kept after page 2 (review):', st['late'][:30])
    return lines, flags, st

def ruleset(pdf, name, label, numpat=r'\d+[A-Z]?'):
    """Convert, split table of contents from body, add markers, check headings against the table of contents in order.
    A heading is a full-size line 'Rule N. ...' that follows a blank line or starts a page."""
    lines, flags, st = convert(pdf, name)
    hp = re.compile(rf'^\s*Rule ({numpat})\. \S')
    ish = lambda i: bool(hp.match(lines[i])) and not flags[i][0] and (i == 0 or lines[i - 1] == '' or flags[i][1])
    b0 = next(i for i in range(len(lines)) if ish(i))
    toc = [m.group(1) for l in lines[:b0] for m in [re.match(rf'^\s*(?:Rule )?({numpat})\. \S', l)] if m]
    body, found = [], []
    for i in range(b0, len(lines)):
        if ish(i):
            body += ['', f'## {label} {hp.match(lines[i]).group(1)}', '']; found.append(hp.match(lines[i]).group(1))
        body.append(lines[i])
    print('   toc entries', len(toc), 'headings', len(found), 'distinct numbers', len(set(found)), '| in toc not in text', sorted(set(toc) - set(found)), '| in text not in toc', sorted(set(found) - set(toc)), '| same order', toc == found)
    return '\n'.join(lines[:b0]).strip('\n'), '\n'.join(body).strip('\n') + '\n', toc, found, st

NOTE = ('**Left out on purpose:** the source PDF is a typeset extract of the Wyoming Court Rules volume and prints, after the text of many rules, case annotations, editor\'s notes, '
        'cross references and law-review references in small two-column type. Those are editorial notes, not court-adopted text, and are not reproduced here. '
        'The "History:" note of each rule is kept.')
METHOD = ('Text read line by line with `pdftotext -bbox-layout`; running headers and page numbers removed; typographic ligatures (fi, fl, ff) written as plain letters; '
          '`##` markers added. Line breaks and end-of-line hyphens are as printed. Nothing reworded.')
P = 'https://www.wyocourts.gov/court-rules/'
U = 'https://www.wyocourts.gov/app/uploads/'

def head(title, status, sources, extra):
    return f"# {title}\n\n<!-- MATERIALS STATUS ({RET}): {status} -->\n\n**Source:** {sources} Retrieved {RET} by direct download. {METHOD}\n\n{NOTE}\n\n{extra}\n\n---\n\n"

def dups(found): return sorted({x for x in found if found.count(x) > 1}, key=lambda x: [int(n) if n.isdigit() else n for n in re.findall(r'\d+|\D+', x)])

if __name__ == '__main__':
    # ---------- rpc.md
    toc_t, body, toc, found, st = ruleset(f'{src}/rules-of-professional-conduct-for-attorneys-at-law.pdf', 'rpc', 'Rule', r'\d\.\d+[A-Z]?')
    assert toc == found
    # the Preamble and Scope sit between the table of contents and Rule 1.0, in full-size type
    i = toc_t.index('\nPreamble: a Lawyer’s Responsibilities.'); pre, toc_t = toc_t[i + 1:], toc_t[:i]
    assert pre.count('\nScope.\n') == 1 and 'Appendix I.' in toc_t
    pre = '## Preamble\n\n' + pre.replace('\nScope.\n', '\n\n## Scope\n\nScope.\n')
    d = dups(found)
    open(f'{out}/rpc.md', 'w').write(head('Wyoming Rules of Professional Conduct for Attorneys at Law',
        f'ON FILE in full: Preamble, Scope and {len(found)} rule headings ({len(set(found))} rule numbers), with comments and history notes. Annotations left out.',
        f'Wyoming Judicial Branch, Court Rules, "Rules of Professional Conduct for Attorneys at Law", {U}2026/06/WY-Rules-Prof-Conduct-Eff.-9-21-26.pdf (linked from {P}rules-of-professional-conduct-for-attorneys-at-law/). The file name carries "Eff. 9-21-26"; the court\'s page lists as its latest order "Order Amending Rule 1.15 of the Rules of Professional Conduct for Attorneys at Law", signed 7/21/2026, effective 9/21/2026.',
        f'All {len(toc)} entries in the PDF\'s table of contents were matched, in order, to a heading in the text. The source prints two versions of {" and ".join("Rule " + x for x in d)}, one headed "[Effective until ...]" and one headed "[Effective ...]"; both are kept and both carry the same `##` marker, so read the bracketed date in the heading line. The table of contents lists an "Appendix I."; see the end of the file.')
        + toc_t + '\n\n' + pre + '\n\n' + body)
    print('   two versions:', d, '| Appendix heading in body:', bool(re.search(r'(?mi)^\s*Appendix I', body)))

    # ---------- disciplinary-procedure.md
    toc_t, body, toc, found, st = ruleset(f'{src}/wyoming-rules-of-disciplinary-procedure.pdf', 'discipline', 'Rule')
    assert set(toc) == set(found)
    d = dups(found)
    open(f'{out}/disciplinary-procedure.md', 'w').write(head('Wyoming Rules of Disciplinary Procedure',
        f'ON FILE in full: {len(found)} rule headings ({len(set(found))} rule numbers).',
        f'Wyoming Judicial Branch, Court Rules, "Wyoming Rules of Disciplinary Procedure", {U}2025/01/WYOMING-RULES-OF-DISCIPLINARY-PROCEDURE-1.pdf (linked from {P}wyoming-rules-of-disciplinary-procedure/). The PDF prints no edition date. The court\'s page lists as its latest orders "Order Amending the Wyoming Rules of Disciplinary Procedure", signed 06/25/2019, and "Order Nunc Pro Tunc Amending the Wyoming Rules of Disciplinary Procedure", signed 07/12/2019, both effective 09/01/2019.',
        f'The source still prints two versions of {", ".join("Rule " + x for x in d)}: one headed "(Effective until September 1, 2019.)" and one headed "(Effective September 1, 2019.)". Both are kept and carry the same `##` marker; read the heading line and use the version now in effect.')
        + toc_t + '\n\n' + body)
    print('   two versions:', d)

    # ---------- admission-discipline.md
    a_toc, a_body, atoc, afound, st = ruleset(f'{src}/rules-and-procedures-governing-admission-to-the-practice-of-law.pdf', 'admission', 'Admission Rule')
    b_toc, b_body, btoc, bfound, st = ruleset(f'{src}/rules-governing-the-wyoming-state-bar-and-the-authorized-practice-of-law.pdf', 'state bar', 'State Bar Rule')
    c_toc, c_body, ctoc, cfound, st = ruleset(f'{src}/contingent.pdf', 'contingent fees', 'Contingent Fee Rule')
    assert btoc == bfound and ctoc == cfound
    ad, bd = dups(afound), dups(bfound)
    print('   admission two versions:', ad, '| state bar two versions:', bd, '| state bar text mentions 2025 or 2026:', bool(re.search(r'202[56]', b_body)))
    open(f'{out}/admission-discipline.md', 'w').write(head('Wyoming Admission Rules, Rules Governing the Wyoming State Bar and the Authorized Practice of Law, and Contingent Fee Rules',
        f'ON FILE: Part 1 admission rules ({len(afound)} rule headings, {len(set(afound))} rule numbers); Part 2 State Bar and authorized-practice rules ({len(bfound)} headings, {len(set(bfound))} numbers; historical Rule 10, see Part 4 for its 2026 replacement); Part 3 contingent fee rules ({len(cfound)} headings; from a 2016 printer\'s proof; form layout flattened).',
        f'Wyoming Judicial Branch, Court Rules. Part 1: "Rules and Procedures Governing Admission to the Practice of Law", {U}2025/01/Rules-and-Procedures-Governing-Admission-to-the-Practice-of-Law-eff-8.12.26.pdf (linked from {P}rules-and-procedures-governing-admission-to-the-practice-of-law/); the file name carries "eff 8.12.26" and the court\'s page lists as its latest order "Order Amending the Rules and Procedures Governing Admission to the Practice of Law", signed 6/12/2026, effective 8/12/2026. '
        f'Part 2: "Rules Governing the Wyoming State Bar and the Authorized Practice of Law", {U}2025/01/RULES-GOVERNING-THE-WYOMING-STATE-BAR-AND-THE-AUTHORIZED-PRACTICE-OF-LAW-Nov-2021-1.pdf (linked from {P}rules-governing-the-wyoming-state-bar-and-the-authorized-practice-of-law/); the file name carries "Nov-2021". '
        f'Part 3: "Rules Governing Contingent Fees for Members of the Wyoming State Bar", {U}2025/01/RULES_GOVERNING_CONTINGENT_FEES_FR_MEMBERS_OF_THE_WYOMING_STATE_BAR-1.pdf (linked from {P}rules-governing-contingent-fees-for-members-of-the-wyoming-state-bar/); the PDF is a printer\'s proof stamped "Date: 03/02/16"; the stamp lines are removed.',
        f'The `##` markers carry a prefix naming the rule set ("Admission Rule 101", "State Bar Rule 8", "Contingent Fee Rule 5"); the prefix is this file\'s, not the source\'s.\n\n'
        f'**Cautions.** (1) Part 1 prints two versions of Rules {", ".join(ad)}: "[Effective until August 12, 2026]" and "[Effective August 12, 2026]"; both are kept under the same marker. '
        f'(2) Part 2 comes from a file named "Nov-2021" and prints two versions of Rule {", ".join(bd)}. The court\'s page lists a later "Order Amending Rule 10 of the Rules Governing the Wyoming State Bar and the Authorized Practice of law", signed 11/25/2025, effective 1/26/2026; for that amendment use Part 4. The earlier Rule 10 omits the nonprofit corporation provisions. '
        f'(3) Part 3: the court\'s page lists the adopting order (effective 03/14/1978) and one amending order (effective 05/05/1987). Attachments I to IV (forms) are printed after Rule 6 in this copy, but a form\'s blanks and columns are flattened into lines; the court also publishes a scanned copy of the attachments ({U}2025/01/ContingentFees-1.pdf), which is the better copy of the forms and is not on file.\n\n'
        '**Not on file:** Rules of the Board of Continuing Legal Education, Rules of Procedure Governing Unauthorized Practice of Law, Wyoming Rules for Fee Arbitration, Client Protection Fund rules, Bylaws of the Wyoming State Bar, Wyoming statutes on attorneys, and case law. The court\'s list is at https://www.wyocourts.gov/court-rules/ .')
        + '# Part 1: Rules and Procedures Governing Admission to the Practice of Law\n\n' + a_toc + '\n\n' + a_body
        + '\n---\n\n# Part 2: Rules Governing the Wyoming State Bar and the Authorized Practice of Law\n\n' + b_toc + '\n\n' + b_body
        + '\n---\n\n# Part 3: Rules Governing Contingent Fees for Members of the Wyoming State Bar\n\n' + c_toc + '\n\n' + c_body)

    # ---------- opinions: pointer files only
    open(f'{out}/opinions-index.md', 'w').write(f"""# Wyoming Ethics Guidance: Where to Find It

<!-- MATERIALS STATUS ({RET}): No State Bar texts. See the later public-lawyer locators. -->

No State Bar opinion is reproduced here. No list of formal ethics opinions was found in this build: the Wyoming State Bar's "Ethics Help" page (https://www.wyomingbar.org/for-lawyers/lawyer-resources/ethics-help/ , read {RET}) describes an Ethics Hotline answered by Bar Counsel and says "Advice given by Bar Counsel via the Ethics Hotline is non-binding and intended only to be informational." Whether the Wyoming State Bar publishes formal ethics opinions elsewhere was not confirmed in this build. The Wyoming Supreme Court's opinions, including attorney discipline decisions, are published at https://www.wyocourts.gov/ .

## Public-lawyer and judicial leads · December 17, 2026

- [Wyoming Supreme Court Judicial Ethics Advisory Committee 2016-03](https://www.wyocourts.gov/app/uploads/2025/02/201603.pdf). For a municipal judge who practices criminal defense, distinguish the judge’s court, overlapping matters, client conflict and appearance concerns. Compare [Committee Rule 6(d), version effective December 1, 2025](https://www.wyocourts.gov/app/uploads/2025/01/Rules-of-the-WSC-Judicial-Ethics-Advisory-Committee-eff-Dec-2025.pdf). Check the inquiring judge’s circumstances separately from a different judge’s knowledge, reliance and materially matching facts. This concerns evidence of good faith. Do not assume immunity.
- [Attorney General AGO 1983-008](https://wyoleg.gov/InterimCommittee/2019/05-20191024AGOpiniononCountyBoardRep.pdf). Identify the government client and current enabling statute before advising a county or another public body.

The locators are external. No standalone text was obtained for republication.

Do not state the number, date or holding of any opinion from memory.
""")
    open(f'{out}/opinions-full.md', 'w').write(f"""# Wyoming Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`. Do not quote or characterize any opinion from memory.
""")

# ---------- Part 4. Display the new designations in the redline and identify the superseded text.
order = Path(src) / 'rule10-2026.pdf'
digest = sha256(order.read_bytes()).hexdigest()
if digest != '1263b8381f9c0cfd9778714ac05a2ba74b365731ebf1bd2e61775d1c1f46b7b1':
    raise ValueError('Review Wyoming Rule 10 order and redline')
text = subprocess.check_output(['pdftotext', '-layout', order, '-'], text=True)
# In the reviewed PDF the new underlined letter precedes the struck-out old letter on pp. 3–5.
for current, old in zip('defghij', 'cdefghi'):
    text, count = re.subn(rf'^( *)\({current}{old}\)', rf'\g<1>({current})', text, flags=re.M)
    if count != 1:
        raise ValueError('Check Wyoming Rule 10 redline ' + current)
pages = text.rstrip().split('\f')
if len(pages) != 5 or re.findall(r'^ *\(([a-j])\) ', text, re.M) != list('abcdefghij'):
    raise ValueError('Check Wyoming Rule 10 coverage')
path = Path(out) / 'admission-discipline.md'
marker = '## State Bar Rule 10\n'
book = path.read_text()
assert book.count(marker) == 1
book = book.replace(marker, marker + '\n**Historical text.** For January 26, 2026 onward, start with the amendment in Part 4 below and check subsequent orders.\n')
book += f"""
---

# Part 4 · State Bar Rule 10 amendment effective January 26, 2026

[Wyoming Supreme Court order](https://www.wyocourts.gov/app/uploads/2025/11/Order-Amending-Rule-10-for-the-Authorized-Practice-of-Law-Effective-Jan-2026.pdf) signed November 25, 2025. Retrieved December 16, 2026. SHA-256 `{digest}`.

**Reading guide.** This order adds nonprofit corporations in (a), a new (c) and related changes. Use the new lettering (d)–(j) for the former (c)–(i). The text below omits the seven struck letters and retains the underlined additions in ordinary type. Compare the marked PDF before quoting. Verify later amendments.
"""
for n, page in enumerate(pages, 1):
    book += f'\n### State Bar Rule 10 order · PDF p. {n}\n\n'
    book += '\n'.join(line.rstrip() for line in page.splitlines()).strip() + '\n'
path.write_text(book)

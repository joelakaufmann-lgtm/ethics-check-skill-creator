"""Build Georgia reference files from the State Bar of Georgia's online Handbook.
Usage: python3 -I tools/build_ga.py <src dir> <out references dir>
<src dir> holds handbook.html, one saved copy of https://www.gabar.org/handbook/ (see BUILD-NOTES).

The Handbook page carries every part, chapter and rule as one data block (element id "bar-rules-data").
Each entry has a title and an HTML body. Paragraph labels such as (a), (1), (i) are not typed in the
bodies: they are nested ordered lists, and the State Bar's stylesheet draws the labels by nesting depth
((a), then (1), then (i), then (A)). This script draws them the same way and changes no words."""
import re, sys, os, json, html
from html.parser import HTMLParser

src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
URL = 'https://www.gabar.org/handbook/'

def load():
    s = open(f'{src}/handbook.html', errors='replace').read()
    m = re.search(r'<data id="bar-rules-data" value="([^"]*)"', s)
    return json.loads(html.unescape(m.group(1)))

def roman(n):
    o = ''
    for v, r in ((1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')):
        while n >= v: o += r; n -= v
    return o
def alpha(n):
    o = ''
    while n > 0: n, r = divmod(n - 1, 26); o = chr(97 + r) + o
    return o
def label(depth, n):   # the stylesheet's four levels
    return '(' + (alpha(n), str(n), roman(n), alpha(n).upper())[min(depth, 3)] + ')'

class Conv(HTMLParser):
    """HTML body to plain text. Words are untouched; list labels are drawn from list nesting."""
    BLOCK = {'p', 'div', 'blockquote', 'table', 'tr', 'ul', 'ol', 'hr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.o = []; self.lists = []; self.conflicts = 0; self.fresh = False
    def brk(self, n=2, keep_label=False):
        if self.fresh and keep_label: return   # text of a list item starts on the label's own line
        self.fresh = False
        t = ''.join(self.o).rstrip(' ')
        k = len(t) - len(t.rstrip('\n'))
        self.o = [t + '\n' * max(0, n - k)] if t else []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'br': self.brk(1) if not ''.join(self.o).endswith('\n') else self.o.append('\n')
        elif tag in ('ol', 'ul'):
            if tag == 'ol':
                d = sum(1 for k in self.lists if k[0] == 'ol')
                t = a.get('type')
                if t and t != 'a1iA'[min(d, 3)]: self.conflicts += 1
            self.brk(2); self.lists.append([tag, 0])
        elif tag == 'li':
            self.brk(2)
            if self.lists:
                self.lists[-1][1] += 1
                d = sum(1 for k in self.lists if k[0] == 'ol') - 1
                ind = '    ' * (len(self.lists) - 1)
                self.o.append(ind + (label(d, self.lists[-1][1]) if self.lists[-1][0] == 'ol' else '-') + ' ')
                self.fresh = True
        elif tag == 'td' or tag == 'th':
            if self.o and not ''.join(self.o[-1:]).endswith('\n'): self.o.append(' | ')
        elif tag in self.BLOCK: self.brk(2, keep_label=True)
    def handle_endtag(self, tag):
        if tag in ('ol', 'ul'):
            if self.lists: self.lists.pop()
            self.brk(2)
        elif tag in self.BLOCK or tag == 'li': self.brk(2)
    def handle_data(self, d):
        d = re.sub(r'\s+', ' ', d.replace('\xa0', ' '))
        cur = ''.join(self.o[-1:])
        if (not self.o or cur.endswith('\n') or cur.endswith(' ')) and d.startswith(' '): d = d[1:]
        if d: self.o.append(d); self.fresh = False

def text(body):
    c = Conv(); c.feed(body or ''); c.close()
    t = ''.join(c.o)
    t = '\n'.join(l.rstrip() for l in t.split('\n'))
    return re.sub(r'\n{3,}', '\n\n', t).strip(), c.conflicts

J = load()
BY = {x['Id']: x for x in J}
URLN = {x['UrlName']: x for x in J}
def kids(x): return [c for c in J if c.get('ParentId') == x['Id']]   # data order is display order
STATS = dict(conflict_rules=[])

def marker(title):
    t = re.sub(r'\s+', ' ', title).strip()
    m = re.match(r'^RULE (\d\.\d+(?: ?\([IVX]+\))?)', t)
    if m: return 'Rule ' + m.group(1).replace(' (', '(')
    m = re.match(r'^Rule (\d+-\d+(?:\.\d+)?)', t)
    if m: return 'Rule ' + m.group(1)
    m = re.match(r'^Rule (4)\.(221\.1)\b', t)
    if m: return 'Rule 4-221.1'
    return t.rstrip('.')

def render(x, level, o, found, skip=()):
    """Append x and its descendants. Rules and other leaves get a '## ' marker; containers a '# ' line."""
    if x['UrlName'] in skip: return
    title = re.sub(r'\s+', ' ', x['Title']).strip()
    ks = kids(x)
    body, conf = text(x['Content'])
    if conf: STATS['conflict_rules'].append(title)
    if ks:
        o += ['', '# ' + title, '']
        if body: o += [body, '']
        for k in ks: render(k, level + 1, o, found, skip)
    else:
        mk = marker(title)
        o += ['', '## ' + mk, '', title, '']
        o += [body if body else '(No text under this heading in the source.)', '']
        found.append(mk)

def head(title, status, what, extra):
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): {status} -->

**Source:** State Bar of Georgia, online Handbook, {URL}, retrieved {RET} (one page, which carries the whole Handbook as a data block). {what} The page prints no edition date; it is the State Bar's current text as of the retrieval date. Converted from each entry's HTML to plain text; `#` and `##` markers added; each entry's title is repeated on the line under its marker exactly as the source gives it. Nothing reworded. Earlier versions of rules that the page also carries ("Revisions") are left out.

**Paragraph labels.** The source does not type most paragraph labels. It marks paragraphs as nested lists, and the State Bar's page draws "(a)", "(1)", "(i)", "(A)" by nesting depth. This copy draws them the same way. Where a rule's own markup asks for a different label style at some level, the rule is named in `BUILD-NOTES.md`. If a label matters, check the rule on the State Bar's page.

{extra}

---
"""

P4 = URLN['part4']; ch = {re.match(r'CHAPTER (\d)', k['Title']).group(1): k for k in kids(P4)}
c1 = kids(ch['1'])
is_rpc = lambda k: re.match(r'^(RULE \d\.\d|PREAMBLE|SCOPE|Contents)', k['Title']) is not None
first = [k for k in c1 if re.match(r'^Rule 4-10[12]\b', k['Title'])]
rpc = [k for k in c1 if is_rpc(k)]
rest = [k for k in c1 if k not in first and k not in rpc]

# ---------- rpc.md
o, found = [], []
o += ['', '# ' + P4['Title'].strip(), '', '# ' + ch['1']['Title'].strip(), '']
for k in first + rpc: render(k, 0, o, found)
nums = [f for f in found if re.match(r'^Rule \d\.\d', f)]
# completeness: the source's own Contents entry lists the rules
toc_txt, _ = text(URLN['rule70']['Content'])
toc = re.findall(r'(?m)^(\d\.\d+(?: ?\([IVX]+\))?) ', toc_txt)
toc = ['Rule ' + t.replace(' (', '(') for t in toc]
print('rpc: numbered rules', len(nums), '| contents entry lists', len(toc), '| in contents, no heading:', sorted(set(toc) - set(nums)), '| heading, not in contents:', sorted(set(nums) - set(toc)))
empty = [f for f, k in zip(found, first + rpc) if not (k['Content'] or '').strip()]
open(f'{out}/rpc.md', 'w').write(head('Georgia Rules of Professional Conduct (State Bar of Georgia Rules, Part IV, Chapter 1, Rules 4-101 and 4-102)',
    f'ON FILE in full, with comments: Rules 4-101 and 4-102, Preamble, Scope and {len(nums)} numbered rule headings (1.0 through 9.5).',
    'This file is the first part of Part IV, Chapter 1 of the Handbook: Rule 4-101, Rule 4-102, the Preamble, Scope and the numbered Georgia Rules of Professional Conduct with their comments.',
    f'Each numbered rule states its maximum penalty after the rule text and before the Comment. Headings with no rule text in the source: {", ".join(empty) or "none"}. Rules 4-103 through 4-111 and Chapters 2 through 4 of Part IV are in `disciplinary-procedure.md`.') + '\n'.join(o) + '\n')

# ---------- disciplinary-procedure.md
o, fd = [], []
o += ['', '# ' + P4['Title'].strip(), '', '# ' + ch['1']['Title'].strip() + ' (Rules 4-103 through 4-111)', '']
for k in rest: render(k, 0, o, fd)
for n in '234': render(ch[n], 0, o, fd)
print('discipline: headings', len(fd))
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Georgia Disciplinary Procedure (State Bar of Georgia Rules, Part IV: Rules 4-103 through 4-111 and Chapters 2 through 4)',
    f'ON FILE in full ({len(fd)} rule headings, some reserved or empty in the source).',
    'This file is the rest of Part IV: Rules 4-103 through 4-111 of Chapter 1, Chapter 2 (Disciplinary Proceedings), Chapter 3 (reserved) and Chapter 4 (Advisory Opinions).',
    '**Not on file:** the Internal Rules of the State Disciplinary Board, the Internal Rules of the State Disciplinary Review Board and the Rules of the Clerk of the State Disciplinary Boards, which the Handbook publishes under "Ethics & Discipline"; and decisions of the Supreme Court of Georgia.') + '\n'.join(o) + '\n')

# ---------- admission-discipline.md: the other numbered Parts
PARTS = ['part12', 'part14', 'part3', 'part23', 'part13', 'part15', 'part16', 'part17', 'part18', 'part19', 'part20', 'part21', 'part22', 'part52', 'part53']
SKIP = ('chapter77',)   # Unlicensed Practice of Law Advisory Opinions: opinions, not rules
o, fa = [], []
for p in PARTS: render(URLN[p], 0, o, fa, SKIP)
print('other parts: headings', len(fa), '| parts', [URLN[p]['Title'][:28] for p in PARTS])
open(f'{out}/admission-discipline.md', 'w').write(head('Georgia: Other State Bar Rules (Parts I, II, III, V to XVI: organization, membership, admission, fee arbitration, CLE, IOLTA, unlicensed practice and more)',
    f'ON FILE: Parts I, II, III (reserved), V, VI, VII, VIII, IX, X, XI, XII, XIII (reserved), XIV (rules only), XV and XVI of the State Bar rules ({len(fa)} headings). NOT ON FILE: the Supreme Court of Georgia\'s Rules Governing Admission to the Practice of Law.',
    'This file holds every numbered Part of the State Bar rules other than Part IV, in Handbook order.',
    '**Not on file:** the Supreme Court of Georgia\'s Rules Governing Admission to the Practice of Law (Rule 1-203 in this file refers to them); the Unlicensed Practice of Law Advisory Opinions that the Handbook prints under Part XIV; the State Bar Bylaws, Standing Board Policies, Standing Executive Committee Policies and division bylaws; Georgia statutes (O.C.G.A.); and case law.') + '\n'.join(o) + '\n')

# ---------- opinions: identifiers only (see BUILD-NOTES rights check)
P46 = URLN['part46']; ops = kids(P46); rows = []
for k in ops:
    t = re.sub(r'\s+', ' ', k['Title']).strip()
    m = re.search(r'(\d{2}-R?\d+)\s*$', t) or re.search(r'Opinion (?:No\. )?(\d+)\s*$', t)
    rows.append(f"| {m.group(1) if m else ''} | {t.replace('|', '/')} |")
print('opinions listed', len(rows), '| without a number:', [r for r in rows if r.startswith('|  |')])
open(f'{out}/opinions-index.md', 'w').write(f"""# Georgia Formal Advisory Opinions: List of Identifiers

<!-- MATERIALS STATUS ({RET}): {len(rows)} entries listed by title only. NO opinion text, summaries or holdings are on file. -->

**Source:** State Bar of Georgia, online Handbook, {URL}, section "Advisory Opinions", "Formal Advisory Opinions", retrieved {RET}. The titles below are copied as the Handbook lists them, in Handbook order. The Handbook also has a "Topical Index" and a "Formal Advisory Opinion Rules Index"; neither is reproduced.

**Why only a list.** The State Bar of Georgia's Terms of Use (https://www.gabar.org/terms-of-use, read {RET}) say that, other than page caching, users are "not authorized to download or modify the Website or any portion of it, except with express written consent of the State Bar", and exclude "any derivative use of this site or its contents". The opinions are therefore not bundled. Rules 4-401 through 4-404 (in `disciplinary-procedure.md`) govern Informal and Formal Advisory Opinions; read Rule 4-403 for how an opinion is issued and what weight it has, including the difference between an opinion the Supreme Court of Georgia has reviewed and one it has not.

**How to use.** This list tells you only that an opinion with that number exists in the Handbook as of the retrieval date. It does not say what the opinion holds, whether the Supreme Court approved it, or whether it has been withdrawn or modified. Read the opinion in the State Bar's Handbook (start at https://www.gabar.org/ and open the Handbook) before citing it. Never state an opinion's holding, date or status from memory.

| Number | Title as listed in the Handbook |
|---|---|
""" + '\n'.join(rows) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# Georgia Formal Advisory Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. The State Bar of Georgia's Terms of Use restrict downloading and derivative use of its site content (see `opinions-index.md` and `BUILD-NOTES.md`). `opinions-index.md` lists the Formal Advisory Opinions by number and title only. Do not quote or characterize any opinion from memory.
""")
print('rules whose markup asks for a different label style:', STATS['conflict_rules'])

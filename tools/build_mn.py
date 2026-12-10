"""Build Minnesota reference files from saved Office of the Revisor of Statutes court-rule pages.
Usage: python3 -I tools/build_mn.py <src dir> <out references dir>
<src dir> holds <set>-toh.html (table of headnotes) and <set>_NNN.html (one page per rule, in table order)
for the sets prcond, prrule, pradmi, prsupr, prboar, prclsb, prlawy (see BUILD-NOTES)."""
import re, sys, os, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://www.revisor.mn.gov/court_rules/rule/{c}-toh/'

def toh(c):
    """Return (title, edition line, [(number, headnote)]) from the table of headnotes."""
    s = open(f'{src}/{c}-toh.html', errors='replace').read()
    i = s.find('subtype_header'); j = s.find('</main>', i)
    t = html_to_text(s[s.find('>', s.find('</h2>', i)) + 1:j])
    ed = re.search(r'With amendments effective through ([A-Z][a-z]+ \d{1,2}, \d{4})', t)
    eff = re.search(r'((?:Effective|Adopted) [A-Z][a-z]+ \d{1,2}, \d{4})', t)
    b = s[s.find('TABLE OF HEADNOTES', i):j]
    rows = [(re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', a))).strip(), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip())
            for a, h in re.findall(r'(?s)<tr[^>]*>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>', b)]
    return (ed.group(1) if ed else None), (eff.group(1) if eff else None), rows

def page(f):
    """One rule page -> (heading text or None, plain text). Text is not reworded."""
    s = open(f, errors='replace').read()
    i = s.find('</h2>', s.find('subtype_header')); j = s.find('</main>', i)
    b = s[i + 5:j]
    b = re.sub(r'<\?xml[^>]*\?>', '', b)
    b = re.sub(r'(?s)<span class="headnote">(.*?)</span>', r' \1', b)
    hd = re.search(r'(?s)<h3 class="courtr_no"[^>]*>(.*?)</h3>', b)
    # a paragraph letter sits in its own <h4> before the paragraph it labels: join the two
    b = re.sub(r'(?s)<h4 class="courtr_item_no"[^>]*>(.*?)</h4>\s*<p[^>]*>', r'<p>\1', b)
    b = re.sub(r'(?i)</td>', ' ', b)
    t = html_to_text(b)
    h = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', hd.group(1)))).strip() if hd else None
    return h, t

def ruleset(c, label, marker):
    ed, eff, rows = toh(c)
    parts, n, nums = [], 0, []
    for f in sorted(glob.glob(f'{src}/{c}_[0-9][0-9][0-9].html')):
        h, t = page(f)
        if not t.strip(): continue
        # the source prints one conduct-rule heading ("7.1") without the word "Rule"
        m = re.match(r'^(?:Rule|RULE|OPINION NO\.|Opinion No\.)\s*([\dA-Za-z.\-]+?)\.?(?:\s|$)', h or '') or re.match(r'^(\d\.\d+)(?:\s|$)', h or '')
        if m:
            parts.append(f'## {marker} {m.group(1)}\n\n{t}\n'); nums.append(m.group(1)); n += 1
        else:
            first = t.split('\n')[0].strip()
            name = first if len(first) <= 80 else 'appendix or form (' + os.path.basename(f)[:-5] + ' in the source set)'
            parts.append(f'## {label}: {name}\n\n{t}\n')
    return ed, eff, rows, parts, n, nums

def head(title, status, source, extra=''):
    return f"# {title}\n\n<!-- MATERIALS STATUS ({RET}): {status} -->\n\n**Source:** {source}\n\n{extra}---\n\n"

METHOD = (f"retrieved {RET}, one page per rule, by scripted download. The Office of the Revisor of Statutes is the Minnesota Legislature's publisher of Minnesota Statutes, "
          "Rules and court rules. Converted from the rule pages to plain text, one paragraph per block; a paragraph letter the page sets apart from its paragraph is joined to it; "
          "`##` markers added. Nothing reworded.")

# ---------- rpc.md
ed, eff, rows, parts, n, nums = ruleset('prcond', 'Minnesota Rules of Professional Conduct', 'Rule')
want = [a for a, h in rows if re.fullmatch(r'\d\.\d+', a)]
print('rpc rules', n, 'table of headnotes', len(want), 'missing', sorted(set(want) - set(nums)), 'extra', sorted(set(nums) - set(want)))
open(f'{out}/rpc.md', 'w').write(head('Minnesota Rules of Professional Conduct',
    f'ON FILE in full ({n} rules, with the Preamble and Scope and the comments the Revisor publishes with each rule).',
    f'Minnesota Office of the Revisor of Statutes, Minnesota Court Rules, Professional Rules, "Minnesota Rules of Professional Conduct", {BASE.format(c="prcond")}; the table of headnotes reads "{eff}" and "With amendments effective through {ed}"; {METHOD}') + '\n'.join(parts))
RPC_ED = ed

# ---------- disciplinary-procedure.md
ed, eff, rows, parts, n, nums = ruleset('prrule', 'Rules on Lawyers Professional Responsibility', 'Rule')
want = [a.rstrip('.') for a, h in rows if re.fullmatch(r'\d+\.?', a)]
print('rlpr rules', n, 'table', len(want), 'missing', sorted(set(want) - set(nums)))
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Minnesota Rules on Lawyers Professional Responsibility',
    f'ON FILE in full ({n} rules).',
    f'Minnesota Office of the Revisor of Statutes, Minnesota Court Rules, Professional Rules, "Rules on Lawyers Professional Responsibility", {BASE.format(c="prrule")}; the table of headnotes reads "{eff}" and "With amendments effective through {ed}"; {METHOD}') + '\n'.join(parts))
RLPR_ED = ed

# ---------- admission-discipline.md
SETS = [('pradmi', 'Rules for Admission to the Bar', 'Admission Rule'),
        ('prsupr', 'Rules of the Supreme Court on Lawyer Registration', 'Lawyer Registration Rule'),
        ('prboar', 'Rules of the Minnesota State Board of Continuing Legal Education', 'CLE Rule'),
        ('prclsb', 'Rules of the Minnesota Client Security Board', 'Client Security Board Rule')]
body, lines, tot = [], [], 0
for k, (c, label, marker) in enumerate(SETS, 1):
    ed, eff, rows, parts, n, nums = ruleset(c, label, marker)
    want = [a.rstrip('.') for a, h in rows if re.fullmatch(r'[\d.]+', a)]
    print(c, 'rules', n, 'pages', len(parts), 'table', len(want), 'missing', sorted(set(want) - set(nums)))
    tot += n
    lines.append(f'- Part {k}: {label}, {n} rule pages; table of headnotes reads "{eff}" and "With amendments effective through {ed}"; {BASE.format(c=c)}')
    body.append(f'# Part {k}: {label}\n\n' + '\n'.join(parts))
open(f'{out}/admission-discipline.md', 'w').write(head('Minnesota Admission, Lawyer Registration, Continuing Legal Education and Client Security Rules',
    f'ON FILE in full ({tot} rule pages in four rule sets).',
    f'Minnesota Office of the Revisor of Statutes, Minnesota Court Rules, Professional Rules, https://www.revisor.mn.gov/court_rules/pr/; {METHOD}',
    '\n'.join(lines) + '\n\nThe `##` markers carry a prefix naming the rule set ("Admission Rule 4", "Lawyer Registration Rule 2", "CLE Rule 9", "Client Security Board Rule 3.02" style); the prefix is this file\'s, not the source\'s. **Not on file:** the Supervised Practice Rules, the Rules of the Minnesota State Board of Legal Certification, the Professionalism Aspirations, the Code of Judicial Conduct, and Minnesota Statutes.\n\n') + '\n---\n\n'.join(body))

# ---------- opinions
ed, eff, rows, parts, n, nums = ruleset('prlawy', 'Lawyers Professional Responsibility Board Opinions', 'Opinion No.')
title = {a: h for a, h in rows}
idx, rep = [], 0
for p_, num in zip(parts, nums):
    g = lambda lab: (re.search(rf'(?m)^{lab}:\s*(.+?)\.?\s*$', p_) or [None, ''])[1]
    adopted, amended, repealed = g('Adopted'), '; '.join(re.findall(r'(?m)^Amended:\s*(.+?)\.?\s*$', p_)), g('Repealed')
    status = f'Repealed {repealed}' if repealed else 'No repeal shown'
    rep += bool(repealed)
    idx.append(f'| {num} | {title.get(num, "")} | {adopted} | {amended} | {status} |')
print('opinions', n, 'table rows', len(rows), 'repealed', rep, 'missing', sorted(set(title) - set(nums)))
src_op = (f'Minnesota Office of the Revisor of Statutes, Minnesota Court Rules, Professional Rules, "Lawyers Professional Responsibility Board Opinions", {BASE.format(c="prlawy")}; {METHOD} '
          'The opinions are issued by the Lawyers Professional Responsibility Board, a board of the Minnesota Supreme Court.')
open(f'{out}/opinions-index.md', 'w').write(head('Minnesota Lawyers Professional Responsibility Board Opinions: Index',
    f'ON FILE: all {n} numbered opinions the Revisor lists ({rep} shown as repealed, {n - rep} with text).', src_op,
    'Titles are from the table of headnotes. Adopted, amended and repealed dates are from each opinion page. A repealed opinion is listed for completeness; its page carries only its dates. Full text: `opinions-full.md`.\n\n')
    + '| No. | Title | Adopted | Amended | Status |\n|---|---|---|---|---|\n' + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(head('Minnesota Lawyers Professional Responsibility Board Opinions: Full Text',
    f'ON FILE: all {n} numbered opinions the Revisor lists ({rep} repealed, shown with dates only).', src_op,
    'Check `opinions-index.md` for status before relying on an opinion.\n\n') + '\n'.join(parts))
print('editions', RPC_ED, RLPR_ED)

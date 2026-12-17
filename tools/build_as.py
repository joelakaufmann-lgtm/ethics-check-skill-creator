"""Build American Samoa reference files.
Usage: python3 -I tools/build_as.py <src dir> <out references dir>
<src dir> holds hcr.html, the saved page https://asbar.org/court-rule/high-court-rules/ (see BUILD-NOTES)."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
URL = 'https://asbar.org/court-rule/high-court-rules/'

t = open(f'{src}/hcr.html', errors='replace').read()
a = t.find('<div class="Section1">'); b = t.find('<div class="fl-col ', a)
assert a > 0 and b > a and t.count('<div class="Section1">') == 1
L = html_to_text(t[a:b]).split('\n')
mod = re.search(r'<meta property="article:modified_time" content="([\d\-]+)T', t).group(1)

first = next(i for i, l in enumerate(L) if l.startswith('RULE 1. TITLE.'))
ROM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']
parts = {}
for i, l in enumerate(L):
    if i < first - 4: continue
    m = re.match(r'^(X|IX|VIII|VII|VI|V|IV|III|II|I)\.\s*[A-Z]', l)
    if m and m.group(1) not in parts: parts[m.group(1)] = i
assert list(parts) == ROM, list(parts)
bounds = [parts[r] for r in ROM] + [len(L)]
def part(r):
    k = ROM.index(r); seg = L[bounds[k]:bounds[k + 1]]; o = []; n = 0
    for l in seg:
        m = re.match(r'^RULES? (\d+(?:-\d+)?)\.?', l)
        if m: o += ['', f'## HCR Rule {m.group(1)}', '']; n += 1
        o.append(l)
    return '\n'.join(o).strip('\n') + '\n', n

SRC = (f'American Samoa Bar Association, "High Court Rules (HCR)", {URL} (page metadata: last modified {mod}), retrieved {RET}. '
       'These are rules of the High Court of American Samoa as reproduced on the Bar Association\'s site; no site of the High Court itself was found in this build, '
       'and the page carries no edition date, so **whether this copy is current is not confirmed**. Individual rules carry their own "Effective" lines. '
       'Page markup converted to plain text; site navigation and the page\'s contents list removed; `## HCR Rule` markers added. Nothing reworded; typographical slips on the page are kept.')

p1, n1 = part('I'); p7, n7 = part('VII')
assert 'RULE 104.' in p7 and 'American Bar Association Model Rules of Professional Conduct' in p7
open(f'{out}/rpc.md', 'w').write(f"""# American Samoa: High Court Rules, Rules of Conduct (HCR 101-106), with the General Provisions (HCR 1-5)

<!-- MATERIALS STATUS ({RET}): PARTIAL. ON FILE: the High Court's adopting rule (HCR 104) and the other Rules of Conduct, verbatim. NOT ON FILE: the American Bar Association Model Rules of Professional Conduct, which HCR 104 adopts by reference. -->

**American Samoa adopts model text by reference.** HCR 104 says the conduct of attorneys and legal practitioners "shall be governed by the American Bar Association Model Rules of Professional Conduct." The High Court Rules do not set out their own conduct rules, and the page does not say which edition of the Model Rules applies. **The Model Rules themselves are not bundled in this skill**: they are an American Bar Association publication under ABA copyright and were neither fetched nor reproduced. Read them at the ABA's own site, and do not quote Model Rule text from memory.

**Source:** {SRC}

---

# Part I. General Provisions

{p1}
---

# Part VII. Rules of Conduct

{p7}""")

p9, n9 = part('IX')
open(f'{out}/admission-discipline.md', 'w').write(f"""# American Samoa: High Court Rules, Part IX, Rules of Admission (HCR 131-147)

<!-- MATERIALS STATUS ({RET}): ON FILE as reproduced on the American Samoa Bar Association site ({n9} rule headings). Currency not confirmed. No trust-account or continuing legal education rules were found on that page. -->

**Source:** {SRC}

---

{p9}""")

p10, n10 = part('X')
open(f'{out}/disciplinary-procedure.md', 'w').write(f"""# American Samoa: High Court Rules, Part X, Disciplinary Rules (HCR 151-183)

<!-- MATERIALS STATUS ({RET}): ON FILE as reproduced on the American Samoa Bar Association site ({n10} rule headings). Currency not confirmed. -->

**Source:** {SRC}

---

{p10}""")
print('parts I', n1, 'VII', n7, 'IX', n9, 'X', n10)

open(f'{out}/opinions-index.md', 'w').write(f"""# American Samoa Ethics Opinions: Status

<!-- MATERIALS STATUS ({RET}): NO opinions indexed or bundled. -->

No ethics opinion is listed or reproduced here. The American Samoa Bar Association's Ethics page (https://asbar.org/ethics-and-grievance-committee/, read {RET}) lists no opinions of its own. It points to HCR 104, to the ABA Model Rules, and to the American Bar Association's ETHICSearch service, and it gives an Ethics Grievance Form for complaints to the Bar's Ethics and Grievance Committee.

American Bar Association ethics opinions are ABA publications and are not bundled. High Court of American Samoa decisions are published on the Bar Association's site under "Legal Resources"; two [trial orders](trial-orders.md) are bundled separately.

Do not state the number, date or holding of any opinion or decision from memory.
""")
open(f'{out}/opinions-full.md', 'w').write(f"""# American Samoa Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): NOT BUNDLED. -->

No opinion text is on file. See `opinions-index.md`.
""")

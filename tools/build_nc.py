"""Build North Carolina rpc.md from saved State Bar rule pages.
Usage: python3 -I tools/build_nc.py <src dir> <out references dir>
<src dir> holds urls.txt and rules/NNN.html in the same order."""
import re, sys, html
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
BASE = 'https://www.ncbar.gov'
urls = [l.strip() for l in open(f'{src}/urls.txt') if l.strip()]
parts, nums = [], []
for i, u in enumerate(urls, 1):
    s = open(f'{src}/rules/{i:03d}.html', errors='replace').read()
    title = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'(?s)<h1 class="headline">(.*?)</h1>', s).group(1))).strip()
    a = s.index('<div class="ruleContent">'); b = s.find('</section>', a)
    body = s[a:b]
    k = body.find('Related Ethics Opinions')
    if k > 0: body = body[:body.rfind('<', 0, k)]
    body = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', body)
    paras = re.split(r'(?i)</p>|</h\d>|</li>|<br\s*/?>\s*<br\s*/?>|</tr>', body)
    o = []
    for p in paras:
        t = html.unescape(re.sub(r'<[^>]+>', '', p)).replace('\xa0', ' ')
        t = re.sub(r'\s+', ' ', t).strip()      # Word-export HTML wraps lines inside a paragraph; rejoin them
        if t: o.append(t)
    num = re.match(r'^(\d\.\d+(?:-\d)?)', title).group(1)
    nums.append(num)
    parts.append(f"## Rule {num}\n\nRule {title}\n\n" + '\n\n'.join(o) + '\n')
open(f'{out}/rpc.md', 'w').write(f"""# North Carolina Rules of Professional Conduct

<!-- MATERIALS STATUS ({RET}): ON FILE in full ({len(parts)} rule pages), with comments and history notes. -->

**Source:** North Carolina State Bar, Rules of Professional Conduct, {BASE}/for-lawyers/ethics-and-governing-rules/rules-of-professional-conduct/, one page per rule, retrieved {RET}. The rules are codified at 27 N.C. Admin. Code Chapter 2. Each page's rule text, comment and history note converted to plain text, one paragraph per block (line breaks inside a paragraph, an artifact of the page, are joined); `## Rule` markers added; the page's list of related ethics opinions is not reproduced. Headings are as the State Bar's site prints them. Nothing reworded.

The History Note at the end of each rule gives its authority and amendment dates; use it to date a provision.

---

""" + '\n'.join(parts))
print('rules', len(parts), nums)

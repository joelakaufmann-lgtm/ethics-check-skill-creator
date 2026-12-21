"""Build Pennsylvania reference files from saved Pennsylvania Code chapter pages (204 Pa. Code chs. 71, 81, 82, 83).
Usage: python3 -I tools/build_pa.py <src dir> <out references dir>"""
import re, sys, os, html
src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
U = 'https://www.pacodeandbulletin.gov/Display/pacode?file=/secure/pacode/data/204/chapter{c}/chap{c}toc.html&d=reduce'

def chapter(c):
    s = open(f'{src}/pa{c}.html', errors='replace').read()
    thru = re.search(r'changes effective through\s*(\d+ Pa\.B\. \d+ \([^)]+\))', re.sub(r'<[^>]+>', '', s))
    i = s.find('<!--sectbreak')
    j = s.find('</main>', i); j = j if j > 0 else s.find('<footer', i); j = j if j > 0 else len(s)
    b = s[i:j]
    b = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', b)
    # mark section headings before stripping tags
    b = re.sub(r'(?is)<h4 class="pacode-section-title">(.*?)</h4>', lambda m: '\n\n@@H@@' + re.sub(r'<[^>]+>', '', m.group(1)) + '\n\n', b)
    b = re.sub(r'(?i)<br\s*/?>', '\n', b); b = re.sub(r'(?i)<p\b[^>]*>|</p>|</?center>|</?div[^>]*>|</?h\d[^>]*>|</tr>', '\n', b)
    t = html.unescape(re.sub(r'<[^>]+>', '', b)).replace('\xa0', ' ')
    k = t.find('No part of the information on this site')   # start of the site footer
    if k > 0: t = t[:k]
    o, n = [], 0
    for l in t.split('\n'):
        l = l.rstrip()
        if l.startswith('@@H@@'):
            h = re.sub(r'\s+', ' ', l[5:]).strip()
            m = re.match(r'^(Rule [\d.]+?|§ [\d.]+?|Section ?\d+)\.? ', h + ' ')
            o += ['', f'## {m.group(1) if m else h}', '', h, '']; n += 1
        elif l.strip():
            o += [re.sub(r'^ {1,4}', '', l), '']
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(o)).strip() + '\n', n, (thru.group(1) if thru else 'the date shown on the site')

def head(title, c, n, thru, extra):
    return f"""# {title}

<!-- MATERIALS STATUS ({RET}): ARCHIVED PUBLICATION ({n} sections). -->

**Source:** Pennsylvania Code, Title 204, Chapter {c}, {U.format(c=c)}, retrieved {RET}. The site states that it reflects Pennsylvania Code changes effective through {thru}. The Pennsylvania Code is the Commonwealth's official codification. Converted from the chapter page to plain text, one paragraph per block; `##` markers added at each section heading; the "Source" history notes after each section are kept. Nothing reworded.

{extra}

---

"""
t81, n81, th = chapter(81)
open(f'{out}/rpc.md', 'w').write(head('Pennsylvania Rules of Professional Conduct (204 Pa. Code Chapter 81)', 81, n81, th, 'Subchapter A is the Rules of Professional Conduct with comments (Pa.R.P.C.). The chapter also contains the IOLTA rules (Subchapter B) and related trust-account regulations (Subchapters C and D); they follow the conduct rules below.') + t81)
t83, n83, th = chapter(83)
open(f'{out}/disciplinary-procedure.md', 'w').write(head('Pennsylvania Rules of Disciplinary Enforcement (204 Pa. Code Chapter 83)', 83, n83, th, '**Edition gap.** This copy omits Rule 222. Check [No. 266 and the judicial service changes](court-orders.md) before using Rules 102, 201 and 219. Rule 403 appears first as reserved and then with the later emeritus text.\n\nCite as Pa.R.D.E. Covers the Disciplinary Board, grounds and types of discipline, procedure, reciprocal discipline, disability, reinstatement, annual registration (Rule 219), and the Lawyers Fund for Client Security (Subchapter E).\n\n**Not on file:** the Disciplinary Board Rules and Procedures (204 Pa. Code Chapters 85 to 93).') + t83)
t71, n71, th = chapter(71); t82, n82, _ = chapter(82)
open(f'{out}/admission-discipline.md', 'w').write(head('Pennsylvania Bar Admission Rules and Continuing Legal Education Rules (204 Pa. Code Chapters 71 and 82)', '71 (and 82)', n71 + n82, th, f'Part 1 is the Pennsylvania Bar Admission Rules (Pa.B.A.R.), Chapter 71, {n71} sections. Part 2 is Chapter 82, Continuing Legal Education, {n82} sections ({U.format(c=82)}).\n\nAdmission pro hac vice is Pa.B.A.R. 301. **Not on file:** procedural rules of other courts on pro hac vice motions, and Pennsylvania statutes.') + '# Part 1: Pennsylvania Bar Admission Rules (Chapter 71)\n\n' + t71 + '\n---\n\n# Part 2: Continuing Legal Education (Chapter 82)\n\n' + t82)
print(n81, n83, n71, n82, th)

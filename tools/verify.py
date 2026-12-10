"""Check the whole example-skills library.

Usage: python3 tools/verify.py [example-skills dir]
Exit status is non-zero if any check fails.
"""
import os, re, sys

E = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'example-skills')
EXPECTED = 56
REQUIRED_DOCS = ['LICENSE.md', 'DISCLAIMER.md', 'BUILD-NOTES.md']
fails = []; warns = []

def fail(msg): fails.append(msg)

dirs = sorted(d for d in os.listdir(E) if d.startswith('ethics-check-') and os.path.isdir(os.path.join(E, d)))
if len(dirs) != EXPECTED: fail(f'expected {EXPECTED} jurisdiction folders, found {len(dirs)}')
skills = [d for d in dirs if os.path.exists(os.path.join(E, d, 'SKILL.md'))]
stubs = [d for d in dirs if d not in skills]

for d in stubs:
    files = sorted(os.listdir(os.path.join(E, d)))
    if files != ['STATUS.md']: fail(f'{d}: a stub must contain only STATUS.md, found {files}')

for d in skills:
    p = os.path.join(E, d)
    if os.path.exists(os.path.join(p, 'STATUS.md')): fail(f'{d}: built skill still has STATUS.md')
    s = open(os.path.join(p, 'SKILL.md')).read()
    m = re.match(r'(?s)^---\n(.*?)\n---\n', s)
    if not m: fail(f'{d}: no YAML frontmatter'); continue
    fm = m.group(1)
    nm = re.search(r'^name:\s*(\S+)', fm, re.M)
    if not nm or nm.group(1) != d: fail(f'{d}: frontmatter name does not match folder')
    dm = re.search(r'(?s)^description:\s*>?\s*\n?(.*?)(?=^\w+:|\Z)', fm, re.M)
    desc = ' '.join(l.strip() for l in dm.group(1).strip().split('\n')) if dm else ''
    if not desc: fail(f'{d}: empty description')
    if len(desc) >= 1024: fail(f'{d}: description is {len(desc)} characters (limit 1024)')
    for f in REQUIRED_DOCS:
        if not os.path.exists(os.path.join(p, f)): fail(f'{d}: missing {f}')
    ref = os.path.join(p, 'references')
    if not os.path.isdir(ref): fail(f'{d}: no references/ folder'); continue
    for name in set(re.findall(r'`(?:references/)?([a-z0-9\-]+\.md)`', s)):
        if not os.path.exists(os.path.join(ref, name)): fail(f'{d}: SKILL.md mentions {name}, which is not in references/')
    for root, _, fs in os.walk(p):
        for f in fs:
            fp = os.path.join(root, f)
            if os.path.getsize(fp) > 50 * 1024 * 1024: fail(f'{fp}: over 50 MB')
            if f.endswith('.md') and f not in ('LICENSE.md',):
                t = open(fp, errors='replace').read()
                if f == 'SKILL.md' and re.search(r'<[A-Z][A-Z_\-]{2,}>', t):
                    fail(f'{fp}: unresolved <PLACEHOLDER> token')
                if f == 'SKILL.md' and re.search(r'\bTODO\b|\bSTUB\b', t): fail(f'{fp}: TODO/STUB marker')
    # opinions: rows in the index vs sections in the full text
    idx = os.path.join(ref, 'opinions-index.md'); full = os.path.join(ref, 'opinions-full.md')
    if os.path.exists(idx) and os.path.exists(full):
        ft = open(full, errors='replace').read()
        if 'NOT BUNDLED' in ft or 'NOT PROVIDED' in ft:
            pass  # declared gap
        else:
            sections = len(re.findall(r'^## .*\d', ft, re.M))  # opinion headings carry a number; internal headings do not
            rows = len(re.findall(r'^\| (?!-)', open(idx, errors='replace').read(), re.M))
            if sections == 0: warns.append(f'{d}: opinions-full.md has no "## " sections')
            elif rows < sections: warns.append(f'{d}: {sections} opinion sections but only {rows} index table rows')

print(f'{len(dirs)} folders: {len(skills)} skills, {len(stubs)} stubs')
for w in warns: print('WARN', w)
for f in fails: print('FAIL', f)
print('OK' if not fails else f'{len(fails)} failure(s)')
sys.exit(1 if fails else 0)

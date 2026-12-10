"""Build Michigan opinions files from saved State Bar of Michigan opinion pages.
Usage: python3 -I tools/build_mi_opinions.py <src dir> <out references dir>
<src dir> holds ops_ids.json and ops/<ID>.html."""
import re, sys, os, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text

src, out = sys.argv[1], sys.argv[2]
RET = '2026-12-09'
ids = json.load(open(f'{src}/ops_ids.json'))
def key(k):
    s, n = k.split('-'); return (['R', 'RI', 'J', 'JI'].index(s), int(n))
full, idx, missing, odd, noted = [], [], [], [], []
for k in sorted(ids, key=key):
    p = f'{src}/ops/{k}.html'
    if not os.path.exists(p): missing.append(k); continue
    s = open(p, errors='replace').read()
    m = re.search(r'(?s)<div id="[^"]*EthicsOpinionsSearchDetail_divDescription"[^>]*>(.*?)<div class="btnPanel">', s)
    if not m: odd.append(k); continue
    t = html_to_text(m.group(1)).strip()
    if len(t) < 200: odd.append(k)
    flat = re.sub(r'\s+', ' ', t)
    hm = re.search(r'(?m)^\s*' + re.escape(k.split('-')[0]) + r'-0*' + str(int(k.split('-')[1])) + r'\s*$', t)   # the opinion-number line
    note = re.sub(r'\s+', ' ', t[:hm.start()]).strip() if hm else ''
    if len(note) > 300: note = note[:300].rsplit(' ', 1)[0] + ' ...'
    if note: noted.append(k)
    d = re.search(r'(?m)^\s*((January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4})\s*$', t)   # the date on its own line
    sy = re.search(r'SYLLABUS\s*(.*?)\s*(?:References?:|TEXT\b|\Z)', flat)
    syl = sy.group(1) if sy else ''
    if len(syl) > 400: syl = syl[:400].rsplit(' ', 1)[0] + ' ...'
    url = f'https://www.michbar.org/opinions/ethics/numbered_opinions?OpinionID={ids[k]}&Type=4'
    full.append(f"## {k}\n\n**Source:** {url}\n\n{t}")
    idx.append(f"| {k} | {d.group(1) if d else ''} | {note.replace('|', '/')} | {syl.replace('|', '/')} |")
RIGHTS = f"Ethics opinions published by the State Bar of Michigan at https://www.michbar.org/opinions/ethicsopinions. The State Bar's site carries the notice \"© Copyright 2026 SBM. All rights reserved.\"; no terms restricting reuse were found on {RET}, and the site's robots file does not restrict the opinion pages. If the State Bar objects, replace the text with links."
SCOPE = "**Scope:** the opinions the State Bar lists on its \"Opinions Interpreting MRPC\" page. R- opinions are formal and RI- opinions informal; the J- and JI- opinions listed there are judicial ethics opinions that also cite the Rules of Professional Conduct. Opinions that the State Bar does not list as interpreting the MRPC are not included."
NOTICE = "The State Bar's own notice: its ethics opinions \"are advisory and non-binding in nature\", and some listed opinions, though not expressly superseded, may be outmoded because of later changes in case law, statutes or rules. Check every opinion's date against the current rule in `rpc.md`."
open(f'{out}/opinions-index.md', 'w').write(f"""# State Bar of Michigan Ethics Opinions: Index

<!-- MATERIALS STATUS ({RET}): {len(idx)} opinions indexed; full text in opinions-full.md. -->

{RIGHTS}

{SCOPE}

{NOTICE}

**How to use.** Find candidates here, then read each in full in `opinions-full.md` (section `## RI-381`, for example). The note column is any notice the State Bar prints above the opinion (for example that a later opinion modified it, or that cited provisions have since been amended); read it first. The Syllabus column is the opinion's own syllabus, cut at about 400 characters where long. For a rule-by-rule list, see https://www.michbar.org/opinions/ethics/mrpc.

| Opinion | Date | State Bar note on the opinion page | Syllabus |
|---|---|---|---|
""" + '\n'.join(idx) + '\n')
open(f'{out}/opinions-full.md', 'w').write(f"""# State Bar of Michigan Ethics Opinions: Full Text

<!-- MATERIALS STATUS ({RET}): {len(full)} opinions on file. -->

{RIGHTS}

{SCOPE}

{NOTICE}

Each opinion is the text of the State Bar's opinion page converted to plain text; nothing reworded. Read the whole opinion before quoting it.

---

""" + '\n\n---\n\n'.join(full) + '\n')
print('with page note', len(noted)); print('opinions', len(full), 'missing', len(missing), missing[:8], 'odd', odd[:10])

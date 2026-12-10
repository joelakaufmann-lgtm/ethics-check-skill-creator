import re, sys, os, html, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import html_to_text
SRC = sys.argv[1]; OUT = sys.argv[2]
TOPICS = [
 ("Confidentiality", r"confiden|privileged information|secrets"),
 ("Conflicts of interest", r"conflict|adverse|former client|opposing part|dual representation"),
 ("Imputation and screening", r"imput|screen|disqualif"),
 ("Fees and fee division", r"\bfees?\b|contingen|referral|division of|fee-splitting|split"),
 ("Trust accounts and client property", r"trust account|safekeep|client funds|escrow|IOLTA|client(?:'|’)s? file|client files"),
 ("Advertising and solicitation", r"advertis|solicit|letterhead|firm name|trade name|website|barratry|business card"),
 ("Communication with represented or unrepresented persons", r"represented by counsel|unrepresented|communicat\w+ with (?:a |an |the )?(?:opposing|adverse|represented)"),
 ("Candor and litigation conduct", r"candor|tribunal|perjur|false evidence|witness|discovery"),
 ("Unauthorized practice and nonlawyers", r"unauthorized practice|nonlawyer|non-lawyer|paralegal|legal assistant|layman|lay person"),
 ("Law firms, partners and employment", r"partner|associate|of counsel|law firm|departing|non-compet|sale of (?:a )?(?:law )?practice"),
 ("Government and public lawyers, judges", r"judge|prosecut|district attorney|county attorney|city attorney|public official|legislat|government"),
 ("Withdrawal and termination", r"withdraw|terminat"),
 ("Business dealings and nonlegal services", r"business transaction|title company|insurance|real estate|collection agenc|corporation"),
 ("Technology", r"email|e-mail|cloud|metadata|internet|electronic|artificial intelligence|social media"),
]
def parse(n):
    s = open(f'{SRC}/{n}.html', errors='replace').read()
    i = s.find('<h1'); j = s.find('<footer'); b = s[i:j]
    m = re.search(r'(?s)<time[^>]*>(.*?)</time>', b); date = html_to_text(m.group(1)) if m else ''
    m = re.search(r'(?s)<h1[^>]*>(.*?)</h1>', b); title = html_to_text(m.group(1)) if m else ''
    m = re.search(r'(?s)<div class="question">(.*?)</div>\s*<div class="tabs2">', b)
    q = html_to_text(m.group(1)) if m else ''
    labels = dict((k, html_to_text(v)) for k, v in re.findall(r'(?s)<button role="tab"[^>]*id="(\w+)_button"[^>]*>(.*?)</button>', b))
    panels = []
    parts = re.split(r'<div[^>]*role="tabpanel"[^>]*id="(\w+)_tab"[^>]*>', b)
    for k in range(1, len(parts), 2):
        body = parts[k + 1]
        cut = body.find('<div class="citation"')
        if cut >= 0: body = body[:cut]
        txt = html_to_text(body)
        if txt: panels.append((labels.get(parts[k], parts[k]), txt))
    return dict(n=n, date=date, q=q, panels=panels, rev=' Revised' if 'revised' in title.lower() else '')
nums = sorted(int(f[:-5]) for f in os.listdir(SRC) if f.endswith('.html'))
ops = [parse(n) for n in nums]
empty = [o['n'] for o in ops if not o['panels'] and not o['q']]
full = ["""# Opinions of the Professional Ethics Committee for the State Bar of Texas — Full Text

**Issuing body:** Professional Ethics Committee for the State Bar of Texas, whose members are appointed by the Supreme Court of Texas (Tex. Gov't Code §§ 81.091-81.095). Opinions are advisory; by statute they are not binding on the Supreme Court.

**Source:** opinion pages hosted by the Texas Center for Legal Ethics, https://www.legalethicstexas.com/resources/opinions/ (one page per opinion; Opinions 642 and 644 are published there as "Revised"), retrieved 2026-12-09. HTML converted to text without editing; section labels ("Question Presented", "Statement of Facts", "Discussion", "Conclusion") are the host's.

**Coverage:** %d opinions, numbers %d through %d.%s

**Caveats:** Each opinion applies the rules in force on its date. Older opinions apply the former Texas Code of Professional Responsibility or the earlier Canons of Ethics, and several TDRPC rules were renumbered effective October 1, 2024. Map every cited rule to the current text in `rpc.md` before relying on an opinion.

---
""" % (len(ops), nums[0], nums[-1], (" No text was found on the host's page for: " + ', '.join(map(str, empty)) + ".") if empty else "")]
rows = []; topic_map = collections.defaultdict(list); rule_map = collections.defaultdict(list)
for o in ops:
    alltext = o['q'] + '\n' + '\n'.join(t for _, t in o['panels'])
    full.append(f"\n## Opinion {o['n']}{o['rev']} ({o['date']})\n")
    if o['q']: full.append(f"**Question Presented**\n\n{o['q']}\n")
    for lab, txt in o['panels']: full.append(f"**{lab}**\n\n{txt}\n")
    # caption: the question, or for older opinions the first all-caps caption line
    cap = re.sub(r'\s+', ' ', o['q']).strip()
    if not cap:
        for line in alltext.split('\n'):
            l = line.strip()
            if len(l) > 8 and l.upper() == l and re.search(r'[A-Z]{4}', l) and not re.search(r'L\. ?Rev|Bar J', l, re.I):
                cap = l; break
    if len(cap) > 220: cap = cap[:217].rsplit(' ', 1)[0] + '...'
    cap = cap.replace('|', '/')
    rules = sorted(set(re.findall(r'\bRules? (\d\.\d{2})', alltext)), key=lambda x: float(x))
    old = sorted(set(re.findall(r'\bDR ?(\d-\d{3})', alltext)))
    canons = sorted(set(re.findall(r'\bCanons? (\d{1,2})\b', alltext)), key=int)
    cite = ', '.join(['Rule ' + r for r in rules] + ['DR ' + r for r in old] + ['Canon ' + c for c in canons])
    tags = [t for t, pat in TOPICS if re.search(pat, cap + ' ' + o['q'], re.I)] or [t for t, pat in TOPICS if len(re.findall(pat, alltext, re.I)) >= 3]
    for t in tags: topic_map[t].append(o['n'])
    for r in rules: rule_map[r].append(o['n'])
    rows.append(f"| {o['n']}{o['rev']} | {o['date']} | {cap} | {cite} | {'; '.join(tags)} |")
open(f'{OUT}/opinions-full.md', 'w').write('\n'.join(full))
idx = [f"""# Opinions of the Professional Ethics Committee for the State Bar of Texas — Index

**Use:** skim this index at the start of every question, then open `opinions-full.md` and read each on-point opinion in full before quoting or relying on it.

**How this index was made.** Number and date come from each opinion's page. "Question or caption" is the opinion's own Question Presented (truncated at about 220 characters) or, for older opinions with no stated question, its own headline. "Authorities cited" lists rule, DR and Canon numbers found in the opinion text by pattern-matching. "Topics" were **assigned by keyword matching** and are a discovery aid only: they can be over- or under-inclusive and say nothing about the holding.

**Reliability notes**

- {len(ops)} opinions, numbers {nums[0]} through {nums[-1]}; this table has one row per section in `opinions-full.md`.
- Older opinions apply the former Texas Code of Professional Responsibility (DR numbers) or the earlier Canons of Ethics. A "Rule N.NN" citation in an opinion dated before October 2024 may refer to a rule that has since been renumbered (for example, Safekeeping Property and Declining or Terminating Representation moved). Check `rpc.md`.
- Later opinions sometimes overrule, modify or limit earlier ones. Read forward in time on any topic and say so if two opinions conflict.
- Opinions are advisory and are not binding on the Supreme Court of Texas.

## Master table

| Op. | Date | Question or caption (from the opinion) | Authorities cited (pattern-matched) | Topics (keyword-assigned) |
|---|---|---|---|---|
"""]
idx.append('\n'.join(rows))
idx.append("\n\n## Topic cross-reference (keyword-assigned)\n")
for t, _ in TOPICS:
    idx.append(f"- **{t}:** " + ', '.join(map(str, topic_map[t])))
idx.append("\n## Rule cross-reference (TDRPC numbers as cited in each opinion; numbering may predate the 2024 renumbering)\n")
for r in sorted(rule_map, key=lambda x: float(x)):
    idx.append(f"- **Rule {r}:** " + ', '.join(map(str, rule_map[r])))
open(f'{OUT}/opinions-index.md', 'w').write('\n'.join(idx) + '\n')
print('opinions', len(ops), 'range', nums[0], nums[-1], 'missing numbers', sorted(set(range(nums[0], nums[-1] + 1)) - set(nums))[:20], 'empty', empty[:20])
print('no caption', sum(1 for r in rows if r.split('|')[3].strip() == ''), 'no topics', sum(1 for r in rows if r.split('|')[5].strip() == ''))
for f in ['opinions-full.md', 'opinions-index.md']: print(f, os.path.getsize(f'{OUT}/{f}'))

"""Build five references from the December 12 Part IV capture. No network.
python3 -I tools/build_sc.py /path/to/sc-practice-of-law /new/ethics-check-sc/references
"""
import hashlib
import json
from pathlib import Path
import re
import sys

INDEX = 'https://www.sccourts.org/resources/judicial-community/court-rules/'
MANIFEST = 'deb90b3ac00aa95457789118c6ef51b1fa08ac6e9327c965ada928539b0d14ce'
RULES = 'fd201c498bab2470742bdf4a9149a8c6ec74aaa1aa50bfa6062ae7a4d69c841c'
BAR = 'https://www.scbar.org/for-lawyers/quicklinks/legal-resources/ethics-advisory-opinions/'
OPINIONS = """# South Carolina Bar Ethics Advisory Committee · selected index

Reviewed December 16, 2026 using the [public directory]({bar}) and the linked publications. These are lookup terms, not titles or holdings. No complete series, exact issue dates, withdrawal or supersession checks. Match the identifier, status and facts at the publisher. The Committee disclaims disciplinary authority. Check the Supreme Court rules and decisions independently.

| Number | Topic | Rule checks | Original |
|---|---|---|---|
| 25-01 | ACH debits from trust for a federal agency payment | RPC 1.15 and Rule 417, especially Rules 1, 2 and 5 | [Bar](https://www.scbar.org/media/3ljlgz24/eao-25-01-final.pdf) |
| 25-02 | Local co-counsel, alternative business structures and fees | RPC 1.5, 5.4, 5.5, 8.4 and 8.5 | [Bar](https://www.scbar.org/media/l33jrxhj/eao-25-02-final.pdf) |
| 26-01 | Title searches, scope of engagement and lenders | Start with RPC 1.2 and check the complete opinion for other rules | [Bar](https://www.scbar.org/media/rzial3el/eao-26-01-final.pdf) |

Do not combine this series with judicial advisory opinions. Recheck changes after issuance, including the November 2026 amendment to Comment 4 to RPC 1.15 when a charging lien is involved.
""".format(bar=BAR)


def build(src, dest):
    manifest = (src / 'manifest.json').read_bytes()
    if hashlib.sha256(manifest).hexdigest() != MANIFEST:
        raise ValueError('Review changed SC inventory before rebuilding')
    groups = {'rpc': [], 'disciplinary-procedure': [], 'admission-discipline': []}
    digest = hashlib.sha256()
    for row in json.loads(manifest)['files']:
        name = row['path']
        if name.startswith('appendices/'):
            continue
        file = src / name
        if file.is_symlink() or not file.resolve().is_relative_to(src.resolve()):
            raise ValueError(name)
        raw = file.read_bytes()
        digest.update(hashlib.sha256(raw).digest())
        body = raw.decode().split('---\n', 2)[2].strip()
        if not body.startswith('# ' + row['title']) or row['source_url'] not in body:
            raise ValueError('Source heading or address mismatch ' + name)
        # The HTML named anchors did not survive the original conversion.
        body = re.sub(r'(?<=\])\(#_ftn(?:ref)?\d+\)', '', body)
        key = {'rule-407': 'rpc', 'rule-413': 'disciplinary-procedure'}.get(
            name[:8], 'admission-discipline')
        groups[key].append('#' + body)
    if digest.hexdigest() != RULES or [len(v) for v in groups.values()] != [62, 35, 54]:
        raise ValueError('Part IV text or inventory changed')
    descriptions = {
        'rpc': 'Rule 407 · Preamble, Scope, professional conduct rules and comments',
        'disciplinary-procedure': 'Rule 413 · Rules for Lawyer Disciplinary Enforcement',
        'admission-discipline': 'Other Part IV rules · admission, governance, trust accounts and related matters'}
    dest.mkdir(parents=True, exist_ok=False)
    for key, pages in groups.items():
        header = f"""# South Carolina · {descriptions[key]}

**Partial research copy.** {len(pages)} entries from the supplied December 12, 2026 Markdown capture of the [Judicial Branch’s Part IV]({INDEX}). Individual source links and amendment notes follow. Check the official text, later orders and effective dates before applying it. Comments guide interpretation. Paragraph nesting and footnote formatting are unofficial. Appendices, forms and separate orders are outside this file.

See rpc.md for Rule 407, disciplinary-procedure.md for Rule 413 and admission-discipline.md for the other Part IV rules including Rules 402, 404, 412, 416 and 417.

"""
        (dest / (key + '.md')).write_text(header + '\n\n'.join(pages) + '\n', encoding='utf-8')
    (dest / 'opinions-index.md').write_text(OPINIONS, encoding='utf-8')
    (dest / 'opinions-full.md').write_text(
        '# South Carolina Bar · no full opinion texts\n\nFive historical [State Ethics Commission texts](state-ethics.md) address public lawyers. The separate Bar series has '
        'three locators in [the index](opinions-index.md). Reuse rights were not established. '
        f'Consult the [South Carolina Bar]({BAR}) for originals and current status.\n', encoding='utf-8')


if __name__ == '__main__':
    build(*map(Path, sys.argv[1:]))

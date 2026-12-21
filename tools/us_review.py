"""Check the December 20 source review and render the U.S. review table offline."""
from collections import Counter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'example-skills'
REPORT = ROOT / 'docs/us-source-review.md'
SECTION = '## December 20, 2026 source review'
TOPICS = ('Confidentiality', 'Current clients', 'Safekeeping')
PREFIX = dict(fl='Rule 4-', mo='Rule 4-', ia='Rule 32:', ut='Rule 3-', vi='Rule 211.',
              wi='SCR 20:', pr='Regla ', ks='KRPC ', tn='RPC ', nj='RPC ', wa='RPC ',
              md='Md. Rule 19-30', ne='§ 3-50', sc='Rule 407, SCACR — RPC ', az='ER ')
SPLIT = dict(vi=['1.15'] + [f'1.15-{i}' for i in range(1,7)],
             ga=['1.15(I)', '1.15(II)', '1.15(III)'], wa=['1.15A', '1.15B'],
             il=['1.15', '1.15A', '1.15B', '1.15C'], co=['1.15' + s for s in 'ABCDE'],
             nc=['1.15-' + str(i) for i in range(1, 5)], **{'or':['1.15-1','1.15-2']})
LIMITS = {
    'as': 'Incorporation only. Confirm the ABA edition.',
    'mp': 'Incorporation only. Check the applicable ABA text and local exceptions.',
    'dc': 'Selected orders only. Verify the full current provisions.',
    'md': 'Research notes and excerpts only.',
    'az': 'Read the dated conflict order separately. Supplement the historical safekeeping selection with [ER 1.15(g) in R-23-0006](references/conduct-orders.md) and verify the current edition.',
    'ok': 'External confidentiality and conflicts texts. Foundation copy for funds.',
    'ky': 'Connector text for 1.6 and 1.7. Dated quotation for 1.15.',
    'nj': 'Unconfirmed connector text.',
    'mo': 'Unconfirmed connector text.',
    'vt': 'Historical base with later order notes.',
    'co': 'Read subsequent orders ahead of the 2023 volume.',
    'wy': 'Select the correct version at September 21, 2026.',
    'fl': 'See separate trust accounting rules for substantive requirements.',
}


def locators(folder):
    """Locate the operative headings, never an unanchored match in a contents list."""
    code = folder.name[-2:]
    values = []
    for i, number in enumerate(('1.6','1.7','1.15')):
        name = 'nrpc' if code == 'nv' else 'rpc'
        prefix = PREFIX.get(code, 'Rule ')
        ids = SPLIT.get(code, [number]) if i == 2 else [number]
        if code in ('as', 'mp'):
            prefix, ids = '', ['HCR Rule 104' if code == 'as' else 'Rule 3']
        elif code == 'nm':
            prefix, ids = '', ['Rule 16-' + ('106','107','115')[i] + ' NMRA']
        elif code == 'ky':
            prefix, ids = '', [f'SCR 3.130({number})']
            if i == 2:
                name = 'safekeeping'
        elif code == 'tx':
            ids = [('1.05','1.06','1.15')[i]]
        elif code == 'dc':
            name = 'conduct-2015' if i == 2 else 'conduct-orders'
        elif code == 'az' and i == 1:
            name = 'conduct-orders'
        elif (code == 'az' and i == 0) or (code == 'ok' and i < 2):
            values.append(f'External {prefix}{number}')
            continue
        elif code == 'ok':
            prefix = 'Foundation copy of Rule '
        lines = (folder / 'references' / (name + '.md')).read_text(encoding='utf-8').splitlines()
        points = []
        for rule in ids:
            start = '' if code in ('nv', 'ca', 'dc') else r'#{2,3} '
            pattern = re.compile('^' + start + re.escape(prefix + rule) + r'(?=$|[ .:–-])')
            hits = [n for n,s in enumerate(lines, 1) if pattern.match(s)]
            if code == 'ca':
                hits = [n for n in hits if not re.search(r'\d$|was amended', lines[n-1])]
            if code == 'vi' and rule == '1.15':
                hits = [n for n in hits if ' Generally' in lines[n-1]]
            expected = 2 if (code, i) in {('wy', 2), ('dc', 0)} else 1
            if len(hits) != expected:
                raise ValueError(f'{code} {rule} found on lines {hits}, expected {expected} heading(s)')
            points.extend(map(str, hits))
        label = (prefix + ids[0]).removeprefix('Foundation copy of ').removeprefix('Rule 407, SCACR — ')
        if len(ids) > 1:
            label += ' through ' + ids[-1]
        values.append(f'[{label}](references/{name}.md) · ' + ('line ' if len(points) == 1 else 'lines ') + ', '.join(points))
    return values


def table(folder):
    values = locators(folder)
    return '\n'.join(['| Topic | Local starting line |', '|---|---|',
                      *(f'| {topic} | {v} |' for topic,v in zip(TOPICS,values)), '',
                      LIMITS.get(folder.name[-2:], 'Check the applicable edition and later amendments.')])


def report():
    rows, counts = [], Counter()
    for folder in sorted(LIB.glob('ethics-check-??'), key=lambda f: (f.name != 'ethics-check-nv', f.name)):
        code = folder.name[-2:]
        notes = (folder / 'BUILD-NOTES.md').read_text(encoding='utf-8')
        if notes.count(SECTION) != 1:
            raise ValueError(f'{code}: missing or repeated review')
        record = notes.split(SECTION)[1].strip()
        finding = record.split('\n')[0]
        if not re.match(r'^\*\*(Comparison|Local|Publication|Rebuild)\.\*\* \[.+?\]\(https://', finding):
            raise ValueError(f'{code}: missing source or verification level')
        if table(folder) not in record:
            raise ValueError(f'{code}: recheck rule locators')
        instructions = (folder / 'SKILL.md').read_text(encoding='utf-8')
        if '[December 20 review](BUILD-NOTES.md)' not in instructions:
            raise ValueError(f'{code}: unlinked review')
        if code != 'nv' and finding not in instructions:
            raise ValueError(f'{code}: instructions disagree with the review')
        page = (ROOT / 'wiki/jurisdictions' / f'{code}.md').read_text(encoding='utf-8')
        if SECTION + '\n\n' + finding not in page:
            raise ValueError(f'{code}: wiki disagrees with the review')
        name = re.search('^title: (.+)$', page, re.M)[1]
        counts[finding.split('.')[0][2:]] += 1
        rows.append(f'| [{name}](../example-skills/{folder.name}/BUILD-NOTES.md#december-20-2026-source-review) | {finding} |')
    if len(rows) != 56:
        raise ValueError('Expected 56 U.S. jurisdictions')
    return f"""# U.S. source review · December 20, 2026

[Nevada findings](../example-skills/ethics-check-nv/BUILD-NOTES.md) · [Improvement plan](us-source-improvement.md) · [Collection checklist](us-completion-plan.md)

**Start with the [50-state rebuild register](../wiki/rebuild/index.md).** It includes Nevada and the second pass for the other 49 states. The table below preserves the initial checks, including the District of Columbia and five territories. Later comparisons, source editions and open issues are in the linked state records. See [reproduction instructions](../tools/README.md#december-20-state-rebuilds).

## First pass

Open a jurisdiction for the exact file and starting lines for confidentiality, current-client conflicts and client funds. These are navigation checks. They do not establish the current law. Each result below applies only to the described material.

| Level | Jurisdictions | Evidence |
|---|---:|---|
| Rebuild | {counts['Rebuild']} | Nevada’s four Legislature files and three court PDFs produced two rulebooks, a privilege and discovery selection and a remote-practice supplement. |
| Comparison | {counts['Comparison']} | A specific provision, date, document or set of identifiers was compared with the publisher. |
| Publication | {counts['Publication']} | A targeted publisher record was reviewed for a date, scope, status or research route. |
| Local | {counts['Local']} | The finding relies on local evidence. The link is a lead for further checks. |

Before the second pass, the offline replay reproduced 204 base reference files across 51 jurisdictions from the December archive and later input folders. The separate Nevada replay reproduced four more. The other imported skills (Arizona, California, New York and Washington) received targeted checks only in that pass. The base replay excludes some supplements and manually prepared files. No blanket update to reuse permissions, case treatment or effective dates is implied.

## Findings and limits

| Jurisdiction | Dated check and remaining action |
|---|---|
""" + '\n'.join(rows) + '\n'


if __name__ == '__main__':
    result = report()
    if sys.argv[1:] == ['--write']:
        REPORT.write_text(result, encoding='utf-8')
    elif sys.argv[1:] or result != REPORT.read_text(encoding='utf-8'):
        raise SystemExit('Review the differences before running tools/us_review.py --write')
    print('56 jurisdictions, 168 topic routes and source review table checked')

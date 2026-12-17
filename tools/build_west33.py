"""Rebuild six factual opinion finding aids from local browser captures.

python3 -I tools/build_west33.py SOURCE NEW_STAGE
SOURCE contains Chrome body text ak.txt and co.txt, visible anchor pairs
az.links and nm.links as JSON [label, href] arrays, and sdy.json with
[year, visible tab text] pairs. ND uses the checked-in SBAND rule index.
Never include extracted abstracts or private opinion text in this output.
"""
from collections import defaultdict
import json
from pathlib import Path
import re
import sys

LIBRARY = Path(__file__).resolve().parents[1] / 'example-skills'
PAGES = {
    'ak': 'https://alaskabar.org/ethics-discipline/ethics-opinions/adopted-ethics-opinions-topical/',
    'az': 'https://www.azcourts.gov/cld/Ethics-Advisory-Committee/Opinions-Issued-by-the-Committee',
    'co': 'https://www.cobar.org/ethicsopinions',
    'nd': 'https://www.sband.org/for-lawyers/legal-resources/ethics-and-opinions',
    'nm': 'https://www.sbnm.org/Leadership/Committees/Ethics-Advisory-Committee/Ethics-Advisory-Opinions',
    'sd': 'https://www.statebarofsouthdakota.com/ethics-opinions/',
}


def table(code, title, note, labels, rows):
    assert rows and all(len(r) == len(labels) and '|' not in ''.join(r) for r in rows)
    lines = [f'# {title}', '',
             f'[Publisher directory]({PAGES[code]}) · [Earlier inventory](opinions-index.md) · December 16, 2026.',
             '', note, '',
             'Identifiers only. Read the original, confirm the issuer and check amendment, '
             'withdrawal, applicable rules and subsequent treatment before describing advice. '
             'Public access alone does not establish a right to reproduce the text.', '']
    for row in [labels, ['---'] * len(labels), *rows]:
        lines.append('| ' + ' | '.join(row) + ' |')
    return '\n'.join(lines) + '\n'


def alaska(src):
    lines = (src / 'ak.txt').read_text(encoding='utf-8').splitlines()
    start = lines.index('Accountants', lines.index('Topics:') + 1)
    end = lines.index('Witness', start) + 1
    topic = {s.strip().casefold(): s.strip() for s in lines[start:end] if s.strip()}
    groups = defaultdict(list)
    # The top list uses the singular while the heading uses plural.
    topic['communications with retained experts'] = 'Communications with Retained Experts'
    current = None
    for s in lines[end:lines.index('Back To The Top')]:
        s = s.strip()
        if s.casefold() in topic:
            current = topic[s.casefold()]
        elif (m := re.match(r'^(\d{2,4}-\d+)\b', s)):
            assert current
            if m[1] not in groups[current]:
                groups[current].append(m[1])
    ids = {i for items in groups.values() for i in items}
    old = (LIBRARY / 'ethics-check-ak/references/opinions-index.md').read_text(encoding='utf-8')
    chrono = set(re.findall(r'^\| (\d+-\d+) \|', old, re.M))
    assert len(chrono) == 144 and '2026-1' in groups['Withdrawal']
    rows = [(k, ', '.join('76-4 (cross-reference in 89-2)' if i == '76-4' else i for i in v))
            for k, v in groups.items()]
    return table('ak', 'Alaska · Opinions by subject',
                 f'The topical directory yielded {len(ids)} distinct number strings under {len(rows)} topics. '
                 'A number can appear in several groups. The chronological list is the starting point for '
                 'adoption and status. Some labels may be erroneous or use different numbering. '
                 'The 148 strings include one continuation reference to 76-4 in the withdrawal note for 89-2. '
                 'Only 147 distinct number strings begin their own listings. Compare 2001-1 with 2001-01. '
                 'Check the original before matching either way.\n\n'
                 'Topical only — ' + (', '.join(sorted(ids - chrono)) or 'none') +
                 '\n\nChronological only — ' + (', '.join(sorted(chrono - ids)) or 'none'),
                 ['Topic', 'Listed numbers'], rows)


def colorado(src):
    rows = {}
    for line in (src / 'co.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\d{1,3})\s+', line)
        if not m:
            continue
        if m[1] in rows:
            break  # The default list repeats under other views.
        flags = [flag for flag in ('withdrawn', 'revised', 'amended', 'addendum')
                 if flag in line.lower()]
        dates = re.findall(r'\b(?:\d{1,2}[-/]){1,2}\d{2,4}\b|\b(?:19|20)\d\d\b', line)
        rows[m[1]] = (m[1], ', '.join(flags) or '—', ', '.join(dates) or '—')
    assert len(rows) == 124 and rows['65'][1] == 'withdrawn' and '151' in rows
    return table('co', 'Colorado · Formal opinion status checks',
                 '124 numbered lines from the first directory view. Check each number on the publisher page. '
                 'Flags are literal status keywords found on the same line. Numeric date fragments and years '
                 'are search clues and can include references to other documents. No flag establishes present '
                 'validity. For 136 also read the directory’s separate ABA 496 note. For 151 reconcile '
                 'the adoption date and the later PDF listing.',
                 ['Number', 'Directory flags', 'Date clues in printed order'], list(rows.values()))


def links(src, code):
    anchors = json.loads((src / f'{code}.links').read_text(encoding='utf-8'))
    pairs = [(n.strip(), url) for n, url in anchors if '.pdf' in url.lower()]
    rows = list(dict.fromkeys(pairs))
    if code == 'az':
        assert len(rows) == 10 and all(re.fullmatch(r'EO-\d\d-\d+(?:/\d+)*', n) for n, _ in rows)
        return table('az', 'Arizona · Court committee opinions',
                     'Ten PDF listings from the Supreme Court’s Ethics Advisory Committee. The combined '
                     '19-0004/0005/0007 label links to one document. Check the status of 19-0010 because '
                     'its filename refers to a draft. Keep this court committee directory separate from '
                     'the 297 historical State Bar identifiers and the unauthorized practice series.',
                     ['Committee label', 'Court file'], [(n, f'<{u}>') for n, u in rows])
    assert len(pairs) == 275 and len(rows) == 102
    by_url, by_number = defaultdict(list), defaultdict(list)
    for n, u in rows:
        assert re.fullmatch(r'\d{4}-\d+', n) and u.startswith('https://www.sbnm.org/')
        by_url[u].append(n)
        by_number[n].append(u)
    assert len(by_url) == 97 and len(by_number) == 100
    return table('nm', 'New Mexico · Advisory opinion directory',
                 'The 275 visible PDF links collapse to 102 distinct number and URL pairs, '
                 '100 printed labels and 97 destinations. Preserve all variants. The labels 1984-5 '
                 'and 2001-1 each lead to two files. Some URLs also have multiple labels. '
                 'Compare each PDF caption with its directory entry before citing the year or number.',
                 ['Listed identifier', 'Labels pointing to this address', 'Publisher file'],
                 [(n, ', '.join(by_url[u]), f'<{u}>') for n, u in sorted(rows, reverse=True)])


def south_dakota(src):
    tabs = json.loads((src / 'sdy.json').read_text(encoding='utf-8'))
    rows = []
    for year, visible in tabs:
        for line in visible.splitlines():
            if (m := re.match(r'^(\d{4}-\d+)\b', line)):
                numbers = re.findall(r'\b[1-8]\.\d{1,2}\b', line)
                rows.append((year, m[1], ', '.join(dict.fromkeys(numbers)) or '—'))
    assert len(tabs) == 34 and len(rows) > 100
    return table('sd', 'South Dakota · Ethics opinion year tabs',
                 f'{len(rows)} number lines on {len(tabs)} year tabs. Use the tab, then find the '
                 'number on the Bar page. Rule numbers are numeric search clues on the same line. '
                 'Some older tabs provide only identifiers. A gap or missing rule number does not '
                 'establish that a topic was omitted or an opinion was withdrawn.',
                 ['Tab', 'Printed number', 'Rule clues'], rows)


def north_dakota():
    src = (LIBRARY / 'ethics-check-nd/references/opinions-index.md').read_text(encoding='utf-8')
    rows = re.findall(r'^\| \[([^\]]+)\].*? \| (.*?) \| <(https://[^>]+)> \|$', src, re.M)
    by_label, by_url = defaultdict(set), defaultdict(set)
    for rule, label, url in rows:
        by_label[label].add(url)
        by_url[url].add(label)
    assert len(rows) == 359 and len(by_url) == 226
    issues = [(label, rule, ', '.join(sorted(by_url[url])), f'<{url}>') for rule, label, url in rows
              if len(by_label[label]) > 1 or len(by_url[url]) > 1]
    return table('nd', 'North Dakota · Ambiguous opinion links',
                 f'Screen of 359 references in the SBAND index. {sum(len(v)>1 for v in by_label.values())} '
                 'exact labels lead to multiple URLs, while '
                 f'{sum(len(v)>1 for v in by_url.values())} destination has multiple labels. '
                 'These are review flags, not a conclusion that any opinion was duplicated. Resolve '
                 'the title page and date of each PDF, check short and long years, and verify revisions.',
                 ['Listed identifier', 'Rule', 'Labels at this URL', 'Publisher file'], sorted(issues))


if __name__ == '__main__':
    source, stage = map(Path, sys.argv[1:])
    documents = {'ak': alaska(source), 'co': colorado(source), 'sd': south_dakota(source),
                 'az': links(source, 'az'), 'nm': links(source, 'nm'), 'nd': north_dakota()}
    stage.mkdir(parents=True, exist_ok=False)
    for code, body in documents.items():
        out = stage / f'ethics-check-{code}' / 'references'
        out.mkdir(parents=True)
        (out / 'opinion-locators.md').write_text(body, encoding='utf-8')

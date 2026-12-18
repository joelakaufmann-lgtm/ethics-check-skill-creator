"""Check the Maine opinion attachment ledger and render the research guide.

python3 -I tools/build_me_attachments.py CAPTURES NEW_FILE
CAPTURES contains the 55 reviewed PDF files named ROW-TIMESTAMP.bin.
No network access or redistribution of the attached documents is needed.
"""
import csv
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys


HERE = Path(__file__).resolve().parent
REFERENCES = HERE.parent / 'example-skills/ethics-check-me/references'
INDEX = 'https://www.mebaroverseers.org/attorney_services/ethics_opinions.html'
HOST = 'https://www.maine.gov/tools/whatsnew/attach.php'
ORIGINAL = 'https://www.mebaroverseers.org/attorney_services/opinion.html?id=2261243'


def records():
    with (HERE / 'maine-attachments.csv').open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def verify_copy(folder, row):
    path = folder / f"{row['row']}-{row['capture']}.bin"
    data = path.read_bytes()
    if not data.startswith(b'%PDF-') or sha256(data).hexdigest() != row['sha256']:
        raise ValueError(f'Check identity and edition of {path.name}')
    rendered = subprocess.check_output(['pdftotext', '-layout', '-enc', 'UTF-8', path, '-'])
    if rendered.count(b'\f') != int(row['pages']) or len(rendered.strip()) < 650:
        raise ValueError(f'Check pages and extractability of {path.name}')


def render(rows, folder=None):
    index = (REFERENCES / 'opinions-index.md').read_text(encoding='utf-8')
    filings = {r[0][1:]: r for line in index.splitlines() if line.startswith('| #')
               for r in [line[2:-2].split(' | ')]}
    expected = [n for n, entry in filings.items() if n != '221' and entry[4]] + ['226']
    if len(expected) != 55 or [r['row'] for r in rows] != expected:
        raise ValueError('Check the 54 labeled rows and separate unlabeled link')
    groups = {}
    lines = [
        '# Maine opinion archive', '',
        f'[Board index]({INDEX}) · Reviewed December 17, 2026', '',
        'Start with the original opinion and check its later treatment. The Board’s third column has '
        '54 labeled links to 51 distinct PDFs. Three pairs share a file (#77 and #86, #151 and #170, '
        '#183 and #194). An additional link without a label in row #226 leads to a payment apps opinion. '
        'A linked file can be an opinion copy, a joint article or a later review.', '',
        'The numbers at left identify **Board rows**. The dates beside them come from the labels. '
        'The June 2015 link in row #61 says #85 but discusses #61, #30 and #98. The April 2015 link in '
        'row #85 covers newsletters. These research checks are original notes. Open the archived source '
        'before quoting it. Check current rules and vacatur notices independently.', '',
        'For #58 compare the Title 19-A citations on p. 1 with Maine’s '
        '[Title 17-A § 38](https://legislature.maine.gov/statutes/17-A/title17-Asec38.html) and '
        '[§ 39](https://legislature.maine.gov/statutes/17-A/title17-Asec39.html). '
        'For #221 compare footnote 1 with [30-A § 256](https://legislature.maine.gov/statutes/30-A/title30-Asec256.html).', '',
        '## Opinion and attachment lookup', '',
        '| Board row | Archived publication | Research check |', '|---|---|---|',
        f'| [#221]({ORIGINAL}) | [March 2020 opinion](https://web.archive.org/web/20210116212933/{ORIGINAL}) '
        '| Four matching copies · Check conflicts and supervision during a firm-funded assignment to a district attorney’s office and on return. The live body is blank. |',
    ]
    for row in rows:
        n, stamp, identifier = row['row'], row['capture'], row['id']
        _, _, _, _, label, url = filings[n]
        if not identifier.isdigit() or not url.endswith('?id=' + identifier):
            raise ValueError(f'Check Board record for row {n}')
        datetime.strptime(stamp, '%Y%m%d%H%M%S')
        if not re.fullmatch(r'[0-9a-f]{64}', row['sha256']):
            raise ValueError(f'Invalid digest for row {n}')
        groups.setdefault(row['sha256'], []).append(n)
        check = row['check']
        locator, sep, note = check.partition(' · ')
        pages = [int(v) for v in re.findall(r'\d+', locator)]
        if (not sep or not pages or min(pages) < 1 or max(pages) > int(row['pages'])
                or '|' in check or not note):
            raise ValueError(f'Review the research check for row {n}')
        if folder is not None:
            verify_copy(folder, row)
        name = re.sub(r'^.*?(?=January|February|March|April|May|June|July|August|September|October|November|December)',
                      '', label).rstrip('])') if label else 'Unlabeled link'
        archive = f'https://web.archive.org/web/{stamp}id_/{HOST}?id={identifier}&an=1'
        lines.append(f"| [#{n}]({url}) | [{name} · PDF]({archive}) | {check} |")
    if [pair for pair in groups.values() if len(pair) > 1] != [['77','86'], ['151','170'], ['183','194']]:
        raise ValueError('Recheck the shared documents')
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    source, output = map(Path, sys.argv[1:])
    guide = render(records(), source)
    with output.open('x', encoding='utf-8') as stream:
        stream.write(guide)

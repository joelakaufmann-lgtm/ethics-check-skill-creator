"""Stage New Jersey court rule research copies and committee opinions.

Run python3 -I tools/build_nj_east33.py CAPTURES NEW_REFERENCE_DIR
Use the listed State Library PDFs and one Descrybe document-order JSON per
rule, e.g. r21-6.json. Keep original passage strings in chunks, version_id
as id, citation, url, total_chunks as total, and char_count as chars.
"""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys


OPINIONS = [
    ('735', 'Keyword advertising, modified by the Court in 2025', 'June 25, 2019', '79144',
     'https://dspace.njstatelib.org/server/api/core/bitstreams/70b2a926-846d-450a-9d3e-16da85aa973a/content',
     '0b2f578aa9783834bdea5f08b688a46e4a7cf12234684506e9dd4515d59297ee'),
    ('735 Supplement', 'Landing-page disclaimer after Supreme Court review', 'December 8, 2025', '151951',
     'https://dspace.njstatelib.org/server/api/core/bitstreams/7c6986cb-65ab-4e9d-af56-1cd31c518fbd/content',
     '2c6b1838599bb4b01b3dc5c5cc51908d226a9fca73f98b3ab45cd5d64f2073b6'),
    ('740', 'UPL 58 · Companies offering legal services', 'June 21, 2021', '77284',
     'https://dspace.njstatelib.org/server/api/core/bitstreams/7f758085-2c3b-494f-84fb-cc48d2d0da96/content',
     'd5c554c436adbdf187cf7b81b5586bab563ecd77cdd7dfe436cc62af3b109f00'),
    ('741', 'CAA 47 · Referral payments and purported marketing leads', 'June 21, 2021', '77283',
     'https://dspace.njstatelib.org/server/api/core/bitstreams/ee905d48-4008-4547-b3c7-f28fe0ccbdc6/content',
     '241e592057385999ae9c1399d4391d84683d7345e22faf1b123e5245e373486e'),
    ('742', 'UPL 59 · Remote work from a New Jersey home', 'October 6, 2021', '78618',
     'https://dspace.njstatelib.org/server/api/core/bitstreams/fe6fff03-210b-4130-bbf4-3906fc2042b9/content',
     'fd4df0108ade131ad3312a2486f8c5d8ca83d0ba4f0c1849000d91a69a5d884d'),
]
DISCIPLINE = ['20', *(f'20-{i}' for i in range(1, 16)), '20-15A', *(f'20-{i}' for i in range(16, 24))]
PRACTICE = ['19-6', '21-1', '21-6', '24-1', '24-2', '24-3', '24-4']
NOTICE = """**Unconfirmed court rule copies.** Retrieved through Descrybe on December 16, 2026. The [Judiciary](https://www.njcourts.gov/attorneys/rules-of-court) refused access from this research session. Check every rule against the official text, effective dates and later orders before relying on it. These are selected provisions. Missing numbers do not establish repeal, reservation or absence. The source links and version identifiers below are locators. Compare headings, lists, footnotes and possible page artifacts with the originals."""
SCOPE = """# New Jersey · Published ACPE opinions

The [New Jersey State Library](https://dspace.njstatelib.org/) preserves the underlying committee PDFs. These are Supreme Court Advisory Committee on Professional Ethics publications, including joint opinions with the Committee on Attorney Advertising (CAA) and Committee on the Unauthorized Practice of Law (UPL). Under [Rule 1:19-6](admission-discipline.md), check the effect on ethics committees and any Supreme Court review. The court’s interpretation controls. Verify subsequent action for every identifier. The June and October 2021 copies say “Professional Conduct” in the issuance line but identify the Advisory Committee on Professional Ethics in the caption.

**735 was modified.** Read the June 2019 publication with [In re Opinion No. 735, 260 N.J. 482 (May 22, 2025)](https://law.justia.com/cases/new-jersey/supreme-court/2025/a-61-62-19.html) and the December 2025 Supplement below. Check the required paid-search landing-page disclosure before any use. Distinguish keyword purchases from deceptive redirection. The court did not decide the latter question.

December 16, 2026 snapshot. Extracted PDF text with whitespace normalized. Verify original pagination, footnotes and symbols. Check the effective version of the cited RPC, applicable rules on multijurisdictional practice and current ethics notices. No comprehensive status check was performed."""


def rules(src, numbers, heading):
    lines = ['# New Jersey · ' + heading, NOTICE]
    for number in numbers:
        data = json.loads((src / f'r{number}.json').read_text(encoding='utf-8'))
        chunks = data['chunks']
        title = 'R. 1:' + number
        raw = '\n\n'.join(chunks)
        delta = data['chars'] - len(raw)
        if (data['citation'] != title or not raw.startswith(title + '. ') or len(chunks) != data['total']
                or not data['url'].startswith('https://www.njcourts.gov/attorneys/rules-of-court?')
                or not re.fullmatch('[a-f0-9-]{36}', data['id']) or delta not in (0, 1, -1)):
            raise ValueError(f'Reconcile {number}')
        lines += ['## ' + title, f"[Publisher locator]({data['url']}) · Descrybe version `{data['id']}` · "
                  f"{len(chunks)} passages · reported length minus rejoined length {delta}",
                  '\n'.join(line.rstrip() for line in raw.splitlines()).strip()]
    return '\n\n'.join(lines)


def build(src, stage):
    index = [SCOPE, '', 'See [the five texts](opinions-full.md).', '',
             '| ACPE | Date | Research topic | Source |', '|---|---|---|---|']
    full = [SCOPE, '[Index](opinions-index.md)']
    for no, label, date, handle, url, digest in OPINIONS:
        path = src / f'nj{handle}-0.pdf'
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Check State Library record {handle}')
        raw = subprocess.check_output(['pdftotext', '-layout', path, '-'], encoding='utf-8')
        if not re.search(r'OPINION ' + no[:3] + r'\b', raw[:900], re.I):
            raise ValueError(f'Reconcile ACPE {no}')
        index.append(f'| {no} | {date} | {label} | [PDF]({url}) |')
        full += [f'## ACPE {no} · {label}', f'[State Library PDF]({url}) · {date}']
        for i, page in enumerate(raw.rstrip('\f').split('\f'), 1):
            text = '\n'.join(line.strip() for line in page.splitlines()).strip()
            full.append(f'### PDF page {i}\n\n' + re.sub(r'\n{3,}', '\n\n', text))
    sources = {'opinions-index': '\n'.join(index), 'opinions-full': '\n\n'.join(full),
               'disciplinary-procedure': rules(src, DISCIPLINE, 'Disciplinary rules'),
               'admission-discipline': rules(src, PRACTICE, 'Opinion effect, practice, records and admission')}
    stage.mkdir(exist_ok=False, parents=True)
    for name, text in sources.items():
        (stage / (name + '.md')).write_text(text.rstrip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]))

"""Offline Georgia, Kentucky, the Carolinas and Tennessee release checks.

python3 -I tools/build_southeast_refresh.py CODE INPUT NEW_REFERENCES [--check]
See each BUILD-NOTES for the archived input layout. Requires pdftotext.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_southern_refresh import digest, flat, run, text, write
from build_advisories import carolina, paragraphs, plain, review
from build_central26 import rules
from build_court_supplements import kentucky as order
from build_court_updates import GA_ORDERS, build as court
from build_kentucky12 import render
from build_practice12 import territorial
from build_public_ethics import sc as commission
from build_sc import build as court_rules

EDITIONS = {
    'ga': '8580c2f679863c8cf16191e1e56a39ea1de832fe28c81305481e53e79395ca3f',
    'sc': '7a38ca424be91e0a03c2b0639a9b7d74e606f904fbe85d28418bab41ab6aa222',
    'ky': '58a65c3b2ac95ece355c28ba6fdea7b9fca68a12514139c6ac5d469d0031109a',
    'nc': '4eb5b92502d8fcf6df7784e3e1fced568041fd7e6a05b3e2b4c992f12b46148f',
    'tn': '1e06753ed14504651f330e1c462571f3cf801f2e55dbd6dc64a22ddc102c6c17',
}


def fingerprint(src):
    data = ''.join(f'{p.relative_to(src)} {digest(p)}\n'
                   for p in sorted(src.rglob('*')) if p.is_file() and not p.name.startswith('.'))
    return sha256(data.encode()).hexdigest()


def tennessee(src, out):
    run('tn', src, out)
    pages = text(src / 'vacatur.pdf').strip().split('\f')
    if (len(pages) != 14 or 'M2018-01932-SC-BAR-BP' not in pages[0]
            or 'we vacate' not in pages[-1] or 'except as provided otherwise' not in pages[-1]):
        raise ValueError('Check vacatur and qualifications')
    if (out / 'opinions-full.md').read_text().count('## Formal Ethics Opinion 2017-F-163') != 2:
        raise ValueError('Check both historical entries')
    body = ["""# Tennessee · Prosecutor disclosure and vacatur of 2017-F-163

[Supreme Court of Tennessee, M2018-01932-SC-BAR-BP](https://docs.tbpr.org/pub/inre-petition-to-stay-the-effectiveness-of-formal-ethics-opn%202017-f-163.pdf), August 23, 2019. Read the decision before using either [Board list entry](opinions-index.md). The disposition covers **both** entries, including the one without a status label.

Compare [RPC 3.8(d)](rpc.md) with the discussion of scope and timing at pp. 11–14. Page 14 states a qualified holding. Check applicable statutes, criminal procedure, constitutions, cases and any later rule changes. A search hit for an argument or quoted opinion in this decision does not establish that the court adopted it.

Court text by PDF page, extracted with Poppler on December 20, 2026. Check footnotes, emphasis and line breaks in the original."""]
    for i, page in enumerate(pages, 1):
        body.append(f'## PDF page {i}\n\n~~~text\n' +
                    '\n'.join(line.rstrip() for line in page.strip().splitlines()) + '\n~~~')
    write(out, 'prosecutor-disclosure', '\n\n'.join(body))


def nc_status(src):
    urls = re.findall(r'<loc>(https://www\.ncbar\.gov/[^<]+?/proposed-2026-formal-ethics-opinion-([\d-]+)/)</loc>',
                      (src / 'sitemap1.xml').read_text())
    expected = {'2': 'withdrawn', '2-1': 'published-for-comment', '3': 'adopted',
                **{str(n): 'published-for-comment' for n in (4, 5, 6)}}
    if len(urls) != len(expected) or set(k for _, k in urls) != set(expected):
        raise ValueError('Review proposal URLs')
    rows = ["""# North Carolina · 2026 Formal Ethics Opinion status

[State Bar sitemap](https://www.ncbar.gov/sitemap-1.xml) and individual pages checked December 20, 2026. The address can keep the word “proposed” after adoption. The [48-entry index](opinions-index.md) includes [2026 FEO 1](opinions-full.md), adopted October 30. This supplement adds **2026 FEO 3**, bringing the selection to 49 adopted texts. Search both files.

For FEO 2 distinguish the withdrawn version from the separate October publication for comment. Neither belongs in the adopted selection. Recheck each status before use.

| Official page | Status | Date shown |
|---|---|---|"""]
    for url, key in sorted(urls):
        raw = (src / f'proposed-{key}.html').read_text()
        title = plain(re.search(r'<h1 class="headline">(.+?)</h1>', raw, re.S)[1])
        status = re.search(r'class="statusColor ([^"]+)"', raw)[1]
        if status != expected[key]:
            raise ValueError(f'Review FEO {key} status')
        date = re.search(r'<span class="date">(.+?)</span>', raw)
        date = plain(date[1]) if date else 'Check page'
        rows.append(f'| [{title}]({url}) | {status.replace("-", " ").capitalize()} | {date} |')
        if status == 'adopted':
            if key != '3' or date != 'July 24, 2026' or not title.startswith('2026 Formal Ethics Opinion 3'):
                raise ValueError('Confirm adopted opinion')
            block = raw.split('<div class="ethicsContent">', 1)[1].split('<div class="ethicsOpinionPrevNext">', 1)[0]
            body = paragraphs(block)
            if not body.startswith('Inquiry #1:') or 'Next:' in body or 'metadata' not in body:
                raise ValueError('Check opinion body')
            entry = f'## 2026 FEO 3\n\n[{title}]({url}) · Adopted {date}\n\n{body}'
    return '\n'.join(rows) + """

Material is the property of the North Carolina State Bar. [Reprint terms](https://www.ncbar.gov/publications-resources/reprint-permission/). Only adopted opinion text follows. HTML formatting, nonbreaking spaces and paragraph breaks normalized. Navigation and separate summary omitted.

""" + entry


def north_carolina(src, out):
    run('nc', src, out)
    for name, body in carolina(src).items():
        write(out, name, body)
    write(out, 'opinions-2026', nc_status(src))


def transition(src, rpc):
    raw = text(src / '202642.pdf')
    pattern = (r'(\d+)\. Rules of the Supreme Court \(SCR\) Rule 3\.130\(([^)]+)\) is renumbered as'
               r'\s+Rule (3\.06\([^)]+\)|3\.01\.030) and shall read')
    entries = list(re.finditer(pattern, raw))
    covered = set(re.findall(r'^## SCR 3\.130\(([^)]+)\)', rpc, re.M))
    if ([int(m[1]) for m in entries] != list(range(20, 86))
            or {m[2] for m in entries} != covered | {'1.15', '5.8'}
            or entries[0][3] != '3.01.030' or 'SCR 3.01.030(1.0) Definitions' not in raw
            or 'Rule 3.130 is renumbered as Rule 3.06(1.0)' not in flat(raw)):
        raise ValueError('Review order numbering and source coverage')
    url = 'https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/202642.pdf'
    rows = [f"""# Kentucky · Future numbering in Order 2026-42

**Scheduled for July 1, 2027 until further order.** Confirm later court orders and the governing date. This is a locator for the [published order](future-order-2027.md). It does not establish that wording or commentary carries over.

Item 19, [pp. 31–32]({url}#page=31), uses 3.06(1.0) for the general professional conduct material. Item 20, [p. 36]({url}#page=36), moves the definitions to 3.01.030 and prints the heading 3.01.030(1.0). Verify those exact locators in the final compilation. Do not replace every 3.130 prefix mechanically.

The earlier copies are research aids. Confirm the rule and effective date separately. See the [safekeeping and intermediary review](safekeeping.md) for 1.15, 5.8 and deletion of 2.2. Page numbers locate the start of each renumbering instruction.

| Earlier SCR | Order destination as directed | Item | PDF page | Earlier copy |
|---|---|---|---|---|"""]
    for m in entries:
        item, number, dest = m.groups()
        page = raw.count('\f', 0, m.start()) + 1
        link = '[Connector](rpc.md)' if number in covered else '[Supplement](safekeeping.md)'
        rows.append(f'| 3.130({number}) | {dest} | {item} | [{page}]({url}#page={page}) | {link} |')
    return '\n'.join(rows)


def kentucky(src, out):
    run('ky', src, out)
    write(out, 'admission-discipline', rules(src, 'ky', 'admission'))
    write(out, 'disciplinary-procedure', rules(src, 'ky', 'discipline'))
    write(out, 'court-review', review(src, 'ky')['court-review'])
    write(out, 'opinions-full', render((src / 'kentucky.json').read_bytes()))
    write(out, 'future-order-2027', order(src))
    write(out, 'recusal', next(body for code, _, body in territorial(src) if code == 'ky'))
    run('ky_safekeeping', src / 'e458.pdf', src / '5.8.json', out.parent / 'kba')
    path = out.parent / 'kba/ethics-check-ky/references/safekeeping.md'
    (out / path.name).write_bytes(path.read_bytes())
    write(out, 'transition', transition(src, (out / 'rpc.md').read_text()))


def georgia(src, out):
    run('ga', src, out)
    court('ga', src, out.parent / 'court')
    for path in (out.parent / 'court').glob('*.md'):
        (out / path.name).write_bytes(path.read_bytes())
    index = (out / 'opinions-index.md').read_text()
    body = (out / 'opinions-full.md').read_text()
    rows = ["""# Georgia · Formal Advisory Opinion status

[The Bar’s August announcement](https://prod.gabar.org/home/2026/08/21/formal-advisory-opinion-no.-24-1-issued-pursuant-to-bar-rule-4-403) confirms that the Court approved 24-1 on August 11, 2026. The June date in the research wrapper conflicts with both that notice and the decision. Read the question about document requests through third-party vendors in the [decision and appendix](opinions-full.md). Compare the roles of the requesting lawyer and vendor and the basis for each charge.

Read [Rule 4-403](disciplinary-procedure.md) before assigning weight. Distinguish approval or modification from a denial of review. The [Handbook list](opinions-index.md) alone establishes neither approval nor continued effect. These are five of 90 entries. Always check final Georgia Reports text and later orders.

| FAO | Court register | Subject | Verification point |
|---|---|---|---|"""]
    checks = {'24-1': 'August 11, 2026. Final copy at 325 Ga. 195.',
              '22-1': 'Check the June 11, 2024 decision, governing jurisdictions and local contacts.',
              '20-1': 'May 6, 2022 correction. June 1 denial of reconsideration. Use 313 Ga. 803.',
              '16-2': 'December 12, 2017 substitute, revised April 16, 2018. Check retraction of 10-2.',
              '13-1': 'Check the September 22, 2014 decision and later closing authority.'}
    for number, docket, year, subject, *_ in GA_ORDERS:
        if f'| {number} |' not in index or f'## FAO {number} ' not in body or docket not in body:
            raise ValueError(f'Check {number} against both lists')
        rows.append(f'| {number} | [{docket}](https://www.gasupreme.gov/{year}-opinions/) | {subject} | {checks[number]} |')
    rows.extend(['', '## Court publications · December 20, 2026 retrieval', '',
                 'Use these court copies first for the four dockets below. The 16-2 attachment on PDF pages 3–7 is scanned. Read those pages in the original before relying on the research appendix. For 13-1 only the earlier [research copy](opinions-full.md) is on file. Poppler text preserves the court page divisions. Check the originals for layout and emphasis.'])
    for number, path, identifier, count in [
        ('24-1', '2026/08/s26u0157.pdf', '325 Ga. 195', 8),
        ('22-1', '2024/06/s24u0609.pdf', '319 Ga. 306', 9),
        ('20-1', '2022/05/s21u0879_sub2.pdf', '313 Ga. 803', 12),
        ('16-2', '2017/12/s17u0553.pdf', 'April 16, 2018', 2),
    ]:
        pdf = src / Path(path).name
        pages = text(pdf).strip().split('\f')
        if len(pages) != count or identifier not in pages[0]:
            raise ValueError(f'Check {number} court copy')
        url = 'https://www.gasupreme.gov/wp-content/uploads/' + path
        rows.extend(['', f'## FAO {number} · [{identifier}]({url})', '', f'SHA-256 `{digest(pdf)}`'])
        for i, page in enumerate(pages, 1):
            rows.extend(['', f'### PDF page {i}', '', block(page)])
    write(out, 'opinion-status', '\n'.join(rows))


def block(page):
    return '~~~text\n' + '\n'.join(line.rstrip() for line in page.strip().splitlines()) + '\n~~~'


def south_carolina(src, out):
    target = out.parent / 'sc'
    court_rules(src / 'part-iv', target)
    for path in target.glob('*.md'):
        (out / path.name).write_bytes(path.read_bytes())
    write(out, 'state-ethics', commission(src)['state-ethics'])
    rule = (out / 'rpc.md').read_text()
    discipline = (out / 'disciplinary-procedure.md').read_text()
    comment, = [s for s in rule.splitlines() if 'charging lien' in s.lower()]
    published = plain((src / 'rule-115.html').read_text())
    november = text(src / '2026-11-12-01.pdf')
    if flat(comment) not in flat(november) or flat(comment) not in flat(published):
        raise ValueError('Comment [4] differs from the order or published rule')
    if not all(mark in discipline for mark in ['450 days', 'January 2, 2027', 'first complaint filed']):
        raise ValueError('Check RLDE 19(g)')
    rows = ["""# South Carolina · Three 2026 amendment orders

[April 8, case 2024-000803](https://www.sccourts.org/media/opinions/advSheets/no142026.pdf#page=16). The order was effective immediately, with a separate start for filing preliminary review requests. Under [RLDE 19(g)](disciplinary-procedure.md), **January 2, 2027** is the earliest filing date. Check for a stay, action under (d), the first complaint date, the 450 days, contents and service. Review does not follow automatically. Distinguish the separate 90-day period for filing formal charges and the consent provision for a letter of caution. The judicial discipline attachment is outside this selection.

[August 26, case 2026-001461](https://www.sccourts.org/media/opinions/advSheets/no322026.pdf#page=8). Check [Rules 401 and 402](admission-discipline.md), [RPC 4.2 Comment 3 and 7.3(d)(2)–(3)](rpc.md). For solicitations, confirm telephone and address requirements against the operative text.

[November 12, case 2025-000843](https://www.sccourts.org/media/courtOrders/PDFs/2026-11-12-01.pdf). The court adopted Option 3 for RPC 1.15 Comment 4, effective immediately. The paragraph matches both the [published rule](https://www.sccourts.org/resources/judicial-community/court-rules/appellate/rule-407/rule-115/) and [December capture](rpc.md) after HTML removal and spacing normalization. Check who holds the funds and the basis for a charging lien before applying (e).

Court texts retrieved December 20, 2026. Page numbers refer to the linked PDFs. Poppler extraction. Check the publisher for subsequent action, signatures and layout."""]
    for name, first, last, docket in [('no142026.pdf', 16, 20, '2024-000803'),
                                      ('no322026.pdf', 8, 8, '2026-001461'),
                                      ('2026-11-12-01.pdf', 1, 2, '2025-000843')]:
        path = src / name
        pages = text(path).split('\f')[first - 1:last]
        if docket not in pages[0] or len(pages) != last - first + 1:
            raise ValueError(docket)
        rows.extend([f'## {docket}', f'SHA-256 `{digest(path)}`'])
        for i, page in enumerate(pages, first):
            rows.extend([f'### PDF page {i}', block(page)])
    write(out, 'amendment-orders', '\n\n'.join(rows))


def main():
    builds = {'ga': georgia, 'ky': kentucky, 'nc': north_carolina, 'sc': south_carolina, 'tn': tennessee}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('code', choices=builds)
    parser.add_argument('source', type=Path)
    parser.add_argument('references', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if fingerprint(args.source) != EDITIONS[args.code]:
        raise ValueError('Source inventory changed. Review files before updating the edition.')
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / 'references'
        out.mkdir()
        builds[args.code](args.source.resolve(), out)
        files = {f.name: f.read_bytes() for f in out.glob('*.md')}
        if args.check:
            current = {f.name: f.read_bytes() for f in args.references.glob('*.md')}
            diff = sorted(k for k in files.keys() | current.keys() if files.get(k) != current.get(k))
            if diff:
                raise SystemExit(f'Check differences in {diff}')
        else:
            args.references.mkdir(parents=True, exist_ok=False)
            for name, data in files.items():
                (args.references / name).write_bytes(data)
        print(args.code, len(files), 'references checked' if args.check else 'references staged')


if __name__ == '__main__':
    main()

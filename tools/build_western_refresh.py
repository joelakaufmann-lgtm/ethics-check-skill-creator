"""Rebuild western order indexes from the archived publications in BUILD-NOTES.

Run tools/replay.py first for the base manuscripts. Feed this program the same
source directory with the extra files named in order-review.md. No network I/O.
"""
import argparse
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess
import sys

if __package__:
    from . import build_west26
else:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_west26

PUBLICATIONS = {
    'hi': {
        'board-order.pdf': 'https://dbhawaii.org/wp-content/uploads/250712-Order-Amending-DB-Rules-22-and-8b.pdf',
        'board.html': 'https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/',
    },
    'co': {
        **{name: item[0] for name, item in build_west26.SOURCES.items() if name.startswith('co')},
        'adopted.html': 'https://www.coloradojudicial.gov/supreme-court/adopted-proposed-rule-changes?status_rule_change=adopted',
        'co_admission.pdf': 'https://www.coloradolegalregulation.com/PDF/BLE/Colorado%20Rules%20of%20Admission%20March%202026.pdf',
        'crs2023-court-rules.pdf': 'https://content.leg.colorado.gov/sites/default/files/images/olls/crs2023-court-rules.pdf',
        'rc_2023_17.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2024-01/Rule%20Change%202023%2817%29.pdf',
        'rc_2024_02.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2024-01/Rule%20Change%202024%2802%29.pdf',
        'rc_2024_06.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2024-05/Rule%20Change%202024%2806%29.pdf',
        'rc_2024_16.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2024-09/Rule%20Change%202024%2816%29.pdf',
        'rc_2024_18.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2024-10/Rule%20Change%202024%2818%29.pdf',
        'rc_2025_07.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2025-02/Rule%20Change%202025%2807%29.pdf',
        'rc_2025_14.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2025-06/Rule%20Change%202025%2814%29.pdf',
        'rc_2025_19.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2025-10/Rule%20Change%202025%2819%29.pdf',
        'rc_2025_24.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2025-12/Rule%20Change%202025%2824%29.pdf',
        'rc_2025_27.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2025-12/Rule%20Change%202025%2827%29.pdf',
        'rc_2025_29.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2025-12/Rule%20Change%202025%2829%29.pdf',
        'rc_2026_02.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2026-01/Rule%20Change%202026%2802%29.pdf',
        'rc_2026_03.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2026-01/Rule%20Change%202026%2803%29.pdf',
        'rc_2026_04.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2026-03/Rule%20Change%202026%2804%29.pdf',
        'rc_2026_14.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2026-09/Rule%20Change%202026%2814%29_0.pdf',
        'rc_2026_15.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2026-10/Rule%20Change%202026%2815%29.pdf',
        'rc_2026_16.pdf': 'https://www.coloradojudicial.gov/sites/default/files/2026-12/Rule%20Change%202026%2816%29.pdf',
    },
    'wy': {
        'lsc.html': 'https://www.lsc.gov/about-lsc/laws-regulations-and-guidance/advisory-opinions/advisory-opinion-2017-003',
        'cfr.pdf': 'https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/pdf/CFR-2025-title45-vol5-sec1610-6.pdf',
        '201603.pdf': 'https://www.wyocourts.gov/app/uploads/2025/02/201603.pdf',
        'admission-order.pdf': 'https://www.wyocourts.gov/app/uploads/2026/07/Order-Amending-Bar-Admission-Rules-6-12.pdf?v=1783531075',
        'contingent.pdf': 'https://www.wyocourts.gov/app/uploads/2025/01/RULES_GOVERNING_CONTINGENT_FEES_FR_MEMBERS_OF_THE_WYOMING_STATE_BAR-1.pdf?v=1778425080',
        'order115.pdf': 'https://www.wyocourts.gov/app/uploads/2026/07/Order-amending-Rule-1.15-of-the-Rules-of-Prof-Conduct-July-2026.pdf?v=1784914108',
        'order55.pdf': 'https://www.wyocourts.gov/app/uploads/2025/01/Order-Rules-Prof.-Conduct-Nunc-pro-tunc-Correcting-Rule-5.5c2-1.pdf?v=1778425079',
        'order61.pdf': 'https://www.wyocourts.gov/app/uploads/2026/07/Order-Amending-Rule-6.1b-of-the-Rules-of-Professional-Conduct-for-Attorneys-6.17.26.pdf?v=1783530879',
        'rule10-2026.pdf': 'https://www.wyocourts.gov/app/uploads/2025/11/Order-Amending-Rule-10-for-the-Authorized-Practice-of-Law-Effective-Jan-2026.pdf?v=1778425203',
        'rules-and-procedures-governing-admission-to-the-practice-of-law.pdf': 'https://www.wyocourts.gov/app/uploads/2025/01/Rules-and-Procedures-Governing-Admission-to-the-Practice-of-Law-eff-8.12.26.pdf?v=1784147198',
        'rules-governing-the-wyoming-state-bar-and-the-authorized-practice-of-law.pdf': 'https://www.wyocourts.gov/app/uploads/2025/01/RULES-GOVERNING-THE-WYOMING-STATE-BAR-AND-THE-AUTHORIZED-PRACTICE-OF-LAW-Nov-2021-1.pdf?v=1778425080',
        'rules-of-professional-conduct-for-attorneys-at-law.pdf': 'https://www.wyocourts.gov/app/uploads/2026/06/WY-Rules-Prof-Conduct-Eff.-9-21-26.pdf?v=1786719132',
        'wyoming-rules-of-disciplinary-procedure.pdf': 'https://www.wyocourts.gov/app/uploads/2025/01/WYOMING-RULES-OF-DISCIPLINARY-PROCEDURE-1.pdf?v=1778425081',
    },
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def text(pdf):
    data = subprocess.run(['pdftotext', '-layout', pdf, '-'], text=True, capture_output=True, check=True)
    return ' '.join(data.stdout.split())


def require(test, reason):
    if not test:
        raise ValueError(reason)


def conduct_index(code, rpc):
    sections = list(re.finditer(r'^## Rule ([\d.A-E]+)\b.*$', rpc, re.M))
    require(len(sections) == {'co': 67, 'hi': 57, 'wy': 61}[code], 'rule count')
    numbers = [m[1] for m in sections]
    repeated = {n for n in numbers if numbers.count(n) > 1}
    require(repeated == ({'6.1', '1.15'} if code == 'wy' else set()), 'rule versions')
    require({'1.6', '1.7', '1.15', '8.5'} <= set(numbers), 'missing rule')
    return [(m[1], m[0], rpc.count('\n', 0, m.start()) + 1) for m in sections]


def hawaii(src, refs, rpc, discipline):
    # A plain-text comparison cannot distinguish the struck sentence on page 4.
    require(digest(src / 'board-order.pdf') == '624302b168b64da3679f0097d6b153a9f0771e070936e1b569acd838893951d1',
            'Check Rule 8(b) against the new image')

    def listing(file):
        html = (src / file).read_text()
        require('Formal opinions are binding on all members of the bar' in html, 'weight')
        start = html.index('The following formal opinions are currently in effect')
        return html[start:html.index('INFORMAL OPINIONS', start)]
    live = listing('board.html')
    require(live == listing('db_fo.html'), 'Board listing changed')
    require(len(re.findall(r'Number (?:\d+|18 and 22):', live)) == 22, 'index rows')
    require([int(n) for n in re.findall(r'Number (\d+): Deleted', live)] == [35, 39, 49], 'deleted')
    require((refs / 'opinions-full.md').read_text().count('## Formal Opinion No.') == 19, 'opinion texts')
    order = text(src / 'board-order.pdf')
    require(order.count('Adopted June 26, 2025, effective June 26, 2025.') == 2, 'DB dates')
    require(discipline.count('### DB Rule ') == 33 and
            ' '.join(discipline.split()).count('effective October 23, 2025') >= 2, 'Board compilation')
    return """## June 26 or October 23, 2025

Compare the original amendment marks in DB No. 25-8001 with [Disciplinary Board Rules 8 and 22](disciplinary-procedure.md).

- The order records adoption and immediate effect on June 26, 2025 on pages 1, 3 and 4. Page 4 bears the July 11 signature date. The filing stamp on page 1 is July 12. Both rules in the compilation give July 12 as the amendment date and October 23 as the effective date. Obtain the controlling record before applying a deadline, especially in the intervening period.
- On page 4 the final sentence of Rule 8(b) about review of informal written opinions is struck through. Plain PDF extraction retains those deleted words. The compilation omits them. For the weight of formal opinions, distinguish the Board website’s statement that they bind bar members from the advisory wording in the rules and RSCH 2.4(e)(7).
- For discovery or hearing dates, compare the marked changes to Rule 22 on pages 1–3 with the applicable version of RSCH 2.7 and 2.12.

The Board list matched the archived listing exactly across all 22 rows. [Nineteen texts](opinions-full.md) include one joint document for 18 and 22. See the [index](opinions-index.md) for deletions 35, 39 and 49. Individual PDFs were replayed from December 12. Check later changes independently."""


def wyoming(src, refs, rpc, discipline):
    opinion = (refs / 'opinions-full.md').read_text().split('~~~text')[1].split('~~~')[0]
    listing = unescape(re.sub('<[^>]*>', ' ', (src / 'lsc.html').read_text()))
    body = listing[listing.index('QUESTION PRESENTED'):listing.index('Graduate Fellow') + len('Graduate Fellow')]
    require(''.join(opinion.split()) == ''.join(body.split()), 'LSC publication changed')
    quote = re.search(r'^> (.+)$', (refs / 'opinions-index.md').read_text(), re.M)[1]
    require(''.join(quote.split()) in ''.join(text(src / '201603.pdf').split()), '2016-03 extract')
    require(digest(src / 'cfr.pdf') == '1f7f33051d65806663a0c0e9f7359710390f3bd96077837f4953c558b7dd476e',
            'Review the text of 45 CFR § 1610.6')
    require(digest(src / 'order61.pdf') == 'cd0fcf83580eb9a6eeeb213e18169128166b19c24f856287ff4998e5a786171b',
            'Check the new Rule 6.1(b) scan')
    flat = ' '.join(rpc.split())
    correction = 'if the lawyer, or a person the lawyer is assisting, is authorized by law or order to appear in such proceeding'
    require(correction in text(src / 'order55.pdf') and correction in flat, '5.5(c)(2)')
    require('effective September 21, 2026' in text(src / 'order115.pdf'), '1.15 date')
    require('effective August 12, 2026' in text(src / 'admission-order.pdf'), 'admission date')
    require(discipline.count('## Rule ') == 37, 'discipline')
    require((refs / 'admission-discipline.md').read_text().count('## Admission Rule ') == 62, 'admission')
    for rule, phrase in [('1.15', 'Wyoming Foundation for Civil Justice'), ('6.1', 'donating in the aggregate')]:
        _, first, second = re.split(rf'(?m)^## Rule {re.escape(rule)}$', rpc)
        require(phrase not in ' '.join(first.split('##')[0].split()) and phrase in ' '.join(second.split('##')[0].split()),
                'version check ' + rule)
    return """## Choosing a version

| Effective date | Source | Where to look |
|---|---|---|
| April 15, 2024 | order55.pdf | The nunc pro tunc order corrects the February 6 order. The authorization language in Rule 5.5(c)(2) matches the corrected passage. Distinguish temporary practice from admission. |
| January 26, 2026 | rule10-2026.pdf | Use Part 4 of [admission and practice](admission-discipline.md) alongside the earlier State Bar Rule 10 in Part 2 for nonprofit entities. |
| August 12, 2026 | admission-order.pdf | Compare the attached admission amendments with the paired versions in Part 1. |
| August 17, 2026 | order61.pdf | Check the second Rule 6.1(b) and comments for voluntary giving and aggregate contributions. The order is a scan. Check markings on page 2. |
| September 21, 2026 | order115.pdf | The second Rule 1.15 names the Wyoming Foundation for Civil Justice in the IOLTA provisions. Check the order image for deletions. Rule 1.15A deals separately with client files. |

The [discipline compilation](disciplinary-procedure.md) has 37 headings for 27 numbers. Check the September 2019 split. The [opinion index](opinions-index.md) separates federal Legal Services Corporation guidance, judicial and government sources and Bar leads. A current general Bar opinion series remains unverified."""


def colorado(src, refs, rpc, discipline):
    opinions = build_west26.opinions(src, 'co')['opinions-full']
    require(re.sub(r'\n{3,}', '\n\n', opinions.strip()) + '\n' == (refs / 'opinions-full.md').read_text(),
            'Judicial ethics opinions changed')
    page = (src / 'adopted.html').read_text()
    require(re.search(r'Rule Change 2026\((\d+)\)', page)[1] == '16', 'check recent adopted list')
    require('January 15, 2027' in text(src / 'rc_2026_16.pdf'), 'future date')
    require('September 1, 2025' in text(src / 'rc_2025_14.pdf'), 'Rule 255 date')
    admissions = (refs / 'admission-discipline.md').read_text()
    require('Rule 203.6.' in admissions and '## Rule 203.6' not in admissions, 'Chapter 18 join')
    orders = re.findall(r'^\| Rule Change (\d{4}\(\d+\)) \| ([^|]+) \| ([^|]+) \|$', rpc + discipline, re.M)
    require(len(orders) == len(set(x[0] for x in orders)) == 13, 'order count')
    lines = []
    for number, rules, adopted in orders:
        filename = 'rc_' + number.replace('(', '_')[:-1] + '.pdf'
        require(number in text(src / filename), 'order mismatch ' + number)
        lines.append(f'| [{number}]({PUBLICATIONS["co"][filename]}) | {rules} | {adopted} |')
    return """## Applying the Colorado orders

Read amended portions with the unchanged parts of the 2023 volume. The first ten rows correspond to the conduct rules and the last three to [discipline](disciplinary-procedure.md). For multiple amendments, follow the effective dates and preserve portions an intervening order leaves unchanged.

| Order | Provisions | Adoption and effect |
|---|---|---|
""" + '\n'.join(lines) + """

For [admission](admission-discipline.md), Chapter 18 reflects 2026(04). Read 2026(15) separately for Rule 203.6 from October 12, 2026. The March compilation lacks a standalone 203.6 heading.

Two additional orders have different scopes. Rule Change 2025(14) concerns Rule 255 and the Office of Attorney Professional Excellence, effective September 1, 2025. Rule Change 2026(16) concerns public access Rule 3 on recording and media coverage, adopted December 10, 2026 for January 15, 2027. Neither amends the lawyer conduct rules. Consult the original orders below.

The [three judicial ethics opinions](opinions-full.md) concern dual roles. The separate Colorado Bar Association series remains external. Verify status before relying on a locator."""


def render(code, src, refs):
    rpc = (refs / 'rpc.md').read_text()
    discipline = (refs / 'disciplinary-procedure.md').read_text()
    index = conduct_index(code, rpc)
    review = {'hi': hawaii, 'wy': wyoming, 'co': colorado}[code](src, refs, rpc, discipline)
    title = {'hi': 'Hawaiʻi', 'wy': 'Wyoming', 'co': 'Colorado'}[code]
    rows = []
    for number, heading, line in index:
        flag = heading.split('[', 1)[1].rstrip(']') if '[' in heading else ''
        if code == 'wy' and number in ('1.15', '6.1'):
            flag = 'Earlier text' if not any(row.startswith(f'| {number} |') for row in rows) else 'Later text'
        rows.append(f'| {number} | {line} | {flag or "—"} |')
    inputs = []
    for name, url in PUBLICATIONS[code].items():
        label = 'Dec 9 archive' if name == 'co_admission.pdf' else 'Dec 20'
        inputs.append(f'| [{name}]({url}) | {label} | `{digest(src / name)}` |')
    return '\n'.join([
        f'# {title} · order review · December 20, 2026', '', review, '',
        '## Conduct rule locations', '',
        'Starting lines in [rpc.md](rpc.md) include reserved and repealed headings. A blank note gives no assurance of currency.', '',
        '| Rule | Line | Version or order |', '|---|---|---|', *rows, '',
        '## Source files', '',
        'See [build notes](../BUILD-NOTES.md) for original editions and access limits. Dates are retrieval dates in 2026.', '',
        '| Publication | Retrieved | SHA-256 |', '|---|---|---|', *inputs, '',
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('code', choices=PUBLICATIONS)
    parser.add_argument('source', type=Path)
    parser.add_argument('references', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = args.references / 'order-review.md'
    data = render(args.code, args.source, args.references).encode()
    if args.check:
        require(path.read_bytes() == data, 'different order review')
    else:
        path.write_bytes(data)
    print(args.code, path, sha256(data).hexdigest())


if __name__ == '__main__':
    main()

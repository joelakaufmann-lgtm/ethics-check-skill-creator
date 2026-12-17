"""Stage official advisory rulings for lawyers in public service.

Usage: python3 -I tools/build_east33.py ct|ma|nh CAPTURES NEW_REFERENCE_DIR
Source URL and filename pairs are below. Use Poppler 26.04 for PDF byte replay.
NH uses the unconfirmed court rule JSON captures described below. Verify currency separately.
"""
from hashlib import sha256
from html import unescape
from pathlib import Path
import json
import re
import subprocess
import sys


GUIDES = {
    'ct': """# Connecticut · Government lawyers and outside work

The [Office of State Ethics](https://portal.ct.gov/ethics/advisory-opinions/numerical-list-and-summaries/advisory-opinions---summaries) publishes these Citizens’ Ethics Advisory Board rulings. They interpret the state ethics code for public officials and employees. Consult [Conn. Gen. Stat. § 1-81(a)(3)](https://www.cga.ct.gov/current/pub/chap_010.htm#sec_1-81) for their effect on the Board, judicial review and the conditions on reliance. Check the original petition facts, later amendments and any revocation. Read the separate lawyer conduct rules on conflicts, confidentiality and transitions from public service, including Rules 1.6, 1.7 and 1.11.

No Connecticut Bar Association opinions or Statewide Grievance Committee advertising opinions are included. Consult the [Bar Committee on Professional Ethics](https://www.ctbar.org/news/CBAPublications/informal-ethics-opinions) and Practice Book § 2-28B for those separate inquiries. Never extrapolate a statutory public-service determination to a disciplinary clearance.

Sources checked December 16, 2026. PDF page breaks and indentation are normalized. The signature image, seals and graphic layout are omitted. Compare citations and footnotes with the originals before quoting.""",
    'ma': """# Massachusetts · Lawyers moving between government and private practice

These historical [State Ethics Commission rulings](https://www.mass.gov/info-details/state-ethics-commission-public-legal-opinions) address specific questions under the conflict of interest law, G.L. c. 268A. [G.L. c. 268B, § 3(g)](https://malegislature.gov/Laws/GeneralLaws/PartIV/TitleI/Chapter268B/Section3) governs their limited effect on the Commission. Check the precise request, good faith, completeness of the facts, amendment or revocation, and the statute applicable on the date in question. No status history is certified.

Apply S.J.C. Rule 3:07 and the relevant lawyer rules separately, including Rules 1.6, 1.7 and 1.11. These public-service rulings do not determine disciplinary liability, substitute for modern guidance or include the Boston Bar Association or Massachusetts Bar Association opinion series.

Sources checked December 16, 2026. Only the published ruling text and its footnotes are reproduced from Mass.gov. Navigation, website summaries and page design are omitted. HTML formatting and whitespace are normalized. Check citations, numbering and apparent typographical errors at the original before quoting.""",
}

RECORDS = {
    'ct': [
        ('2025-3', 'September 18, 2025', 'Outside mediation and estate drafting by a public agency lawyer',
         'ct25.pdf', 'https://portal.ct.gov/-/media/ethics/advisory_opinions/2025/advisory-opinion-no-2025-3.pdf?rev=9dceed3d7cfa416692fc584758aee8d8&hash=E1BFCBC386C0797A0B0A1B9C30994EC0',
         '8c5d8d66fa101cb7d7a874f009d0054c7082610f409d69b8ce961ea9851a5fb8'),
        ('2014-7', 'October 23, 2014', 'Former assistant attorney general changing sides',
         'ct14.pdf', 'https://portal.ct.gov/-/media/ethics/advisory_opinions/2014/advisoryopinion20147pdf.pdf?rev=9b22262ba8c7459793c05201ecb05f76&hash=47C2C6C15686ABAAAFB8DE399B13965F',
         '8e12add049619c63f30335bc16c96d15e489607739c277c597d6b586de09dbea'),
        ('2013-2', 'April 18, 2013', 'Caucus counsel representing a legislator before the FOI Commission',
         'ct13.pdf', 'https://portal.ct.gov/-/media/ethics/advisory_opinions/2013/advisoryopinion20132pdf.pdf?rev=333b687065224963b75d8bec64dbc9b4&hash=29B21D89BF385E2AC4F92E4F97374F36',
         'd34893a942c1cb693f61fe5c3e30a9ea1c633b47f9514595e62b1b19cd4ae6f5'),
    ],
    'ma': [
        ('88-21', '09/14/1988', 'State attorney serving on a city commission and moving to private work',
         'ma.html', 'https://www.mass.gov/opinion/ec-coi-88-21',
         '20ba2004fc700d0e953ad2be460a75d37cfbef9f7ef96a5953c768223fd99a7d'),
        ('87-34', '08/17/1987', 'Former government attorney and continuing regulatory proceedings',
         'ma34.html', 'https://www.mass.gov/opinion/ec-coi-87-34',
         'b7ef8fa99be2d57e3fa11ddeeba1e16de4476a47531371cfac1684d425ab5ffe'),
        ('80-45', '05/13/1980', 'Former court employee appearing as a private lawyer',
         'ma45.html', 'https://www.mass.gov/opinion/ec-coi-80-45',
         'd4ff2de70441d309b7804c5efe73c0cd6c6119f4966e6d8b3511b2a9ecbd57ae'),
    ],
}


def ruling(src, row):
    number, date, title, name, url, expected = row
    path = src / name
    if name.endswith('.pdf'):
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Check PDF edition for {number}')
        raw = subprocess.check_output(['pdftotext', '-layout', path, '-'], encoding='utf-8')
        pages = raw.rstrip('\f').split('\f')
        if not (number in pages[0] and 'By order of the Board' in pages[-1]):
            raise ValueError(f'Check ruling boundaries for {number}')
        return '\n\n'.join(f'### Source page {i}\n\n' + '\n'.join(
            line.strip() for line in page.splitlines()).strip() for i, page in enumerate(pages, 1))
    html = path.read_text(encoding='utf-8')
    if 'EC-COI-' + number not in html or date not in html:
        raise ValueError(f'Check opinion metadata for {number}')
    body = html.split('id="ma-end-sticky-toc"')[1].split('</section>', 1)[1].split('id="feedback"')[0].rsplit('<', 1)[0]
    body = re.sub(r'<(?:br\b|/p\b|/h\d\b)[^>]*>', '\n', body)
    body = unescape(re.sub(r'<[^>]+>', '', body))
    body = '\n\n'.join(' '.join(line.split()) for line in body.splitlines() if line.strip())
    if not body.startswith('Facts') or sha256(body.encode()).hexdigest() != expected:
        raise ValueError(f'Check ruling content for {number}')
    return body


def nh_rules(src, out):
    """One nhNN.json per rule with the same document-order fields as build_nj_east33."""
    entries = ['# New Hampshire · Attorney discipline and admission',
               '**Unconfirmed research copies.** Verify against the [Judicial Branch](https://www.courts.nh.gov/rules-supreme-court-state-new-hampshire), the official publication and later orders. '
               'Descrybe supplied these documents on December 16, 2026. The court page returned HTTP 403 in Chrome. '
               'The publication date, effective dates and completeness have not been independently confirmed. '
               'Do not calculate a deadline or determine admission eligibility from this extract alone.',
               'Start with 37 for the discipline system and 37A for its procedure. For admission check 42, '
               '42A for unpaid fees, 42B for character and fitness, 42C and 42D for foreign practice, '
               'and 42E for oaths and updates. [Rules 50 and 50-A](admission-discipline.md) cover trust accounts.']
    for number in ('37', '37A', '42', '42A', '42B', '42C', '42D', '42E'):
        data = json.loads((src / f'nh{number}.json').read_text(encoding='utf-8'))
        raw = '\n\n'.join(data['chunks'])
        if (data['citation'] != 'N.H. Sup. Ct. R. ' + number or not raw.startswith('Rule ' + number + '. ')
                or data['chars'] - len(raw) not in (0, 1) or len(data['chunks']) != data['total']
                or not data['url'].startswith('https://www.courts.nh.gov/rules-supreme-court-state-new-hampshire#page-id-')
                or not re.fullmatch('[a-f0-9-]{36}', data['id'])):
            raise ValueError(f'Reconcile {number}')
        entries += ['## Supreme Court Rule ' + number,
                    f"[Court locator]({data['url']}) · Descrybe version `{data['id']}` · {data['total']} passages",
                    '\n'.join(line.rstrip() for line in raw.splitlines()).strip()]
    out.mkdir(parents=True, exist_ok=False)
    (out / 'court-rules.md').write_text('\n\n'.join(entries) + '\n', encoding='utf-8')


def build(code, src, out):
    if code == 'nh':
        return nh_rules(src, out)
    prefix = 'CEAB ' if code == 'ct' else 'EC-COI-'
    index = [GUIDES[code], '', 'See [ruling texts](opinions-full.md). Dates are issue dates.', '',
             '| Number | Date | Research topic | Source |', '|---|---|---|---|']
    full = [GUIDES[code], 'See the [index](opinions-index.md) for dates and topics.']
    for row in RECORDS[code]:
        number, date, topic, name, url, digest = row
        text = ruling(src, row)
        index.append(f'| {number} | {date} | {topic} | [Original]({url}) |')
        full.extend([f'## {prefix}{number} · {topic}', f'[Official publication]({url}) · {date}', text])
    out.mkdir(parents=True, exist_ok=False)
    for name, body in [('index', '\n'.join(index)), ('full', '\n\n'.join(full))]:
        (out / f'opinions-{name}.md').write_text(body.rstrip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    build(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))

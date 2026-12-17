"""Build Vermont references from the dated court files and Bar topic page.

Run python3 -I tools/build_vt.py INPUT_DIR OUTPUT_REFERENCES_DIR.
Keep redline orders separate. New editions require review of amendments and cut points.
"""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urljoin


SOURCES = {
    'misconduct2017.pdf': ('b6f73a43f573348567bcb370fbc6c2af1a055483d01aa20c667cea00da422fda',
        'https://www.vtcourts.gov/sites/default/files/documents/PROMULGATEDVRPrP8.4%28g%29.pdf'),
    'competence2019.pdf': ('2c77cc131a1fd7497daa7adc6c2323e6dba5e4316991f5eb5a0fdf8c18937f54',
        'https://www.vtcourts.gov/sites/default/files/documents/PROMULGATEDV.R.Pr_.C.%201_0_0.pdf'),
    'rpc.pdf': ('3ca3a975514d7e5f312ad18f98bd5749c72b43858c833810b9ae15e71d061c0f',
        'https://www.vtcourts.gov/sites/default/files/documents/VermontRulesofProfessionalConduct.pdf'),
    'ao9.pdf': ('197e46773fa4ebf821e30fc24b5fe9835a5c71619af8e575cff78e1f57d4ce42',
        'https://www.vtcourts.gov/sites/default/files/documents/A.O.%209%20-%204.1.21.pdf'),
    'admit.pdf': ('9461cdd02c8e384e979cf4d9783642aaf7ccba09b4db7a7a81ab2c69831113e2',
        'https://www.vtcourts.gov/sites/default/files/documents/900-00014%20-%20Rules%20of%20Admission%202026.07.01.pdf'),
    'discipline2026.pdf': ('37f624330e261164c1c84463b08aa3933abe41a3baac78f7ecfe466a4cf461ea',
        'https://www.vtcourts.gov/PROMULGATED-AO9Rules13D15A16B17C18and27A--STAMPED'),
    'admit2027.pdf': ('5298636c8153ee28649047413cf9eb7dc767aa00037ad872238111e57f53378a',
        'https://www.vtcourts.gov/PROMULGATEDRulesofAdmission9band13STAMPED'),
    'conflict2018.pdf': ('c26a9d01b33a61984d45de76165e4c61c7a024d9243d54f51450a9bab3629e40',
        'https://www.vtcourts.gov/sites/default/files/documents/PROMULGATED%20V.R.Pr_.C.%201.7%20and%201.8.pdf'),
    'conduct2022.pdf': ('444f33ddc7b84bc70e337d687928eb13bdcb46290c4bd0086e1540e0686a391a',
        'https://www.vtcourts.gov/sites/default/files/documents/PROMULGATEDVRPrC1.2%201.6%201.15A%203.1%204.4%205.3%205.5%208.3%20and%208.4--STAMPED.pdf'),
    'discipline2025a.pdf': ('e42c71663c940d000c63018954cae5254544b5de403056fa1b632671ecca37cb',
        'https://www.vtcourts.gov/PROMULGATED--AO9Rule12D--STAMPED'),
    'discipline2025b.pdf': ('ef9eb46ea24364a66b17e24f9e0be3275af8d7dbfc026cedd5a4439ee557d924',
        'https://www.vtcourts.gov/PROMULGATED--AO9Rules256CDand12--STAMPED'),
    'admit2026.pdf': ('65445908694d0c0127e251afa4b7d1b7bd19101d05b618d53fdff7ed89d2b895',
        'https://www.vtcourts.gov/PROMULGATEDRulesofAdmission2I913band14STAMPED'),
}
INDEX_DIGEST = '96815e6528bab7daa151d14f5f8e4b9a5e84a141d9d96a677a5b69c920a36f75'
BAR = 'https://www.vtbar.org/advisory_ethics/conflict-of-interest/'
ORDERS = 'https://www.vtcourts.gov/attorneys/rules/promulgated'
ARCHIVE = 'https://www.vtcourts.gov/about-vermont-judiciary/memos-vermont-bar'
DATE = '2026-12-16'
URL = {name[:-4]: data[1] for name, data in SOURCES.items()}


def header(title, status):
    return f'# {title}\n\n<!-- MATERIALS STATUS ({DATE}): {status} -->\n\n'


def sections(src, key):
    """Stop at editorial material. Reject missing rules and changed boundaries."""
    file = src / (key + '.pdf')
    raw = subprocess.check_output(['pdftotext', '-layout', str(file.resolve()), '-']).decode()
    pages = raw.rstrip('\n\f').split('\f')
    if len(pages) != {'rpc': 157, 'ao9': 30, 'admit': 42}[key]:
        raise ValueError(f'Unexpected page count for {key}')
    if key == 'rpc':
        toc = re.findall(r'^(\d\.\d+[ABC]?)\. +', '\n'.join(pages[:2]), re.M)
        pattern = r'^Rule ([1-8]\.\d+[ABC]?)\. +[A-Z]{2,}'
        if len(toc) != 63:
            raise ValueError('Check conduct table of contents')
    elif key == 'admit':
        toc = re.findall(r'^\s*RULE (\d+)\. ', raw.split('Introductory Board')[0], re.M)
        pattern = r'^RULE (\d+)\. [A-Z]'
        if toc != list(map(str, range(1, 30))):
            raise ValueError('Check admission table of contents')
        pages[0] = ''
        pages[1] = pages[1].split('Introductory Board')[1]
    else:
        pattern = r'^Rule (\d+)\. [A-Z]'
        toc = list(map(str, range(1, 29)))

    rules = {}
    active = None
    for page, body in enumerate(pages, 1):
        for raw_line in body.splitlines():
            line = ' '.join(raw_line.split())
            if not line or line.isdigit() or line.startswith(('900-000014 Rules of Admission',
                                                              'A.O. 9 with amendments through')):
                continue
            if match := re.match(pattern, line):
                active = match[1]
                if active in rules:
                    raise ValueError(f'Duplicate {key} heading {active}')
                rules[active] = (page, [])
            if re.match(r'^(Comments?\.?$|Reporter.s Note|Historical Citation|Board.s Note|ANNOTATIONS|HISTORY|\[1\])', line):
                active = None
            if active:
                rules[active][1].append(line)
    if list(rules) != toc:
        raise ValueError(f'Check {key} identifiers or sequence: {list(rules)}')
    return rules


def render(key, rules, label, warnings):
    parts = []
    for number, (page, lines) in rules.items():
        title, *body = lines
        while body and (body[0].isupper() or (key == 'ao9' and body[0] == 'Incapacitated')):
            title += ' ' + body.pop(0)
        if not body and 'REPEALED' not in title:
            raise ValueError(f'Empty rule {number}')
        warning = warnings.get(number, '')
        parts.append(f"## {title}\n\n> [{label}, p. {page}]({URL[key]}#page={page}) {warning}".rstrip())
        if body:
            parts.append('\n'.join(body))
    return '\n\n'.join(parts) + '\n'


def conduct(src):
    rules = sections(src, 'rpc')
    intro = header('Vermont Rules of Professional Conduct', 'Historical rule text and selected later changes.')
    intro += f"""Source — Vermont Judiciary [157-page compilation]({URL['rpc']}), downloaded December 16, 2026. The file contains amendments effective May 9, 2016. No reliable through-date was identified. The numbered text below preserves that older edition, including two repeal markers. It omits the preamble, scope, comments, reporter’s notes and separate annotations. See Scope ¶¶ 14 and 21 in the PDF for interpretive guidance. The text of the rules controls.

**Do not rely on the historical text as current law.** Check the [court rules portal](https://www.vtcourts.gov/attorneys/rules), [earlier bar memos]({ARCHIVE}) and [promulgated orders]({ORDERS}) for the governing date. These selected changes do not trace every intervening order.

## Selected later orders to read first

The summaries below are research aids. Open each order to see insertions and deletions. We retrieved the four orders from the Judiciary on December 16, 2026.

- **September 18, 2017.** The [July 14 order, pp. 1–3]({URL['misconduct2017']}) replaces the employment language of Rule 8.4(g). Read the broader practice-related harassment and discrimination provision, its knowledge standard, protections for legitimate advice and advocacy and cross-reference to Rule 1.16.
- **March 12, 2018.** The [January 8 order, pp. 1–3]({URL['conflict2018']}) removes Comment 12 to Rule 1.7, adds a prohibition in Rule 1.8(j) with an exception for a preexisting consensual sexual relationship, and moves the imputation provision to (k). Read the new language before relying on the historical (j).
- **September 9, 2019.** The [July 9 order]({URL['competence2019']}) addresses well-being in Comment 9 to Rule 1.1. Distinguish the guidance from the rule itself.
- **November 14, 2022.** The [September 13 order]({URL['conduct2022']}) covers Rules 1.2(c), 1.6, 1.15A, 3.1, 4.4, 5.3, 5.5, 8.3 and 8.4. Read the relevant rule and comment amendments together. The Board’s notes are advisory.
- **Disclosure.** On [page 3]({URL['conduct2022']}#page=3), Rule 1.6(c) adds guidance from bar counsel at (3), moves the claim and defense provision to (4), and adds a narrow conflict-check provision at (5). Check reasonable necessity, the employment or firm change, privilege and client prejudice. New (d) adds a reasonable-efforts duty covering inadvertent disclosure and unauthorized access. Separately evaluate mandatory disclosures under (b).
- **Pooled accounts.** [Pages 7–8]({URL['conduct2022']}#page=7) add Rule 1.15A(b) on signatories and direct supervision, item-level deposit records, named-payee checks and authorized electronic transfers. Former (b)–(d) move to (c)–(e). Also check 1.5, 1.15 and 1.15B for the fee arrangement, ownership, disputed funds, collection and account selection.

"""
    warnings = dict.fromkeys('1.2 1.6 1.15A 3.1 4.4 5.3 5.5 8.3 8.4'.split(),
                             f"**Check the [2022 order]({URL['conduct2022']}) before use.**")
    for n in ('1.7', '1.8'):
        warnings[n] = f"**See the [2018 order]({URL['conflict2018']}) on 1.7 Comment 12 and 1.8.**"
    warnings['8.4'] += f" **See also the [2017 replacement of (g)]({URL['misconduct2017']}).**"
    return intro + render('rpc', rules, 'Historical PDF', warnings)


def discipline(src):
    intro = header('Vermont Supreme Court Administrative Order No. 9', 'April 2021 baseline with selected later orders.')
    intro += f"""Source — Vermont Judiciary [A.O. 9 through April 1, 2021]({URL['ao9']}), Professional Responsibility Program, and the three Supreme Court orders below. Downloaded from the court on December 16, 2026. Numbered rules only, excluding publisher annotations, historical citations and notes. Compare [promulgated orders]({ORDERS}) and [older memos]({ARCHIVE}) before using any procedure or calculating a deadline.

## Later changes to check before using the 2021 text

These are summaries of selected changes. **No consolidation of the redlines is attempted.** Verify every step against the order, current text and applicable time-computation rules.

- **July 1, 2025.** The [March 10 order]({URL['discipline2025a']}) amends Rule 12.D on independent review, including a 30-day period from the decision date and review on the record. For later events check the next order.
- **January 1, 2026.** The [October 6, 2025 order]({URL['discipline2025b']}) revises Rules 2, 5, 6.C–D and 12. Bar Counsel screens complaints. Distinguish resolution, referral and dismissal. Under [Rule 12.B–D, pp. 4–5]({URL['discipline2025b']}#page=4), check specifically for a B.6 dismissal. The complainant has 30 days from Bar Counsel’s decision to seek Board chair review on the record. Do not apply this route automatically to a referral or count from assumed receipt.
- **July 1, 2026.** The [February 10 order]({URL['discipline2026']}) changes Rules 13.D, 15, 16.B, 17.C, 18 and 27.A. For filings, distinguish filing with the Board from service on the respondent and read Rule 18 with the electronic filing rules. For access, read [Rule 16.B, p. 4]({URL['discipline2026']}#page=4) for protective orders, work product, deliberations and private admonitions. After formal proceedings begin, an admonition triggers confidentiality within the program under (B)(3), subject to joint waiver or a good-cause order by the Board chair. Check Rule 8 separately for assistance matters.

"""
    warnings = dict.fromkeys('2 5 6 12'.split(), '**See January 2026 changes above.**')
    warnings.update(dict.fromkeys('13 15 16 17 18 27'.split(), '**See July 2026 changes above.**'))
    return intro + render('ao9', sections(src, 'ao9'), 'April 2021 PDF', warnings)


def admissions(src):
    intro = header('Admission to the Vermont Supreme Court', 'Unofficial July 2026 edition. Future change separate.')
    intro += f"""Source — Vermont Supreme Court, Board of Bar Examiners, [Rules of Admission, unofficial version as of July 1, 2026]({URL['admit']}). Downloaded from the Judiciary with the orders below on December 16, 2026. Rules 1–29 only. Board’s notes, forms, continuing licensure materials and court-specific admission requirements outside these rules are omitted.

For trust accounts see [conduct Rules 1.15–1.15B](rpc.md), including the separate 2022 amendment. For attorney discipline see [Administrative Order 9](disciplinary-procedure.md).

## Examination and transfer dates

- The [April 7, 2026 order]({URL['admit2026']}) addresses Rules 2(l), 9, 13(b) and 14 effective July 1, 2026. Check the exam type, administration date and score window separately.
- **Future change as of this build.** The [October 27, 2026 order, pp. 1–2]({URL['admit2027']}) takes effect January 1, 2027. It deletes the attempt limits in Rules 9(b)(3) and 13(c) and reletters later paragraphs in Rule 13. Do not assume retroactivity or apply the older numbering to later events. Check [subsequent orders]({ORDERS}) and transition instructions.

"""
    return intro + render('admit', sections(src, 'admit'), 'July 2026 unofficial PDF',
                          dict.fromkeys(['9', '13'], '**See the January 2027 change above.**'))


def opinions(src):
    html = (src / 'bar-conflicts.html').read_text(encoding='utf-8')
    rows = re.findall(r'<a [^>]*?href="([^"]*\.pdf)"[^>]*>(.*?)</a>', html, re.I)
    pairs = ''.join(f'{n.strip()} {u}\n' for u, n in rows)
    if sha256(pairs.encode()).hexdigest() != INDEX_DIGEST:
        raise ValueError('Bar conflicts index changed. Review identifiers, links and status.')
    links = defaultdict(list)
    for href, number in rows:
        url = urljoin(BAR, href)
        if url not in links[number.strip()]:
            links[number.strip()].append(url)
    if (len(rows), len(links), sum(map(len, links.values()))) != (246, 145, 172):
        raise ValueError('Reconcile Bar index duplicates')
    index = header('Vermont Bar Association advisory ethics index', 'Conflict of interest topic only. No opinion texts.')
    index += f"""Source — [Vermont Bar Association, Conflict of Interest]({BAR}), public HTML downloaded December 16, 2026. This topic page contains 246 linked occurrences of 145 labels with 172 distinct PDF destinations. Repeated labels appear once below with all distinct links in listing order. Multiple links can reflect repeated postings. They do not establish separate opinions or revisions.

Use these numbers only to locate candidates. Verify issuer, exact number, date, title, cited rules, publication history, withdrawal, subsequent authority and current status in the originals. PDF contents and availability are unverified. The upload path is not an issue date. Other topics and any unlinked entries are outside the index. See the [topic directory](https://www.vtbar.org/advisory_ethics/).

| Listed identifier | Publisher links |
|---|---|
"""
    for label, urls in links.items():
        files = ' · '.join(f'[PDF {i}]({url})' for i, url in enumerate(urls, 1))
        index += f'| {label} | {files} |\n'
    full = header('Vermont Bar Association advisory opinions', 'No opinion text bundled for the Bar series.')
    full += f"""Source — [Vermont Bar Association conflicts listing]({BAR}), checked via public HTML on December 16, 2026. No full opinions were retrieved for republication. The separate [Judicial Ethics Committee texts](public-advisories.md) concern practicing probate judges. Use the [partial index](opinions-index.md) for locators only. Read the issuing body’s complete opinion and verify its continuing applicability before referring to a holding. Separately check the [Professional Responsibility Board’s decisions](https://www.vtcourts.gov/about-vermont-judiciary/boards-and-commitees/professional-responsibility/prb-decisions) and Supreme Court decisions for disciplinary authority.
"""
    return index, full


def build(src, dest):
    for name, (digest, _) in SOURCES.items():
        file = src / name
        if file.is_symlink() or sha256(file.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Review changed Vermont source: {name}')
    index, full = opinions(src)
    files = {'rpc': conduct(src), 'disciplinary-procedure': discipline(src),
             'admission-discipline': admissions(src), 'opinions-index': index, 'opinions-full': full}
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise ValueError('Use an empty staging directory')
    for name, body in files.items():
        (dest / (name + '.md')).write_text(body, encoding='utf-8')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Usage: python3 -I tools/build_vt.py INPUT_DIR OUTPUT_REFERENCES_DIR')
    build(Path(sys.argv[1]), Path(sys.argv[2]))

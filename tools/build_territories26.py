"""Offline replay for the territories and Oklahoma. Run with SOURCE NEW_STAGE.

Use Chrome source captures and Poppler pdftotext -layout. The Oklahoma JSON
contains Descrybe passage_text arrays by case_id. gc and role are extracts
from c9449273 and c4756304. rule is the c2637124 search excerpt from the
Rule 8.2 heading. No editorial summaries are used. See the build records.
"""
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess
import sys

PINS = {
    'asamani.html.txt': '96f5fcce6347ff0fb9b30c2ca686bd3ffdcf492c31c8b088ccc86e9910fa926a',
    'gu15.pdf': 'e112fe963b4714d6466d475c81665a949220b4a41e554d358124b60b941078ba',
    'mp8543.pdf': 'd4ab392f750226c8fc9dcd5d1c075aea5c48c0ff21cc8d49debfbc28c8132561',
    'mp8561.pdf': '0ffcb1bbd8cd990b60f77198714eb72f6387e0a7d58f8e4db0571f9fffe4f721',
    'ok-passages.json': '729ff78658d6d021836f79cd664e87e536d266d5aa206a1268debe4723d3fe0e',
}
REVIEW = 'Checked December 16–17, 2026. Verify the source, applicable version, later orders and forum before relying on any passage.'


def capture(source, file):
    path = source / file
    if sha256(path.read_bytes()).hexdigest() != PINS[file]:
        raise ValueError(f'Check edition and extraction boundaries for {file}')
    if file.endswith('.pdf'):
        return subprocess.check_output(['pdftotext', '-layout', str(path), '-'], encoding='utf-8')
    return path.read_text(encoding='utf-8')


def oklahoma(src):
    d = json.loads(capture(src, 'ok-passages.json'))
    def paragraphs(body):
        return re.sub(r' (¶ \d+ |/s/Robert L\.)', r'\n\n\1', body)
    first = paragraphs(d['c4061825'][0])
    second = d['c2601778'][0].split('{6 Discussion:')[0].rstrip()
    for i, token in enumerate(('T2 Question', '13 Facts', '[4 Answer', '[5 Question'), 2):
        second = second.replace(token, f'¶ {i} ' + token.split(' ')[1])
    second = paragraphs('¶ 1 ' + second)
    if not first.endswith('Craig, Secretary') or '¶ 5 Question' not in second:
        raise ValueError('Verify the panel opinion boundaries')
    rule = d['rule'].replace(' b) A lawyer', '\n\n(b) A lawyer')
    return f"""# Oklahoma · lawyer candidates and former clients

**Historical and limited.** The Judicial Ethics Advisory Panel addresses judicial conduct. The Oklahoma Bar Association’s separate [lawyer opinions](opinions-index.md) remain external. Under [2020 OK 33, Rules 5–9](https://law.justia.com/cases/oklahoma/supreme-court/2020/2020-ok-33.html), the Council on Judicial Complaints may consider a requester’s reliance. The panel cannot bind the disciplinary authorities. Both opinions below predate the April 2011 judicial code. Check the current code, campaign-finance law and any later changes. {REVIEW}

Research copies from Descrybe primary passages. Paragraph numbers and whitespace normalized. Read the signed publications before quoting.

## Lawyer as candidate · Rule 8.2

[2007 OK 22](https://law.justia.com/cases/oklahoma/supreme-court/2007/448812.html), historical text only, c2637124. Verify the current wording independently. Apply the lawyer rule to the candidate and identify the relevant judicial canon before analyzing solicitation or acknowledgements.

RULE 8.2 {rule}

## 2007 OK JUD ETH 2 · May 14, 2007 · 162 P.3d 985

[Publication locator](https://openjurist.org/162/p3d/985/judicial-ethics-opinion-2007-2-5324872) · c4061825. Read the supersession notice first. The question concerns thanking supporters, distinct from asking for a contribution.

{first}

## 2010 OK JUD ETH 1 · March 4, 2010 · 228 P.3d 548

[Publication locator](https://www.leagle.com/decision/inadvokco110720000843) · c2601778. **Paragraphs 1–5 only.** The discussion is omitted. Check the departing attorney’s independent client-protection duties. The second question was expressly left unanswered.

{second}

## Disciplinary procedure · selected provisions only

The following primary extracts from April 10, 2023 concern separate proceedings. Do not calculate a deadline from these excerpts. Read the complete orders, [discipline index](disciplinary-procedure.md), current Appendix 1-A and actual notice.

### [2023 OK 37](https://law.justia.com/cases/oklahoma/supreme-court/2023/2023-ok-37.html) · Rule 6.2A(1), opening sentence

c9449273 · The order specifies June 1, 2023 as the effective date. The remaining service, response, relief and disposition provisions are omitted.

{d['gc'][0]}

{d['gc'][1]}

### [2023 OK 38](https://law.justia.com/cases/oklahoma/supreme-court/2023/2023-ok-38.html) · Rule 10, selected procedure

c9449274 · Separate a personal incapacity proceeding from a disciplinary complaint. Check the rest of this order for the interim process, client notices and exceptions.

{d['c9449274'][1]}

{d['c9449274'][2]}"""


def guam(src):
    raw = capture(src, 'gu15.pdf')
    lines = raw.split('\n')
    def section(start, end):
        return '\n'.join(l.strip() for l in lines[start-1:end] if l.strip()
                         and not re.match(r'^(COL |4 GCA |CH\. 15 |\d+$)', l.strip()))
    texts = [section(a, b) for a, b in [(214, 358), (454, 467), (611, 631)]]
    for text, match in zip(texts, ['§ 15203.', '§ 15210.', '(2) It shall']):
        if not text.startswith(match) or 'NOTE:' in text:
            raise ValueError('Check Guam text boundaries')
    return f"""# Guam · public service and private representation

[Compiler of Laws, 4 GCA ch. 15](https://col.guamcourts.gov/sites/default/files/04gc015_Q.pdf) · COL 2026-05-05. Selected enacted text, with running headers and compiler annotations omitted. {REVIEW}

Identify the agency, official action, compensation, employment end date and any prior participation. Read the definitions and disclosure provisions in the original. Compare [GRPC 1.6, 1.7 and 1.11](rpc.md) independently. Check both former-employee restrictions and current duties before accepting private work.

## Confidentiality, fair treatment and conflicts

{texts[0]}

## Leaving government

{texts[1]}

## Commission advice · § 15401(a)(2)

{texts[2]}

Check who requested the advice, the facts supplied, good-faith reliance, amendment and revocation. The [Commission’s AO 2026-001](https://guamethics.com/sites/default/files/docs/pages/ethics-opinions-and-decisions/advisory-and-informal-advisory/advisory-opinion-no-ao-2026-001.pdf) concerns school fundraising. It is excluded from lawyer advisory coverage."""


def marianas(src):
    a = capture(src, 'mp8543.pdf').split('§ 8543. ')[1].split('Source:')[0].strip()
    b = capture(src, 'mp8561.pdf').split('(j) To render')[1].split('Source:')[0].strip()
    return f"""# Northern Mariana Islands · advising former public employees

[Office of the Public Auditor](https://opa.cnmi.gov/ethics-opinions/) · [Government Ethics Code Advisory Opinion 2015-03, July 28, 2015](https://opa.cnmi.gov/wp-content/uploads/2026/03/72815-GovernmentEthicsCodeAdvisoryOpinionon2015-03.pdf). The public memorandum responds to counsel’s request about former regulators assisting private clients with permits. Verify the scan and later treatment. The former employees’ professional licenses are unconfirmed. This is a government ethics research lead. It does not supply lawyer-specific advisory coverage.

Separate an existing proceeding from later business transactions and contracts. Check personal and substantial participation and assistance behind the scenes, even without an appearance. Compare the independent professional duties incorporated under [Rule 3](rpc.md). Respect statutory confidentiality. {REVIEW}

## [1 CMC § 8543](https://cnmilaw.gov/docs/cmc_section/T1/8543.pdf)

§ 8543. {a}

## [1 CMC § 8561(j)](https://cnmilaw.gov/docs/cmc_section/T1/8561.pdf)

(j) To render{b}"""


def samoa(src):
    raw = capture(src, 'asamani.html.txt')
    body = raw[raw.index('ORDER GRANTING AND DENYING MOTIONS'):raw.index('Search All Cases')].strip()
    body = '\n\n'.join(s.strip() for s in body.splitlines() if s.strip())
    if 'It is so Ordered.' not in body or '[12]' not in body:
        raise ValueError('Verify order and footnotes')
    return f"""# American Samoa · multiple defendants represented by one office

[American Samoa Government v. Amani, 2 A.S.R.3d 71](https://asbar.org/case-law/2asr3d71/) · High Court, Trial Division, March 24, 1998. Order with footnotes, excluding publisher headnotes. {REVIEW}

Map each lawyer to each defendant and identify what information passed between them. Compare actual conflict, ineffective assistance and the professional rules governing withdrawal. Do not generalize the disposition across all three lawyers. Compare [Haleck and Majhor](trial-orders.md) and [HCR 104](rpc.md). This judicial ruling supplies no separate advisory opinion.

{body}"""


def main(src, stage):
    docs = {'as': ('multiple-clients', samoa(src)), 'gu': ('public-service', guam(src)),
            'mp': ('postemployment', marianas(src)), 'ok': ('candidate', oklahoma(src))}
    stage.mkdir(parents=True, exist_ok=False)
    for code, (name, body) in docs.items():
        dest = stage / f'ethics-check-{code}' / 'references'
        dest.mkdir(parents=True)
        (dest / (name + '.md')).write_text(body.strip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

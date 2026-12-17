"""Build American Samoa's separately licensed LSC opinion and its research guide.

Usage: python3 -I tools/build_as4.py /path/to/AO-2014-008.pdf stage
Requires Poppler. Operates locally on the reviewed PDF only.
"""

import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess


DIGEST = '2ccabf75afc90a1cefd9c683a549267bdcd66b1e6ccd5d6c558a7e7b74684cc6'
SOURCE = 'https://www.lsc.gov/sites/default/files/LSC/pdfs/AO-2014-008.pdf'
TERMS = 'https://www.lsc.gov/terms-use'
LICENSE = 'https://creativecommons.org/licenses/by-sa/4.0/'
ARCHIVE = 'https://www.lsc.gov/about-lsc/laws-regulations-and-guidance/advisory-opinions'
PART = 'https://www.ecfr.gov/current/title-45/subtitle-B/chapter-XVI/part-1626'

NOTICE = f"""# Legal Services Corporation · AO-2014-008

**Attribution and license.** Legal Services Corporation (LSC), Office of Legal Affairs, Mark Freedman and Ronald S. Flagg. [Original opinion, December 5, 2014]({SOURCE}). [LSC’s terms]({TERMS}) license its text under [Creative Commons Attribution-ShareAlike 4.0 International]({LICENSE}). This separate Markdown edition carries the same license. The tool’s noncommercial restriction does not apply to this file. Commercial reuse is permitted. Retain attribution, indicate changes, share adaptations under the same license and impose no additional restrictions. See the linked terms for third-party rights and warranty disclaimers. No endorsement is implied.

**Changes.** The opinion text and all seven notes follow. Letterhead and running headers are omitted. Headings, line breaks, note numbering and signature layout are reformatted. The original web addresses are historical citations.

---

"""

INDEX = f"""# American Samoa · Opinions and authority

## Services provided in American Samoa

[LSC Office of Legal Affairs, AO-2014-008](opinions-full.md) · December 5, 2014 · [Original PDF]({SOURCE}) · [CC BY-SA 4.0]({LICENSE})

An LSC-funded program must decide whether it may represent a client in American Samoa. The Office of Legal Affairs concluded that the restrictions on assistance to noncitizens in § 504(a)(11) and 45 CFR Part 1626 did not apply to services provided there. The opinion ties this conclusion to the geographic reach of specific Immigration and Nationality Act provisions. Its scope is limited to that funding question.

1. Identify the LSC recipient, funding conditions, service location and work proposed. [45 CFR § 1626.3]({PART}/section-1626.3) excludes normal intake and referrals from its definition of legal assistance.
2. Check the operative appropriation, grant conditions, [Part 1626]({PART}) and [later LSC guidance]({ARCHIVE}). The eCFR copy dated December 15, 2026 does not list American Samoa in § 1626.10(a)(1). The basis for the answer in the opinion is its interpretation of the incorporated immigration law. Verify that interpretation remains applicable before accepting or declining a matter.
3. Check financial eligibility, other restrictions, conflicts and local authority to practice separately. The opinion supplies no general client eligibility determination or disciplinary protection.

## Services outside American Samoa

[LSC EX-2000-1019](https://www.lsc.gov/sites/default/files/LSC/laws/pdfs/olaeo/EX-2000-1019.pdf) · November 1, 2000 · External only. The first question concerned an American Samoan seeking assistance in Oklahoma. Separate the client’s circumstances from the place of representation. Do not extend AO-2014-008 to services elsewhere based on origin alone.

## Territorial professional conduct

The [American Samoa Bar Association’s Ethics and Grievance Committee](https://asbar.org/ethics-and-grievance-committee/) provides a complaint route and points to ABA resources. No locally issued advisory series was verified. Check [HCR 104](rpc.md), the edition incorporated for the relevant date and the authorized ABA text. ABA opinions remain external. Treat [the trial orders](trial-orders.md) and [Amani](multiple-clients.md) as judicial decisions. Never infer an opinion number, date or holding from memory.
"""


def render(raw):
    pages = raw.strip().split('\f')
    if len(pages) != 3:
        raise ValueError('Expected three pages')
    main = []
    notes = []
    for page, text in enumerate(pages, start=1):
        if page == 1:
            _, found, text = text.partition('Advisory Opinion # AO-2014-008')
            if not found or not text.lstrip().startswith('Date:'):
                raise ValueError('Opinion identifier missing')
        else:
            header = f'AO-2014-008\nDecember 5, 2014\nPage {page}\n'
            if not text.startswith(header):
                raise ValueError(f'Unexpected header on page {page}')
            text = text[len(header):]
        pieces = re.split(r'^([1-7])[ \t]*$', text, flags=re.M)
        main.append(pieces[0].strip())
        for key, note in zip(pieces[1::2], pieces[2::2]):
            if int(key) != len(notes) + 1:
                raise ValueError('Footnotes out of order')
            # The historical Census and territorial URLs wrap across PDF lines.
            note = note.replace('ASD\nP2&', 'ASDP2&').replace('2012-\n04-', '2012-04-')
            note = ' '.join(note.split())
            note = re.sub(r'http://[^ ]+(?<!\.)', r'`\g<0>`', note)
            notes.append(f'**[{key}]** {note}')

    # Sentences on pages one and two continue after the notes on the next page.
    body = ' '.join(main)
    refs = r'(?<=[.”])([1-7])(?=\s)'
    if len(notes) != 7 or re.findall(refs, body) != list('1234567'):
        raise ValueError('Expected seven notes and matching markers')
    body = re.sub(refs, r' [\1]', body)
    body = body.replace('\nSubject:', '\n\nSubject:', 1)
    blocks = [' '.join(p.split()) for p in re.split(r'\n[ \t]*\n+', body)]
    titles = ['QUESTION PRESENTED', 'BRIEF ANSWER', 'BACKGROUND AND ANALYSIS', 'CONCLUSION']
    if [p for p in blocks if p in titles] != titles:
        raise ValueError('Section mismatch')
    if not blocks[-1].endswith('RONALD S. FLAGG Vice President & General Counsel'):
        raise ValueError('Missing signature')
    formatted = ['## ' + p if p in titles else p for p in blocks]
    return NOTICE + '\n\n'.join([*formatted, '## Notes', *notes]) + '\n'


def build(pdf, stage):
    data = pdf.read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError('Source changed. Review identity, publication terms and text before use.')
    raw = subprocess.check_output(['pdftotext', '-layout', '-enc', 'UTF-8', '-', '-'], input=data)
    opinion = render(raw.decode('utf-8'))
    stage.mkdir(parents=True, exist_ok=True)
    (stage / 'opinions-full.md').write_text(opinion, encoding='utf-8')
    (stage / 'opinions-index.md').write_text(INDEX, encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('stage', type=Path)
    args = parser.parse_args()
    build(args.pdf, args.stage)

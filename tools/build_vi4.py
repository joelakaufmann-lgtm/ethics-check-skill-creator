"""Virgin Islands public lawyer advice. Run with SOURCE NEW_STAGE and Poppler.

SOURCE/olc77-31.pdf is the two-page Department of Justice publication.
Verify all text against the page images if the publication or extractor changes.
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys


DIGEST = '521c5ed806fa374accbab1dde71d70a3deab1d314029b51f912cc0078d5cd037'
PUBLISHER = ('https://www.justice.gov/olc/opinion/applicability-hatch-act-service-'
             'united-states-attorney-and-assistants-delegates-virgin')
PDF = 'https://www.justice.gov/file/147966/dl?inline='

INDEX = f"""# U.S. Virgin Islands · lawyer advisory index

## Federal public lawyer ethics

**[Opinion 77-31](opinions-full.md) · May 31, 1977 · 1 Op. O.L.C. 123–124.** The [U.S. Department of Justice, Office of Legal Counsel]({PUBLISHER}) answered questions from the U.S. Attorney for the Virgin Islands about running for and serving as constitutional convention delegates. [Full federal publication]({PDF}). Historical advice under the then-current Hatch Act, former 5 U.S.C. § 7326(b) and the personnel rules in force at the time. The opinion does not apply territorial Rule 211. No current approval or reliance protection is established.

The election described in the opinion excluded party designations on the ballot. Compare the partisan contest in footnote 1. Separate the legal question about candidacy from the office’s ability to function and the distinct leave question. For a current matter check each of the following.

1. **Office and election.** Identify the lawyer’s employer, appointment, position, nomination process, parties and campaign conduct. The [statutory history of § 7326](https://www.law.cornell.edu/uscode/text/5/7326) records the 1993 revision. The section now addresses penalties. Check [§ 7322](https://www.law.cornell.edu/uscode/text/5/7322), [§ 7323](https://www.law.cornell.edu/uscode/text/5/7323) and [§ 7324](https://www.law.cornell.edu/uscode/text/5/7324). The [Office of Special Counsel](https://www.osc.gov/services/hatch-act/faq/) cautions that the actual election can be partisan despite its local label.
2. **Time and resources.** Check the employee’s restrictions with the [DOJ ethics office](https://www.justice.gov/jmd/political-activities). Identify any use of authority, official time, staff, facilities or government property. Obtain current leave and outside activity guidance. Do not infer leave approval from eligibility to run.
3. **Criminal matters.** A campaign connection to someone involved in an investigation or prosecution calls for a separate inquiry. Use [28 CFR § 45.2](https://www.law.cornell.edu/cfr/text/28/45.2) to identify covered relationships and check reporting to a supervisor, disqualification and the required findings for continued participation. The [1980 OLC opinion](federal-prosecutors.md) addresses investigative authority only.
4. **Lawyer duties.** Check the tribunal, licensure and governing rules under [Rule 211.8.5](rpc.md) and the [federal framework](federal-prosecutors.md). If territorial rules govern, identify the client, assignments and competing interests. Compare Rules 211.1.3, 211.1.11(d), 211.1.7(a)(2) and (b), and 211.3.8. Verify the operative versions separately.

## Territorial research

No Virgin Islands Bar or territorial disciplinary advisory series was verified by December 17, 2026. Inquire with the [Virgin Islands Bar Association](https://www.usvibar.org/page/PracticeTools) and [Office of Disciplinary Counsel](https://supreme.vicourts.org/offices_of_the_court/office_of_disciplinary_counsel/attorney_discipline) about availability. These leads do not establish an issuing body.

The Board on the Unauthorized Practice of Law cannot render advisory opinions on that subject under [Rule 212.1(b)](admission-discipline.md). For its written opinions check Rule 212.26 and confidentiality limits.

For reciprocal discipline, search Supreme Court decisions under [Rule 207.18](disciplinary-procedure.md), including [the 2022 decision in SCT-CIV-2022-0005](https://supreme.vicourts.org/court_opinions/published_opinions/2022_published_opinions/in_re__moorhead__s_c_t-_c_i_v-2022-0005). Check subsequent treatment. Keep adjudications and advisory guidance distinct.
"""

INTRO = f"""# Virgin Islands · federal lawyers as constitutional convention delegates

**Historical federal advice.** U.S. Department of Justice, Office of Legal Counsel, [Opinion 77-31]({PUBLISHER}), May 31, 1977, [1 Op. O.L.C. 123–124]({PDF}). The question came from the U.S. Attorney for the Virgin Islands and includes the attorney’s assistants. OLC addressed a particular nonpartisan election, interference with official duties and leave. Footnote 1 contrasts a party-nominated election.

The Hatch Act changed after this opinion. See [current research steps and separate territorial sources](opinions-index.md) before using it. No lawyer ethics advisory opinions from a territorial body are included. The [1980 federal memorandum](federal-prosecutors.md) concerns investigative jurisdiction.

Complete text, including signature and footnote, checked against both printed pages on December 17, 2026. Spacing, line-end hyphenation and capitalization of the signature are normalized. Verify quotations in the official PDF.
"""


def extract(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError('Review changed OLC PDF against printed pages 123 and 124.')
    raw = subprocess.check_output(['pdftotext', '-layout', str(path), '-'], encoding='utf-8')
    pages = raw.strip().split('\f')
    if len(pages) != 2:
        raise ValueError('Expected the two-page 1977 memorandum.')
    sections = [INTRO]
    for number, page in enumerate(pages, 123):
        lines = page.strip().splitlines()
        if lines.pop().strip() != str(number):
            raise ValueError(f'Expected printed page {number}.')
        text = '\n'.join(' '.join(line.split()) for line in lines)
        text = re.sub(r'\n{2,}', '\n\n', text.strip()).replace('\xad\n', '')
        if number == 123:
            if not text.startswith('May 31, 1977\n\n77-31') or not text.endswith('territory or'):
                raise ValueError('Check opinion number and first page boundary.')
        else:
            # The second page's small capitals and footnote have irregular OCR spacing.
            for old, new in (
                ('o f ', 'of '), ('O n this point', 'On this point'),
                ('L eon U lm an', 'Leon Ulman'), ('no ted', 'noted'),
                ('D eputy', 'Deputy'), ('A ttorney', 'Attorney'), ('G eneral', 'General'),
                ('H atch A c t', 'Hatch Act'), ('U nited', 'United'), ('S tate', 'State'),
                ('w here', 'where'), ('w ould', 'would'), ('nom inated', 'nominated'),
                ('p arty', 'party'), ('not prohibited.1', 'not prohibited.¹'), ('1 It should', '¹ It should'),
            ):
                text = text.replace(old, new)
            if not text.startswith('possession of the United States.') or not text.endswith('party name and emblem.'):
                raise ValueError('Check continuation and closing footnote.')
        sections.append(f'### Printed page {number}\n\n~~~text\n{text}\n~~~\n')
    return '\n'.join(sections)


def main(source, stage):
    full = extract(source / 'olc77-31.pdf')
    stage.mkdir(parents=True, exist_ok=False)
    dest = stage / 'ethics-check-vi' / 'references'
    dest.mkdir(parents=True)
    (dest / 'opinions-index.md').write_text(INDEX, encoding='utf-8')
    (dest / 'opinions-full.md').write_text(full, encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

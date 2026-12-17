"""Offline replay of December 17 Caribbean supplements. Pass SOURCE NEW_STAGE.

The two Harlan letters are hand transcriptions of identified pages. The
original volume is required to confirm the source version. Extract the two
federal texts with Poppler, keeping the printed pagination and footnotes.
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

HASHES = {
    'ia.pdf': '0b796a521d62ac99cb83ce188bf1a9a5bc29c5b8b909d4659cc1b16b25ef7732',
    'olc.pdf': '6a95d2c186f1c4cb3f26cb631ebfe8a6512f09f634a72f647d8098b037779953',
    'vi.pdf': 'd0dc7e4860ff6abe255c485bfe63ac6735d0855624e36fd5653a17131449018f',
}
VOLUME = 'https://archive.org/download/opinionsattorne00genegoog/opinionsattorne00genegoog.pdf'
JUDGES = 'https://www.justice.gov/file/149676/dl?inline='
FBI = 'https://www.justice.gov/file/151506/dl?inline='
OCR = ('Source text from the U.S. Department of Justice, Office of Legal Counsel (OLC). '
       'The publisher’s synopsis is excluded. '
       'Check the linked PDF before quoting. OCR can split words, join footnote numbers to text or misread citations.')

INDEX = """# Puerto Rico · historical advice to government officials

December 17, 2026. [Read the three documents](opinions-full.md) in English. They predate both the current Reglas and the matters in the bundled disciplinary decisions. No current Colegio advisory series has been verified.

| Issuer and date | What the document answers | Limits |
| --- | --- | --- |
| Attorney-General of Porto Rico, December 16, 1901, vol. I, p. 87 | Could a fiscal take on notarial practice? Harlan advised the Acting Governor against combining these roles. | Historical advice on professional incompatibility. Recheck the law governing the office, outside employment and notarial practice. |
| Same office, July 19, 1902, vol. I, p. 174 | Harlan raised a character issue with the Chief Justice on a notarial application. | The letter questions the applicant’s bar status. It supplies neither a finding of misconduct nor the final outcome. |
| U.S. DOJ, November 2, 1981, 5 Op. O.L.C. 318 (excerpts) | How should federal prosecutors handle representation of judges before whom they appear? See the Puerto Rico examples on pp. 318–319. | Federal advice only. Check current DOJ policy, professional rules, disqualification law and local federal rules separately. |

**Uso actual.** Para analizar las funciones de una persona fiscal, identifique la fecha, el cargo, el foro y el cliente de cada gestión. Consulte las [Reglas 1.7, 1.11 y 3.8](rpc.md) y la [guía de servicio público](servicio-publico.md). Verifique por separado la Ley Notarial y el Reglamento Notarial. Ninguna de estas comunicaciones interpreta las Reglas de 2026.

Find [Tribunal Supremo decisions](https://poderjudicial.pr/tribunal-supremo/decisiones-del-tribunal-supremo/) separately. Compare [2024 TSPR 118](ethics-ruling.md) and [2026 TSPR 21 and 114](discipline-2026.md). Check when each act took place before applying the former Cánones or the current Reglas.
"""

HISTORY = f"""# Puerto Rico · historical government lawyer advice

[Scope and present-day checks](opinions-index.md). The first two documents are transcribed from James S. Harlan, *Opinions of the Attorney-General of Porto Rico*, vol. I (The Banks Law Publishing Company, New York, 1903). Original English, with small caps and line breaks normalized. Publisher headnotes omitted. Neither letter establishes the law today.

## Fiscals Not to Practice as Notaries

[Printed page 87, scan page 108]({VOLUME}#page=108) · Advice to the Acting Governor

[Endorsement.] Office of the Attorney-General.

December 16, 1901. Respectfully returned to the Acting Governor.

It is clear that a fiscal may not with propriety act as a notary. The Act entitled “An Act relating to notarial practice in Porto Rico,” gives the right to act as notaries only to those lawyers that are “in the exercise of their profession before the insular courts.” It is to be fairly inferred from this language that the privilege is not open to fiscals. They are not exercising their profession, in the sense of that Act ; but, on the contrary, are acting in an official capacity which makes the exercise by them of the profession of notary incompatible.

Moreover, in article 427 of the compilation of organic provisions relating to the administration of justice, translated by the War Department, July 18, 1899, it is expressly provided that persons appointed to offices in the department of public prosecution shall not practice law. This is an expression of public policy in relation to fiscals which, in my judgment, would necessarily exclude the fiscal from practicing as a notary.

In addition to this, I am strongly of the opinion that the government should not permit those who are enjoying good salaries to engage in practice and thus to diminish the professional rewards and opportunities of lawyers who are not in official position.

JAMES S. HARLAN.

## Notary—Moral Character

[Printed page 174, scan page 195]({VOLUME}#page=195) · Recommendation on an application. The letter recounts allegations. The ultimate decision is unknown.

Office of the Attorney-General,

July 19, 1902.

Sir: I have the honor to hand you herewith the application of Antonio Suliveres Rivera of Arecibo for appointment as a notary, together with his bond. The latter has been presented for my approval in accordance with law.

The petitioner is the man that was the subject of a communication by me to you on the 23d of November last, with which I transmitted for your consideration certain letters in his own handwriting, in which he advised a client, in case he could not get sufficient witnesses to testify in his behalf in a suit then pending, to purchase them. On the 23d of December, on behalf of your court, you made a response, indicating that nothing could be done under the law as it existed. You, however, characterized his proposals to his client as acts of immorality.

As the new law under which lawyers may be permitted to practice as notaries requires them to be of good moral character, I call the matter to your attention in the hope that you will see fit to refuse the application. I certainly shall not approve the bond until you have in writing approved the petition.

I also observe with some astonishment that the man now refers to himself as a lawyer. Will you be kind enough to advise me whether he has been admitted to the bar ? At the time the matter first came to my attention, he did not claim to enjoy that title.

Very respectfully,

JAMES S. HARLAN.

The Chief Justice.

## Ethical Issues Raised by Assistant United States Attorneys’ Representation of Judges

[5 Op. O.L.C. 318–322]({JUDGES}) · Federal excerpts. The main request came from Southern California. See pp. 318–319, especially notes 3–5, for the examples from U.S. Attorney Raymond L. Acosta in Puerto Rico. Distinguish representation of the judge from the judge’s recusal obligations. This memo gives no interpretation of Puerto Rico’s conduct rules.

**Extent.** The excerpts cover the inquiry, the background and the three alternatives OLC considered. They omit the ABA quotation in note 5, the discussion and extended quotation of ABA materials on pp. 320–321, and notes 6–10. Read the original for qualifications about disclosure, concurrent representation and waiver. No present authorization to appear or disclose information follows from these examples.

{OCR}
"""

VIRGIN_ISLANDS = f"""# Virgin Islands · identifying the prosecuting authority

[Federal Bureau of Investigation Authority to Investigate a Killing in the Virgin Islands]({FBI}), 4B Op. O.L.C. 795–796, October 2, 1980.

This federal memorandum explains why the FBI could assist the U.S. Attorney if authorized by the Attorney General. It addresses investigative jurisdiction. It gives no lawyer ethics advice. Never use its account of a local agreement, monetary limits or sentencing thresholds to allocate a present case.

## Checks for a prosecutor’s conduct

1. Identify who is prosecuting, the charge, forum, place of conduct and relevant date. Verify the then-applicable [48 U.S.C. § 1617](https://www.law.cornell.edu/uscode/text/48/1617), [§ 1612](https://www.law.cornell.edu/uscode/text/48/1612), local law and any current allocation agreement. Section 1617 was amended in 1984.
2. Separate the power to prosecute from the ethics rules governing the lawyer. For a federal attorney check [28 U.S.C. § 530B](https://www.law.cornell.edu/uscode/text/28/530B) and [28 CFR § 77.2(a), (h)–(k)](https://www.law.cornell.edu/cfr/text/28/77.2). The definitions include territorial rules and distinguish pending proceedings from other work. Verify the federal court’s rules and the rest of Part 77.
3. Compare [Rules 211.8.5 and 211.3.8](rpc.md). Confirm the operative version and test probable cause, access to counsel, waivers and timely disclosure independently. If a lawyer acted in multiple roles, document the duties attached to each.

Complete federal memorandum, pp. 795–796. {OCR}
"""


def excerpts(page, text):
    """Keep federal background and analysis separate from third-party quotations."""
    if page == 319:
        text = text[:text.index('&“')] + '5 [ABA quotation omitted.] ' + text[text.index('Mr. Acosta expressed'):]
    if page == 320:
        text = text[:text.index('represented.') + len('represented.')] + '\n\n[ABA discussion omitted.]'
    if page == 321:
        text = text[text.index('In view of the obvious'):text.index('6W hether')].strip()
    if page == 322:
        text = text[:text.index('States A ttorneys may wish')].strip() + '\n\n[Notes 6–10 omitted.]'
    for old, new in [('Adm inistrative', 'Administrative'), ('o f ', 'of '), ('L etter', 'Letter'),
                     ('F o r example', 'For example'), ('w hich', 'which'), ('attomey-client', 'attorney-client'),
                     ('cert, denied', 'cert. denied'), ('at l.4', 'at 1.4'), ('1We', '1 We'),
                     ('Lorenz.1These', 'Lorenz.1 These'), ('3.®', '3.9')]:
        text = text.replace(old, new)
    return text


def federal(path, date, first, count):
    raw = subprocess.check_output(['pdftotext', '-layout', str(path), '-'], encoding='utf-8')
    pages = raw.strip().split('\f')
    if len(pages) != count:
        raise ValueError(f'Unexpected page count in {path}')
    pages[0] = pages[0][pages[0].index(date):]
    parts = []
    for page, block in enumerate(pages, first):
        lines = [line.strip() for line in block.strip().splitlines()]
        if lines.pop() != str(page):
            raise ValueError(f'Check printed page {page} of {path}')
        text = re.sub(r'[ \t]+', ' ', '\n'.join(lines).strip())
        text = text.replace('\xad\n', '').replace('\xad', '-')
        # Correct recognizer spacing in headings, signatories and the jurisdiction clause.
        for old, new in [('TH E', 'THE'), ('T H E', 'THE'), ('G EN ER A L', 'GENERAL'),
                         ('L a r r y L . S im m s', 'Larry L. Simms'), ('L eo n U lm an', 'Leon Ulman'),
                         ('Office o f Legal Counsel', 'Office of Legal Counsel'),
                         ('cognizable rn United States', 'cognizable in United States'), ('§519).The', '§ 519). The')]:
            text = text.replace(old, new)
        if path.name == 'olc.pdf':
            text = excerpts(page, text)
        parts.append(f'### Printed page {page}\n\n{text}')
    return '\n\n'.join(parts)


def main(src, stage):
    for name, digest in HASHES.items():
        if sha256((src / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Source changed. Review {name} before rebuilding.')
    pr = federal(src / 'olc.pdf', 'November 2, 1981', 318, 5)
    vi = federal(src / 'vi.pdf', 'October 2, 1980', 795, 2)
    stage.mkdir(parents=True, exist_ok=False)
    for code, name, text in [('pr', 'opinions-index', INDEX), ('pr', 'opinions-full', HISTORY + '\n' + pr),
                             ('vi', 'federal-prosecutors', VIRGIN_ISLANDS + '\n' + vi)]:
        dest = stage / f'ethics-check-{code}' / 'references'
        dest.mkdir(parents=True, exist_ok=True)
        (dest / f'{name}.md').write_text(text.strip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

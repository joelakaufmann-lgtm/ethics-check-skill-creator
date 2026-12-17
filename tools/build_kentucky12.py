"""Rebuild the two judicial ethics texts from Descrybe primary case passages.

Pass SOURCE NEW_STAGE. SOURCE/kentucky.json stores the two raw court passage
arrays by Descrybe case ID, with no summaries, tokens or platform metadata.
"""
from hashlib import sha256
import json
from pathlib import Path
import sys


DIGEST = '6d4e82af27745d236e47dc9e0b15724a0450fcc0e4bec9983d3431ea8ecdd27b'
SHAKE = 'https://openjurist.org/122/sw3d/577/shake-v-ethics-committee-of-the-kentucky-judiciary-1881350'
MCDONALD = 'https://openjurist.org/3/sw3d/740/mcdonald-v-ethics-committee-ky-judiciary-1773318'
WINTER = 'https://www.opn.ca6.uscourts.gov/opinions.pdf/16a0206p-06.pdf#page=8'
RULE = 'https://govt.westlaw.com/kyrules/Document/N0EBE8DD0D17611EFA55DB935C8241364'


def render(source):
    if sha256(source).hexdigest() != DIGEST:
        raise ValueError('Review changed Kentucky case passages before release.')
    raw = json.loads(source)
    # Shake 579, 584. Join contiguous passages at sentence or citation boundaries.
    opening, reasoning, reporting, decision = raw['c1881350']
    body = ' '.join((opening[opening.index('The question presented was'):], reasoning,
                     reporting[:reporting.index(' Movant requests')]))
    body = body.replace('5A(l)(c)', '5A(1)(c)')
    for start in ('It was suggested to the Committee', 'This interpretation of the Code'):
        body = body.replace(' ' + start, '\n\n' + start)
    adopted = decision[decision.index('For the foregoing reasons'):decision.index(' LAMBERT, C.J.')]
    if not body.endswith('must be reported individually.') or 'is hereby adopted' not in adopted:
        raise ValueError('Verify delimitation of JE-98 and disposition.')

    # McDonald 742, 746. Preserve the signature notation as extracted.
    opening, answer, decision = raw['c1773318']
    advisory = opening[opening.index('Question: May retired'):].replace(' Answer:', '\n\nAnswer:')
    advisory += '\n\n' + answer.replace(' s/ Chairman', '\n\ns/ Chairman')
    vacated = decision[:decision.index(' LAMBERT, C.J.')]
    if not advisory.endswith('s/ Chairman') or 'JE-95 is hereby vacated' not in vacated:
        raise ValueError('Verify delimitation of JE-95 and disposition.')

    return f"""# Kentucky · historical judicial ethics advice

**Scope.** [SCR 3.130(8.2)(b)](rpc.md) requires lawyers seeking judicial office to follow applicable judicial conduct provisions. The Kentucky Supreme Court reproduced the committee’s advice below when reviewing it. These are the questions, answers and reasoning as preserved in the judgments, with each court disposition separately identified. The originals, including any subsequent cautions or annotations, have not been independently compared. See the [separate KBA E-series directory](opinions-index.md) for lawyer ethics opinions. No KBA text is reproduced.

## JE-98 · fundraiser tickets · adopted under former Canon 5

[*Shake v. Ethics Committee of the Kentucky Judiciary*]({SHAKE}), 122 S.W.3d 577, 579, 584 (Ky. December 18, 2003), No. 2002-SC-0247-OA.

**Committee text in Part II, p. 579**

{body}

**Court disposition in Part IV, p. 584**

{adopted}

**Use today.** JE-100 was a separate mediation issue. For JE-98, record whose campaign the appearance advances, who pays, the amount, guests and any requested donation. The old amounts and food-and-drink test cannot establish a current safe harbor. Check [SCR 4.300, Canon 4]({RULE}), especially Rule 4.1(A)(4)–(5), comments [8]–[9], applicable exceptions and election finance statutes for the date in question. Compare the [Sixth Circuit’s discussion of contributions and tickets in *Winter v. Wolnitzek*]({WINTER}), slip pp. 8–9 (August 24, 2016), under the code before it. A [secondary source](https://ezel.ai/ethics-opinions/judicial-ky/98-campaign-fundraiser-ticket-contributions) reports a caution referring to *Carey v. Wolnitzek*, 2008 WL 4602786. Verify that notation and later history. Distinguish soliciting campaign funds from contributing to someone else’s campaign.

## JE-95 · retired judges and endorsements · VACATED

**Do not apply this advice.** [*McDonald v. Ethics Committee of the Kentucky Judiciary*]({MCDONALD}), 3 S.W.3d 740, 742, 746 (Ky. 1999, amended November 15), No. 99-SC-00531-OA. The committee answered a judicial candidate’s inquiry on April 20, 1999. Identify whether the person is a candidate, a judge currently serving, or a retiree considering an assignment. Check the application provisions of SCR 4.300, Rule 4.1(A)(3) and current decisions before advising.

**Committee text on p. 742, vacated**

{advisory}

**Court disposition on p. 746**

{vacated}

Research copies checked December 17, 2026 against Descrybe primary opinion passages c1881350 and c1773318. Spacing and paragraph breaks normalized. The numeral in Canon 5A(1)(c) replaces an apparent lowercase letter in the extraction. Verify pinpoints, signature formatting and later history against the official publications before quoting.
"""


def main(source, stage):
    text = render((source / 'kentucky.json').read_bytes())
    stage.mkdir(parents=True, exist_ok=False)
    dest = stage / 'ethics-check-ky' / 'references'
    dest.mkdir(parents=True)
    (dest / 'opinions-full.md').write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

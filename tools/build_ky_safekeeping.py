"""Stage the Kentucky court rule quoted in E-458 and the separate 5.8 connector text.

Usage: python3 -I tools/build_ky_safekeeping.py E-458.pdf 5.8.json NEW_STAGE
Keep original sources private. Requires Poppler. See BUILD-NOTES for JSON fields.
"""
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import sys

SOURCE = '4365833cef1a6612ac4672de4728deca1fb46796a2e40b32ca3a7004a7376315'
# Independently compared with the court order text at the page locators below.
RULE = 'c082d2468c44d1e243f97005a97a54b8da9dcac5d9965c7ed6215e6ef5659c63'
ORDERS = 'https://www.kycourts.gov/Courts/Supreme-Court/Supreme%20Court%20Orders/'
KBA = 'https://kybar.org/Portals/0/Admin/Ethics%20Opinions/'
COMPILED = 'https://govt.westlaw.com/kyrules/Document/N45D4E370BB6A11ECB07CABA075E1F7F9'


def extract(page):
    quote, marker, _ = page.strip().partition('\nEmphasis Added.')
    paragraphs = re.split(r'\n(?=\([a-e]\) )', quote)
    if not marker or [s[:3] for s in paragraphs] != ['(a)', '(b)', '(c)', '(d)', '(e)']:
        raise ValueError('Check the page, rule boundaries and paragraph labels.')
    rule = '\n\n'.join(' '.join(p.split()) for p in paragraphs)
    if sha256(rule.encode()).hexdigest() != RULE:
        raise ValueError('Rule text changed. Compare all five paragraphs against the court orders.')
    return rule


def services(data):
    # Compare only the original passages in document order. Ignore editorial summaries.
    if (data.get('version_id') != '1f4a8824-6e3e-4a71-b180-d8607a9eeaa6'
            or data.get('citation') != 'SCR 3.130(5.8)' or data.get('jurisdiction') != 'Kentucky'
            or data.get('total_chunks') != 2 or len(data.get('chunks', [])) != 2
            or data.get('char_count') != 894):
        raise ValueError('Check the source identity and both connector passages for 5.8.')
    text = '\n'.join(data['chunks'])
    if sha256(text.encode()).hexdigest() != 'a6d305f02bce6dee14efbbfbe60b039a552240874274e55354aba2ead5098755':
        raise ValueError('Compare all of 5.8 with the amendment before updating the text.')
    return text.replace('\n', '\n\n')


def render(rule, related):
    return f"""# Kentucky · Client property, intermediary work and law-related services

## SCR 3.130(1.15) Safekeeping property

**Edition.** This is the court rule as quoted on March 15, 2024 in [KBA E-458, PDF p. 2]({KBA}KBA%20E-458.pdf?ver=a96G8kBH-UZb9QXwPYYH_w%3D%3D#page=2). The quotation excludes the committee’s explanation and emphasis. The five paragraphs match the indexed amendment texts identified below. Check the [compiled rule]({COMPILED}), Supreme Court Commentary and intervening orders for the date of conduct. No full, current compilation was verified in this review.

{rule}

## Which version applies?

| Provision | Supreme Court of Kentucky source | Check |
|---|---|---|
| (a) and (d) | [Order 2009-05, pp. 62–63]({ORDERS}200905.pdf#page=62), effective July 15, 2009 | Use these pages for separation, records and service charges. Later amendments affect the other paragraphs. |
| (b) and (c) | [Order 2013-12, § XIII, p. 9]({ORDERS}201312.pdf#page=9), effective January 1, 2014 | Compare the earlier reference to third persons in (b) and (c) with the amended provisions. Paragraph (a) still addresses third-person property. |
| (e) | [Order 2017-18, § XVI, p. 10]({ORDERS}201718.pdf#page=10), effective January 1, 2018 | Cross-check the advance-fee exception against the version of 1.5(f) in force. See [Order 2020-03, § V, p. 4]({ORDERS}202003.pdf#page=4), effective March 1, 2020, and the [conduct copy](rpc.md). |
| Prospective renumbering | [Order 2026-42, item 35, pp. 51–52]({ORDERS}202642.pdf#page=51), effective July 1, 2027 subject to further order | Use [SCR 3.06(1.15)](future-order-2027.md) only after confirming it took effect for the relevant date. |

The indexed compilation lists April 1, 2022 as an effective date. Its rule history identifies the amendment to (e) as effective January 1, 2018. [Order 2022-11, § X, p. 7]({ORDERS}202211.pdf#page=7) removed the year label from the Commentary across the range 1.1–8.5. That provision does not amend the operative words of 1.15. Verify the signed orders and later amendments before assigning an effective date to particular language.

## Questions before releasing money

- Identify the owner of the funds, all competing claimants and the legal basis of each claim. Distinguish a dispute between lawyer and client from a claim by an outsider. For the latter, read E-458 and check any relevant lien, assignment, court order, agreement and governing law separately. The KBA opinion remains external.
- Compare the fee agreement with 1.5(f) before applying (e). Check any signed writing, informed consent, fee amount, scope and time period. Distinguish sums already earned from costs or services still to be incurred.
- Confirm the applicable banking, overdraft, interest and account requirements independently. Review [1.17(g) and 1.19](rpc.md) separately for a practice sale or dissolution.

## SCR 3.130(2.2) · Former intermediary rule

[Order 2009-05, § XXII, p. 75]({ORDERS}200905.pdf#page=75) expressly deleted SCR 3.130(2.2), effective [July 15, 2009]({ORDERS}200905.pdf#page=1). For earlier conduct, locate the historical text. Check the work actually undertaken. Compare [1.7 on conflicts and 2.4 on neutral service](rpc.md) and read the status warning on [KBA E-361, p. 1]({KBA}KBA_E-361.pdf#page=1) before using older advice.

## SCR 3.130(5.8) · Responsibilities regarding law-related services

[Order 2022-11, § XIII, p. 9]({ORDERS}202211.pdf#page=9) added 5.8 effective [April 1, 2022]({ORDERS}202211.pdf#page=1). The two paragraphs below are from Descrybe, checked against indexed court order text on December 17, 2026. The [compiled rule](https://govt.westlaw.com/kyrules/Document/NA15B5730BB6D11ECB07CABA075E1F7F9) and Commentary remain unconfirmed. For later conduct check the prospective renumbering in [Order 2026-42, item 65](future-order-2027.md).

{related}

First identify the service under (2). Then check whether the lawyer separates the legal work from other services. Where another entity provides the service, identify who controls it and document what the recipient understood about legal protections.

[Source checks and limitations](../BUILD-NOTES.md)
"""


def main(pdf, connector, stage):
    data = pdf.read_bytes()
    if sha256(data).hexdigest() != SOURCE:
        raise ValueError('Check the publication, rules and reuse terms before changing source.')
    page = subprocess.check_output(
        ['pdftotext', '-f', '2', '-l', '2', '-enc', 'UTF-8', '-raw', '-', '-'], input=data
    ).decode('utf-8')
    text = render(extract(page), services(json.loads(connector.read_text(encoding='utf-8'))))
    stage.mkdir(parents=True, exist_ok=False)
    folder = stage / 'ethics-check-ky' / 'references'
    folder.mkdir(parents=True)
    (folder / 'safekeeping.md').write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

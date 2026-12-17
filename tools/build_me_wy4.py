"""Rebuild the Maine and Wyoming supplements from reviewed local sources.

python3 -I tools/build_me_wy4.py SOURCE NEW_STAGE
Use the named original PDFs and the LSC page's rendered Chrome innerText.
Keep source captures private. The separate LSC output is licensed CC BY-SA 4.0.
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys


HASHES = {
    'map.pdf': 'e0ed351a34ffdb9e45ad0bd3e08d26068af0b46508989aca76a391c532160258',
    'fund.pdf': '31ae69dacd4e89b267dac149d0dbe19a20b4bb37b8dbf5eeae10e472efadd318',
    'cfr.pdf': '1f7f33051d65806663a0c0e9f7359710390f3bd96077837f4953c558b7dd476e',
    'ao17.html.txt': 'c5fa711392916ee5f03dec30c0bd71943a0ce01cdd537ff8485e044bab36e2ed',
}
LSC = 'https://www.lsc.gov/about-lsc/laws-regulations-and-guidance/advisory-opinions/advisory-opinion-2017-003'
CFR = 'https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/pdf/CFR-2025-title45-vol5-sec1610-6.pdf'
COURT = 'https://www.courts.maine.gov/rules/text/'


def pdf(path, mode):
    return subprocess.check_output(['pdftotext', '-enc', 'UTF-8', mode, str(path), '-']).decode()


def maine(path, pages, count):
    parts = pdf(path, '-layout').rstrip().split('\f')
    if len(parts) != pages:
        raise ValueError(f'{path.name}: page count changed')
    # Omit the tables of contents. Retain paragraph indentation and page breaks.
    start = 'PREAMBLE' if path.name == 'map.pdf' else 'RULE 1. PURPOSE AND SCOPE'
    first = next(i for i, page in enumerate(parts) if start in page)
    parts[first] = parts[first][parts[first].index(start):]
    numbers = re.findall(r'^\s*RULE\s+(\d+)\.', '\n'.join(parts[first:]), re.M)
    if list(map(int, numbers)) != list(range(1, count + 1)):
        raise ValueError(f'{path.name}: rule sequence changed')
    return '\n\n'.join(f'### PDF page {i}\n\n~~~text\n{part.rstrip()}\n~~~'
                       for i, part in enumerate(parts[first:], first + 1))


def federal(path):
    raw = pdf(path, '-raw')
    text = raw[raw.index('§1610.6 Exceptions'):raw.index('§1610.7 Notification')]
    text = ' '.join(text.replace('-\n', '').split()).replace('§1610.6', '§ 1610.6')
    if (re.findall(r'part (\d+)', text) != ['1613', '1615', '1626', '1637']
            or not text.endswith('1637;') or 'separately funded public defender' not in text):
        raise ValueError('unexpected section 1610.6 boundaries')
    return re.sub(r' \(([a-d])\) ', r'\n\n> (\1) ', text)


def lsc(path):
    text = path.read_text(encoding='utf-8')
    body = text[text.index('\nQUESTION PRESENTED\n'):text.index('\nContact Information\n')].strip()
    if (not body.endswith('Graduate Fellow') or body.count('[fn]') != 1 or body.count('[/fn]') != 1
            or 'Legal Aid of Wyoming' not in body):
        raise ValueError('incomplete LSC opinion')
    return f"""# Legal Services Corporation · Advisory Opinion 2017-003

**Attribution and terms.** Legal Services Corporation (LSC), Office of Legal Affairs. Ronald S. Flagg, Stefanie K. Davis and Blair L. Gilbert. [Original publication]({LSC}) · [LSC terms](https://www.lsc.gov/terms-use) · [Creative Commons Attribution–ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). © 2026 Legal Services Corporation, as displayed on the site. No endorsement is implied.

**Changes.** Captured December 17, 2026. The full opinion follows as plain text. The title, attribution and layout are editorial. Navigation, menus and link targets are omitted. The displayed inline footnote markers and original citations are retained. This file is available separately under CC BY-SA 4.0, including for commercial reuse. Credit the authors and source, link the license, identify changes and apply the same license to adaptations. The noncommercial tool license does not restrict this file.

## AO-2017-003 · Civil commitment representation

~~~text
{body}
~~~"""


def outputs(src):
    yield 'me', 'assistance', f"""# Maine Assistance Program for Lawyers and Judges

[Maine Judicial Branch, rules with amendments effective April 11, 2025]({COURT}mr_map_2025-04-11.pdf). Retrieved December 17, 2026. Preamble and Rules 1–10. The contents page is omitted. Page labels are editorial. Check the court copy and later orders before relying on this search text.

For a self-referral, court referral or request for a progress report, start with Rules 6–7. Read the exceptions in Rules 8 and 9 alongside [professional conduct Rule 8.3](rpc.md). Identify the role of each participant and the origin of each item of information before reaching a reporting conclusion.

{maine(src / 'map.pdf', 9, 10)}"""
    yield 'me', 'client-protection', f"""# Maine Lawyers’ Fund for Client Protection

[Maine Judicial Branch, rules with amendments effective April 22, 2019]({COURT}mrlfcp_2019-04-24.pdf). Retrieved December 17, 2026. Rules 1–18, including reserved Rule 16. The table of contents is omitted. Page labels are editorial. Check line breaks, joined words and subsequent orders against the original before quoting.

Trace the claimant, conduct, loss and timing under Rules 10–12, then check the payment and recovery provisions in Rules 13–15. Review confidentiality in Rule 17 and compensation in Rule 18 before undertaking representation. Check the [separate grievance procedure](disciplinary-procedure.md) independently.

{maine(src / 'fund.pdf', 13, 18)}"""
    yield 'wy', 'opinions-full', lsc(src / 'ao17.html.txt')
    yield 'wy', 'public-defense', f"""# Wyoming · funded representation in civil commitment cases

[LSC AO-2017-003]({LSC}) applies to Legal Aid of Wyoming’s arrangement with Laramie County. The [separately licensed text](opinions-full.md) addresses whether specified funding restrictions applied to representation of indigent people with appointed counsel. Some clients could not attest to their status. Avoid assuming a civil case automatically falls outside the public defender exception.

1. Identify the right to appointed counsel and the statute in effect at the time. Start with Wyo. Stat. § 25-10-109(g) in the opinion and check the [legislature’s current text](https://www.wyoleg.gov/StateStatutes/Statutes).
2. Identify the government’s undertaking, the contract, who paid for the work and whether any LSC money supported it. Trace the actual funding for this matter.
3. Check the applicable edition of Part 1610 and the incorporated restrictions. The 2017 opinion cites § 1610.6(a) for the exception. In the 2025 text below, the introductory clause contains the program test. Paragraph (a) lists criminal proceedings and paragraph (c) points to Part 1626. Verify [the current regulation](https://www.ecfr.gov/current/title-45/section-1610.6) before relying on the older locator.
4. Assess the client’s capacity, confidentiality, conflicts and the payer’s influence separately under [Wyoming Rules 1.14, 1.6, 1.7, 1.8(f) and 5.4](rpc.md). The funding opinion does not decide those professional duties.

## Federal regulation · October 1, 2025 edition

[45 CFR § 1610.6, GovInfo]({CFR}). Retrieved December 17, 2026. Federal regulation only. Line wraps and end-of-line word breaks normalized. Neighboring sections omitted.

> {federal(src / 'cfr.pdf')}"""


def main(src, dest):
    for name, expected in HASHES.items():
        if sha256((src / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'{name}: changed source, review before extraction')
    records = list(outputs(src))
    dest.mkdir(parents=True, exist_ok=False)
    for code, name, text in records:
        folder = dest / f'ethics-check-{code}' / 'references'
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f'{name}.md').write_text(text.rstrip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

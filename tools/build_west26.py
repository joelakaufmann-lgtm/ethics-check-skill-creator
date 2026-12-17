"""Rebuild the separately sourced lawyer opinions and Arizona court materials.

python3 -I tools/build_west26.py SOURCE NEW_STAGE
Use the PDFs listed below and UTF-8 innerText of the Utah opinion pages in Chrome.
The Arizona county attorney letter is transcribed from PDF pages 155–156.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess


SOURCES = {
    'co.pdf': ('https://www.coloradojudicial.gov/sites/default/files/2025-07/C.J.E.A.B.%20Ad.%20Op.%202025-02.pdf',
            '6a16daaaea3b4a3ae736eb6746adb5cca7baae5fb3978925c7f03ede1bf7d319'),
    'co23.pdf': ('https://www.coloradojudicial.gov/media/12674',
            'f51ead6e9f66d5661b7003e4b90c6ad6493ca153aa4fe94ade4ea0e6f668e08b'),
    'co22.pdf': ('https://www.coloradojudicial.gov/media/13046',
            '58dcdbbbf660c488faf8a0569eb44e42255e0a553b04093b240adb2a514c9cea'),
    'nd.pdf': ('https://attorneygeneral.nd.gov/wp-content/uploads/2023/02/01-L-37.pdf',
            'af58770fb18eb7b87bc9c01c9641cd6492693dc76fc4665871be2ab8ec1c39e8'),
    'ndburke.pdf': ('https://attorneygeneral.nd.gov/wp-content/uploads/2023/03/95burk03.pdf',
            'b0528aabb8b561a92dde2769c52238f2fe18db9f7704988ce78c2cba6c099aae'),
    'ndburke2002.pdf': ('https://attorneygeneral.nd.gov/wp-content/uploads/2023/02/02-L-10.pdf',
            '8420e79562b301a5315b68586c86a7ecf5b0ce509896c70ca80546e7ab20b0f9'),
    'ut07.txt': ('https://www.utcourts.gov/en/court-records-publications/publications/judicial-ethics-opinions/ethics-opinions/2007/07-2.html',
            'bde27bac1bc9ecd7dc20913719b731366578860daa2db0567d7e954c553f7980'),
    'ut96.txt': ('https://www.utcourts.gov/en/court-records-publications/publications/judicial-ethics-opinions/ethics-opinions/1996/96-1.html',
            'c4caf6b56e4b26d5e8d44c359d519188eca36ce6d03e9481fe58e77540004291'),
    'az20.pdf': ('https://www.azcourts.gov/Portals/0/215/Documents/082720FOrderR-20-0034LPABS.pdf',
            '1b4a45f105b4bc7d7e19c12bbae4de7c21cf76b249197c68d8fc365303191ff4'),
    'az25.pdf': ('https://www.azcourts.gov/Portals/0/20/2008-2025%20Rule%20Minutes-Orders/2025%20Rules/R-25-0024%20FinalRulesOrder.PDF',
            '1e991b2cfe1fe56cc72251d54f3f90f8f8ee32026ef4d73881b9ec25ae7e12ea'),
    'azhistory.pdf': ('https://archive.org/download/biennialreporta11offigoog/biennialreporta11offigoog.pdf',
            'a07ef5b5905e1d0f77e187f81847502be4227fe019d249feb8b28443bc463cd1'),
}

EDITION = ('Research copies checked December 16, 2026. Verify the cited source, effective '
           'date, current rules and later action before reliance. Read each original before quoting.')

AZ_LETTER = """## County attorney advice · June 17, 1920

**Printed page 144**

June 17, 1920.

Hon. W. F. Timmons,
County Attorney,
Yuma, Arizona.

In answer to your letter of yesterday, calling attention to the demand of your Superior Court Reporter, presented to the Board of Supervisors, I would state that I have carefully read your letter and duly considered the facts therein stated. I appreciate the importance of the case, and the necessity for our giving prompt attention to the request of the State Department for full particulars as to the Calles murder case therein mentioned. The gravity of this case was brought to the attention of this office and the Governor of the State through diplomatic channels in Washington and Mexico, which demanded our prompt and courteous attention.

Paragraph 2505, Revised Statutes of Arizona, 1913, designating the twelve officers of the county, does not mention the court reporter as one of them. While he must take an official oath when appointed, he is subject to change at any time at the will of the Superior Judge. Subdivision 2 of Paragraph 2391 Revised Statutes of Arizona, designating county charges, states “the compensation of the county attorney, his deputy and stenographer and all expenses necessarily incurred by him in criminal cases arising within the county.” As another county charge, Subdivision 11 of said paragraph reads:

“The contingent expenses necessarily incurred for the use and benefit of the county.”

In such a contingency out of which the claim of the court reporter arises, it would be a calamity if the county officers would be unable to promptly respond for want of authority to meet the financial question of expense required thereby. Every precaution, of course, should be observed by the county attorney and the board of supervisors, in approving claims under the provisions of said Paragraph 2391, Revised Statutes of Arizona.

The law constitutes the county attorney the legal adviser of the Board of Supervisors, under Paragraph 2530, and in the performance of that duty he shall oppose all claims against the county which he deems illegal, and of course he

**Printed page 145**

would not oppose a claim which he deems to be legal, and he should so advise. Said Paragraph constitutes him the legal adviser of all county officers (see Subdivision 6).

This letter in response to your inquiry is written under the provisions of Paragraph 107, R. S. A., 1913, which requires me to exercise supervisory powers over county attorneys, and to give to them my opinion in writing without fee when requested.

I feel that the expense of the services performed in this case is a legal charge, but I do not mean by that that an overcharge should be allowed, and your office, as well as the board of supervisors, should watchfully guard against it. It would seem that the matter is fully covered under the charges enumerated in Paragraph 2391, R. S. A., and most certainly you and no other official (or person) are the legal adviser of all officers of Yuma County."""


def source(folder, name):
    path = folder / name
    if sha256(path.read_bytes()).hexdigest() != SOURCES[name][1]:
        raise ValueError(f'Changed source: {name}')
    if name.endswith('.txt'):
        return path.read_text(encoding='utf-8')
    if name == 'azhistory.pdf':
        return AZ_LETTER
    raw = subprocess.check_output(['pdftotext', '-layout', str(path), '-']).decode()
    return [page.strip() for page in raw.split('\f') if page.strip()]


def pdf_text(pages, first=1):
    return '\n\n'.join(f'**PDF page {i}**\n\n' + '\n'.join(
        line.strip() for line in body.splitlines()) for i, body in enumerate(pages, first))


def arizona(folder):
    auth = source(folder, 'az20.pdf')
    exam = source(folder, 'az25.pdf')
    if len(auth) != 91 or len(exam) != 19 or 'Rule 35.' not in exam[3]:
        raise ValueError('Check Arizona order pagination')
    screening = auth[74]
    if 'he or she is the respondent is' not in screening:
        raise ValueError('Compare Rule 55(b) redline')
    screening = screening.replace('he or she is the respondent is', 'the respondent is')
    return {
        'opinions-full': '\n\n'.join([
            '# Arizona · Attorney General advice to county counsel',
            'Historical research only. The [1919–1920 Biennial Report](' + SOURCES['azhistory.pdf'][0] +
            '#page=155) addresses the county attorney’s duties when reviewing a reporter’s fees. '
            'Compare client identity, independent judgment and reporting duties with the rules in force '
            'on the relevant date. Only the original letter appears below. Line breaks and quotation '
            'marks normalized from the scan. The [State Bar](opinions-index.md) and '
            '[court committee](opinion-locators.md) series remain external.', EDITION,
            source(folder, 'azhistory.pdf')]),
        'authorization': '\n\n'.join([
            '# Arizona Supreme Court · practice authority and admission',
            'Two dated texts. Apply each only after comparing later changes. '
            'For the balance of the rules see the [research checklist](admission-discipline.md).', EDITION,
            '## Rules 31 through 31.3 · January 1, 2021',
            '[R-20-0034, August 27, 2020, attachment 1](' + SOURCES['az20.pdf'][0] + '#page=9). '
            'Use the source if a line wraps unexpectedly or language appears duplicated.',
            pdf_text(auth[8:15], 9),
            '## Rule 35 · January 1, 2026',
            '[R-25-0024, August 28, 2025, attachment A](' + SOURCES['az25.pdf'][0] + '#page=4). '
            'Consult the order for separate changes to Rules 34 and 37 and check the latest exam notices.',
            pdf_text(exam[3:10], 4)]),
        'screening': '\n\n'.join([
            '# Arizona Supreme Court · investigation and screening',
            '[R-20-0034, August 27, 2020, page 75](' + SOURCES['az20.pdf'][0] + '#page=75). '
            'Rule 55 amendments effective January 1, 2021. Historical excerpt only. '
            'The court’s underlined additions are retained and the struck words “he or she is” '
            'are omitted. Unchanged material shown by placeholders must be checked separately. '
            'Never use this extract to calculate a deadline. See the [discipline checklist](disciplinary-procedure.md).',
            EDITION, pdf_text([screening], 75)])}


SERIES = {
    'co': ('Colorado Supreme Court · Judicial Ethics Advisory Board',
           'Lawyers serving as part-time judicial officers. [Chief Justice Directive 94-01, XIII(A)](https://www.coloradojudicial.gov/sites/default/files/2024-08/CJD%2094-01%20Judicial%20Ethics%20Advisory%20Board%20Amended%20August%2013%202024.pdf) '
           'gives compliance with a written opinion evidentiary weight as a good-faith effort under the judicial code. '
           'Neither the Supreme Court nor the Commission on Judicial Discipline is bound. '
           'Check private practice separately under the lawyer rules, including conflicts and former judicial service. '
           'The [Colorado Bar Association series](opinions-index.md) remains external.',
           [('co.pdf', '2025-02 · municipal judge and prosecutor in the same district'),
            ('co23.pdf', '2023-01 · part-time prosecution in an adjoining district'),
            ('co22.pdf', '2022-04 · former client seeking clemency')]),
    'nd': ('North Dakota Attorney General · public lawyers',
           'These [Attorney General opinions](https://attorneygeneral.nd.gov/attorney-generals-office/legal-opinions/) concern statutory limits on public lawyers. '
           'The issuer describes the effect on officials pending judicial resolution. Check subsequent law, '
           'the official’s role and any later action. The criminal statute discussed in 95-L-154 does not '
           'resolve a separate professional conduct question. For former prosecutors check Rules 1.9 and 1.11. '
           'For county representation check client identity, authority to retain counsel, independence and control. '
           '[SBAND opinions](opinions-index.md) remain external.',
           [('ndburke.pdf', '95-L-154 · former prosecutor and parole letter'),
            ('nd.pdf', '2001-L-37 · authority to retain private counsel'),
            ('ndburke2002.pdf', '2002-L-10 · selection of insurance defense counsel')]),
    'ut': ('Utah Ethics Advisory Committee · judicial roles and legal practice',
           'These historical informal judicial opinions address restrictions on law practice. '
           '[UCJA 3-109(9)](https://legacy.utcourts.gov/rules/view.php?rule=3-109&type=UCJA) assigns good-faith evidentiary effect to compliance with an informal '
           'opinion. Binding interpretations are reserved for formal opinions. Confirm the current judicial code '
           'and role definitions. Do not apply lawyer Rule 1-522 to these materials. The separate '
           '[Bar opinion series](opinions-index.md) remains external.',
           [('ut07.txt', '07-2 · part-time traffic referee and criminal practice'),
            ('ut96.txt', '96-1 · full-time justice court and practice restrictions')]),
}


def opinions(folder, code):
    name, note, rows = SERIES[code]
    result = ['# ' + name, note, EDITION, '## Opinion index']
    result.extend('- [' + label + '](' + SOURCES[key][0] + ')' for key, label in rows)
    for key, label in rows:
        obj = source(folder, key)
        if code == 'ut':
            start = '\nInformal Opinion 07-2\n' if key == 'ut07.txt' else '\nINFORMAL OPINION 96-1\n'
            body = obj[obj.index(start):obj.index('\nUtah Courts\n')].strip()
        else:
            body = pdf_text(obj)
        if key == 'ndburke.pdf':
            # The private individual's identity is unnecessary to the prosecutor analysis.
            person = re.search(r'Based upon the information that I have received, (\w+) (\w+)', body)
            if not person:
                raise ValueError('Check the name suppression in 95-L-154')
            body = re.sub(r'\b(?:' + re.escape(person[1]) + r'\s+)?' + re.escape(person[2]) + r'\b',
                          '[name omitted]', body)
            body = '**Editorial note.** The private individual’s name is omitted throughout this letter.\n\n' + body
        if label.split()[0] not in body:
            raise ValueError(label)
        result.extend(['## ' + label, '[Original publication](' + SOURCES[key][0] + ')', body])
    return {'opinions-full': '\n\n'.join(result)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('stage', type=Path)
    args = parser.parse_args()
    outputs = {'az': arizona(args.source)}
    for code in SERIES:
        outputs[code] = opinions(args.source, code)
    args.stage.mkdir(parents=True, exist_ok=False)
    for code, files in outputs.items():
        path = args.stage / ('ethics-check-' + code) / 'references'
        path.mkdir(parents=True)
        for name, text in files.items():
            clean = re.sub(r'\n{3,}', '\n\n', text.strip())
            (path / (name + '.md')).write_text(clean + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()

"""Rebuild court and commission supplements from checked local copies.

python3 -I tools/build_public_ethics.py SOURCE NEW_STAGE [as dc gu mp ok pr sc vi]
The hashes identify the selected research editions, not their legal currency.
"""
from hashlib import sha256
from html import unescape
from pathlib import Path
import argparse
import re
import subprocess


HASHES = {
    'dcbar2015.pdf': 'a22a9978e21fec510599ecf77553e606f33a7307f98eb84da0c3de15c6dae628',
    'dc242.pdf': 'cd22a8cc39a0f66896a384bd0cc7f76dcb94e7b904050f20b02a4e8f8fabea2b',
    'dc251.pdf': '6a58b63ec7de2e52a78d1fe4a57aed9a312768c7cec75d9bc9cd5a02838a20e6',
    'gu04.pdf': '61a9eb06f19b1926bfc57fd9e5e956e704f70875471105415d872195a7206a03',
    'pr21.pdf': '882656f010d523c2c77fafc49d25a5d4a5e0ac21f778dbde3a6ab1008fff220b',
    'pr114.pdf': 'bb215508bbb058b1f5ffd26e25c4c84e3eb79964217d17c1617e79fcdeb873de',
    'r07.pdf': '152b14132deaf5b0a088baf7a06b82e24821bfb0e7885a4f54da825d6844bf42',
    'ok5-local.pdf': '4e13d077909564b13c2c09842483bd649bbde1299d5149d16e53f86ce567ebbf',
    'AO92008N.NEW.pdf': '50b8df92adb871efe043b614d72a44c14ce8f88d5f8bf9e5ac0bf8fc0035761c',
    'AO92169N.NEW.pdf': 'ce149980a5164fb5d3940ec8cc27bb1dee4c40e398aad6e05e642a1026b77451',
    'AO92217N.NEW.pdf': '1b647f1612ee6f9e7053ea65350ab178e6e06eea110853c9947976c71ccabb98',
    'AO93002N.NEW.pdf': '2f2053c0473a0845fae9acdd14f20bf8fd8329616f2e4024cb9e7ebcf25cbc34',
    'AO93048N.NEW.pdf': 'b1c05a8a15a264edec211f8f9b189195084c80bf4c3b50c9517f19610378dfa1',
    'as133.html': '0de2663782e225c723ec67a921fab1933358a3f7114cb9651c83a76a1acf250f',
    'asM.html': '1b0bece181f811d720eb58b358c8e14cdff9959cfb6b8e3b1beb4fce66652b69',
    'vi303.html': 'c650873538993db28e738421b7e031e2e9cb6a03a1c53e5d6c492adde8fd626a',
}
COURT = 'https://www.dccourts.gov/sites/default/files/2017-06/'
SEC = 'https://ethics.sc.gov/sites/ethics/files/Documents/Advisory%20Opinions/Advisory%20Opinion%20Topics/'
SC_OPINIONS = [
    ('92008', 'November 20, 1991', 'Leaving a public agency and appearing before it'),
    ('92169', 'May 27, 1992', 'County counsel defending clients after local arrests'),
    ('92217', 'October 21, 1992', 'County counsel’s law partner, spouse and county insurance'),
    ('93002', 'September 16, 1992', 'Lawyer on a municipal land bank commission'),
    ('93048', 'December 16, 1992', 'Extra city work for the city attorney’s firm · revised'),
]
REVIEW = ('Checked December 16, 2026. Research copy. Read the source image before quoting. '
          'Confirm amendments, later decisions, effective dates and applicable forum. '
          'A historical decision does not establish anyone’s current status.')


def read(src, name):
    path = src / name
    if sha256(path.read_bytes()).hexdigest() != HASHES[name]:
        raise ValueError(f'Check the changed original {name}')
    if name.endswith('.html'):
        raw = path.read_text(encoding='utf-8')
        body = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', raw, flags=re.S)
        return ' '.join(unescape(re.sub('<[^>]+>', ' ', body)).split())
    raw = subprocess.check_output(['pdftotext', '-layout', path, '-'], encoding='utf-8')
    return '\f'.join('\n'.join(line.rstrip() for line in p.splitlines()).strip() for p in raw.split('\f')).strip()


def pages(body, first=1):
    return '\n\n'.join(f'**Source page {i}**\n\n{p.strip()}' for i, p in enumerate(body.split('\f'), first))


def sc(src):
    out = ['# South Carolina · public lawyers and private representations',
           'These five State Ethics Commission rulings apply the state ethics statute to public service. '
           'Read the [conditions for formal opinions](https://ethics.sc.gov/advisory-opinions) and '
           '[S.C. Code § 8-13-320(11)](https://www.scstatehouse.gov/code/t08c013). Confirm the law '
           'on the relevant date, the requesting party’s facts and any amendment or revocation. '
           'The ruling dates and series years can differ. Do not assume current protection.',
           'Check RPC 1.7, 1.9, 1.10 and 1.11 independently under [Rule 407](rpc.md). '
           'Separate statutory recusal from client consent and imputation. The [Bar opinions](opinions-index.md) '
           'are a different series. ' + REVIEW,
           '| SEC number | Printed date | Issue |', '|---|---|---|']
    bodies = []
    for n, date, topic in SC_OPINIONS:
        name = f'AO{n}N.NEW.pdf'
        key = f'AO{n[:2]}-{n[2:]}'
        text = read(src, name)
        if key not in text or date not in text or 'DISCUSSION' not in text:
            raise ValueError(key)
        text = '\n'.join(line for line in text.split('\n') if not line.startswith('F:\\APPS')).strip()
        url = SEC + '19' + n[:2] + '/' + name
        out.append(f'| [{key}]({url}) | {date} | {topic} |')
        bodies.extend([f'## SEC {key} · {topic}', f'[Commission PDF]({url}) · {date}', pages(text)])
    return {'state-ethics': '\n\n'.join(out[:3] + ['\n'.join(out[3:])] + bodies)}


def dc(src):
    rule = read(src, 'dcbar2015.pdf')
    start = rule.index('Rule XI. Disciplinary Proceedings')
    body = rule[start:rule.index("Rule XII. Clients", start)].strip()
    numbers = re.findall(r'(?:^|\f)\s*Section (\d+(?:\.\d+)?)\.', body, re.M)
    if numbers != sorted([str(i) for i in range(1, 21)] + ['8.1', '12.1'], key=float):
        raise ValueError('Reconcile Rule XI')
    repeal = read(src, 'dc251.pdf').split('No. M-251-15')[1]
    if 'Section 19 (f)' not in repeal or 'March 1, 2016' not in repeal:
        raise ValueError('Check supersession')
    conduct = read(src, 'dc242.pdf')
    if not all(key in conduct for key in ('Rule 1.10-', 'Rule 1.15-', 'Rule 7.1-')):
        raise ValueError('Check the amended version')
    conduct = conduct[conduct.index('Rule 1.10-'):].split('ENTERED BY DIRECTION')[0].strip()
    return {
        'discipline-2016': '\n\n'.join([
            '# District of Columbia · Rule XI as published for January 31, 2016',
            '**Historical only. Section 19(f) was deleted effective March 1, 2016.** '
            'The later order appears first to prevent reliance on the earlier provision. '
            'Review the [subsequent orders and current publication](disciplinary-procedure.md) before '
            'using a deadline, sanction, reinstatement condition or trust-account provision. '
            'The court PDF text layer has OCR errors, including letters in place of numbers. ' + REVIEW,
            '## Later deletion · February 4, 2016',
            f'[Order M-251-15]({COURT}M-251-15-order-2016.pdf)',
            'No. M-251-15' + repeal.rstrip(),
            '## Earlier Rule XI · December 23, 2015',
            f'[Order M-250-15]({COURT}M-250-15.pdf) · Rule XI only. '
            'All 22 section headings, including 8.1 and 12.1, appear in order. '
            'Use this version for its effective period instead of inferring missing provisions from the 2008 excerpts.',
            pages(body, 1 + rule[:start].count('\f'))]),
        'conduct-2015': '\n\n'.join([
            '# District of Columbia · imputation, safekeeping and communications',
            f'[Court of Appeals amended order M-242-12]({COURT}M-242-12_amended.pdf) · listed October 27, 2015. '
            'Historical Rule 1.10, Rule 1.15 and Rule 7.1 materials. Compare the court’s bold revisions, '
            'numbering and OCR against the PDF. Formatting is not preserved. Check later changes '
            'in the [order list](rpc.md) and [2025 materials](conduct-orders.md). ' + REVIEW,
            pages(conduct)])}


def pr(src):
    out = ['# Puerto Rico · Aplicación de las Reglas de Conducta Profesional de 2026',
           'Decisiones disciplinarias del Tribunal Supremo. Se excluye la primera hoja de cada PDF '
           'con la ficha editorial. Coteje los textos con la edición oficial, las correcciones y las '
           'órdenes posteriores. Verifique la fecha de cada acto y la vigencia de la norma. '
           'No infiera el estado profesional actual de ninguna persona a partir de estas decisiones.',
           'Consulte las [Reglas](rpc.md) y separe el requerimiento judicial de la conducta que originó '
           'la queja. Compare las obligaciones de responder a las órdenes del Tribunal, la facultad '
           'disciplinaria y las consecuencias del incumplimiento. No son opiniones consultivas.']
    for n, case in [('21', 'AB-2025-0079'), ('114', 'TS-16,789')]:
        body = read(src, 'pr' + n + '.pdf').split('\f', 1)[1]
        if case not in body or '8.1' not in body or '3.3' not in body:
            raise ValueError(case)
        out.extend([f'## 2026 TSPR {n} · {case}',
                    f'[Tribunal Supremo](https://dts.poderjudicial.pr/ts/2026/2026tspr{n}.pdf) · '
                    'Consultado el 16 de diciembre de 2026.', pages(body, 2)])
    return {'discipline-2026': '\n\n'.join(out)}


def gu(src):
    text = read(src, 'gu04.pdf')
    start = text.index('[30]')
    body = text[start:].split('[55]')[0]
    if '[34]' not in body or '2024 Guam 18' not in body:
        raise ValueError('Check the imputation discussion')
    return {'imputation': '\n\n'.join([
        '# Guam · People v. Crisostomo, 2026 Guam 4',
        '[Supreme Court of Guam, paragraphs 30–54](https://guamcourts.gov/sites/default/files/SupremeCourtOpinions/Opinion%20%282026%20Guam%204%29.pdf) · '
        'Selected judicial reasoning only. Read the opinion from the start and the conclusion at paragraph 55 '
        'for the case posture and disposition. This extract omits earlier witness testimony. ' + REVIEW,
        'Separate the conflict of appointed counsel from imputation to the alternate defender’s office. '
        'Compare the court’s treatment of 2024 Guam 18 with the [GRPC](rpc.md), especially Rule 1.10. '
        'Check the particular screening facts, the timing of withdrawal and any required court permission. '
        'The decision does not establish a Bar advisory series.', pages(body.strip(), 1 + text[:start].count('\f'))])}


def mp(src):
    text = read(src, 'r07.pdf')
    if re.findall(r'(?:^|\f) *Rule (\d+)\.', text, re.M)[-22:] != [str(i) for i in range(1, 23)]:
        raise ValueError('Check the discipline headings')
    return {'discipline-2019': '\n\n'.join([
        '# Northern Mariana Islands · September 17, 2019 discipline compilation',
        '[Commonwealth Law Revision Commission](https://www.cnmilaw.gov/docs/courtrules/R07.pdf) · '
        'Read this later publication alongside the [2015 order](disciplinary-procedure.md). '
        'Do not assume the date in a compilation changes every provision. '
        'Rule 5 stops at subdivision (c). For voluntary lawyer assistance, '
        'consult the [2026 announcement](https://www.nmijudiciary.gov/news/supreme-court-issues-new-rule-on-lawyer-assistance-program) '
        'and obtain the signed order before stating the scope of Rule 5(d). '
        'Rule 3 incorporates outside material. Do not supply omitted ABA text from memory. ' + REVIEW,
        pages(text)])}


def ok(src):
    law = read(src, 'ok5-local.pdf').split('\f', 1)[1]
    law = law[law.index('§5-2. Oath.'):law.index('§5-14.')].strip()
    if '§5-3. Duties' not in law or '§5-13.' not in law:
        raise ValueError('Check Oklahoma Title 5')
    law = re.sub(r'^Oklahoma Statutes - Title 5\. Attorneys and State Bar +Page \d+\s*$', '', law, flags=re.M)
    return {'title-5': '\n\n'.join([
        '# Oklahoma · selected Title 5 statutory sections',
        'Local legislative PDF os5.pdf, Title 5, Attorneys and State Bar. '
        'The file metadata is dated November 4, 2026. That does not establish the legal edition. '
        'No official byte match was confirmed. Verify against the '
        '[Oklahoma statutes and session laws](https://oksenate.gov/publications/oklahoma-statutes) before citing. ' + REVIEW,
        'Section 5-3 addresses attorney duties. Trace authority, receipt of client funds and liens through '
        '§§ 5-4 to 5-9. Read the admission and discipline provisions in §§ 5-12 and 5-13 with the '
        '[separate court publications](disciplinary-procedure.md). This selection does not contain '
        'the full court appendices or any advisory opinion.', law.replace('\f', '\n\n')])}


def samoa(src):
    out = ['# American Samoa · representation and withdrawal',
           'These High Court orders illustrate rule use by the trial court. Compare [HCR 104](rpc.md) '
           'with the governing model-rule edition for the relevant date. Do not assume that an old '
           'citation resolves the version adopted today. Judicial text only, with headings and footnotes '
           'where present. Publisher summaries, headnotes and navigation excluded. ' + REVIEW]
    for name, order, caption, url in [
        ('as133.html', 'ORDER GRANTING MOTION TO DISQUALIFY', 'Haleck v. TRT, Inc. · CA No. 20-02 · June 27, 2003',
         'https://asbar.org/case-law/7asr3d133-d26/'),
        ('asM.html', 'ORDER DENYING MOTION TO WITHDRAW', 'American Samoa Government v. Majhor · CR Nos. 10-03 and 21-03 · June 16, 2004',
         'https://asbar.org/case-law/american-samoa-govt-v-majhor2/')]:
        text = read(src, name)
        body = text[text.index(order):].split(' Legal Resources Search All Cases')[0]
        if 'It is so ordered.' not in body or 'Bar Association. All Rights' in body:
            raise ValueError(caption)
        body = re.sub(r' (?=\[\d+\] [A-Z]|\*{6,})', '\n\n', body)
        out.extend(['## ' + caption, f'[High Court order]({url})', body])
    return {'trial-orders': '\n\n'.join(out)}


def vi(src):
    text = read(src, 'vi303.html').split('Last item for navigation')[-1]
    body = text.split('Case Notes')[0].strip()
    if not body.startswith('Rule 303.') or not body.endswith('Dec. 1, 1996.'):
        raise ValueError('Review historical territorial rule')
    return {'territorial-rule': '\n\n'.join([
        '# U.S. Virgin Islands · historical Territorial Court Rule 303',
        '[Superior Court rule archive](https://superior.vicourts.org/court_rules/part_ix_virgin_islands_bar/rule_303_professional_responsibility) · '
        'Historical comparison only. The page refers to the Territorial Court and ends with dates through 1996. '
        'Its case annotations are excluded. This is not a current filing route or a source of current deadlines. ' + REVIEW,
        'Begin with [Supreme Court Rule 207](disciplinary-procedure.md), especially the Board identified in '
        '207.2 and the July 2014 transition in 207.28. Distinguish the historical commission or committee '
        'terminology below. Check current orders, the Office of Disciplinary Counsel and the forum before '
        'using an older reference to discipline, reciprocal action or reinstatement.',
        re.sub(r' (?=\([a-z]\) )', '\n\n', body)])}


BUILDERS = {'as': samoa, 'dc': dc, 'gu': gu, 'mp': mp, 'ok': ok, 'pr': pr, 'sc': sc, 'vi': vi}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('stage', type=Path)
    parser.add_argument('codes', nargs='*')
    args = parser.parse_args()
    documents = {c: BUILDERS[c](args.source) for c in args.codes or BUILDERS}
    args.stage.mkdir(parents=True, exist_ok=False)
    for code, docs in documents.items():
        dest = args.stage / f'ethics-check-{code}' / 'references'
        dest.mkdir(parents=True)
        for name, text in docs.items():
            (dest / f'{name}.md').write_text(text.strip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()

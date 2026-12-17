"""Extract four official judicial decisions separately from bar opinion files.

python3 -I tools/build_ethics_rulings.py SOURCE_DIR STAGING [mp pr vi vt]
Store each original PDF under its filename below. Use Poppler 26.04.0 for
byte replay. Each requested skill receives references/ethics-ruling.md only.
"""
import argparse
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re
import subprocess


@dataclass(frozen=True)
class Decision:
    filename: str
    url: str
    digest: str
    first: int
    last: int
    # Whitespace-normalized retained pages, separated by a form feed.
    text_digest: str
    title: str
    court: str
    guide: str


CASES = {
    'mp': Decision(
        'mp1999.pdf', 'https://cnmilaw.gov/docs/supreme/1999-MP-03.pdf',
        '4858c62f44e8c1edf37c3cdaf6e71c904f2feb54447187a2b60dcf884fd24f64',
        1, 17, '69e2cf97f8c600829dfc741e6c09db96fa0141e49d7a2e79f7dbec999d5aa8c4',
        'Feliciano v. Commonwealth Superior Court · 1999 MP 3',
        'Supreme Court of the Northern Mariana Islands · Original Action 98-006 · February 4, 1999',
        """**Substitution and disqualification.** The court denied the petition challenging refusal to substitute counsel. Read PDF pages 12–15 for the prior representations, confidential information, imputation, screening and whose waivers were missing. Trace the guardian’s interests separately from those of the minor and estate. Pages 16–17 include additional orders specific to this litigation.

The Model Rule language quoted in 1999 cannot establish the governing edition today. Follow the local incorporation inquiry in [disciplinary grounds](rpc.md) and check later decisions before evaluating a proposed screen or waiver."""),
    'pr': Decision(
        'pr2024.pdf', 'https://dts.poderjudicial.pr/ts/2024/2024tspr118.pdf',
        '1147b9f1d975a99f858d805bf43a439b7e82dd149685133f81f9117ed01cfe54',
        2, 15, 'b4f49bc392b60cc4ff7fdc5e400cd7758236c441d1032b0be1c188ae35699d8a',
        'In re José E. Santiago Maldonado · 2024 TSPR 118',
        'Tribunal Supremo de Puerto Rico · AB-2023-0210 · 14 de noviembre de 2024',
        """**Disciplina bajo el Código de 1970.** El texto de la Opinión Per Curiam identifica los Cánones 18, 19, 20, 23 y 35 en las páginas 2 y 13 del PDF. La ficha preliminar de la página 1, excluida de esta reproducción, menciona el Canon 25 en lugar del 35. Verifique el texto judicial y cualquier corrección oficial. La Sentencia de la página 15 impone una suspensión inmediata de tres meses del ejercicio de la abogacía. Consulte el registro vigente para determinar el estado actual del abogado.

Compruebe las fechas de la conducta. Compare los [Cánones de 1970](codigo-etica-1970.md) con las [Reglas vigentes desde el 1 de enero de 2026](rpc.md) antes de aplicar este análisis a hechos posteriores."""),
    'vi': Decision(
        'vi2020.pdf',
        'https://supreme.vicourts.org/UserFiles/Servers/Server_12810860/File/Opinions/Published/2020/'
        'FINAL%20OPINION%20Sekou%20v_%20Moorhead%20_Civ%202018-0011%20%28003%29%20%28WS%29.pdf',
        '5e91319052c6bed1a1ff9341f8fc3a9124d9ea2e16316212e15183cd745513f9',
        1, 49, 'a930b514933bcdebfb0a5a3d87081078d9a72d927ad4c118c20a5ee0fcf7d339',
        'Sekou v. Moorhead · 2020 VI 4',
        'Supreme Court of the Virgin Islands · S. Ct. Civ. No. 2018-0011 · April 24, 2020',
        """**Government counsel and concurrent conflicts.** Read the majority at ¶¶ 17–18, especially footnote 4 on PDF page 9. Identify the client in each matter, the capacity in which the official was sued and the claimed adversity. The court affirmed the denial of disqualification. Check the evidentiary record before applying the harmless-error analysis to another hearing.

Justice Swan’s opinion concurring in part and dissenting in part starts on PDF page 16. Attribute the potential agency conflicts on PDF pages 40–41 to that separate opinion. Compare both analyses with [Rule 211.1.7](rpc.md) and verify the governing statute and rule edition."""),
    'vt': Decision(
        'vtPRB.pdf', 'https://www.vtcourts.gov/sites/default/files/documents/2008-214.pdf',
        'cdd5553525079d86f07871202526894019255fff9dc29e3fdccac6a33ca77947',
        1, 17, '584dd676a31d5ca8ff5f49e95cd4b0100e26e93dd8cec218b61c678552541229',
        'In re PRB Docket Nos. 2007-046 and 2007-047 · 2009 VT 115',
        'Vermont Supreme Court · Nos. 2008-214 and 2008-215 · November 25, 2009',
        """**Recording and truthfulness.** Distinguish the act of recording from the lawyers’ false denial to a potential witness. The majority affirmed a Rule 4.1 violation and found no additional Rule 8.4(c) violation. Read ¶¶ 6–19 for the reasoning and ¶¶ 20–25 for the sanction. Check the wording of the disposition in ¶ 25 before describing the sanction.

Separate the Burgess concurrence at ¶ 26 from Chief Justice Reiber’s partial dissent at ¶ 30. Check the version of [Vermont’s rules](rpc.md) in force on the relevant date and verify recording law separately. The slip opinion carries a revision notice."""),
}


def extract(source, case):
    pdf = source / case.filename
    if sha256(pdf.read_bytes()).hexdigest() != case.digest:
        raise ValueError(f'Review changed source {pdf}')
    raw = subprocess.check_output(['pdftotext', '-layout', '-enc', 'UTF-8', str(pdf), '-'],
                                  encoding='utf-8')
    pages = raw.removesuffix('\f').split('\f')
    if len(pages) != case.last:
        raise ValueError(f'Review page count for {pdf}')
    pages = pages[case.first - 1:]
    normalized = '\f'.join(' '.join(p.split()) for p in pages)
    if (any(not p.strip() for p in pages) or '\ufffd' in normalized or '~~~' in normalized
            or sha256(normalized.encode('utf-8')).hexdigest() != case.text_digest):
        raise ValueError(f'Review extracted pages of {pdf}')
    sections = [f'# {case.title}', case.court,
                '**Judicial decision.** This adjudication is separate from advisory ethics opinions. '
                'Check subsequent treatment, final publication and controlling law before citing.',
                case.guide, '## Source and extraction',
                f'[Official PDF]({case.url}) · pages {case.first}–{case.last} · retrieved December 16, 2026',
                f'Original filename in build: {case.filename} · SHA-256 {case.digest}',
                'The text below reproduces the judicial decision under the government edicts doctrine. '
                'Page numbers identify PDF positions. Layout extraction may affect spacing, symbols and '
                'footnote order. Verify quotations against the PDF.']
    for n, page in enumerate(pages, case.first):
        lines = '\n'.join(line.rstrip() for line in page.splitlines()).strip('\n')
        body = re.sub(r'\n{3,}', '\n\n', lines)
        sections.append(f'## PDF page {n}\n\n~~~text\n{body}\n~~~')
    return '\n\n'.join(sections) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('stage', type=Path)
    parser.add_argument('codes', nargs='*')
    args = parser.parse_args()
    codes = args.codes or list(CASES)
    if set(codes) - CASES.keys():
        parser.error('Choose from mp, pr, vi, vt')
    texts = {code: extract(args.source, CASES[code]) for code in codes}
    for code, text in texts.items():
        folder = args.stage / f'ethics-check-{code}' / 'references'
        folder.mkdir(parents=True, exist_ok=True)
        with (folder / 'ethics-ruling.md').open('x', encoding='utf-8') as output:
            output.write(text)


if __name__ == '__main__':
    main()

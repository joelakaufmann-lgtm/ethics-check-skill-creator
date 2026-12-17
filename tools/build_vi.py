"""Virgin Islands court texts. Run with a folder of the four originals and a fresh references path."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

PDF = '211.pdf'
BAR = 'VI Bar Rules.docx'
DISC = 'VI SCt Rules - Atty Discipline.docx'
UPL = '212.pdf'
UPL_URL = 'https://supreme.vicourts.org/UserFiles/Servers/Server_12810860/File/Court%20Rules/Amendments%20to%20212%2012-2-14.pdf'
EXPECTED = {
    UPL: '8762f32d417c329f479e229088d732f533f978d273ce0cab7464eb6b1d69cd09',
    PDF: '665ed9c03396f75cd03d817aa716e89c29d6130ae72b7327e99c49d0a476af29',
    BAR: '958e764b0f6904509a7a1d592642452e9ff9bd819cd4dc6ab55e5e438fd22305',
    DISC: 'e461d9a6c32675e4fd0c24f27aac91f1cc01b06d900742459d375c22a91948b2',
}
COURT = 'https://supreme.vicourts.org/offices_of_the_court/'
ORDERS = COURT + 'office_of_the_clerk/promulgation_and_administrative_orders'
ODC = COURT + 'office_of_disciplinary_counsel/attorney_discipline'
NOTICE = f"""**Historical research copy.** No consolidated edition date established. Check the [Supreme Court’s orders]({ORDERS}) from adoption through the relevant date and retrieve amendments before reliance. Do not use file timestamps as effective dates."""


def conduct(file):
    raw = subprocess.check_output(['pdftotext', '-layout', str(file), '-'], encoding='utf-8')
    pages = raw.rstrip().split('\f')
    if len(pages) != 35:
        raise ValueError('Check Rule 211 pagination')
    result = ['# Virgin Islands · Rule 211',
              '[Judiciary PDF](https://www.vicourts.org/common/pages/DisplayFile.aspx?itemId=17624388) retrieved December 16, 2026. Poppler layout extraction. PDF page numbers below count the opening page. Printed numbering begins on the next page. See Rule 203(a) in admission-discipline.md for the February 1, 2014 transition.',
              NOTICE]
    for i, page in enumerate(pages):
        lines = page.strip().splitlines()
        if i and lines.pop().strip() != str(i):
            raise ValueError(f'Check page footer on PDF page {i+1}')
        # Keep the line sequence, including text continuing across page breaks.
        result.append(f'**PDF page {i+1}**')
        result.append('\n'.join(('## ' if l.startswith('Rule 211.') else '') + l.strip() for l in lines))
    text = '\n\n'.join(result)
    numbers = re.findall(r'^## Rule 211\.(\d+\.\d+(?:-\d+)?)', text, re.M)
    if len(set(numbers)) != 65 or len(numbers) != 65 or not {
        '1.6', '1.7', '1.15', '8.5', *(f'1.15-{n}' for n in range(1, 7))
    }.issubset(numbers):
        raise ValueError('Rule 211 heading inventory changed')
    return text


def word(file):
    # These exact DOCX files have seven automatic list labels. Their formats
    # come from word/numbering.xml. Preserve the rest as printed, including 207. 9.
    with ZipFile(file) as z:
        root = ET.fromstring(z.read('word/document.xml'))
    disc = file.name == DISC
    title = 'Rule 207 · Attorney disciplinary enforcement' if disc else 'Rules 201–206 · Admission and membership'
    note = ('Rule 207.28 specifies July 1, 2014 and addresses pending matters. Compare '
            f'[the Court’s discipline page]({ODC}) with the rule before relying on an office designation.'
            if disc else 'Rule 203(a) identifies Rule 211 and its transition. Consult rpc.md for Rule 211. Check current admission requirements, forms, fees and orders separately.')
    out = ['# Virgin Islands · ' + title,
           f'[Judiciary rules library](https://www.vicourts.org/rules) · {file.name} · browser capture recorded December 10, 2026. Word paragraph extraction. The source uses automatic numbering in some lists. Check the original for indentation and cross-references.',
           NOTICE, note]
    counts = Counter()
    for p in root.findall('.//{*}p'):
        parts = []
        for e in p.iter():
            tag = e.tag.split('}')[-1]
            if tag == 't':
                parts.append(e.text or '')
            elif tag in ('tab', 'br', 'cr'):
                parts.append(' ')
        line = ''.join(parts).strip()
        if not line:
            continue
        num = p.find('./{*}pPr/{*}numPr/{*}numId')
        if num is not None:
            key = int(next(iter(num.attrib.values())))
            counts[key] += 1
            mark = {15: f'{counts[key]}.', 22: '(1)', 23: '(A)', 24: f'({counts[key]})'}[key]
            line = mark + ' ' + line
        out.append(('## ' if re.match(r'^Rule 20[1-7]\.', line) else '') + line)
    if counts != ({22: 1, 23: 1, 24: 2} if disc else {15: 3}):
        raise ValueError('Review Word numbering')
    text = '\n\n'.join(out)
    ids = re.findall(r'^## Rule (20[1-7](?:\. *\d+)?)\b', text, re.M)
    expected = ([f'207.{n}' for n in range(1, 30)] if disc else
                ['201','202',*(f'202.{n}' for n in range(1,6)),'203','204','205','206'])
    if [n.replace(' ', '') for n in ids] != expected:
        raise ValueError(f'Review rule headings {ids}')
    return text


def unauthorized_practice(file):
    raw = subprocess.check_output(['pdftotext', '-layout', str(file), '-'], encoding='utf-8')
    pages = raw.rstrip().split('\f')
    if len(pages) != 12:
        raise ValueError('Check Rule 212 pagination')
    result = ['# Virgin Islands · Rule 212 · Board on the Unauthorized Practice of Law',
              f'[Supreme Court PDF]({UPL_URL}) retrieved December 16, 2026. Rule 212.28 addresses January 1, 2015 and pending proceedings. Poppler layout extraction with page numbers replaced by markers.',
              NOTICE,
              'Read this with Rule 203(d) above. Distinguish Rule 212.1(b) on advisory opinions from the permanent file in Rule 212.26. The latter cites “Rule 21” as printed. Check Rule 212.21 and obtain clarification before disclosing records.']
    for i, page in enumerate(pages, start=1):
        lines = page.strip().splitlines()
        if lines.pop().strip() != str(i):
            raise ValueError(f'Check footer on Rule 212 PDF page {i}')
        result.append(f'**Rule 212 · PDF page {i}**')
        body = '\n'.join(line.rstrip() for line in lines).strip()
        result.append(re.sub(r'^Rule 212\.(?=\d+\. )', '## Rule 212.', body, flags=re.M))
    text = '\n\n'.join(result)
    if re.findall(r'^## Rule 212\.(\d+)\.', text, re.M) != [str(n) for n in range(1, 29)]:
        raise ValueError('Review Rule 212 headings')
    return text


def build(src, dest):
    for name, digest in EXPECTED.items():
        if sha256((src / name).read_bytes()).hexdigest() != digest:
            raise ValueError('Review changed court file ' + name)
    files = {
        'rpc': conduct(src / PDF),
        'admission-discipline': word(src / BAR) + '\n\n---\n\n' + unauthorized_practice(src / UPL),
        'disciplinary-procedure': word(src / DISC),
        'opinions-index': f"""# Virgin Islands · research routes

December 16, 2026. No verified public series of advisory lawyer ethics opinions was located for this package. No identifiers or opinion status verified. Inquire with the [Virgin Islands Bar Association](https://www.usvibar.org/page/PracticeTools) and [Office of Disciplinary Counsel]({ODC}) about availability. These leads do not establish an issuing body.

The Board on the Unauthorized Practice of Law cannot render advisory opinions on that subject under Rule 212.1(b). For its written opinions check Rule 212.26 and confidentiality limits.

Separate advisory opinions from adjudications. For reciprocal discipline, search Supreme Court decisions for Rule 207.18, including [the 2022 decision in SCT-CIV-2022-0005](https://supreme.vicourts.org/court_opinions/published_opinions/2022_published_opinions/in_re__moorhead__s_c_t-_c_i_v-2022-0005). Read the decision and check subsequent treatment before relying on it. Do not treat an advisory opinion, judicial ethics opinion or government ethics publication as a disciplinary ruling.""",
        'opinions-full': f"""# Virgin Islands · no opinion texts

December 16, 2026. No lawyer ethics advisory opinions are reproduced. Publication, currency and reuse rights are unresolved. See [research routes](opinions-index.md) and check with the [Office of Disciplinary Counsel]({ODC}). Obtain the original, issuer, identifier, date, full reasoning and later treatment. The absence of a text supplies no answer about permissible conduct.""",
    }
    dest.mkdir(parents=True, exist_ok=False)
    for key, body in files.items():
        (dest / (key + '.md')).write_text(body.rstrip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    build(*map(Path, sys.argv[1:]))

"""Rebuild the three public opinion supplements from official local editions.

python3 -I tools/build_east26.py CAPTURES NEW_STAGE [de md vt nh]
Use the names and source addresses below. For the image-only PDFs run
pdftoppm -r 240 -png SOURCE.pdf SOURCE, then tesseract SOURCE-1.png SOURCE-1
on each numbered page with the default English model. Save the NHBA post sitemap as nhbar.xml. Retain the original
redactions. Check OCR against the images before quoting.
"""

import argparse
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess


DE = 'https://courts.delaware.gov/forms/download.aspx?id='
VT = 'https://www.vtcourts.gov/media/'
MD = 'https://dsd.maryland.gov/advisoryopinions/Pages/advisoryo.'
EDITION = {
    'de': [
        ('de26.pdf', DE + '347998', 'JEAC 2026-1 · November 12, 2026 · Partner retirement and receivables',
         'ab35a5f881122db849ea6992eeabc4a0975837d3b852dad12a510b9760856828'),
        ('de04.pdf', DE + '78288', 'JEAC 2004-2 · August 26, 2004 · Firm withdrawal under former Canon 5C',
         'c60cbc4d522b657fb1e8401fec73e4d93df2ec2519f1ea429a4892c5ba1e7f10'),
    ],
    'vt': [
        ('vt32.pdf', VT + '18627', 'JEC 32 · December 20, 2024 · Deputy prosecutor in another county',
         '7aaad2b9ab90e8b2bd27accd0d3d104be6af4f06f8b63507eb96bd8c8ba09146'),
        ('vt30.pdf', VT + '18457', 'JEC 30 · October 4, 2024 · Criminal defense association membership',
         'fc172fda51788ecffd1dc07d90f05adadcbeba81e30670e23ba4bb0834f466d7'),
    ],
    'md': [
        ('md1980.03.html', MD + '1980.03.aspx', '80-3 · February 28, 1980 · Another firm lawyer represents applicants', 'e644d0f69c784f3a4d108f8874f5e5ea62cb0f3b90723c6a88ec1e428eb921bc'),
        ('md1980.23.html', MD + '1980.23.aspx', '80-23 · November 20, 1980 · Reporting a law partnership', '19a3d0014c8dfb09d6a1e26862df59c1ea284c3c867aa170c57326c4c83a2d5d'),
        ('md1981.20.html', MD + '1981.20.aspx', '81-20 · May 27, 1981 · Retained community college counsel', '0f01835c383a620215b014883fc45032d9f1546a99d2ca8a4ac260998de41443'),
    ],
}
INTRO = {
    'de': """# Delaware · Lawyers taking judicial office

These two redacted [Judicial Ethics Advisory Committee opinions](https://courts.delaware.gov/jeac/) address a departing partner’s financial ties and judicial disqualification. Compare the timing of capital, fee receivables, retirement payments and any unresolved contingent matters separately. The 2026 opinion distinguishes the 2004 facts and applies later numbering. Neither gives a general timetable for taking cases involving a former firm. Check the rules for withdrawing lawyers separately, including client choice, conflicts, confidentiality, fees and safekeeping of property.

[Court on the Judiciary Rule 18(b)–(d)](https://courts.delaware.gov/jeac/rules.aspx) addresses the Committee’s powers and publication. A requesting judicial officer who relied on an opinion can offer it as prima facie evidence of permissibility for conforming conduct. Do not extend that effect to another lawyer. The [State Bar Association opinions](opinions-index.md) remain external.""",
    'vt': """# Vermont · Practicing lawyers serving as probate judges

The [Judicial Ethics Committee](https://www.vtcourts.gov/about-vermont-judiciary/boards-and-committees/judicial-ethics) considered two different forms of participation in criminal practice. For Opinion 32, verify the counties, probate matters, priority of judicial service and any overlap or confidential information. For Opinion 30, check the activities of the association and how membership might appear to litigants. Examine conflicts and duties to clients under the professional rules independently.

[Administrative Order 35](https://www.vtcourts.gov/sites/default/files/documents/Committee-AO35.pdf) addresses publication, confidentiality and disciplinary use. Reliance gives no immunity. Check the facts and current code before applying either opinion. The private [Vermont Bar Association series](opinions-index.md) is separate.""",
    'md': """# Maryland · Historical State Ethics Commission opinions for public lawyers

These [official advisory rulings](https://dsd.maryland.gov/advisoryopinions/Pages/default.aspx) address public service and disclosure under former Article 40A. Distinguish a board member’s firm, the outside counsel retained by a board and a lawyer-legislator’s own financial interests. Identify the public entity, role, employer, compensation and client. Verify present law, disclosure forms and Commission jurisdiction before drawing any current conclusion. Check confidentiality, conflicts, imputation and government service under the lawyer rules separately.

See General Provisions [§ 5-301](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ggp&enactments=false&section=5-301) and [§ 5-303](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ggp&enactments=false&section=5-303) for today’s distinction between public formal opinions and informal advice. Preserve redactions. Do not infer identities or claim immunity. These are distinct from [MSBA guidance](opinions-index.md).

Public opinion HTML checked December 16, 2026. Paragraph breaks, spacing and typographic characters normalized. Check superscripts and footnotes against the original before quoting.""",
}


def maryland(source):
    # Exclude site navigation and scripts, whose per-request values change.
    body = source.read_text(encoding='utf-8').split('<ao>', 1)[1].split('<script', 1)[0]
    body = re.sub(r'<sup>(\d+)</sup>', r'[\1]', body)
    body = re.sub(r'</p>|</ao>|</blockquote>', '\n\n', body)
    body = unescape(re.sub('<[^>]*>', '', body))
    body = body.replace('\x97', '—').replace('\x96', '–').replace('\x92', '’')
    return '\n\n'.join(' '.join(p.split()) for p in re.split(r'\n\s*\n', body) if p.strip())


def scan(source):
    if source.stem == 'de04':
        pages = subprocess.check_output(['pdftotext', str(source), '-'], text=True).split('\f')
    else:
        pages = [source.with_name(f'{source.stem}-{n}.txt').read_text(encoding='utf-8')
                 for n in range(1, 7 if source.stem == 'de26' else 5)]
    if source.stem.startswith('vt'):
        pages = [re.sub(r'^Docusign Envelope ID:.*', '', p) for p in pages]
        pages[0] = re.sub(r'To: .*', 'To: [name redacted in posted version pursuant to A.O. 35, ¶ 6]', pages[0])
        if source.stem == 'vt32':
            pages = pages[:3]  # page 4 contains signatures only
            pages[2] = pages[2].replace('act asa', 'act as a')
        else:
            closing = 'not permitted by the Code.'
            pages[3] = pages[3][:pages[3].index(closing) + len(closing)]
        if 'Conclusion' not in pages[-1] or 'Signed by:' in ''.join(pages):
            raise ValueError('Verify the signature boundary')
    if source.stem == 'de26':
        pages[3] = pages[3].replace('2.11(A)(2){(c)', '2.11(A)(2)(c)').replace('... knows]', '... know[s]')
    return '\n\n'.join(f'**Source page {n}**\n\n{p.strip()}' for n, p in enumerate(pages, 1) if p.strip())


def nh_locators(source):
    # A URL prefix is neither an opinion number nor a status determination.
    urls = re.findall(r'<loc>(https://www\.nhbar\.org/[^<]+)</loc>', source.read_text(encoding='utf-8'))
    found = {}
    for url in urls:
        match = re.fullmatch(r'https://www\.nhbar\.org/(?:ethics/)?(?:opinion-)?(\d{4}[-/]\d{1,2}[-/]\d+).*', url)
        if match:
            found.setdefault(match[1], set()).add(url)
    if len(found) != 159 or sum(map(len, found.values())) != 162:
        raise ValueError('Review the changed NHBA sitemap')
    output = ['''# New Hampshire · Bar opinion research links

The [NHBA post sitemap](https://www.nhbar.org/post-sitemap.xml) contained 163 matching URL occurrences when checked December 16, 2026. One exact repeat was removed. The remaining 162 URLs begin with 159 different number strings after the optional ethics and opinion labels. This is a selection by URL format. The strings do not confirm opinion numbers, dates or whether each page is an opinion. Look for additional items in the [Bar search](https://www.nhbar.org/ethics-opinions2/).

For municipal work begin with 2020-21-02 and 2005-06-04. For prosecutors check 2022-23-02 against current fee-sharing, conflict and public-employment rules. For a witness who may testify falsely, check 2025-26-01 alongside the facts about knowledge, representation and the tribunal. Read the originals before stating the advice or its status. Only factual links are included. No Bar texts or annotations were copied.

The same prefix points to different paths for 1985-6-7, 1992-93-12 and 1996-97-6. Verify the identifier printed inside each document before citing or treating those as duplicates.

| URL number string | NHBA page |
|---|---|''']
    for key, paths in sorted(found.items()):
        for pos, url in enumerate(sorted(paths), 1):
            output.append(f'| {key} | [Check page {pos}]({url}) |')
    return '\n'.join(output) + '\n'


def build(code, saved):
    if code == 'nh':
        return nh_locators(saved / 'nhbar.xml')
    content = [INTRO[code]]
    if code != 'md':
        content.append('Published versions checked December 16, 2026. Search copies include OCR. '
                       'Redacted spaces may appear blank. Signature graphics, electronic envelope identifiers '
                       'and signature blocks on Vermont opinions are omitted. Verify the scan, citations, '
                       'punctuation, redactions and later treatment before quoting.')
    for name, url, title, digest in EDITION[code]:
        source = saved / name
        if code == 'md':
            text = maryland(source)
            data = text.encode('utf-8')
        else:
            data = source.read_bytes()
            text = scan(source)
        if sha256(data).hexdigest() != digest:
            raise ValueError(f'Check the edition of {name}')
        if title.split(' · ')[1] not in text or len(text) < 1250:
            raise ValueError(f'Check the extraction of {name}')
        content.extend(['## ' + title, f'[Official publication]({url})', text])
    return '\n\n'.join(content) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('saved', type=Path)
    parser.add_argument('stage', type=Path)
    parser.add_argument('codes', nargs='*')
    args = parser.parse_args()
    documents = {code: build(code, args.saved) for code in args.codes or [*EDITION, 'nh']}
    args.stage.mkdir(parents=True, exist_ok=False)
    for code, contents in documents.items():
        folder = args.stage / f'ethics-check-{code}' / 'references'
        folder.mkdir(parents=True)
        name = 'opinion-locators.md' if code == 'nh' else 'public-advisories.md'
        (folder / name).write_text(contents, encoding='utf-8')

"""Replay the CNMI legal-aid board supplement using Poppler and two original PDFs.

python3 -I tools/build_mp4.py SOURCE NEW_STAGE
Use mlsc13.pdf and cfr25.pdf from the official URLs below. Keep inputs private.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess


AO = ('https://www.lsc.gov/sites/default/files/LSC/laws/pdfs/olaeo/'
      'AD-OP_2013--007_%20MLSCs_Eligibility-for-LSC-Governing-Body-Waivers_10-1-13.pdf')
CFR = 'https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/pdf/CFR-2025-title45-vol5-part1607.pdf'
RULE = 'https://www.govinfo.gov/content/pkg/FR-2024-08-12/pdf/2024-17729.pdf'
SOURCES = {
    'mlsc13.pdf': (AO, '5255a6d0d7235ae54d21aaad7b4a378cb83cec8f8556bb0f2d888bfbdde0d107'),
    'cfr25.pdf': (CFR, '76127bd4640326cdfc030f43829df872d31d48fa240e1fbb42ad1aaff3c5081a'),
}


def source(folder, name):
    path = folder / name
    if sha256(path.read_bytes()).hexdigest() != SOURCES[name][1]:
        raise ValueError(f'Changed source: {name}')
    mode = '-layout' if name == 'mlsc13.pdf' else '-raw'
    return subprocess.check_output(['pdftotext', mode, str(path), '-']).decode().strip().split('\f')


# External quotations. Bound both ends and leave the surrounding LSC analysis,
# footnote numbers and sources intact, including footnote 49 across pp. 16–17.
OMIT = {
    2: [('“MLSC\npreceded', 'served by the program.”', 'waiver request')],
    15: [('It beg[an]', 'establish [MLSC].', 'published interview'),
         ('“The\nexecutive director', 'from the board.”', 'bylaws'),
         ('It is my recollection', 'MLSC Board.', 'affidavit')],
    16: [('…\n\n             My recollection', 'served on the Board.', 'affidavit continuation')],
    17: [('“social service organizations of the kind', 'throughout Micronesia.”', 'waiver request'),
         ('“By designating state legislatures', 'legislatures as the appointing', 'supplemental statement')],
    18: [('bodies, MLSC has', 'perspectives.”', 'supplemental statement continuation')],
}


def exclude_quotes(page, number):
    for start, end, kind in OMIT.get(number, []):
        if page.count(start) != 1 or page.count(end) != 1:
            raise ValueError(f'Check quotation on page {number}: {kind}')
        lo = page.index(start)
        hi = page.index(end, lo) + len(end)
        page = page[:lo] + f'[Third-party quotation omitted — {kind}]' + page[hi:]
    return page


def opinion(pages):
    if len(pages) != 18:
        raise ValueError('Check the full 18-page LSC publication')
    output = [f"""# Northern Mariana Islands · Legal aid board service

**Historical funding guidance.** The [2024 final rule]({RULE}) changed the attorney share and selection rules effective January 1, 2025. Do not use the old percentages or appointment method for present compliance. Read [45 CFR Part 1607](legal-aid-governance.md) and check later legislation, grants, waivers and bylaws. Local professional obligations require independent review.

## Opinion index

- [2013-007 · MLSC’s Eligibility for Governing Body Waivers]({AO}) · October 1, 2013. Compare the short answer on pp. 1–2, the CNMI Bar appointment on p. 5, footnote 49 spanning pp. 16–17 and the conclusion on p. 18. [Source checks and limits](opinions-index.md).

## 2013-007 · MLSC’s Eligibility for Governing Body Waivers

[Original publication]({AO}) · Legal Services Corporation (LSC), Office of Legal Affairs, Rebecca D. Weir and Ronald Flagg, October 1, 2013. Retrieved December 17, 2026.

**Separate license.** The LSC text and this adaptation are available under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/) under [LSC’s terms](https://www.lsc.gov/terms-use). Retain attribution and the license link, describe changes and share adaptations on the same terms. The software’s noncommercial restrictions do not apply to this text or its adaptation. No endorsement is implied.

**Changes.** Extracted all 18 pages, including notes, with page labels added. Removed branding, repeating headers and footers. Normalized spacing. Bracketed omissions mark third-party passages from the waiver request, interview, bylaws, affidavit and supplemental statement. The first printed footer says 17 pages. The last says 18. Verify quotations, footnote references and the differing 1972 and 1974 dates against the PDF and statute."""]

    for i, page in enumerate(pages, 1):
        lines = page.strip().split('\n')
        if lines[-1].strip() != f'Page {i} of {17 if i == 1 else 18}':
            raise ValueError(f'Unexpected LSC page footer {i}')
        if i > 1 and lines[:2] != ['Advisory Opinion No. 2013-007', 'October 1, 2013']:
            raise ValueError(f'Unexpected LSC header {i}')
        body = exclude_quotes('\n'.join(lines[2:-1]), i)
        text = '\n'.join(re.sub(r'[ \t]+', ' ', line.strip()) for line in body.splitlines())
        text = re.sub(r'\n{3,}', '\n\n', text.strip())
        output.append(f'### PDF page {i}\n\n~~~text\n{text}\n~~~')
    return '\n\n'.join(output) + '\n'


def regulations(pages):
    if len(pages) != 4:
        raise ValueError('Check Part 1607 pagination')
    text = []
    for n, page in enumerate(pages, 464):
        lines = page.splitlines()
        if lines[0] != str(n) or not lines[-2].startswith('VerDate '):
            raise ValueError(f'Unexpected CFR page {n}')
        text.extend(lines[2:-2])
    start = text.index('PART 1607—GOVERNING BODIES')
    end = text.index('PART 1608—PROHIBITED POLITICAL')
    raw = '\n'.join(text[start:end])
    # All line-ending hyphens inside these boundaries split words. Retain
    # internal hyphens in low-income, fee-generating and other compounds.
    body = re.sub(r'(?<=[a-z])-\n(?=[a-z])', '', raw)
    sections = re.split(r'(?m)(?=^§1607\.[1-6] [A-Z])', body)
    if len(sections) != 7 or '§1607.6 Waiver.' not in sections[-1]:
        raise ValueError('Expected six regulations')
    out = [f"""# Legal aid governance · 45 CFR Part 1607

[U.S. Government Publishing Office, 45 CFR, October 1, 2025 edition, pp. 464–467]({CFR}). Retrieved December 17, 2026. Part 1607 only. Preserved the repeated provisions in § 1607.3(c)–(e) and (f)–(h) and the printed cross-references. Joined line breaks and divided words. Excluded adjacent parts and running matter. Check the [regulation history and later changes](https://www.lsc.gov/about-lsc/laws-regulations-and-guidance/lsc-regulations) before applying this dated edition.

**How to check a lawyer’s board role.** Identify the grant recipient, service area, lawyer’s admission, appointing body, dates and applicable waivers. Compare the [historical Micronesian Legal Services Corporation opinion](opinions-full.md) with the [August 12, 2024 final rule, 89 FR 65550]({RULE}). Effective January 1, 2025, § 1607.3(b)(1) specifies at least 33% attorneys and permits selection by the governing body or certain other organizations. The old appointment analysis cannot decide a later selection.

Screen for conflicts under § 1607.3, interference with counsel’s responsibilities under § 1607.4 and compensation, referrals or partner participation under § 1607.5. Check written policies and any § 1607.6 waiver. Evaluate [local professional duties](rpc.md) separately. The following federal text is distinct from the LSC advisory and its license.""", sections[0].strip()]
    for i, section in enumerate(sections[1:], 1):
        if not section.startswith(f'§1607.{i} '):
            raise ValueError(f'Check Part 1607 section {i}')
        parts = re.split(r'\n(?=\([a-z0-9]+\) |\[59 FR )', section.strip())
        heading, *paragraphs = [' '.join(part.split()) for part in parts]
        if i in (1, 2):
            title, sep, intro = heading.partition('Purpose. ' if i == 1 else 'Definitions. ')
            paragraphs.insert(0, intro)
            heading = title + sep.strip()
        out.append('## ' + heading + '\n\n' + '\n\n'.join(paragraphs))
    return '\n\n'.join(out).strip() + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('stage', type=Path)
    args = parser.parse_args()
    results = {
        'opinions-full.md': opinion(source(args.source, 'mlsc13.pdf')),
        'legal-aid-governance.md': regulations(source(args.source, 'cfr25.pdf')),
    }
    args.stage.mkdir(parents=True, exist_ok=False)
    folder = args.stage / 'ethics-check-mp' / 'references'
    folder.mkdir(parents=True)
    for name, body in results.items():
        (folder / name).write_text(body, encoding='utf-8')


if __name__ == '__main__':
    main()

"""Offline Maryland, Massachusetts, New Hampshire and Pennsylvania refresh.

Run with Python 3.10+ and Poppler. Supply the private inputs listed in the
corresponding state notes. An edition change requires a new review.
"""
from pathlib import Path
from hashlib import sha256
from html import unescape
import argparse
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_atlantic_refresh import TOOLS, checked, compact, pdf
import build_east33
import build_east26
import build_md


# The PDF's printed page 15 (PDF p.19) is an image. This transcription is
# valid only for the exact checked edition. The caption's box is omitted.
PETITION = """Section 3.14 Petition for Discipline

(a) Caption. A petition for discipline shall be captioned as follows:

BAR COUNSEL,
Petitioner
vs.                     File No.
James Roe,
Respondent

(b) Contents. The petition shall set forth specific charges of alleged misconduct.

Section 3.15 Service of Petition on Respondent and Answer

(a) A copy of the petition shall be served together with a notice from the Board which
shall

(1) Set twenty days after such service upon the Respondent as the time for answering.

(2) Advise the Respondent that failure to file a timely answer to the petition shall be
deemed an admission of the charges and that averments in the petition are admitted when not
denied in the answer.

(3) Advise the Respondent that failure without good cause to file a timely answer
shall be deemed an act of professional misconduct in violation of Supreme Judicial Court
Rule 4:01, Section 3(1)(c), and shall be grounds for administrative suspension pursuant to
Supreme Judicial Court Rule 4:01, Section 3(2).

(b) Service of the petition shall be made by Bar Counsel.

(c) The Respondent shall file an answer with the Board and serve a copy on Bar
Counsel.

(d) Contents of Answer. The answer shall be in writing, and shall state fully and
completely the nature of the defense. The answer shall admit or deny specifically, and in
reasonable detail, each material allegation of the petition and state clearly and concisely the
facts and matters of law relied upon. Averments in the petition are admitted when not denied
in the answer in accordance with this section."""


def board(src):
    pages = pdf(checked(src, 'bbo.pdf', 'b912c469ab8bbeb421e856e648955f639a6be46fae0a092f44f9a2c5245b2065')).split('\f')
    index = re.findall(r'^Section (\S+)', ''.join(pages[:4]), re.M)
    if len(index) != 121 or pages[18].strip() or 'APPENDIX.' not in pages[51]:
        raise ValueError('Review BBO pagination and transcription')
    result = ['''# Massachusetts · Rules of the Board of Bar Overseers

[Board publication](https://bbopublic.massbbo.org/web/f/BBORules.pdf) retrieved December 20, 2026. See [S.J.C. Rule 4:01, § 5(3)(h)](disciplinary-procedure.md) for delegated authority. The index states that amendments approved October 3, 2024 became effective December 1, 2024. Printed page 1 still carries a 2022 heading. Confirm the controlling version, later orders and service date before any calculation.

Chapters 1–5 only. The reinstatement appendix and index are omitted. Page breaks, spacing and headings are normalized. The running headers and page numbers are removed. Printed page 15, containing § 3.14 and § 3.15(a)–(d), was transcribed from [the page image](https://bbopublic.massbbo.org/web/f/BBORules.pdf#page=19). Check that image before quoting or using the caption.

Read §§ 2.11–2.12 with Rule 4:01 § 8 for the demand following an admonition. Separate service of a disciplinary petition and the answer in § 3.15. Read service provisions in §§ 3.8–3.11 and review any orders in the matter.''']
    found = []
    for n, page in enumerate(pages[4:51], 1):
        if n == 15:
            page = PETITION
        else:
            page = re.sub(r'(?m)^ +Section \d+\.\d+[A-Z]? *$', '', page)
            page, removed = re.subn(r'\n +' + str(n) + r'\s*\Z', '', page)
            if not removed:
                raise ValueError(f'Check BBO printed page {n}')
        if n == 1:
            page = page[page.index('CHAPTER 1.'):]
        lines = []
        for line in page.splitlines():
            line = compact(line)
            match = re.match(r'^Section (\d+\.\d+[A-Z]?):? [A-Z\[]', line)
            if match:
                found.append(match[1])
                line = '\n## ' + line + '\n'
            lines.append(line)
        result.append('\n'.join(lines).strip())
    if found != index:
        raise ValueError(f'Check BBO section headings {found}')
    return re.sub(r'\n{3,}', '\n\n', '\n\n'.join(result))


def chapter311(src):
    doc = checked(src, 'ch311.html', '1d7c4da25044ae20f7c17fbaf7b6d8d76e591f7ec7904905ee264180e9a73e0f').read_text(encoding='cp1252')
    sections = re.split(r'<center><h3>Section 311:([\w-]+)</h3></center>', doc)
    numbers = ['1', '2', '2-a', '3', '4', '5', '6', '7'] + ['7-' + letter for letter in 'abcdefghi']
    numbers.extend(['8', '9', '10', '11', '11-a', '12', '13'])
    if sections[1::2] != numbers:
        raise ValueError('Check Chapter 311 identifiers')
    entries = ['''# New Hampshire · RSA Chapter 311 · Attorneys and counselors

[General Court publication](https://gc.nh.gov/rsa/html/XXX/311/311-mrg.htm) retrieved December 20, 2026. All 24 entries including repeals and source notes. Spacing and heading layout normalized. Verify amendments, constitutional limits, controlling court rules and decisions independently. The chapter alone cannot establish admission eligibility or permission to appear.

Read RSA 311:2-a with [Rules 5.3 and 5.5](rpc.md) and check subject matter, supervision, qualifications, disclosures and income limits. The publication marks a future repeal for January 1, 2030. Paragraph II already has its own repeal marker. For sanctions check §§ 8 and 10 and [Supreme Court Rules 37 and 37A](court-rules.md). For attorney liens compare § 13 with Rule 1.15 and [Rule 50](admission-discipline.md).''']
    for number, block in zip(numbers, sections[2::2], strict=True):
        if block.count('<codesect>') != 1 or block.count('<sourcenote>') != 1:
            raise ValueError('Check statutory boundaries ' + number)
        text = unescape(re.sub(r'<[^>]+>', '', block.replace('<br>', '\n')))
        lines = [compact(s) for s in text.splitlines() if s.strip()]
        if not any(s.startswith('311:' + number + ' ') for s in lines):
            raise ValueError('Check Chapter 311 title ' + number)
        entries.extend(['## RSA 311:' + number, *lines])
    return '\n\n'.join(entries)


ORDERS = [
    ('2026-07', 272, '106855547366587324', '54cbb22ffad7e0b0adba89e9c1dc324d08d0892f0525f4c518437c8975f3a611', 'July 16, 2026 · RPC 5.5'),
    ('2026-03', 267, '106722200351624579', '2a5958515aac1bc8a68ddfb531ae3d1fc1f25c420326b654b9728a4f07fa5b67', 'March 23, 2026 · Pa.R.D.E. 514'),
    ('2026-02', 266, '106677180346758148', '3b2a0e0f9f0e53ba87e27d12256d741727e82878a6def952773f2b5dc1bcf1d3', 'February 11, 2026 · Pa.R.D.E. 222, 102, 201 and 219'),
    ('2023-07', 235, '105608782232172186', 'b27b16d51ea27092cc16b86867e339281eba73b5f1983f5a95cfc6cee2cda3ab', 'July 19, 2023 · RPC 1.17 and disciplinary rules including 403'),
    ('order', 206, '104698174128354443', '3029efc73fe097bc5c426ee37597f4887df2a8a4365b21ce212fc37f7943d957', 'February 24, 2021 · RPC 1.15, Pa.R.D.E. 219 and 502'),
]


def check_pa_letter(src):
    """Keep the reviewed transcription separate from the historical PDF text layer."""
    volume = checked(src, 'ags.pdf', '6bdecd3ea9240872aa00e98f84b9a529a49045e37e0c5e8cb9d4dc1b9ed3e5a6')
    ocr = subprocess.check_output(['pdftotext', '-f', '355', '-l', '356', '-layout', volume, '-'], encoding='utf-8')
    published = TOOLS.parent / 'example-skills/ethics-check-pa/references/opinions-full.md'
    start = 'Office of the Attorney General,'
    ocr = ocr.split(start, 1)[1].split('OLEOMARGARINE LICENSES')[0]
    transcription = published.read_text(encoding='utf-8').split(start, 1)[1]
    for text, expected in [(ocr, '9a3099b42f818a61d637530197f307c11e6ad1cea79aab1734a538f66bc4ae62'),
                           (transcription, '32962f68b13774c63e8482a1fd030191b999accb88ce917cf25e3930a3b1de11')]:
        if sha256(re.sub('[^a-z]', '', text.lower()).encode()).hexdigest() != expected:
            raise ValueError('Recheck the 1917 transcription against PDF pp. 355–356')


def court_orders(src, base):
    check_pa_letter(src)
    rpc = (base / 'rpc.md').read_text(encoding='utf-8')
    enforcement = (base / 'disciplinary-procedure.md').read_text(encoding='utf-8')
    if ('amended July 16, 2026, effective immediately' not in rpc or '## Rule 222' in enforcement
            or 'amended March 23, 2026' not in enforcement or enforcement.count('## Rule 403\n') != 2):
        raise ValueError('Reconcile Chapter 81 or 83 against order dates and identifiers')
    entries = ['''# Pennsylvania · Supreme Court disciplinary rules docket

Five selected orders and the addition of Rule 222. Retrieved December 20, 2026. Per curiam order bodies follow with normalized spacing and dates. Consult the linked originals and all redlines before quoting. Later orders and consolidated text must be checked separately.

**Chapter 83 gap.** The [archived text](disciplinary-procedure.md) omits Rule 222 and contains earlier judge-status provisions. Read No. 266 with its [entire attachment](https://www.pacourts.us/assets/opinions/Supreme/out/Attachment%20-%20106677180346758324.pdf?cb=1) and [Bulletin publication](https://www.pacodeandbulletin.gov/secure/pabulletin/data/vol56/56-9/286.html). The attachment calls the new language proposed. The order adopts it. Check the changes to Rules 102, 201 and 219 visually. Only the new standalone rule is transcribed below.

For [RPC 5.5 and 1.15](rpc.md), compare the relevant conduct date and later amendments. Verify any assessment amount independently. For emeritus status use the operative 403 text and check Rule 105(d) in the [CLE rules](admission-discipline.md). No. 235 makes a specific exception for the annual registration form.''']
    for name, docket, ident, digest, topic in ORDERS:
        body = compact(pdf(checked(src, name + '.pdf', digest)))
        if f'NO. {docket}' not in body or 'PER CURIAM' not in body:
            raise ValueError('Check order ' + name)
        order = body.split('PER CURIAM', 1)[1].split('Additions to the rule', 1)[0].strip()
        order = re.sub(r'(\d) (st|nd|rd|th) day', r'\1\2 day', order)
        file = 'Order' if docket == 235 else 'Order%20Entered'
        link = f'https://www.pacourts.us/assets/opinions/Supreme/out/{file}%20-%20{ident}.pdf?cb=1'
        entries += [f'## [No. {docket}]({link}) · {topic}', order]
    redline = pdf(checked(src, '222.pdf', '8ab61306adf7388018ace2582321b73e0a1c8ab7258ba86120989fa1557a8e94'))
    text = redline[redline.index('Rule 222. Commencement'):].replace('\f', '\n')
    entries.append('## No. 266 · Attachment, pages 6–9')
    entries.extend(compact(s) for s in re.split(r'\n\s*(?=\([a-zA-Z0-9]+\) )', text))
    if not entries[-1].endswith('in (d)(1).'):
        raise ValueError('Check Rule 222 ending')
    return '\n\n'.join(entries)


MD_PDFS = {
    101: '21530ea3c158b5819ad7302cce52635a102fb4a1bcf8f8f04b1f00f22805f460',
    201: 'bdff6eb6261150be41011dca5152b931e8a05670d5a12d8b3749092067f23a76',
    202: '222eac6c2e5a83e5cf2197b643a47c215547298032e04f6edce452b95c766e39',
    203: '11e9c993712af9fb1797bec29e66a9218592fc103dec2251f941c61dc067aa55',
    206: '550481e54f42f39e15e535a2ef76f9570025b46d99dbd99489568890290a9b4d',
    207: 'aceea8b8d73d9caf471df72c2cfc6e1ebb57d3b250aff79a5c43ad9acb454c6e',
    208: 'f7f28c869e3b9303a83f34933f79385af279ccebbb327b69dcc2497f7048c674',
    209: '0cfb0990abe8aa3b8243d2cdcb390798c83144f84b00dab1370586e2a3fb9018',
    210: 'e51299cf5aafa79ca7708a33f8fc98340c10a8c7a7d7fe1815b5efb4f79997ef',
    211: '542f95aa0a14d1447dff942aad719e9f94fcb18bb8e36d8acb52c9924017785c',
    212: 'b29851cbcc352cf3e7daaf2fb8b013dbc2c0c13c572d9d13db09a9ce01bf86a8',
    213: '37f7e3f7baa907066beed4c3cb206cfc717d839240926ccaa8486aeba718151c',
    214: 'f4ea7759ebbdd7aef35a2bc0fe6bf838bcc0dd84b0803279e94dd1579c21e301',
    215: '61cdea9aed581e5c235cabd2d19f5e024659e47483ee77dfba7c3fa0538f02e9',
    218: 'c9df2fbeead2a245dbba8413a6e77a73a7806f9ae992dd0cd0fd7c98c3fb1c03',
    301: '97a05a4ebf2078464938fa9c388db04c32b5d47868ce4a382ecbe6ce9d5b6584',
    302: 'd3b824e55055dae2bf4fcf50fd5e1701cee207709cc2ed11711d72c2a6b4acf4',
    303: '4df9e9407ca099226c216043b506582d8acc607bc013a0fd9c07e08b36788b04',
    304: 'fd8f5ab37f106f104d7955b88c80175372d76354da8b150efa80af6b26b07ce8',
    305: '03cc6c99842aec9df5668fbbfd53af5a21bb1ea77688c3d708b91717e44577c3',
    306: '6929123e765fb21a770ee215773d41f2e0ade81fbdf99ddead18d88ed01b0fe1',
    307: 'cb6c68c3254f38a58f427e241de2cba9cf4521d6d59e1d1734e12464e732c537',
    310: 'c04bbf8656b7c2c358f9751c7fe4b4daea3db0f5d5693d2535aea17f153f7b14',
    311: '3855022258a6aaaa279c162c9b7844da1e041a7deb1a6be6236d174c1e73eb13',
    312: '19cc00761a64cd1b71d5cca87af0135f67d067a390cb5afaf753b23c9d0dc1b5',
    313: '35b84e6f7ac1cb40fba145e18407bbd124bb54b412f4ec9afbc0042899b211b2',
    601: '193a2353b0dc57f8d93c444e5f2a4943f6ae6850661632ca6d1b212bfdcecfb7',
    602: '98939055a0959dc91d98a10516ec3f994b3766e3fd7c4daa7c96543a325df1ec',
    603: '9b5d093b164928ea091fbe5fa32e1010d654a6e450f69f9f80d08fed92f41499',
    604: '37d3652b90dd6f526ab594212de5a6131f0b2de16f890034765391476cff2362',
    605: '0d9f7001d4fc0fa77c4e734b14208382ce8a414b60d94125ce17e7ff64ba7ad5',
    606: '6974dcac50ae2650091408d716cdfbec004f1596c7fce13d96ed569a86dbbf04',
}


def maryland(src):
    root = 'https://mgaleg.maryland.gov/2026RS/Statute_Web/gbo/'
    parts = ["""# Maryland · Business Occupations and Professions · Title 10 selections

[Maryland General Assembly](https://mgaleg.maryland.gov/mgawebsite/Laws/Statutes) · 32 section PDFs from the 2026RS directory, retrieved December 20, 2026. Verify the operative statute, effective dates, session laws and controlling court rules. Selections only. Spacing and page breaks normalized. Link labels use ordinary hyphens.

- For admission check §§ 10-206 through 10-215, the evaluation clause in § 10-218 and the [court rules and notices](admission-discipline.md). Confirm the effect of each statutory exception.
- For trust money use §§ 10-301 through 10-307 alongside [Rule 19-301.15](rpc.md) and Chapter 400. Separate deposit, permitted handling and misuse. Check willfulness and the specific § 10-303 exception in both § 10-307 and § 10-606(b). Distinguish disciplinary proceedings from criminal liability. Sections 10-310 through 10-313 address the Client Protection Fund.
- For unauthorized practice compare definitions in § 10-101 with § 10-206 and §§ 10-601 through 10-606. Check applicable authorization, actual acts and representations separately."""]
    for n, digest in MD_PDFS.items():
        filename = f'10-{n}.pdf'
        raw = pdf(checked(src, filename, digest))
        pages = raw.rstrip('\f').split('\f')
        clean = []
        for i, page in enumerate(pages, 1):
            value, count = re.subn(r'\n *-' + str(i) + r'-\s*\Z', '', page)
            if not count:
                raise ValueError(f'Check {filename} p. {i}')
            clean.append(value)
        text = '\n'.join(clean).strip()
        marker = f'§10–{n}.'
        if (not text.startswith('Article - Business Occupations and Professions')
                or not text.endswith('[Previous][Next]') or text.count(marker) != 1):
            raise ValueError('Check statute ' + filename)
        body = text.split(marker)[1].split('[Previous][Next]')[0].strip()
        if len(body) < 30:
            raise ValueError('Short statute ' + filename)
        parts.append(f'## [§ 10-{n}]({root}{filename})')
        parts.extend(compact(s) for s in re.split(r'\n\s*(?=\([a-zA-Z0-9]+\) )', body))
    return '\n\n'.join(parts)


def build(code, src, root):
    if code == 'md':
        build_md.build(root / 'notes')
        files = {p.name: p.read_bytes() for p in (root / 'notes').glob('*.md')}
        files['public-advisories.md'] = build_east26.build('md', src).encode()
        files['statutes.md'] = (maryland(src) + '\n').encode()
        return files
    base = root / 'base'
    base.mkdir()
    subprocess.run([sys.executable, '-I', TOOLS / f'build_{code}.py', src, base], check=True)
    if code in ('ma', 'nh'):
        build_east33.build(code, src, root / 'supplement')
    files = {p.name: p.read_bytes() for p in root.glob('*/*.md')}
    if code == 'ma':
        name, body = 'board-rules.md', board(src)
    elif code == 'nh':
        files.pop('opinions-index.md', None)  # the later historical collection supersedes placeholders
        files.pop('opinions-full.md', None)
        files['opinion-locators.md'] = build_east26.build('nh', src).encode()
        name, body = 'chapter-311.md', chapter311(src)
    else:
        name, body = 'court-orders.md', court_orders(src, base)
    files[name] = (body.rstrip() + '\n').encode()
    return files


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('code', choices=['ma', 'nh', 'pa', 'md'])
    cli.add_argument('source', type=Path)
    cli.add_argument('destination', type=Path)
    cli.add_argument('--check', action='store_true')
    args = cli.parse_args()
    with tempfile.TemporaryDirectory() as work:
        files = build(args.code, args.source.resolve(), Path(work))
    if not args.check:
        args.destination.mkdir(parents=True, exist_ok=False)
    for name, content in sorted(files.items()):
        path = args.destination / name
        if args.check:
            if path.read_bytes() != content:
                raise SystemExit(f'Review changes in {path}')
        else:
            path.write_bytes(content)
        print(name)


if __name__ == '__main__':
    main()

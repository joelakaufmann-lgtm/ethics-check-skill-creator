"""Offline Nevada release. Inputs are the four Legislature HTML files listed below."""
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import argparse
import re
import subprocess

FILES = {
    'rpc': ('courtrules/rpc.html', 'a33a6fc4bc47d36250b2132ada0b1152bfeae0720d8885ed54278a9612803749'),
    'scr': ('courtrules/scr.html', '5ea2b95b9c699515cde8471af200b276c671d725eb2f81856f7cfe770ec8bf53'),
    'nrcp': ('courtrules/nrcp.html', '99812c5ef90fa83a0b5ded17bb4f1649316b2e1c3cc48c9e91eaca63e2479065'),
    'nrs049': ('nrs/nrs-049.html', '12fa7cd4d512d19a8b1217560426f5f5c12ac76d43c7775cb0bfe8b19dd9ab98'),
}
BASE = 'https://www.leg.state.nv.us/'
HEAD = re.compile(r'^Rule (\d+(?:\.\d+)?[A-Z]?)\. ', re.M)
DOCKET = 'https://acis-api.nvcourts.gov/courts/dc01122c-a19d-4eb7-bfe9-5b96e93c26fd/cms/case/b28f3847-0afd-43ce-ad59-567071bbc9e9/docketentrydocuments/'
ORDER = {
    '633': ('67cdb93f-5a49-444b-aa50-a78e7d09ad40', 'af55aff64c9dc55814ab8328ec58d3514ff874ed554337151dcc1b92df782864'),
    '633A': ('8bb5aa8f-1541-4e67-8e5a-46c83833a0e6', '9e742c2377dbc3fd49fa1bb16f62f30bf09caf1e4dd72bc82a3a520eeaa18ba7'),
    '633B': ('0629f947-5c74-4118-86d3-77ade2375d48', '9535da0f4b115f1972e8f821c26132d8c23ce1af186d05f43ab6c0b6eff94101'),
}


def remote_practice(folder):
    """Read the court's clean exhibits, keeping the earlier compilations intact."""
    out = [
        '# Nevada remote practice · effective December 3, 2026',
        f'[ADKT 633, signed November 3, 2026, pp. 1–2]({DOCKET}{ORDER["633"][0]}) '
        'sets a 30-day interval. The [court index](https://nvcourts.gov/supreme/rules/amendments/supreme_court_rules) '
        'lists December 3. The court filed the clean exhibits on November 10. Retrieved December 20, 2026. '
        'Page breaks, headers, page numbers and spacing normalized.',
        'For December 2 use the earlier [NRPC 5.5](nrpc.md) and check intervening orders. '
        'From December 3 read both exhibits below, subject to later amendments. Check (b) eligibility, '
        '(b)(8), tribunal appearances under (c), limits in (d), discipline in (e) and SCR 42.2. '
        'Check NRPC 5.5A separately. Verify the place of practice and the law authorizing the work.',
    ]
    for key, (doc, digest) in ORDER.items():
        pdf = folder / (key + '.pdf')
        if sha256(pdf.read_bytes()).hexdigest() != digest:
            raise ValueError(f'{key}: review the changed order or exhibit')
        if key == '633':
            continue
        text = subprocess.check_output(['pdftotext', '-layout', str(pdf), '-'], encoding='utf-8')
        start = 'Rule 5.5.' if key == '633A' else 'Rule 42.2.'
        lines = text[text.index(start):].splitlines()
        out.append(f'## [Exhibit {key[-1]}]({DOCKET}{doc})')
        for line in lines:
            s = line.strip()
            if not s or s.isdigit():
                continue
            if s.startswith(start) or re.match(r'^\(\w+\) ', s):
                out.append(s)
            else:
                out[-1] += ('' if out[-1].endswith('-') else ' ') + s
    return '\n\n'.join(out) + '\n'


class Publication(HTMLParser):
    """Retain every nonempty paragraph in order, including history and repeated versions."""
    def __init__(self):
        super().__init__()
        self.lines = []
        self.parts = None

    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            if self.parts is not None:
                raise ValueError('nested paragraph')
            self.parts = []

    def handle_data(self, data):
        if self.parts is not None:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == 'p':
            line = ' '.join(''.join(self.parts).split())
            if line:
                self.lines.append(line)
            self.parts = None


def extract(folder, key):
    data = (folder / (key + '.html')).read_bytes()
    if sha256(data).hexdigest() != FILES[key][1]:
        raise ValueError(f'{key}: different source, review edition and changes before rebuilding')
    parser = Publication()
    parser.feed(data.decode('cp1252'))
    parser.close()
    return parser.lines


def selection(lines, first, stop=None):
    start = next(i for i, s in enumerate(lines) if s.startswith(first))
    end = len(lines) if stop is None else next(
        i for i, s in enumerate(lines) if i > start and s.startswith(stop))
    return lines[start:end]


def render(inputs):
    data = {k: extract(inputs, k) for k in FILES}
    result = {}
    for key, name, title, date, count in (
        ('rpc', 'nrpc', 'Nevada Rules of Professional Conduct', 'October 31, 2025', 66),
        ('scr', 'scr', 'Supreme Court Rules', 'January 20, 2026', 162),
    ):
        lines = data[key]
        body = '\n\n'.join(lines)
        if len(HEAD.findall(body)) != count or 'Amendments Through ' + date not in lines:
            raise ValueError(f'{key}: unexpected headings or edition')
        result[name] = (
            f'# {title}\n\nNevada Supreme Court · [Legislature publication]({BASE}{FILES[key][0]}) · '
            f'compiled through {date} · retrieved December 20, 2026. HTML paragraphs with spacing normalized. '
            'Check [order and date exceptions](../BUILD-NOTES.md) before use, including ADKT 633. '
            'History entries and future versions are included. Check the effective date of each provision.\n\n'
            + body + '\n')
    nrs, civil = data['nrs049'], data['nrcp']
    # Chapter 49 starts with a contents list. Begin after its last section.
    sections = nrs[next(i for i, s in enumerate(nrs) if s.startswith('NRS 49.405 '))+1:]
    statute = selection(sections, 'NRS 49.015 ', 'PROCEEDINGS OF REVIEW COMMITTEE')
    waiver = selection(sections, 'NRS 49.385 ')
    discovery = selection(civil, 'Rule 26. General Provisions', 'Rule 27. Depositions')
    result['privilege'] = (
        '# Nevada privilege and discovery\n\n'
        'Nevada Legislature publications retrieved December 20, 2026. HTML paragraphs with spacing normalized. '
        'Verify later legislation, rule orders, forum and case treatment before reliance.\n\n'
        '## Research directions\n\n'
        'Identify the client and holder, the communication, its recipients and purpose, and any exception or waiver. '
        'Check NRS 49.095(3) and 49.115 separately for shared interests. Distinguish the lawyer’s duties under NRPC 1.6 '
        'from privilege and from trial preparation under NRCP 26(b)(3). For experts read (b)(4)(B)–(D), including '
        'the exceptions in (C). For withheld or produced material compare (b)(5)(A) and (B), NRCP 45 for subpoenas '
        'and NRPC 4.4 for inadvertent transmission.\n\n'
        'Case research leads only — check Canarelli (fiduciaries), Cotter (common interests) and Seibel (crime or fraud) '
        'in the published decisions and check subsequent treatment before attributing a holding. No opinions are reproduced here.\n\n'
        f'## [NRS Chapter 49]({BASE}{FILES["nrs049"][0]}) · 2025 edition\n\n'
        'Selected sections 49.015–49.115 and 49.385–49.405. Intervening privileges omitted.\n\n'
        + '\n\n'.join(statute) + '\n\n## Waiver and related provisions\n\n' + '\n\n'.join(waiver)
        + f'\n\n## [Nevada Rules of Civil Procedure]({BASE}{FILES["nrcp"][0]}) · through October 31, 2025\n\n'
        + '\n\n'.join(discovery) + '\n')
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('inputs', type=Path)
    cli.add_argument('references', type=Path)
    cli.add_argument('--check', action='store_true')
    cli.add_argument('--orders', type=Path, help='directory with 633.pdf, 633A.pdf and 633B.pdf')
    args = cli.parse_args()
    texts = render(args.inputs)
    if args.orders:
        texts['remote-practice'] = remote_practice(args.orders)
    if not args.check:
        args.references.mkdir(parents=True, exist_ok=True)
    for key, text in texts.items():
        path = args.references / (key + '.md')
        if args.check:
            if path.read_bytes() != text.encode():
                raise SystemExit(f'{path} differs')
        else:
            path.write_bytes(text.encode())
        print(path.name, sha256(text.encode()).hexdigest())


if __name__ == '__main__':
    main()

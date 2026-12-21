"""Replay the California and Washington December 20 builds from local government sources.

Usage: python3 -I tools/build_pacific_refresh.py ca|wa INPUTS REFERENCES [--check]
See the respective BUILD-NOTES.md for filenames and edition limits. No network access.
"""
import argparse
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_court_updates import california

CA_COURTS = 'https://courts.ca.gov'
CA_PATH = '/cms/rules/index/nine'
CA_BOOK = CA_COURTS + '/system/files?file=file%2Froc-title-9.pdf'
CA_ORDER = CA_COURTS + '/system/files/rules-court/2025-11-19-rules-effective-12-01-2025.pdf'
CA_NEW = CA_COURTS + '/system/files/file/2026-06-17-rules-effective-08-01-2026.pdf'
CA_BAR = 'https://www.calbar.ca.gov/sites/default/files/portals/0/documents/ethics/ADMIN-ORDER-04-22-26-01-S294427-RULE-7.3.pdf'
WA = 'https://www.courts.wa.gov/court_rules/'
WA_ORDERS = 'https://www.courts.wa.gov/court_rule_related_orders/orders/'
WA_DISCOVERY = {'cr26': 'CR/SUP_CR_26_00_00.pdf', 'er502': 'ER/GA_ER_05_02_00.pdf'}
WA_BOOKS = {
    'RPC': ('rpc', 'Rules of Professional Conduct', 67),
    'APR': ('admission-discipline', 'Admission and Practice Rules', 54),
    'ELC': ('disciplinary-procedure', 'Rules for Enforcement of Lawyer Conduct', 133),
}
WA_ADOPTED = {1685: 'ELC 9.2', 1686: 'APR 15P', 1692: 'RPC 1.5 comment 6',
              1696: 'APR 6', 1698: 'RPC 1.16'}
WA_COMMENT = {1702: 'APR 12', 1708: 'APR 3 and 8', 1709: 'APR 8',
              1716: 'AI and RPC comments'}
# Individual files are hashed in filename order, binding names and bytes.
DIGESTS = {'ca': 'c1136cae80c34acebc917c2706abe89b40dc31af49ddac9d9171fbef5bbba2af', 'wa': '8bc435dabb53cd7c09974e48c268cf22ac2362f3ae50e549faaa754dd1369019'}


def digest(src, names):
    if len(names) != len(set(names)):
        raise ValueError('Duplicate input')
    manifest = ''.join(sha256((src / n).read_bytes()).hexdigest() + '  ' + n + '\n'
                       for n in sorted(names))
    return sha256(manifest.encode()).hexdigest()


def pdf(path):
    text = subprocess.check_output(['pdftotext', '-layout', str(path), '-'], encoding='utf-8')
    if not text.strip() or '\ufffd' in text or '```' in text:
        raise ValueError(f'Check text layer or layout of {path}')
    return '\n'.join(line.rstrip() for line in text.replace('\f', '\n').splitlines()).strip('\n')


def flat(s):
    return ' '.join(s.split())


def plain(s):
    return flat(unescape(re.sub('<[^>]*>', '', s)))


def ca_sources(src):
    links = re.findall(r'href="(/cms/rules/index/nine/rule9_[\d_]+)"',
                       (src / 'nine.html').read_text(encoding='utf-8'))
    if len(links) != 49:
        raise ValueError('Check the California Title 9 contents')
    names = [l.split('/')[-1] + '.html' for l in links]
    files = ['nine.html', 'title9.pdf', 'title9-order.pdf', '981.pdf', '73.pdf', *names]
    return names, files


def ca_opinion_audit(src, references):
    """Classify publisher rows separately from the historical opinion bodies."""
    page = (src / 'coprac.html').read_text(encoding='utf-8')
    seen, missing = [], []
    for row in re.findall(r'<tr[^>]*>(.+?)</tr>', page, re.S):
        number = re.search(r'CAL ((?:19|20)\d\d-\d+)', row)
        if number:
            (missing if 'Not Published' in row else seen).append(number[1])
    texts = (references / 'opinions-full.md').read_text(encoding='utf-8')
    index = (references / 'opinions-index.md').read_text(encoding='utf-8')
    saved = re.findall(r'^## CAL_(\d{4}-\d+)', texts, re.M)
    listed = re.findall(r'^\| \*\*(\d{4}-\d+)\*\*', index, re.M)
    if len(seen) != 189 or len(missing) != 12 or len(set(seen + missing)) != 201:
        raise ValueError('Review COPRAC status changes')
    if len(saved) != 179 or len(set(saved)) != 179 or sorted(saved) != sorted(listed):
        raise ValueError('Reconcile the California opinion identifiers')
    if set(saved) - set(seen) or sorted(set(seen) - set(saved)) != re.findall(
            r'\[(\d{4}-\d+)\]\(https://www.calbar.org/', index):
        raise ValueError('Review the California missing opinions list')
    print('COPRAC · 179 matched, 10 missing, 12 marked not published')


def ca_build(src):
    names, files = ca_sources(src)
    if digest(src, files) != DIGESTS['ca']:
        raise ValueError('Review changed California sources')
    result = california(src)
    for name, text in result.items():
        text = text.replace('December 16, 2026 research snapshot', 'December 20, 2026 research snapshot')
        result[name] = text.replace('· retrieved December 16, 2026 ·', '· retrieved December 20, 2026 ·')
    # Join only the two checked line splits, retaining the original words.
    result['rpc'] = result['rpc'].replace('client’s b\nusiness', 'client’s business').replace(
        'that lawyer i\ns associated', 'that lawyer is associated')
    book = pdf(src / 'title9.pdf')
    order = flat(pdf(src / 'title9-order.pdf'))
    exam = book.split('\nRule 9.24. Professional Responsibility Examination\n')[1]
    paragraphs = ['Rule 9.24. Professional Responsibility Examination',
                  *[flat(v) for v in exam.split('Rule 9.24 adopted effective')[0].strip().split('\n\n')],
                  'Rule 9.24 adopted effective December 1, 2025.']
    if (' '.join(paragraphs[:-1]) not in order or
            'These amendments are effective as of December 1, 2025.' not in order):
        raise ValueError('Rule 9.24 differs from the signed order')
    blocks = [
        '# California Rules of Court · Title 9',
        f'[Judicial Council]({CA_COURTS}{CA_PATH}) · 49 individual 2026 pages retrieved December 20, 2026. '
        'Paragraph spacing normalized. Each link leads to the source for that heading. '
        'Check later changes and dates in [the build notes](../BUILD-NOTES.md).',
        f'The HTML contents omit 9.24. Its text comes from the [Title 9 PDF]({CA_BOOK}), '
        f'checked against [Order 2025-11-19-01]({CA_ORDER}). The PDF omits the newer '
        f'[Rule 9.81]({CA_NEW}), included here from its HTML page. Both sources are needed.'
    ]
    for name in names:
        number = name.removeprefix('rule').removesuffix('.html').replace('_', '.')
        doc = (src / name).read_text(encoding='utf-8')
        title = plain(re.search(r'<h1[^>]*>(.*?)</h1>', doc, re.S)[1])
        content = doc.split('class="box roc__rule__content">')[1].split('</article>')[0]
        rows = [plain(p) for p in re.findall(r'<p\b[^>]*>(.*?)</p>', content, re.S)]
        # 9.7 has a different rule heading within the body. Preserve both.
        if number == '9.7':
            rows.insert(0, plain(re.search(r'<h3>(.*?)</h3>', content, re.S)[1]))
        if plain(content) != ' '.join(filter(None, rows)):
            raise ValueError(f'Missing text in {name}')
        if not title.startswith('Rule ' + number) or not rows:
            raise ValueError(f'Unexpected title or empty {name}')
        url = CA_COURTS + CA_PATH + '/' + name.removesuffix('.html')
        blocks.extend([f'## Rule {number}', f'[Judicial Council page]({url})', title, *filter(None, rows)])
        if number == '9.23':
            blocks.extend(['## Rule 9.24', f'[Court order]({CA_ORDER})', *paragraphs])
    if ('August 1, 2026' not in pdf(src / '981.pdf') or
            'June 1, 2026' not in pdf(src / '73.pdf')):
        raise ValueError('Check effective dates of 9.81 and 7.3')
    result['rules-of-court-title-9'] = '\n\n'.join(blocks)
    return result


def wa_entries(src, kind):
    raw = (src / (kind + '.html')).read_text(encoding='utf-8')
    rows = re.findall(r'<td nowrap valign="top">([^<]+)</td>\s*<td valign="top">'
                      r'<a href="\.\./court_rules/pdf/([^"]+\.pdf)">(.*?)</a>', raw, re.S | re.I)
    entries = [(kind + ' ' + flat(n) + ' — ' + plain(t), path) for n, path, t in rows]
    if kind == 'RPC':
        entries = [('Fundamental Principles of Professional Conduct', 'RPC/GA_RPC_FUNDAMENTAL PRINCIPLES.pdf'),
                   ("Preamble and scope", 'RPC/GA_RPC_PREAMBLEANDSCOPE.pdf'),
                   *entries, ('Appendix · RPC 3.6 guidelines', 'RPC/GA_RPC_Appendix.pdf')]
    urls = list(dict.fromkeys(re.findall(r'href="\.\./court_rules/pdf/([^"]+\.pdf)"', raw, re.I)))
    if [e[1] for e in entries] != urls or len(entries) != WA_BOOKS[kind][2]:
        raise ValueError(f'Check Washington {kind} contents')
    return [(label, path.replace(' ', '%20')) for label, path in entries]


def order_name(number):
    return ('AMENDED%20Order%20-%20' if number == 1716 else '') + f'25700-A-{number}.pdf'


def wa_files(src):
    files = [k + '.html' for k in WA_BOOKS] + [k + '.pdf' for k in WA_DISCOVERY]
    files += [path.split('/')[-1] for kind in WA_BOOKS for _, path in wa_entries(src, kind)]
    return files + [order_name(n) for n in {**WA_ADOPTED, **WA_COMMENT}]


def wa_build(src):
    if digest(src, wa_files(src)) != DIGESTS['wa']:
        raise ValueError('Review changed Washington sources')
    result = {}
    for kind, (name, title, count) in WA_BOOKS.items():
        entries = wa_entries(src, kind)
        blocks = [
            f'# Washington {title} ({kind})',
            f'[Washington Courts]({WA}?fa=court_rules.list&group=ga&set={kind}) · {count} PDFs '
            'retrieved December 20, 2026. Text layer in PDF reading order. Check original formatting, '
            'rule histories and [subsequent orders](orders.md).',
            '## Table of contents',
            '\n'.join('- ' + label for label, path in entries),
        ]
        for label, path in entries:
            body = pdf(src / path.split('/')[-1])
            blocks.extend(['## ' + label, 'Source PDF: ' + WA + 'pdf/' + path, '```text\n' + body + '\n```'])
        result[name] = '\n\n'.join(blocks)
    orders = ['# Washington · selected orders',
              f'[Supreme Court register]({WA}?fa=court_rules.ruleorderpage) · December 20, 2026. '
              'Check the dated order, attachments and later action before relying on any version.',
              '## Effective September 1, 2026',
              'For an August 31 event retrieve the previous version. For a September 1 event read '
              'the amended provision in the bundled court books and confirm any applicable transition.']
    for items in [WA_ADOPTED, WA_COMMENT]:
        if items == WA_COMMENT:
            orders.append('## Published for comment · check for later adoption')
        for number, topic in items.items():
            name = order_name(number)
            text = flat(pdf(src / name))
            needle = 'effective September 1, 2026' if items == WA_ADOPTED else 'for comment'
            if needle not in text:
                raise ValueError(f'Check order {number}')
            orders.append(f'[{topic} · 25700-A-{number}]({WA_ORDERS}{name})')
    orders.append('The amended order on AI comments invites comments by April 30, 2027. '
                  'Do not cite its draft comments as adopted rules.')
    result['orders'] = '\n\n'.join(orders)
    discovery = ['# Washington · trial preparation and waiver',
                 'Washington Courts · December 20, 2026. Start with RPC 1.6 for confidentiality and RPC 4.4 '
                 'for inadvertent delivery. Check [RCW 5.60.060](https://app.leg.wa.gov/rcw/default.aspx?cite=5.60.060) '
                 'separately for the privilege. Check the tribunal and local rules. For Superior Court civil '
                 'discovery distinguish CR 26(b)(4)–(6) from the waiver question in ER 502.']
    for key, path in WA_DISCOVERY.items():
        discovery.extend([f'## [{key.upper()}]({WA}pdf/{path})',
                          '```text\n' + pdf(src / (key + '.pdf')) + '\n```'])
    result['discovery'] = '\n\n'.join(discovery)
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('code', choices=['ca', 'wa'])
    cli.add_argument('inputs', type=Path)
    cli.add_argument('references', type=Path)
    cli.add_argument('--check', action='store_true')
    args = cli.parse_args()
    docs = (ca_build if args.code == 'ca' else wa_build)(args.inputs)
    if args.check and args.code == 'ca':
        ca_opinion_audit(args.inputs, args.references)
    if not args.check:
        args.references.mkdir(parents=True, exist_ok=False)
    for name, text in docs.items():
        data = (text.rstrip() + '\n').encode()
        dest = args.references / (name + '.md')
        if args.check:
            if data != dest.read_bytes():
                raise SystemExit(f'Mismatch in {dest}')
        else:
            dest.write_bytes(data)
        print(name, sha256(data).hexdigest())


if __name__ == '__main__':
    main()

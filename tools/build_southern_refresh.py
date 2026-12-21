"""Rebuild the December 20 Texas, Florida and Louisiana packages from pinned sources.

python3 -I tools/build_southern_refresh.py tx SOURCE STAGE [--check]
SOURCE is one state's input directory. STAGE is a new references directory
or, with --check, an existing references directory to compare byte for byte.
Uses the original per-state builders plus the order checks and supplements here.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import html
import re
import subprocess
import sys
import tempfile

TOOLS = Path(__file__).resolve().parent

INPUTS = {'fl': {'ch1.pdf': '55f7564e8e87e215988fe32afe314ee0c2b5c45b8617514e543accfc60715121',
        'ch10.pdf': 'b4947183ca95775d0969901b408a7dd81bec1e63ec96889f7237cdc85baddfcb',
        'ch14.pdf': 'ac1847fec1d368a60d1ffd38ed9b25aa810cbca00cc02372096da96196c08a94',
        'ch15.pdf': '61d37fddcf13795849751fb96ca94e03e4cbcbc3ae50f3611b91ea048b488fae',
        'ch17.pdf': '84d5fac10e363a23ed8f4cee89f4bf72d82f2db3b686c67c4db727977ae56295',
        'ch3.pdf': '74083685101e8bfa77ae440c48d10bedba09b13ef494fc68ea146e0e407f7334',
        'ch4.pdf': 'b2b12d500e20bcf8535a4b1398a73c3c2296f60043f014cdd3a61a835e9bc302',
        'ch5.pdf': '843e2cbcff094ded46f8a95b2f733ed5c8a09462de26509f4415fe200d8da69d',
        'fl-sc2025-2064.pdf': '812e8bd66f909f09910a283d5f69ab8c5cb1960483255548c4ea3a9b07fed594',
        'fl-sc2026-0249.pdf': '0cc95a6a43876ea8d9b8924c14901328a69ce65d48f15c5ea30a2698b826a80f',
        'fl_ops.out': '1c3d3ef1821af8ca9e0dfa4bea2ea6c87d9a79a1d039ce598bb435c664264556',
        'flboard.txt': 'f9a6c83e305a214c2cfe6c12753baf857a7a142c9181439a8f726db8fab06d44',
        'sc13-889.pdf': '6058ad822af2337761faf4264465df7ff065027e074dcbe8958451708829fd9b',
        'sc14-211.pdf': '32768ad574f7de8c4226c906d509d49c5cf2cc71b1b849c509e6d5433292b7c0',
        'sc20-1220.pdf': 'd94e9fcf37cb3344ee2a9a3af5f1fae4ecc0db2821716469abfc0610537c27b8'},
 'la': {'court-20261216': 'ffcd756afb69440dcde52580a1dec62d5b736ab4f27d00729c01a8fbb1399efd',
        'la_rpc.pdf': '264eb05bad5c5e7c8d454586181c026ec54b7fc1c21e6b0dcad875bf91ee887d',
        'lsba_eth.html': '347e7afabb287f6e177ef04938d92a4034efd1da6fb56c05c11f40bb81e98f3b',
        'ops': '5543a513cc7daf207197e86fd66dc3cd006c9ec7149caca664e5476685476975',
        'order.pdf': 'f090eca53b92eedb65dcab780b6070a27b9b5a97b99f9333dab8da693f53677e',
        'rule1-15.pdf': 'e65abb650d5b7adb8800c984d6e071d9d7a4005c50839d1dec90f5be897d7a10'},
 'tx': {'219137.pdf': 'e4bb8286268f489e274c45f67ace8bd490888eb0f8a9e7648a7574f252a0cb61',
        '229114.pdf': 'b2069b3bb53f2345d825474ed9d6a71d3d4788e2f21e314380acb30ce3766212',
        '249031.pdf': '1a65fd608a49455188ad13f1337eb43afd5124c6f2a111ba125f8b148a21abd1',
        '249054.pdf': '11f1174e2e8b74fc419c49384df7d3d0a07694ce156353a8478439925d4a5085',
        '259012.pdf': 'd04235bef0e278510d6436f5a03aec640e461bdeaf0befa904ba8e44c651b153',
        '259073.pdf': '0cdec2433e952e053750b974e867aaa59504e9f4b5effb06a381c5494290d54e',
        '259097.pdf': 'b39418e156522b4967bac0efd34eeff89c3dfb0685f256b361248b09b69f86c5',
        '269002.pdf': 'a6e02d649288a66809615c057fd3c08b22e6866f0a1d9e6d7d468e35aa3729a2',
        '269042.pdf': '67ffd2c1e737ce4dc3bb03d87cd67a6c8c4cd6ab8819ef685b56afcbded830d8',
        '269074.pdf': 'f29d9901e6a893013313ae036a9f06d0ee84806b8c9a32fa887edd311cfe5f7b',
        '269084.pdf': '6f69af51d3d57deb67010d7b1ece16daa2b01b5716ad231dfcb1e4010e51ecd4',
        'GV.81.htm': '297bfb38d2ce9b2b348a55a7c884cb8737def5a3ba77aed31cf52e5be66ba7c3',
        'bar.pdf': '0186458992ddccc65232e8a7805bbbaf0c066f69242a6902ade181dae3230008',
        'ble_rules.pdf': 'e7011a998e30494d56e371e9c1fdeb25599305dfe95b321650ced9686ab31d8e',
        'opinions.html': '193d5f37343d61547e9ec0d4546c2a976f8e1c5a9f8e1346b8bc7bde44feeade',
        'ops': '653bd3d6d50c3a04c43d89eefad192cdb15d2208217e63bdcc2630c4af21a9ed',
        'tdrpc.pdf': '4fb5ce0ca68642a57121294a52603fc2b2565f4918446deafb5d025dc0f4ed34',
        'trdp.pdf': '1a5af94e8702829e49863e734be411bcfd4d58c01cc767fd935f10c16c358b23'}}

def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def verify(code, src):
    for name, expected in INPUTS[code].items():
        path = src / name
        if name in ('ops', 'court-20261216'):
            pattern = '*' if name != 'ops' else ('*.html' if code == 'tx' else '*.pdf')
            data = ''.join(f'{p.name} {digest(p)}\n' for p in sorted(path.glob(pattern)))
            actual = sha256(data.encode()).hexdigest()
        else:
            actual = digest(path)
        if actual != expected:
            raise ValueError(f'{name} changed. Review the edition before updating pinned inputs.')


def text(path):
    return subprocess.check_output(['pdftotext', '-layout', str(path), '-'], encoding='utf-8')


def flat(s):
    return ' '.join(s.split())


def write(out, name, value):
    (out / (name + '.md')).write_text(value.strip() + '\n', encoding='utf-8')


def run(builder, *args):
    subprocess.run([sys.executable, '-I', '-B', TOOLS / ('build_' + builder + '.py'), *args], check=True)


def act(src):
    raw = (src / 'GV.81.htm').read_text(encoding='utf-8-sig').split('<body>')[1]
    pars = re.compile(r'<p[^>]*>(.*?)</p>', re.S)
    if re.sub('<[^>]*>', '', pars.sub('', raw)).strip():
        raise ValueError('Text outside the expected paragraph layout')
    lines = [flat(html.unescape(re.sub('<[^>]*>', '', p))) for p in pars.findall(raw)]
    sections = [p.split()[1] for p in lines if p.startswith('Sec. 81.')]
    if len(sections) != 104 or len(set(sections)) != 104 or sum(s.startswith('SUBCHAPTER ') for s in lines) != 12:
        raise ValueError('Unexpected chapter 81 structure')
    header = """# Texas State Bar Act · Government Code chapter 81

[Texas Legislature](https://tcss.legis.texas.gov/resources/GV/htm/GV.81.htm) · December 20, 2026 download. All 104 section headings and 12 subchapters. HTML links and styling omitted, spacing normalized. Check legislation after the recorded amendment notes before relying on an effective date.

For committee duties, the effect of opinions and panel review read §§ 81.091–81.095. For unauthorized practice compare §§ 81.101–81.102 with TDRPC 5.05 and any court rules. The statute and the [State Bar Rules](state-bar-rules.md) are separate sources."""
    return '\n\n'.join([header] + [('## ' if s.startswith('SUBCHAPTER ') else '') + s for s in lines if s])


def state_bar(src):
    heading = """# Texas State Bar Rules · historical October 2021 publication

**Read [subsequent orders](amendment-orders.md) first.** Article XIV was repealed effective September 18, 2026. Do not rely on its former military spouse route. Use admission Rule 23 for the updated route. Check Articles I, IV, XI and XII against the later amendments. Check for intervening and later changes before quoting any article.

[State Bar of Texas, October 2021 publication](https://www.texasbar.com/AM/Template.cfm?ContentID=54938&Section=governing_documents1&Template=%2FCM%2FContentDisplay.cfm) · retrieved December 20, 2026. Court rules only. Poppler layout text with page numbers omitted and article headings marked. Consult the PDF for list symbols and formatting."""
    body = text(src / 'bar.pdf').replace('\f', '\n')
    lines = [line.rstrip() for line in body.splitlines() if line.strip() and not line.strip().isdigit()]
    titles = [l.strip() for l in lines if re.fullmatch(r'\s*ARTICLE [IVX]+', l)]
    if len(titles) != 14 or titles[-1] != 'ARTICLE XIV':
        raise ValueError('Review State Bar Rules headings')
    output = [heading]
    for line in lines:
        s = line.strip().replace('\uf084', '•')
        if s in titles:
            output.append('## ' + s)
            if s == 'ARTICLE XIV':
                output.append('**Historical only. Repealed by 26-9074, paragraph 2.**')
        elif s.startswith('Section '):
            output.append('### ' + s)
        else:
            output.append(s)
    return '\n'.join('\n' + s + '\n' if s.startswith(('#', '**')) else s for s in output)


TX_ORDERS = {
    '219137': ('1453097', '2022-01-01', 'Article I(15) · Texas Young Lawyers Association membership. See pp. 1 and 3.'),
    '229114': ('1455459', '2022-12-19', 'Article XII § 11 · MCLE exceptions for judges and judicial officers, p. 3.'),
    '249031': ('1458700', '2024-06-04', 'Article IV § 11(A) · president-elect nominations, p. 3.'),
    '249054': ('1459117', '2024-10-01', 'TDRPC renumbering, new provisions and TRDP 13.05. Read ¶¶ 6–8 to separate rejected proposals, including 8.05, from adopted text.'),
    '259012': ('1460133', '2025-03-07', 'TDRPC 1.05 and 3.05. See pp. 3–4. Use the March 7 compilation for the clean text.'),
    '259097': ('1461639', '2025-09-01', 'Admission Rule 23 and Article XIV. The November 21 final order confirms September 1 effectiveness under 25-9063. Compare 26-9074 before applying either.'),
    '259073': ('1461358', '2025-09-26', 'Article XI § 4(C) · nonprofit governance, p. 3. The revised text specifies the chair plus thirteen members. This does not set the deposit test.'),
    '269002': ('1461882', '2026-01-06', 'Admission Rule 1. Final approval following 25-9070. Check 26-9074 for later changes.'),
    '269074': ('1463343', '2026-09-18', 'Admission amendments and express repeal of Article XIV, ¶¶ 1–2. Consult the September 18 [rulebook](admission-discipline.md), especially Rule 23.'),
    '269042': ('1462880', '2027-01-01', 'Future MCLE change. Article XII § 4(J), p. 4, addresses qualifying free basic civil legal services. Check program approval, the five-hour service ratio and three-credit limit. Do not use for 2026.'),
    '269084': ('1463674', 'Proposal only', 'New admission Rule 22 on expedited licensing for certain employees. The November 20 preliminary order, ¶¶ 1–3, invites comments by February 1, 2027. The September rulebook reserves 22. Require final action before relying on this proposal.'),
}


def tx_orders(src):
    lines = ['# Texas · selected orders through December 20, 2026', '',
             'Read the court PDFs for the full amendments, deletions, transition language and exceptions. '
             'The dates below were checked against the orders. These are research notes. Redline text is omitted because ordinary text extraction merges deleted and added language. '
             'The order search was limited to the [court’s annual lists](https://www.txcourts.gov/supreme/administrative-orders/2026/) for 2021–2026.', '',
             '| Docket | Effective date or status | Scope and reading instructions |', '|---|---|---|']
    for n, (folder, status, scope) in TX_ORDERS.items():
        docket = n[:2] + '-' + n[2:]
        url = f'https://www.txcourts.gov/media/{folder}/{n}.pdf'
        if docket not in text(src / (n + '.pdf')):
            raise ValueError(f'Unexpected docket {n}')
        lines.append(f'| [{docket}]({url}) | {status} | {scope} |')
    return '\n'.join(lines)


def texas(src, out, work):
    for name in ('tdrpc', 'trdp', 'ble_rules'):
        (work / (name + '.txt')).write_text(text(src / (name + '.pdf')), encoding='utf-8')
    run('tx_rules', work, out)
    run('tx_opinions', src / 'ops', out)
    if 'of 710 opinions' not in (src / 'opinions.html').read_text(encoding='utf-8'):
        raise ValueError('Reconcile opinion directory')
    write(out, 'state-bar-act', act(src))
    write(out, 'state-bar-rules', state_bar(src))
    write(out, 'amendment-orders', tx_orders(src))


def fl_orders(src):
    intro = """# Florida · admission orders and the December transition

Court texts in the December 16 archive, checked December 20, 2026. [SC2025-2064](https://flcourts-media.flcourts.gov/content/download/2483731/opinion/Opinion_SC2025-2064.pdf) sets October 1, 2026 at 12:01 a.m. for the accreditation changes. Check Rules 4-13.2 and 3-14.1 in the [October compilation](court-admission.md) and any post-comment orders. Distinguish admission 4-13.2 from lawyer conduct Rule 4-6.6.

[SC2026-0249](https://flcourts-media.flcourts.gov/content/download/2497137/opinion/Opinion_SC2026-0249.pdf), pp. 2–7, sets December 21, 2026. Do not apply the new terms on December 20. Check for intervening orders and determine which event controls before applying a fee or notice period.

## Research table for SC2026-0249

The comparison below covers the changes in the appendix. It is an editorial reading of the marked pages. See the court PDF for conditions, unchanged provisions and exact wording. Plain text extraction joins deleted and added numbers.

| Provision | Earlier terms | From December 21, 2026 under this order | PDF pages |
|---|---|---|---|
| 1-63.5(a), (b) | $25 first page, $50 application copy | $35 first page, $75 application copy. Additional pages still 50 cents each. | 4 |
| 2-28 | $2,200 | $3,000 for reapplication based on rehabilitation | 4 |
| 2-29(a) | $525 | $725 for the within-five-years category | 4 |
| 3-14.3 | $150 | $200 for a defective application | 4–5 |
| 3-14.6 | See earlier (a) and (b) | Distinguish those who have not passed all parts, those who have and registrants. After 90 days of noncompliance the first group risks inactivation with $200 reactivation subject to compliance, the second termination and reapplication, and registrants cancellation and a fee adjustment. | 5 |
| 3-22.1 | $250 | $500 investigative hearing cost | 5 |
| 3-22.3 | $75 or $125 | $100 at least 31 days before, $175 less than 31 days before | 6 |
| 3-23.3 | $600 | $825 formal hearing cost | 6 |
| 3-23.5 | $250 or $600 | $350 at 45–31 days, $825 less than 31 days before | 6 |
| 4-43.1 | $325 | $450 in the first late filing window | 6 |
| 4-43.2 | $625 | $850 in the second window. Check receipt and component deadlines. | 6–7 |
| 4-46(a), (b) | At least 7 days $100, otherwise $200 | At least 14 days $150, otherwise $300. Compare receipt of written notice with examination commencement. | 7 |

## Published decisions before the marked appendices

The following text retains the Court’s opinions, including separate writings. Poppler layout extraction may shift footnotes. The marked appendices remain external."""
    output = [intro]
    for docket, date in [('2025-2064', 'October 1, 2026'), ('2026-0249', 'December 21, 2026')]:
        data = text(src / f'fl-sc{docket}.pdf')
        body, sep, appendix = data.partition('APPENDIX')
        if not sep or f'SC{docket}' not in body or date not in flat(body):
            raise ValueError(f'Unexpected SC{docket} text')
        if docket == '2026-0249':
            for n in re.findall(r'^\| (\d+-[.\d]+)', intro, re.M):
                if n not in appendix:
                    raise ValueError(f'Missing {n}')
        output.extend([f'### SC{docket}', '\n'.join(line.rstrip() for line in body.strip().splitlines())])
    return '\n\n'.join(output)


def florida(src, out, work):
    for n in (1, 3, 4, 5, 10, 14, 15, 17):
        (work / f'ch{n}.txt').write_text(text(src / f'ch{n}.pdf'), encoding='utf-8')
    run('fl', work, out, src)
    run('advisories', 'fl', src, work / 'advisories')
    for path in (work / 'advisories').glob('*.md'):
        (out / path.name).write_bytes(path.read_bytes())
    write(out, 'admission-orders', fl_orders(src))


def louisiana(src, out, work):
    run('la', src, out)
    appendix = text(src / 'order.pdf')
    funds = text(src / 'rule1-15.pdf')
    for filename, raw, start in [('rpc', funds, '(d) Upon receiving'),
                                  ('disciplinary-procedure', appendix, 'e) All motions')]:
        source = flat(raw)
        start_pos = source.index(start)
        provision = source[start_pos:source.lower().index('this rule change', start_pos)]
        local = (out / (filename + '.md')).read_text(encoding='utf-8')
        def normalize(s):
            return re.sub(r'\s+', '', s).replace("'", "’")
        if normalize(provision) not in normalize(local):
            raise ValueError(f'Order differs from {filename}')
    intro = """# Louisiana · two amendments checked December 20, 2026

[Rule 1.15(d) order](https://www.lasc.org/rules/orders/2022/ROPC_RULE1.15%C2%A7%28d%29.pdf), pp. 1–2. The operative paragraph matches the [Board publication](rpc.md) after whitespace and apostrophe normalization. Page 2 gives December 1, 2022. Read (d) on actual knowledge and four specified third-party interests alongside the separate provisions on competing claims and fees. Do not assume every demand establishes an interest.

[Rule XIX, Appendix A, Rule 9(e) order](https://www.lasc.org/rules/orders/2026/Rule_XIX_Appx_A_Rule_9%28e%29.pdf), p. 1. The operative paragraph matches the [discipline reference](disciplinary-procedure.md). Read 9(e) on conference certification separately from service under 9(f) and redaction under 9(g). The order says effective upon signing. The court compilation labels September 30, 2026. The PDF has a blank signature and day. Obtain the signed record for a timing dispute.

The two published PDFs have blank execution lines. These are the published forms of order. Neither is proof of signature. Check later orders and dates independently. Official PDF text below, layout extraction with whitespace normalized."""
    for title, raw in [('Rule 1.15(d)', funds), ('Rule XIX, Appendix A, Rule 9(e)', appendix)]:
        intro += '\n\n## ' + title + '\n\n' + '\n'.join(line.rstrip() for line in raw.strip().splitlines())
    write(out, 'amendment-orders', intro)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('code', choices=INPUTS)
    parser.add_argument('source', type=Path)
    parser.add_argument('references', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    src = args.source.resolve()
    verify(args.code, src)
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        out = work / 'references'
        out.mkdir()
        {'tx': texas, 'fl': florida, 'la': louisiana}[args.code](src, out, work)
        files = {f.name: f.read_bytes() for f in out.glob('*.md')}
        if args.check:
            current = {f.name: f.read_bytes() for f in args.references.glob('*.md')}
            diff = sorted(k for k in files.keys() | current.keys() if files.get(k) != current.get(k))
            if diff:
                raise SystemExit(f'Check differences in {diff}')
        else:
            args.references.mkdir(parents=True, exist_ok=False)
            for name, data in files.items():
                (args.references / name).write_bytes(data)
        print(args.code, len(files), 'references checked' if args.check else 'references staged')


if __name__ == '__main__':
    main()

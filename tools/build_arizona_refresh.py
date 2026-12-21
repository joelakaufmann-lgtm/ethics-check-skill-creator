"""Reproduce the selected Arizona Supreme Court amendments and opinion locators.

Use the PDF filenames and links in the report. Only the reviewed PDFs are
accepted. The historical import is kept distinct from these dated orders.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess

INPUTS = {
    'EO-19-0003': (
        'https://www.azcourts.gov/Portals/0/26/AEA%20Committee/Issued%20Opinions/EO-19-0003%20.pdf?ver=2021-08-02-121822-473',
        '2ad9fd357bc3965ed527fb022d38ce9cf1c2de26b08048348722db2813d9d366'),
    'EO-19-0004': (
        'https://www.azcourts.gov/Portals/0/26/AEA%20Committee/Issued%20Opinions/EO-19-0004-0005-0007.pdf?ver=2021-02-05-115740-613',
        'bc961b2b07b0e5fb1812e67b69452bd1cf04c9542011f875052afb222b95dc52'),
    'EO-19-0006': (
        'https://www.azcourts.gov/Portals/0/26/AEA%20Committee/Issued%20Opinions/EO-19-0006.pdf?ver=2021-02-05-115742-713',
        'e723eb3a138ade9f752926470b290e6f8c9accae886fa3c33613270ad02aa45f'),
    'EO-19-0009': (
        'https://www.azcourts.gov/Portals/0/26/AEA%20Committee/Issued%20Opinions/EO-19-0009.pdf?ver=2021-02-05-115740-983',
        '15b392d8a6b6840d16637309dc4502454ca81ef7934461c553ac1caa1e70c6c3'),
    'EO-19-0010': (
        'https://www.azcourts.gov/Portals/0/26/Revised%20Draft%20EO-19-0010_1-11-8-22%20AH.pdf',
        '85ed6a3f1c272d38362db3f2197b09678627bc68e151154d7e0346405976c62d'),
    'EO-20-0001': (
        'https://www.azcourts.gov/Portals/0/26/AEA%20Committee/Issued%20Opinions/EO-20-0001.pdf?ver=2021-02-05-115741-050',
        '0d9aaa1b7576a97c6557fe1e6127f9fbc6a9bcba7d20109cef30b86191fb6292'),
    'EO-20-0003': (
        'https://www.azcourts.gov/Portals/0/26/AEA%20Committee/Issued%20Opinions/EO-20-0003.pdf?ver=2021-08-30-113057-927',
        '1c543880874c28d43173f5acbd569d314172e6e1e12cebd751215feea4162ad8'),
    'EO-20-0007': (
        'https://www.azcourts.gov/Portals/0/26/AEA%20Committee/Issued%20Opinions/EO-20-0007%20Opinion.pdf?ver=2021-05-19-104606-877',
        '0476ac0b5940116edc016ed29285bc0c83237e3b352d2a6cde9e4f922a99bb15'),
    'EO-20-0008': (
        'https://www.azcourts.gov/Portals/0/26/EO-20-0008%20%20Opinion_1.pdf',
        '3250857253b12af0fc43502269b3e7ea9ff1dc665865916084ef5f013c8d91bb'),
    'EO-20-0010': (
        'https://www.azcourts.gov/Portals/0/26/SC%20PACKET%20FOR%20EO-20-0010%201%205.pdf',
        'a0f21489bb262ca5850b0f5d12daca6d7cc6d4dd332e7eb0caaa00329417c3ac'),
    'R-13-0046': (
        'https://www.azcourts.gov/Portals/0/20/2015Rules/R-13-0046.pdf',
        'e3e4c45977a1ab44675ce53edc466e268280fec3bd65e641203579471a750fc2'),
    'R-18-0006': (
        'https://www.azcourts.gov/Portals/0/20/2018%20Aug%20Rules/R180006.pdf?ver=2018-08-28-153050-903',
        'fa6a15cc0fc943b05e62ac3347ea48f0f3cd0009b6b5db136bef19ee13dfdabb'),
    'R-20-0030': (
        'https://www.azcourts.gov/Portals/0/20/2020%20Rules/Order-R200030.pdf?ver=2020-08-28-132924-057',
        '82908be5f6fd2ee64431b22bd1e06f1fe06b96f161972fefa27874b7a8613770'),
    'R-21-0009': (
        'https://www.azcourts.gov/Portals/0/20/2021%20Rules/R-21-0009%20Rules%20Order.pdf?ver=2021-08-31-105725-170',
        '8ab2a3fb28be9e053665c1a98d742c058035dc390f44c6f5f0c0c7790b754ec9'),
    'R-21-0018': (
        'https://www.azcourts.gov/Portals/0/20/2021%20Rules/R-21-0018%20Final%20Rules%20Order.pdf?ver=2021-08-31-105742-430',
        '48a10d9206c0d803941b5313e5ec9234137cfcc258af89942afa753252e7b460'),
    'R-21-0047': (
        'https://www.azcourts.gov/Portals/0/20/2022%20Rules/R-21-0047%20Final%20Rules%20Order.PDF?ver=BAzBYnjmHgDUfApKGaok0Q%3d%3d',
        '8c94d65e449f9b4e575a1daa817546d9c4befb5c34a66fa463e1c2192e07503c'),
    'R-22-0001': (
        'https://www.azcourts.gov/Portals/0/20/2022%20Rules/R-22-0001%20Final%20Rules%20Order.PDF?ver=6YZUDSRvhcV-4ZOSRfhCQQ%3d%3d',
        'a3e85d9e44f74370b93c9de67c9f93f5a6a8b86665d01423b65beddaa472559e'),
    'R-22-0022': (
        'https://www.azcourts.gov/Portals/0/20/2022%20Rules/R-22-0022%20Final%20Rules%20Order.PDF?ver=81S87oa3GlshHkbicDDzPA%3d%3d',
        '8fb872242a574e3ff77cd70795681d34646de4f075275c0bf9df60e9b4a9da5d'),
    'R-23-0006': (
        'https://www.azcourts.gov/Portals/0/20/2023%20Rules/R-23-0006%20Final%20Rules%20Order.PDF?ver=ngfyu21SSvVoO1nCRz8u4g%3D%3D',
        '07768e241175ada194dc8f1669fc85a3e3c04e5b61def17265d6089967b362cd'),
    'R-23-0018': (
        'https://www.azcourts.gov/Portals/0/20/2023%20Rules/R-23-0018%20Final%20Rules%20Order.PDF?ver=eO9koYXrW0OnEn3J5p7YhQ%3d%3d',
        'd07874fd6931ce6a2cb1a02dc32c3b19eb245b7a76713d50b5a0592dead5615a'),
    'R-23-0056-final': (
        'https://www.azcourts.gov/Portals/0/20/2008-2025%20Rule%20Minutes-Orders/2024%20Rules/R-23-0056%20Final%20Order%20Amending%20Sc%20Rule%2042%20er42.PDF?ver=X3u0wDywMA7pHGSJUaTJnQ%3d%3d',
        'a4b6bb22060df2b6f4b2554c518b2defb2f7e4a945da912725a719cca7e3c855'),
    'R-23-0056': (
        'https://www.azcourts.gov/Portals/0/20/2024%20Rules/R-23-0056%20Final%20Order%20Amending%20ScRule%2042er42.PDF?ver=wyzOwhdxPi3Jgf4gFAh-zA%3D%3D',
        '3f0736cc5085a7bda05f2e53a832a7616d1f9d61635a2afb8a5f4945c140d528'),
    'R-24-0003': (
        'https://www.azcourts.gov/Portals/0/20/2024%20Rules/R-24-0003%20Final%20Rules%20Order%20Amending%20Sc%20Rules%2042%20various%20Ers%20And.PDF?ver=-7icX7747YPAmuPLzCIMpA%3D%3D',
        'faf84f5dc4e601be07fd7900dcceb3a82e2267338135fe4c5aa6a8924f29e8bc'),
    'R-25-0018': (
        'https://www.azcourts.gov/Portals/0/20/2008-2025%20Rule%20Minutes-Orders/2025%20Rules/R-25-0018%20FinalRulesOrder.pdf?ver=V7eqGkH4hJqXNZx9Ievjlw%3d%3d',
        'e95d045a652340a201ebdbf3023680ef09659f64818b3085624bb02546451032'),
    'R-25-0029': (
        'https://www.azcourts.gov/Portals/0/20/2008-2025%20Rule%20Minutes-Orders/2025%20Rules/R-25-0029%20FinalRulesOrder.PDF',
        'd1d74cc0b91d740298d5336cfbea36092b683d0dbdc9c4b4d1b6d47d391fa412'),
    'R-25-0033': (
        'https://www.azcourts.gov/Portals/0/20/2008-2025%20Rule%20Minutes-Orders/2025%20Rules/R-25-0033%20FinalRulesOrder.PDF?ver=zWP4voBVlnRFXl0jraHCRA%3D%3D',
        '0cf8fce59ee88d4c940a89546624aca45f06ddadb75acb513b3cc231f9f319a8'),
    'R200034': (
        'https://www.azcourts.gov/Portals/0/20/2020%20Rules/Order-R200034.pdf?ver=2020-08-28-132928-210',
        '0f671daf6a4ce431fbacdafb7bee9ea568690f9c16168d7f34b47055da3e786e'),
}

# File, year of January 1 effectiveness, subject. Periods refer to the orders
# themselves. Do not infer that a provision survived a subsequent amendment.
ORDERS = {
    'R-13-0046': (2016, 'Screening and imputed conflicts, including ERs 1.10 and 1.11'),
    'R-18-0006': (2019, 'Creation of the Rule 42.1 committee'),
    'R-20-0030': (2021, 'ERs 7.1–7.5, advertising and solicitation'),
    'R200034': (2021, 'R-20-0034, practice structure, ERs 1.0 through 8.3 in Attachment 3 and related rules'),
    'R-21-0009': (2022, 'ER 8.3, assistance programs and reporting'),
    'R-21-0018': (2022, 'Rule 42.1, committee jurisdiction and process'),
    'R-21-0047': (2023, 'Rule 42.1(e), (h), (i) and (k), opinion requests, comment, court review and reconsideration'),
    'R-22-0001': (2023, 'ER 7.1 comment [4] on firm names'),
    'R-22-0022': (2023, 'ER 1.5 comment on dividing fees outside a firm'),
    'R-23-0006': (2024, 'ERs 1.15 and 2.4 and Rule 43, advance funds'),
    'R-23-0018': (2024, 'ER 1.4, private practice insurance notices'),
    'R-23-0056-final': (2025, 'ER 4.2, government contacts, December 3 final order'),
    'R-24-0003': (2025, 'Government lawyers, including the comments to ERs 1.6 and 1.7 and Rule 45'),
    'R-25-0018': (2026, 'ER 8.5 and Rules 60, 64 and 65, discipline across jurisdictions'),
    'R-25-0029': (2026, 'ER 1.16 and ER 3.3 comment [8], inquiry and candor'),
    'R-25-0033': (2026, 'ER 4.2 comment [1], exceptions to the contact restriction'),
}

OPINIONS = {
    'EO-19-0003': 'Social workers and mandatory reporting',
    'EO-19-0004': 'Combined with EO-19-0005 and EO-19-0007, competing claims under ER 1.15(f)',
    'EO-19-0006': 'Financial restrictions when a lawyer departs',
    'EO-19-0009': 'File contents and transition to successor counsel',
    'EO-19-0010': 'Responding to online criticism by a former client. The filename refers to a revised draft. Confirm finality.',
    'EO-20-0001': 'Withdrawal and disclosure to the tribunal',
    'EO-20-0003': 'Lender charges and fee financing',
    'EO-20-0007': 'Former client, false evidence and remedial measures',
    'EO-20-0008': 'Metadata in electronic documents',
    'EO-20-0010': 'Communications with family and friends',
}

# Exact paragraph boundaries on the reviewed page images. A missing unchanged
# paragraph stays marked as such. Adjacent comments are excluded.
SELECTIONS = [
    ('ER 1.4(d) · private practice', 'R-23-0018', 3, '(d) All lawyers', 'insurance during the representation.'),
    ('ER 1.4(d)–(e) · government lawyers', 'R-24-0003', 6, '(d) Unless these', 'ER 4.3 for further guidance.'),
    ('ER 1.7 · current clients', 'R200034', 28, '(a) Except as provided', 'and the other firm.'),
    ('ER 1.15(g) · advance funds', 'R-23-0006', 3, '(g) A lawyer who serves', 'in advance as provided for in this rule.'),
    ('ER 2.4(c) · third-party neutrals', 'R-23-0006', 3, '(c) A lawyer serving', 'with ER 1.15 and Rule 43.'),
    ('Rule 43(a) · trust accounts, opening paragraph', 'R-23-0006', 3, '(a) Duty to Deposit', 'except as follows:'),
    ('ER 1.16(a) · acceptance and withdrawal', 'R-25-0029', 3, '(a) A lawyer shall inquire', 'proposed conduct.'),
    ('ER 4.2(b) · government representatives', 'R-23-0056-final', 4, '(b) A lawyer may communicate', 'same time it is provided to the government representative.'),
    ('ER 8.3 · reporting', 'R-21-0009', 4, '(a) A lawyer who knows', 'applicable to the program or by law.'),
    ('ER 8.5(a) · disciplinary authority', 'R-25-0018', 3, '(a) Disciplinary Authority.', 'another jurisdiction for the same conduct.'),
    ('Rule 42.1(h)–(i) · public comment and court review', 'R-21-0047', 2, '(h) Public Comment Period.', 'reconsider certain issues.'),
    ('Rule 42.1(k) · reconsideration', 'R-21-0047', 3, '(k) Reconsideration.', 'manner as original opinions.'),
]


def read(src, name):
    path = src / (name + '.pdf')
    if sha256(path.read_bytes()).hexdigest() != INPUTS[name][1]:
        raise ValueError(f'Review the new edition of {name} before applying amendment marks')
    out = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True, check=True)
    return [' '.join(p.split()) for p in out.stdout.split('\f') if p.strip()]


def extract(pages, name, page, start, finish):
    body = pages[page - 1]
    if start == '(a) Duty to Deposit':
        # R-23-0006 p. 3 footnote and p. 4 running head.
        body = body.split(' 1 Additions to the text')[0] + ' ' + pages[3].split('Page 4 of 4 ')[1]
    i = body.index(start)
    body = body[i:body.index(finish, i) + len(finish)]
    if name == 'R200034':
        if 'writing., and:' not in body or 'client:;' not in body:
            raise ValueError('Check ER 1.7(b) punctuation')
        body = body.replace('writing., and:', 'writing, and:').replace('client:;', 'client;')
    if name == 'R-21-0009':
        body, marks = re.subn(r'1\.6 or information gained .*?related to the representation of a client\.', '1.6.', body)
        if marks != 1:
            raise ValueError('Check ER 8.3(c) deletion')
    if name == 'R-25-0029':
        if 'represent the client; or (3)' not in body:
            raise ValueError('Check ER 1.16(a)(2) deletion')
        body = body.replace('represent the client; or (3)', 'represent the client; (3)')
    if name == 'R-21-0047':
        changes = {
            2: [('Committee staff The Supreme Court clerk must', 'Committee staff must'),
                ('e- publications', 'e-publications'), ('submit file', 'file'),
                ('opinion to with', 'opinion with'), ('Supreme Court for Supreme Court for review', 'Supreme Court for Supreme Court review')],
            3: [('to Supreme Court clerk the Committee staff', 'to the Committee staff'),
                ('The clerk must then forward copies of the request to all Committee members. ', '')],
        }
        for old, new in changes[page]:
            if body.count(old) != 1:
                raise ValueError('Check Rule 42.1 amendment marks')
            body = body.replace(old, new)
    return re.sub(r' (?=\([a-ei1-4]\) [A-Za-z\[])', '\n\n', body)


def render(src):
    data = {name: read(src, name) for name in INPUTS}
    for name, (year, _) in ORDERS.items():
        if f'effective January 1, {year}' not in ' '.join(data[name][:2]):
            raise ValueError('Check order date ' + name)
    if 'is continued until the December 2024 Rules Agenda' not in ' '.join(data['R-23-0056']):
        raise ValueError('Check intermediate order')
    for name in OPINIONS:
        if name not in data[name][0].replace('–', '-'):
            raise ValueError('Check the publisher file label ' + name)
    if not all(n in data['EO-19-0004'][0] for n in ['EO-19-0005', 'EO-19-0007']):
        raise ValueError('Check combined document')
    rows = ["""# Arizona · selected Supreme Court amendments

These are dated extracts from signed orders. Check the [court’s rules and later orders](https://www.azcourts.gov/rules) for the applicable edition. The [historical selection](rpc.md) has a different provenance. A marker such as [No change] leaves a gap that requires the prior text.

## Applying the orders

- **ER 1.4 numbering.** R-23-0018 and R-24-0003 both print a paragraph (d), on different subjects. The extracts preserve both as issued. Identify whether the question concerns private insurance or government representation. Confirm the current paragraph numbers and whether either order was corrected.
- **Confidentiality and current clients.** Read ER 1.7(a), (b) and (c) separately. For government matters, compare R-24-0003, pp. 7–9. It marks ER 1.6(a)–(e) and ER 1.7(a)–(c) unchanged while addressing comments. Obtain the full confidentiality rule separately.
- **Trust funds.** The imported ER 1.15 ends at (f). For advance funds paid to a neutral or expert, check (g), ER 2.4(c) and Rule 43. Obtain all the unchanged exceptions in Rule 43(a)(1)–(4) before analyzing an account.
- **Candor and evidence.** R-25-0029 prints ER 3.3(a)–(d) unchanged. Read comment [8] on pages 4–5 for the inquiry concerning potentially altered or generated evidence. Examine the basis for suspicion, intent to deceive, reliability of available verification methods and what the lawyer knows after inquiry. Evaluate ER 1.16 separately.
- **Government contacts.** Use the December 3, 2024 final order under R-23-0056. The other order with that number sought further comment. Compare the later R-25-0033, which changes comment [1] and marks (a)–(b) unchanged.

## Selected operative text
"""]
    for title, name, page, first, last in SELECTIONS:
        label = 'R-20-0034' if name == 'R200034' else name.removesuffix('-final')
        at = 'pp. 3–4' if title.startswith('Rule 43') else f'p. {page}'
        rows.extend([f'### {title}', '',
                     f'[{label}, {at}]({INPUTS[name][0]}#page={page}) · effective January 1, {ORDERS[name][0]}', '',
                     extract(data[name], name, page, first, last), ''])
    rows.extend(['## Order inventory', '', '| Court PDF | Effective | Scope | SHA-256 |', '|---|---|---|---|'])
    def row(name, date, scope):
        url, sha = INPUTS[name]
        return f'| [{name}.pdf]({url}) | {date} | {scope} | `{sha}` |'
    for name, (year, topic) in ORDERS.items():
        rows.append(row(name, f'Jan 1, {year}', topic))
    rows.extend([row('R-23-0056', 'Comment only', 'Continued proceedings before the final order'), '',
                 '## Ethics Advisory Committee file checks', '',
                 'December 20, 2026. The ten [listed documents](opinion-locators.md) opened and the first pages matched the file identifiers. These are issue locators only. Check finality, court review under Rule 42.1(i), later developments and withdrawal before relying. The State Bar inventory is separate.', '',
                 '| Court PDF | PDF pages | Topic | SHA-256 |', '|---|---|---|---|'])
    rows.extend(row(name, str(len(data[name])), topic) for name, topic in OPINIONS.items())
    return '\n'.join(rows) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('references', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    dest = args.references / 'conduct-orders.md'
    data = render(args.source).encode()
    if args.check:
        if dest.read_bytes() != data:
            raise SystemExit('Arizona orders differ')
    else:
        dest.write_bytes(data)
    print(dest, sha256(data).hexdigest())


if __name__ == '__main__':
    main()

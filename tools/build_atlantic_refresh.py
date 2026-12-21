"""Offline regional refresh. See each state's BUILD-NOTES.md for private input names.
Run python3 -I tools/build_atlantic_refresh.py ny|nj|ct INPUTS NEW_STAGING or
add --check to compare against an existing references directory. Poppler required.
"""
from hashlib import sha256
from html import unescape
from pathlib import Path
import argparse
import re
import subprocess
import sys
import tempfile

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import build_advisories
import build_east33
import build_nj_east33
import build_ny_history


def checked(src, name, expected):
    path = src / name
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f'{name} changed. Review text, dates and extraction before accepting it.')
    return path


def pdf(path, mode='-layout'):
    return subprocess.check_output(['pdftotext', mode, path, '-'], encoding='utf-8')


def compact(text):
    return ' '.join(text.split())


# Preserve the library's title case while checking every heading against the publication.
NY_TITLES = {
    "1.0": "Terminology",
    "1.1": "Competence",
    "1.2": "Scope of Representation and Allocation of Authority Between Client and Lawyer",
    "1.3": "Diligence",
    "1.4": "Communication",
    "1.5": "Fees and Division of Fees",
    "1.6": "Confidentiality of Information",
    "1.7": "Conflict of Interest: Current Clients",
    "1.8": "Current Clients: Specific Conflict of Interest Rules",
    "1.9": "Duties to Former Clients",
    "1.10": "Imputation of Conflicts of Interest",
    "1.11": "Special Conflicts of Interest for Former and Current Government Officers and Employees",
    "1.12": "Specific Conflicts of Interest for Former Judges, Arbitrators, Mediators or Other Third-Party Neutrals",
    "1.13": "Organization as Client",
    "1.14": "Client With Diminished Capacity",
    "1.15": "Preserving Identity of Funds and Property of Others; Fiduciary Responsibility; Commingling and Misappropriation of Client Funds or Property; Maintenance of Bank Accounts; Record Keeping; Examination of Records",
    "1.16": "Declining, Modifying or Terminating an Engagement",
    "1.17": "Sale of Law Practice",
    "1.18": "Duties to Prospective Clients",
    "2.1": "Advisor",
    "2.2": "[Reserved]",
    "2.3": "Evaluation for Use by Third Persons",
    "2.4": "Lawyer Serving as Third-Party Neutral",
    "3.1": "Non-Meritorious Claims and Contentions",
    "3.2": "Delay of Litigation",
    "3.3": "Conduct Before a Tribunal",
    "3.4": "Fairness to Opposing Party and Counsel",
    "3.5": "Maintaining and Preserving the Impartiality of Tribunals and Jurors",
    "3.6": "Trial Publicity",
    "3.7": "Lawyer as Witness",
    "3.8": "Special Responsibilities of Prosecutors and Other Government Lawyers",
    "3.9": "Advocate in Non-Adjudicative Matters",
    "4.1": "Truthfulness in Statements to Others",
    "4.2": "Communication with Person Represented by Counsel",
    "4.3": "Communicating with Unrepresented Persons",
    "4.4": "Respect for Rights of Third Persons",
    "4.5": "Communication After Incidents Involving Personal Injury or Wrongful Death",
    "5.1": "Responsibilities of Law Firms, Partners, Managers and Supervisory Lawyers",
    "5.2": "Responsibilities of a Subordinate Lawyer",
    "5.3": "Lawyer’s Responsibility for Conduct of Nonlawyers",
    "5.4": "Professional Independence of a Lawyer",
    "5.5": "Unauthorized Practice of Law",
    "5.6": "Restrictions On Right To Practice",
    "5.7": "Responsibilities Regarding Nonlegal Services",
    "5.8": "Contractual Relationships Between Lawyers and Nonlegal Professionals",
    "6.1": "Voluntary Pro Bono Service",
    "6.2": "[Reserved.]",
    "6.3": "Membership in a Legal Services Organization",
    "6.4": "Law Reform Activities Affecting Client Interests",
    "6.5": "Participation in Limited Pro Bono Legal Services Programs",
    "7.1": "Communications Concerning a Lawyer’s Services",
    "7.2": "Payment for Referrals",
    "7.3": "Solicitation of Clients",
    "7.4": "[Reserved]",
    "7.5": "Professional Notices, Letterheads and Names",
    "8.1": "Candor in the Bar Admission Process",
    "8.2": "Judicial Officers and Candidates",
    "8.3": "Reporting Professional Misconduct",
    "8.4": "Misconduct",
    "8.5": "Disciplinary Authority and Choice of Law"
}

NY_INTRO = '# New York Rules of Professional Conduct · 22 NYCRR Part 1200\n\n**Edition warning.** The [July 1, 2026 edition](https://nysba.org/wp-content/uploads/2026/09/NYSBA-NY-Rules-of-Professional-Conduct-as-amended-through-July-1-2026-1.pdf) replaces the June 1, 2026 copy whose internal heading said November 10, 2025. The old copy omitted the June 1 changes to Rule 8.4(g)(2) on pregnancy outcomes and reproductive healthcare and autonomy and predated the [July 1 amendment to Rule 1.16](https://www.nycourts.gov/LegacyPDFS/RULES/jointappellate/Signed%20Letter%20to%20DOS-Joint%20Order%206.1.26.pdf). Both changes are included here. Rule 7.4 is reserved. Verify the conduct date and [court amendments](https://www.nycourts.gov/rules/amendments-joint-rules-departments-appellate-division) before relying on this edition.\n\nThe four Appellate Divisions adopted these joint rules effective April 1, 2009. The PDF title page and printed page 1 give that date. The [NYSBA Professional Standards page](https://nysba.org/attorney-resources/professional-standards/) lists April 1, 2026 instead. Use the court orders to verify effective dates. Consult the association separately for the Preamble, Scope and Comments.\n\nThis is an unofficial rules-only extraction from the July PDF, with normalized spacing, hyphenation and headings. It contains 57 rules and three reserved entries. Check quotations against the applicable official text. The [January 2017 compilation](rpc-official-2017.md) provides a historical comparison only.'


def ny_conduct(src):
    path = checked(src, 'ny-july.pdf', '4b6111200182529e69c14652b6a33e6f5b74b9d42f8e16f8389ee516852a3b0b')
    pages = pdf(path, '-raw').split('\f')[9:259]
    text = '\n'.join('\n'.join(page.splitlines()[2:]) for page in pages)
    blocks = re.split(r'^RULE (\d\.\d+)\n', text, flags=re.M)
    if blocks[1::2] != list(NY_TITLES):
        raise ValueError('Reconcile NY rule identifiers')
    entries = [NY_INTRO]
    for number, block in zip(blocks[1::2], blocks[2::2], strict=True):
        lines = block.partition('\nComment\n')[0].strip().splitlines()
        head = []
        while lines and lines[0].isupper():
            head.append(lines.pop(0))
        title = NY_TITLES[number]
        if re.sub(r'[.\s-]', '', ''.join(head).lower()) != re.sub(r'[.\s-]', '', title.lower()):
            raise ValueError('Check title ' + number)
        body = '\n'.join(lines)
        if (not body) != (number in ('2.2', '6.2', '7.4')) or 'Comment' in body:
            raise ValueError('Check body ' + number)
        body = body.replace('client-\nlawyer', 'client-lawyer').replace('not-\nfor-profit', 'not-for-profit')
        body = re.sub(r'\n(?=\([a-z0-9]+\) |[a-z]\. |Conduct that a reasonable person)', '\n\n', body.replace('-\n', ''))
        body = re.sub(r'(?<!\n)\n(?!\n)', ' ', body)
        entries.append(f'## Rule {number} - {title}' + ('\n\n' + body if body else ''))
    return '\n\n'.join(entries)


def ny_funds(src):
    iola = pdf(checked(src, 'ny175.pdf', 'e617aba3851aae2993bfc331cc163a2e10aee83dd80680473e33a0ec6060b945'))
    report = pdf(checked(src, 'ny176.pdf', '0143267d3efbcdfea1fade0890b1098bd6e1f87937dbba1baa7c4473c1976c5b'))
    # The trustees' running footer and the publisher's citation line are outside the adopted text.
    iola = re.sub(r'^21 NYCRR Part 7000 – Trustees’ Regulations and Procedures +\d+$', '', iola, flags=re.M)
    sections = re.split(r'(?m)^Section 7000\.(\d+) ', iola)
    expected = [str(i) for i in range(1, 23)]
    if sections[1::2] != expected or re.findall(r'^7000\.(\d+) ', sections[0], re.M) != expected:
        raise ValueError('Reconcile Part 7000 with contents')
    parts = ['''# New York · IOLA and bank reporting

The [IOLA Fund](https://www.iola.org/about-iola/iola-laws) lists both publications. Retrieved December 20, 2026. Spacing and page breaks are normalized. Consult the original before quoting. Verify the edition and all later amendments.

For deposits read [Rule 1.15](rpc.md) with [Judiciary Law § 497](judiciary-law.md). Distinguish client property, qualified funds, and bank eligibility. In Part 7000 compare §§ 7000.2, .8, .9, .10 and .11. Verify current rates and eligible institutions directly. In § 1300.1 distinguish bank reporting in (c)–(e), the Fund’s processing in (f)–(g), and lawyer notice in (h). The source retains brackets in (c). Check [the promulgating order](https://www.nycourts.gov/courts/ad2/pdf/20210407JointAppellateOrder-AmendmentstoPart1200%28Rule1.15%29Part1300.pdf) for the operative wording, especially if the bank honored the instrument.

## [21 NYCRR Part 7000](https://www.iola.org/all-documents/laws/175-trustees-regulations-1)

IOLA trustees’ regulations and procedures. This copy has no verified consolidation date and uses some former Code terminology. The contents list uses a singular heading for .10. The body uses the plural.''']
    for n, body in zip(sections[1::2], sections[2::2], strict=True):
        title, _, content = body.partition('\n')
        paragraphs = re.split(r'\n\s*(?=\([a-z0-9]+\) )', content.strip())
        parts.append(f'### Section 7000.{n} {title.strip()}')
        parts.extend(compact(p) for p in paragraphs)
    parts.append('''## [22 NYCRR § 1300.1](https://www.iola.org/all-documents/laws/176-dishonored-check-and-overdraft-rule-22-n-y-c-r-r-part-1300-amended-2021)

Dishonored check and overdraft reports. The publication identifies May 12, 2021 as the Register cutoff. Verify later changes and addresses.''')
    report = report[report.index('(a)    Special bank'):report.index('Cite as (Casemaker)')]
    if re.findall(r'^\(([a-h])\)', report, re.M) != list('abcdefgh'):
        raise ValueError('Check § 1300.1')
    parts.extend(compact(s) for s in re.split(r'\n(?=\([a-h]\))', report))
    return '\n\n'.join(parts)


def ct_examiners(src):
    html = checked(src, 'cb.html', 'dd8edeec5f27b624fd935cd42ca24f9d4c36d829c96867fb9093822414876b2d').read_text(encoding='utf-8')
    august = pdf(checked(src, 'ct-amend.pdf', '0708424773e9b6b91760a23a1b8d369b7eadbce393bfe6eaadf93c53c4183b93'))
    march = pdf(checked(src, 'ct-changes.pdf', 'd86bb5d100b9ed3c5d46e5f2f81b57b775b4d881b9272ef3ee8caa3350096f65'))
    june = pdf(checked(src, 'pblj_8752.pdf', 'abedee45c50bb9eaad291714b52af240a6feae9b999a10a439e4666b042a7a00'))
    for marker, doc in [('August 17, 2026', august), ('March 1, 2027', march), ('January 1, 2027', june)]:
        if marker not in compact(doc):
            raise ValueError('Check amendment ' + marker)
    source = html[html.index('ARTICLE I - Organization'):html.index('<!-- FOOTER -->')]
    body = unescape(re.sub(r'<[^>]+>', '', re.sub(r'<(?:/p|h4|/h4|/button|br)[^>]*>', '\n', source)))
    lines = [compact(s) for s in body.splitlines() if s.strip()]
    if len([s for s in lines if re.match(r'Art\.? [IVX]+(?:\(A\))?-\d', s)]) != 69:
        raise ValueError('Check bar examination article count')
    result = ['''# Connecticut · Bar Examining Committee regulations

[Committee publication](https://ctbaradmissions.jud.ct.gov/regulations) retrieved December 20, 2026. Read with the [Practice Book admissions rules](admission-discipline.md). This is the displayed text of the eleven article panels, including V and V(A). Whitespace and headings normalized. Verify the version governing the application. For candor and fitness start at Article VI, particularly VI-2 through VI-5 and the independent candor provision in VI-8.

## Changes to check

- [Article II-3](https://ctbaradmissions.jud.ct.gov/Art.II-3_4.2026) on foreign legal education was adopted April 24 and published May 19, effective August 17, 2026. Check the redline if the qualifying event predates the change.
- [Articles V and V(A)](https://ctbaradmissions.jud.ct.gov/Notice_12.2026) were addressed on October 9 and published December 1, 2026. Keep the March 1, 2027 changes separate. Read the redline visually before applying insertions or deletions. Article V(A) also has its own July 2026 transition.
- The [June 23, 2026 Practice Book notice](https://www.jud.ct.gov/legalresources/Docs/LJDocs/Misc/2026/26/pblj_8752.pdf) is a separate publication. Check §§ 2-36, 2-38 and 2-47 together for review, appeal and presentment from January 1, 2027. The [discipline file](disciplinary-procedure.md) remains a 2026 edition.''']
    result.extend(('## ' if s.startswith('ARTICLE ') else '### ' if s.startswith(('Art. ', 'Art IX')) else '') + s for s in lines)
    return '\n\n'.join(result)


def nj_other_comparisons(src, rpc):
    """Compare only the portions quoted in the two library publications."""
    pro_se = compact(pdf(checked(src, 'nj746.pdf', 'dbede8320e27b1afbafaa62fbbaca7b62e797f3a47ad87196690904d1be9d6dd')))
    public = compact(pdf(checked(src, 'nj749.pdf', '2d9b937d2420d452a72770d4c9860c8e456c8204931bb03871072118abe5cffc')))
    contact = pro_se[pro_se.index('In representing a client,'):pro_se.index('[RPC 4.2 (emphasis')].strip()
    start, end = contact.split(' . . . ')
    rule = rpc.split('## RPC 4.2\n')[1].split('## RPC 4.3\n')[0]
    if start not in rule or end not in rule or 'litigation control group' not in rule:
        raise ValueError('Check the ellipsis in ACPE 746')
    for quote, label in [('there is a significant risk that the representation', '(2)'),
                         ('A lawyer employed by a public entity', '(l)')]:
        snippet = public[public.index('“' + quote) + 1:].split('”')[0]
        if label + ' ' + snippet.replace('’', "'") not in rpc.replace('’', "'"):
            raise ValueError('Check public-client rule against ACPE 749')
    if 'RPC 1.8(k) provides:' not in public or 'former paragraphs (k) and (l) renumbered' not in rpc:
        raise ValueError('Check paragraph numbering and effective dates')


def nj_funds(src, rpc):
    nj_other_comparisons(src, rpc)
    text = pdf(checked(src, 'nj747.pdf', 'd4c0d4f1ae7af88b525d9740c9b58895cc2200cf63d0f7c976036240a46de57a'))
    captured = rpc.split('## RPC 1.15\n')[1]
    quote = text[text.index('(b) Upon receiving'):text.index('The Rule does not provide')]
    if compact(quote) != compact(captured[captured.index('(b) Upon receiving'):captured.index('(d) A lawyer')]):
        raise ValueError('Check RPC 1.15(b)–(c) against ACPE 747')
    intro = '''# New Jersey · ACPE 747 and 748 · Client funds

## ACPE 747 · Disputed funds

[State Library PDF](https://dspace.njstatelib.org/server/api/core/bitstreams/44da9c08-f5e9-4842-bd44-eeb85aced2a4/content) · September 17, 2024 · retrieved December 20, 2026. Original text with page boundaries, spacing normalized and seal omitted. Check the [other ACPE opinions](opinions-index.md) separately. Verify subsequent treatment, current court rules and the agreement before relying on the opinion.

Page 2 quotes [RPC 1.15(b)–(c)](rpc.md). Distinguish notice and delivery from the obligation to segregate a disputed amount. Check the nature of the claim, efforts to resolve it, authority over the money and the governing documents. For a possible deposit in court obtain current Rule 4:57. The committee’s discussion of clearly frivolous disputes on pages 3–4 is narrow. Elapsed time alone does not resolve entitlement.'''
    liens = pdf(checked(src, 'nj748.pdf', '5f0f637af83094bc3d46c8df976cf57cdbcdf767c90f563a2c502af2df305de5'))
    second = '''## ACPE 748 · Liens

[State Library PDF](https://dspace.njstatelib.org/server/api/core/bitstreams/c8df04ee-ee6a-45be-a3ff-ee348c9c628b/content) · September 17, 2024 · retrieved December 20, 2026. Same normalization. Distinguish notice of a lien from entitlement to payment. Check the source of the legal obligation, client instructions, any undertaking, advice about liability and later authority.'''
    result = []
    for number, doc, count, lead in [(747, text, 4, intro), (748, liens, 6, second)]:
        pages = doc.rstrip('\f').split('\f')
        if len(pages) != count or f'OPINION {number}' not in doc:
            raise ValueError(f'Check ACPE {number}')
        result.append(lead)
        for i, page in enumerate(pages, 1):
            page = re.sub(r'\n +' + str(i) + r'\s*\Z', '', page)
            result.append(f'### ACPE {number} · PDF page {i}\n\n' + compact(page))
    return '\n\n'.join(result)


def build(code, src, tmp):
    base = tmp / 'base'
    if code == 'ny':
        build_ny_history.build(src, base)
        extras = {'rpc': ny_conduct(src), 'client-funds': ny_funds(src)}
    else:
        base.mkdir()
        if code == 'ct':
            checked(src, 'PB.pdf', 'bb406ab49314de7f6b49f5de43e1b2e354465bb70ce52ecc37412ec058db69d6')
        subprocess.run([sys.executable, '-I', TOOLS / f'build_{code}.py', src, base], check=True)
        if code == 'ct':
            build_east33.build('ct', src, tmp / 'supplements')
            extras = {'bar-examiners': ct_examiners(src)}
        else:
            build_nj_east33.build(src, tmp / 'supplements')
            extras = build_advisories.review(src, 'nj')
            extras['acpe-747'] = nj_funds(src, (base / 'rpc.md').read_text(encoding='utf-8'))
    files = {p.name: p.read_bytes() for p in tmp.glob('*/*.md')}
    files.update({k + '.md': (s.rstrip() + '\n').encode() for k, s in extras.items()})
    return files


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('code', choices=['ny', 'ct', 'nj'])
    cli.add_argument('source', type=Path)
    cli.add_argument('destination', type=Path)
    cli.add_argument('--check', action='store_true')
    args = cli.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        files = build(args.code, args.source.resolve(), Path(temp))
    if not args.check:
        args.destination.mkdir(parents=True, exist_ok=False)
    for name, content in sorted(files.items()):
        path = args.destination / name
        if args.check:
            if path.read_bytes() != content:
                raise SystemExit(f'Review changes in {path}')
        else:
            path.write_bytes(content)
        print(name, sha256(content).hexdigest())


if __name__ == '__main__':
    main()

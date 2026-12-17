"""Rebuild the December 16, 2026 CA, GA and VA court material from pinned public files.
Run python3 -I tools/build_court_updates.py ca|ga|va SOURCE NEW_REFERENCES
Combine only the returned files with the other reviewed references for that skill.
"""
from pathlib import Path
from hashlib import sha256
import re
import subprocess
import sys

# Original public URLs and SHA-256, before extraction.
SOURCES = {'caadm': ('https://www.calbar.ca.gov/sites/default/files/portals/0/documents/rules/Rules_Title4_Div1-Adm-Prac-Law.pdf',
           '03fc150e52163629db42f3fb4de151d4aa2d45f66ed093abe2e40fef4c7ab587'),
 'cabaract': ('https://www.calbar.ca.gov/sites/default/files/portals/0/documents/rules/State_Bar_Act.pdf',
              'da7f4a8b5e7d0c97f75560669012fdc993195f04963b0836e0df60840f83708c'),
 'cacle': ('https://www.calbar.ca.gov/sites/default/files/2025-09/Rules_Title2_Div4-MCLE.pdf',
           '99baa4e216513f6134e2a5bf04c7b48705a9b1a1fe5ee1e86204c598150a5a67'),
 'cacli': ('https://www.calbar.ca.gov/sites/default/files/portals/0/documents/rules/Rules_Title2_Div.1.5-CTAPP.pdf',
           '07e84214397973ee75163ecde174feae318d81b4d0059c9b02b9082bbc098b68'),
 'caproc': ('https://www.calbar.ca.gov/sites/default/files/media/9c/9cd220c0-015b-49a1-919e-1230343fcbb2.pdf',
            '9d98a5d42a37fb545a37035cf24f47ccf998dbd4bb6fda98e678aebdbb617ccc'),
 'carpc': ('https://www.calbar.ca.gov/sites/default/files/portals/0/documents/rules/Rules-of-Professional-Conduct.pdf',
           '6b604db5c547b4ef4e0c6ba6365a2a123d4bbfcb951c63bd10ff1458b5f16ba6'),
 'castatus': ('https://www.calbar.ca.gov/sites/default/files/portals/0/documents/rules/Rules_Title2_Div3-Licensee-Status.pdf',
              '9633540e7fd7588cfb84676e25c5f715d95e017eddc19a8acf7f9a11508122a3'),
 'catrust': ('https://www.calbar.ca.gov/sites/default/files/portals/0/documents/rules/Rules_Title2_Div5-Trust-Accts.pdf',
             'c2e473c237f9ce3b8399a011b96407ed0e073ca7a611ba303851b23d0a979208'),
 'gaadm': ('https://www.gabaradmissions.org/getpdfform.action?id=200',
           'e2fe08ab84664a457713714587aeaaa19d4bb4be188dd0bba6e74f41a281d508'),
 'varules': ('https://www.vacourts.gov/static/courts/scv/rulesofcourt.pdf',
             '15a5095aba5043b863d2c7fb26f24c2556cad4908054874c0dff4f770af53a0f')}
# From the court's amendments page in publication order. Preserve successive
# orders with the same opinion number and distinguish approvals from texts.
VA_ORDERS = [('1901',
  'November 24, 2025',
  'Generative AI and fees',
  'va-leo_1901.pdf',
  'e27260173290cb3172e0094a8e74fe6197a49f6d8469b7e38ba97eec655587a4'),
 ('1900',
  'January 4, 2024',
  'Death of a client',
  'va-leo_1900.pdf',
  '1473b7b0ccad522b3955b8ec574b4038d9ad3bc21ac63257dfb27bde629fe8f6'),
 ('1893',
  'April 12, 2023',
  'Parent as next friend',
  'va-leo_1893.pdf',
  '05a77402719f7f316188223a6781076fed5a45c2456f7b40e1b14c678f95bab0'),
 ('1899',
  'January 6, 2023',
  'Flat-fee conversion clause',
  'va-leo_1899.pdf',
  'fec447c129bce5a648dc57c62d21c609751954b64cac1d2efae790de1b83f453'),
 ('1897',
  'September 19, 2022',
  'Reply all and represented parties',
  'va-leo_1897.pdf',
  '0cad90d937f55535d5126fb4d2a5b5a518386bdc037abbbc7cdb2795ac0ef458'),
 ('1898',
  'September 19, 2022',
  'Cryptocurrency advances',
  'va-leo_1898.pdf',
  '1f09fccb6f9a4e80d1b1fe66e50b0ecf6232c883f38cdb3975ef6fa8cc0b7fdc'),
 ('1894',
  'April 20, 2022',
  'Multiple infant claimants',
  'va-leo_1894.pdf',
  '8075dc1c7be7eab593b66ccc04236871b613b4990aa85fb6b54878896cb91540'),
 ('1896',
  'January 11, 2022',
  'Remote practice',
  'va-leo_1896.pdf',
  '1d62eb722ebce236e54fc5d6238d1deb0e57626f60d2d8bbdd3cb712002db5f2'),
 ('1878',
  'May 17, 2021',
  'Predecessor fees',
  'va-leo_1878.pdf',
  'a0ca711332344c0940ad3488978a87c0aed3f6b738edd1bfb4b32b2df3a7b558'),
 ('1850',
  'January 12, 2021',
  'Outsourcing',
  'va-leo_1850.pdf',
  '009768367e6b4cbe3721e48d05082f35abd4db2fc97854c4dc37ac10ce499686'),
 ('1890',
  'January 6, 2021',
  'Represented persons, revised approval and Rule 4.2 Comment 7',
  'va-part_six_sect_ii_rule_4_2_cmt_7_and_leo_1890.pdf',
  '99536d9f5952a3afbe0e1410d5507dab4c46fd186ebb37e0765cf4a89139ee7a'),
 ('1890',
  'April 7, 2020',
  'Vacatur of January order only',
  'va-leo_1890_vacate.pdf',
  '6fd1acbb06590a81b0bc616e6f9ddf366f17bd3a69376185e47fbcfa31ff6e52'),
 ('1891',
  'January 9, 2020',
  'Government officials',
  'va-leo_1891.pdf',
  'feee0fdaf07eb4c6e4247d1abf5584a1681fb7be91825e36c8da3df8ebb6e778'),
 ('1750',
  'October 2, 2019',
  'Advertising amendment only',
  'va-2019_1002_leo_1750.pdf',
  '4881c8a12554cae60bc3415fe3088844c590953b453c7909de6e1544e896007b'),
 ('1872',
  'October 2, 2019',
  'Virtual offices amendment',
  'va-2019_1002_leo_1872.pdf',
  '4fc6f08704726c2227257ab5376985b8b38cb82859b88319e484a96ff0a1f0f6'),
 ('1885',
  'November 8, 2018',
  'Advertising, read with later amendment',
  'va-2018_1108_leo_1885.pdf',
  'dfd9231fab71ea06f59fe963f8397295a617d1bbcc372f49913de032ae4c6e89'),
 ('1889',
  'November 8, 2018',
  'Online matching service',
  'va-2018_1108_leo_1889.pdf',
  '3aa193a474cb97f8f7268da8ec2b38044d889cc76fdb65ee9df0dbaa87192453'),
 ('1750',
  'April 20, 2018',
  'Parental rights appeal',
  'va-2018_0420_leo_1750.pdf',
  '8272b42e902912278e07e17feeebffed53a14a23b50a2a351c0de8c0731e0f71'),
 ('1887',
  'August 30, 2017',
  'Impairment outside supervision',
  'va-2017_0830_leo_1887.pdf',
  '0caa76cc28dafda3cafd93f325cfc13029c4e31e40bd16c0184f3fcd2c61277d'),
 ('1886',
  'December 15, 2016',
  'Supervisory duties and impairment',
  'va-2016_1215_leo_1886.pdf',
  'b951310cf6357d9376604583b91a7d122d6a443111dc828da3493fa6468413cb'),
 ('1329, 1438, 1584, 1606, 1742, 1792, 1856, 1869',
  'November 2, 2016',
  'Group approval only, no opinion texts',
  'va-2016_11_02_leo_1329_1438_1584_1606_1742_1792_1856_1869.pdf',
  '3a4cc9c7da4f26a84607848e3247c33d9681487346f7b0fc04d807c341e1b57b'),
 ('1884',
  'September 30, 2016',
  'Legislator conflicts, scanned order only',
  'va-2016_0930_leo_1884.pdf',
  '5300e7254f1f19bef51b67d8a2ec82bf94528a6f75fdab5e92db6b78916f3bc4'),
 ('1765',
  'February 6, 2004',
  'Intelligence agency work',
  'va-legal_ethics_opinion_no_1765_020304.pdf',
  'c926b4e9b4f41b50dc48dee35fd4fecdef20440014b01c761f2555479d2415ab')]

def pdf(path, digest, *options):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Changed edition, review before extraction: {path.name}')
    raw = subprocess.check_output(['pdftotext', '-layout', *options, str(path), '-'], encoding='utf-8')
    if '\ufffd' in raw:
        raise ValueError(f'Unmapped characters in {path.name}')
    return raw.removesuffix('\f').split('\f')


def pages_text(pages, first=1):
    parts = []
    for i, page in enumerate(pages, first):
        lines = [re.sub(r'[ \t]+', ' ', line.strip()) for line in page.strip().splitlines()]
        parts.append(f'**PDF page {i}**\n\n' + '\n'.join(lines))
    return '\n\n'.join(parts)


def volume(src, key, title, start=1, end=None, split=False):
    url, checksum = SOURCES[key]
    path = src / (key + '.pdf')
    if split:
        # Letter size, 72 points/inch. The x=306 gutter is clear throughout
        # the 2026 body pages. Running titles and footers are outside y=53–733.
        sides = [pdf(path, checksum, '-f', str(start), '-x', str(x), '-y', '53',
                     '-W', '306', '-H', '680') for x in (0, 306)]
        if len(sides[0]) != len(sides[1]):
            raise ValueError('Page pairing failed')
        pages = [a.strip() + '\n\n' + b.strip() for a,b in zip(*sides)]
        # Check all body characters against the full-width extraction on
        # each page, allowing only changes in order and whitespace.
        full = pdf(path, checksum, '-f', str(start), '-x', '0', '-y', '53', '-W', '612', '-H', '680')
        for i,(whole, pair) in enumerate(zip(full, pages, strict=True), start):
            if sorted(''.join(whole.split())) != sorted(''.join(pair.split())):
                raise ValueError(f'{key}: review columns on PDF page {i}')
    else:
        pages = pdf(path, checksum)[start-1:end]
    return (f'## {title}\n\n[Official PDF]({url}) · PDF pages {start}–{start+len(pages)-1}'
            f' · retrieved December 16, 2026 · original SHA-256 `{checksum}`\n\n'
            + pages_text(pages, start))


def california(src):
    common = ('The State Bar of California · December 16, 2026 research snapshot. '
              'Check the original pages, amendments, operative dates and transitions separately. '
              'Page labels use the PDF count. Layout, indentation and tables are approximate. '
              'The original controls.\n\n')
    rpc = volume(src, 'carpc', '2026 Rules of Professional Conduct', 12, split=True)
    # Rule 1.15(b)(1) splits this word across two lines in the PDF.
    rpc = rpc.replace('terminate\nd or the services', 'terminated or the services')
    chart = volume(src, 'carpc', 'Publisher contents and cross-reference charts', 2, 10)
    act = volume(src, 'cabaract', 'State Bar Act · 2026 annual publication', 15, split=True)
    adm = [volume(src, k, name) for k,name in (
        ('caadm','Title 4, Division 1 · Admission to practice'),
        ('cacli','Title 2, Division 1.5 · Client Trust Account Protection Program'),
        ('catrust','Title 2, Division 5 · Trust accounts'),
        ('castatus','Title 2, Division 3 · License status'),
        ('cacle','Title 2, Division 4 · Continuing legal education'))]
    proc = volume(src, 'caproc', 'Rules of Procedure · November 1, 2026')
    return {
        'rpc': '# California · Rules of Professional Conduct\n\n' + common +
               'Read each body page down the left column, then the right. The publisher uses an asterisk for terms defined in Rule 1.0.1. See the charts at the end for former numbering. Confirm table alignment against the PDF.\n\n' + rpc + '\n\n' + chart,
        'state-bar-act': '# California · Business and Professions Code\n\n' + common +
               'Two-column text is in reading order. Contents pages omitted. Distinguish statutory language from amendment and publisher notes. Verify current statutes at the [Legislature](https://leginfo.legislature.ca.gov/).\n\n' + act,
        'admission-discipline': '# California · Admission, license status and client funds\n\n' + common +
               'Selected divisions. Also check [Title 9](rules-of-court-title-9.md), the [State Bar Act](state-bar-act.md), [disciplinary procedure](disciplinary-procedure.md) and [the other State Bar rules](https://www.calbar.ca.gov/legal-professionals/rules/rules-state-bar). Verify forms and fees separately.\n\n' + '\n\n'.join(adm),
        'disciplinary-procedure': '# California · State Bar procedure\n\n' + common +
               'Use the contents for the relevant type of proceeding and the sanctions standards. Read [Title 9](rules-of-court-title-9.md) separately for Supreme Court involvement. Verify later [Title 5 rules](https://www.calbar.ca.gov/legal-professionals/rules/rules-state-bar/title-5-discipline) and local practice requirements.\n\n' + proc,
    }


def virginia(src):
    intro = ('[Supreme Court of Virginia amendment register](https://www.vacourts.gov/courts/scv/amend) '
             '· December 16, 2026. This is the set of 23 orders identified by LEO or legal ethics opinion '
             'PDF filenames in that register. It covers only part of the Virginia State Bar’s series. '
             'The lookup labels below describe subjects and order events. Check the signed order, later '
             'action and applicable conduct rules before reliance. An order amending one passage may '
             'omit the rest of the opinion.\n\n')
    index = ['# Virginia · Legal Ethics Opinion orders\n\n' + intro +
             '**Two changes to check.** The April 2020 order vacated the January 2020 approval of 1890. '
             'Read the separate January 2021 order approving a modified version with the Rule 4.2 comment. '
             'Read the advertising opinion 1750 with the October 2019 amendment. For omitted material use '
             '[the Virginia State Bar](https://vsb.org/).\n\n'
             '| LEO | Court date | Subject or action | In [text file](opinions-full.md) | Court PDF |',
             '|---|---|---|---|---|']
    opinions = ['# Virginia · Legal ethics orders and attached opinions\n\n' + intro +
                'Text from court PDFs with an embedded text layer. Layout and signatures are not preserved. '
                'The two scan-only documents are identified separately in [the index](opinions-index.md). '
                'Check for redlines, omitted passages, footnotes and amendment marks on the original pages.']
    for num, date, topic, filename, checksum in VA_ORDERS:
        url = 'https://www.vacourts.gov/static/courts/scv/amendments/' + filename.removeprefix('va-')
        pages = pdf(src / filename, checksum)
        scan = num == '1884' or num.startswith('1329,')
        index.append(f"| {num} | {date} | {topic} | {'Scan link only' if scan else 'Order text'} | [Original]({url}) |")
        if scan:
            continue
        if num not in pages[0] and num not in ''.join(pages[:2]):
            raise ValueError(f'Review Virginia caption {num}')
        opinions.append(f'## LEO {num} · {date}\n\n{topic} · [Court order]({url}) · SHA-256 `{checksum}`\n\n' +
                        pages_text(pages))
    if len(opinions) != 22 or len(index) != 25:
        raise ValueError('Virginia order inventory changed')
    admissions = volume(src, 'varules', 'Rules of Supreme Court of Virginia · Part One A', 52, 87)
    return {
        'opinions-index': '\n'.join(index), 'opinions-full': '\n\n'.join(opinions),
        'admission-discipline': '# Virginia · Foreign attorneys and limited practice\n\n'
             'Supreme Court of Virginia, Part One A and accompanying forms. Use the dated amendment notes and check the [court register](https://www.vacourts.gov/courts/scv/amend) for later action. See [the Board](https://barexam.virginia.gov/) for general examination admission and current forms. The rest of Part Six, membership and CLE requirements need separate research. See [Paragraph 13](disciplinary-procedure.md) for discipline.\n\n' + admissions,
    }


GA_ORDERS = [('24-1',
  'S26U0157',
  '2026',
  'Document requests through third-party vendors',
  'c10975773',
  'gaorder1.pdf',
  '75a7cc92b073cdc92c2c14c6193f47e5500479c1ebaef6e73ac27a96e47bc6a1'),
 ('22-1',
  'S24U0609',
  '2024',
  'Remote practice from Georgia',
  'c10680311',
  'gaorder0.pdf',
  '1080a87e642ff6799028dd40a26f745f571740e4a5c3e13459bcbb51efca3b8b'),
 ('20-1',
  'S21U0879',
  '2022',
  'Former employees of a represented organization',
  'c10679896',
  'gaorder2.pdf',
  '31fa5c4d3a1ac1cc2ed1501cd1ab4b51f9a2dcb5db1e0068714f81d5ae8e2ddc'),
 ('16-2',
  'S17U0553',
  '2017',
  'Counsel and guardian ad litem for a child',
  'c5749909',
  'gaorder3.pdf',
  '43b4b8fd50c13fe509f29ebf38e62f5f0aa15f65dcf1d9a109dd1af9a0aba251'),
 ('13-1',
  'S14U0705',
  '2014',
  'Witness-only real estate closings',
  'c2735606',
  'gaorder7.pdf',
  '7cb584fefa1dfb0281bd0d48ccb4c54f9e8fdcba79fb40dae0ff5496152bb276')]


def georgia_opinions(src):
    parts = ["""# Georgia · Five Formal Advisory Opinions in Supreme Court decisions

Selected court decisions and their appendices. The separate [Handbook inventory](opinions-index.md) lists 90 identifiers. For the other opinions obtain the applicable text independently. Check Rule 4-403 and any subsequent court action before characterizing the authority of an opinion.

**Verification required.** Descrybe research copies obtained December 16, 2026. Only the judicial text and attachments are extracted. Original case identifiers and SHA-256 digests are provided for comparison. PDF page labels refer to generated copies. Formatting, character recognition, reporter markers, page references and footnotes need confirmation in Georgia Reports. Check the docket on the linked court register for each year.

- **24-1** · The case header says June 16, 2026, but the decision inside reads August 11, 2026. Check the final copy under S26U0157 before citation.
- **20-1** · Read the Court’s modification and footnote 6 with the appendix. The May 3, 2022 decision has a May 6 correction on the court register.
- **16-2** · The court retracts 10-2. Check the substitute and April 16, 2018 revision in the 2017 register. Do not treat the original issuance date as establishing which version applies."""]
    for number, docket, year, subject, case_id, name, digest in GA_ORDERS:
        pages = pdf(src / name, digest)
        pages[0] = pages[0].split('Opinion 1', 1)[1]
        pages = [page.split('Generated by Descrybe for research convenience')[0].rstrip() for page in pages]
        text = pages_text(pages)
        if number not in text or 'APPENDIX' not in text.upper() or 'QUESTION' not in text.upper():
            raise ValueError(f'Check Georgia attachment {number}')
        parts.append(f'## FAO {number} · {subject}\n\n'
                     f'[{docket} · court register](https://www.gasupreme.gov/{year}-opinions/) · '
                     f'Descrybe `{case_id}` · SHA-256 `{digest}`\n\n{text}')
    return '\n\n'.join(parts)


def build(code, src, dest):
    if code == 'ga':
        files = {'opinions-full': georgia_opinions(src),
                 'admission-rules': '# Georgia · Rules governing admission to the practice of law\n\n'
                 'Historical court text from the [Office of Bar Admissions](https://www.gabaradmissions.org/rules). '
                 'Verify later orders, deadlines, instructions, fees and application forms before use. '
                 'Page layout and contents tables may differ.\n\n' +
                 volume(src, 'gaadm', 'Supreme Court of Georgia · revised November 1, 2022')}
    else:
        files = {'va': virginia, 'ca': california}[code](src)
    dest.mkdir(parents=True, exist_ok=False)
    for name, body in files.items():
        (dest / (name + '.md')).write_text(body.rstrip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    build(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))

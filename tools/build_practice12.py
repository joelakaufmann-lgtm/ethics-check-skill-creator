"""Rebuild court extracts and the Guam federal advisory from local captures only.

Usage: python3 -I tools/build_practice12.py SOURCE NEW_STAGE
SOURCE contains PDFs and the Chrome innerText files identified below. Compare
NEW_STAGE/ethics-check-<code>/references with the release before publishing.
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

HASHES = {
    'as104.html.txt': '91f03adc7f65a99189c822b08062e0d1afb6d034974d7f066ea05d5cef897e2b',
    'parisi.html.txt': '6d433da913c3952aa69ac40d6eb253f7b46862751dc107b57b1328ffbeb9fd98',
    'pene.html.txt': '30c0ee6bbefcc7324cd45e04a5b0eaf058cf9fdafcb2ef37c73005c79a27c896',
    'kyje101.pdf': '746b786c16e2449d0b69accfd38a7a3ac0d193f83261a0fd58c42f1bcf35ca19',
    'mp06.pdf': '04dbf7468abf181e296f094e0efcabe7caed09e81031bd5976daf23579fbf073',
    'gu18.pdf': '8eba3a363e5fb88dd5c7831a6f274b86b083b1739258c1fb6f61be6f5ab117dd',
    'olc.pdf': '29d933af19bba16ecdd15debc0baf88b0283d186876f1572464bf23f8518805d',
}
KY = 'https://appellatepublic.kycourts.net/api/api/v1/publicaccessdocuments/23308cd74164ca568f1b0910e8e49e5900eab17df88e9dc87b9f1606a43730a5/download'
MP = 'https://cnmilaw.org/pdf/supreme/2025-MP-06.pdf'
GU = 'https://guamcourts.gov/legacydata/files/Supreme-Court-Opinions/images/2024Guam18.pdf'
OLC = 'https://www.justice.gov/sites/default/files/olc/opinions/1996/09/31/op-olc-v020-p0326_0.pdf'


def pdf(path, count, mode='-layout'):
    raw = subprocess.check_output(['pdftotext', mode, str(path), '-']).decode()
    pages = raw.rstrip().split('\f')
    if len(pages) != count:
        raise ValueError(f'{path.name}: unexpected page count')
    return pages


def extract(text, start, stop):
    pos = text.index(start)
    return text[pos:text.index(stop, pos + len(start))].strip()


def block(text):
    return '> ' + ' '.join(text.split())


def federal(path):
    pages = pdf(path, 5, '-raw')
    parts = []
    for number, page in enumerate(pages, 326):
        # Remove running titles, publisher synopsis and folios. Preserve notes.
        if number == 326:
            page = page[page.index('September 12, 1996'):]
            page = re.sub(r'M e m o r a n d u m .*?\nO f f .*?\nY o u ',
                          'Memorandum Opinion for the Director\nOffice of Government Ethics\n\nYou ', page)
        else:
            page = page.split('\n', 1)[1]
        if not page.strip().endswith(str(number)):
            raise ValueError('unexpected OLC folio')
        text = page.strip()[:-3].strip().replace('\u00ad\n', '')
        # Visual corrections to the scan, particularly notes 1 and 2.
        text = (text.replace("before1'", "before”").replace('communication^]', 'communication[s]')
                .replace('”appearance[s]Mwithin', '“appearance[s]” within')
                .replace('cooling o ff’', 'cooling off”').replace('Office ofLegal Counsel', 'Office of Legal Counsel')
                .replace('2 Hie statute', '2 The statute').replace('2637.I01(c)', '2637.101(c)')
                .replace('[]persuasive', '[ ]persuasive').replace('“ ', '“'))
        parts.append(f'### Page {number}\n\n~~~text\n{text}\n~~~')
    body = '\n\n'.join(parts)
    if 'We conclude that the statute forbids the representation.' not in body or 'RICHARD L. SHIFFRIN' not in body:
        raise ValueError('missing conclusion or signer')
    return f"""# Guam as client · federal post-employment restrictions

## 20 Op. O.L.C. 326 · September 12, 1996

[U.S. Department of Justice, Office of Legal Counsel, pp. 326–330]({OLC}). Memorandum to the Director of the Office of Government Ethics. Official federal work under [17 U.S.C. § 105](https://uscode.house.gov/us/usc/t17/s105/). The text layer contains recognition errors, particularly in quotation marks and citations. Running titles and the synopsis are omitted. Check the scan before quoting.

The issue was a former Navy lawyer’s proposed representation of the Government of Guam before the Federal Maritime Commission in the same litigation. Identify the former role, participation, federal interest, parties, forum and proposed contact. Read pp. 327–330 on Guam’s status and the effect of aligned interests. Verify [18 U.S.C. § 207](https://uscode.house.gov/us/usc/t18/s207/) and implementing regulations in force for the relevant dates.

This is federal executive advice. It does not decide a Guam professional conduct question or confer protection under Guam’s public ethics statute. Check [GRPC 1.9 and 1.11](rpc.md) and [territorial restrictions](public-service.md) separately. No Guam Bar advice is reproduced.

{body}"""


def territorial(src):
    statute = (src / 'as104.html.txt').read_text()
    law = [block(line) for line in statute.splitlines() if line.startswith(('(a) It is unlawful', '(b) A person,'))]
    if len(law) != 2 or not law[1].endswith('class A misdemeanor.'):
        raise ValueError('unexpected section 31.0104')
    parisi = extract((src / 'parisi.html.txt').read_text(), 'Our answer to the question of pro se', 'III. Respondent')
    pene = extract((src / 'pene.html.txt').read_text(), 'Appellant contends that the crime of unauthorized', 'Conclusion')
    def selected(s):
        return '\n\n'.join(block(p) for p in s.splitlines() if p.strip())

    yield 'as', 'practice.md', f"""# American Samoa · who is acting for whom?

Compare the source of the claim, the actual beneficiary and the work performed. For an out-of-territory lawyer claiming personal standing, check any assignment and the admission record. For a nonlawyer, include correspondence and negotiations in the chronology. Verify the current statute, court authorization and rules for the particular practice. These are legislative and judicial extracts only. Editorial summaries, annotations and footnotes are omitted.

## [A.S.C.A. § 31.0104](https://asbar.org/code-annotated/31-0104-unauthorized-practice-of-law-penalty/)

{law[0]}

{law[1]}

## [Parisi v. Parisi, 10 A.S.R.2d 106 (1989)](https://asbar.org/10asr2d106/)

High Court, Part II on assignment and self-representation. Read the order in Part IV before describing the disposition.

{selected(parisi)}

## [Pene v. American Samoa Government, 12 A.S.R.2d 43 (1989)](https://asbar.org/case-law/american-samoa-govt-pene-v/)

Appellate Division, unauthorized practice analysis. Read the full opinion for the separate right-to-counsel question and disposition.

{selected(pene)}"""
    ruling = pdf(src / 'kyje101.pdf', 6)
    pages = '\n\n'.join(f'### Page {i}\n\n~~~text\n' + re.sub(r'\n{2,}', '\n', page.rstrip()) + '\n~~~'
                         for i, page in enumerate(ruling, 1))
    yield 'ky', 'recusal.md', f"""# Kentucky · staff relationships and recusal

[In re Judicial Ethics Opinion JE-101, 2021-SC-000134-RR]({KY}), June 17, 2021. Kentucky Supreme Court review under SCR 4.310. The text below is the court’s opinion. The committee’s complete underlying file is separate.

Identify the staff member, the lawyer appearing, the relevant office and the risk of actual involvement. Compare isolation and disclosure with recusal. Read pp. 5–6 and footnote 6 in context before using the sample disclosure. Check later cases, the current Code of Judicial Conduct and the applicable procedural rules. Confirm all forms and quotations against the scan.

{pages}"""
    ruling = '\n'.join(pdf(src / 'mp06.pdf', 9))
    ruling = re.sub(r'\s*Commonwealth v. Torres, 2025 MP 6\s*', ' ', ruling)
    first = extract(ruling, '¶ 28 ', '¶ 29 ')
    second = extract(ruling, '¶ 29 ', 'prosecuting Torres2.') + ' prosecuting Torres².'
    last = extract(ruling, '¶ 35 ', 'SO ORDERED')
    yield 'mp', 'screening.md', f"""# Northern Mariana Islands · screening prosecutors

[Commonwealth v. Torres, 2025 MP 6]({MP}), August 22, 2025. Selected slip opinion paragraphs. The certified version controls. Check corrections, later history and [Torres I, 2025 MP 5](https://cnmilaw.org/pdf/supreme/2025-MP-05.pdf), especially ¶¶ 56–57.

Trace each lawyer’s previous access, instructions, disqualification date and subsequent role. Identify the evidence supporting an effective screen for the other lawyers. Distinguish the result as to Kingman from the result as to the office. The court considered a particular prosecution. The excerpts do not supply an advisory opinion or resolve the text of NMI Rule 5(d).

{block(first)}

{block(second)}

Footnote 2 and ¶¶ 30–34 omitted. See the original for the alternative ground and procedural history.

{block(last)}"""
    pages = pdf(src / 'gu18.pdf', 51)
    first = pages[-2][pages[-2].index('[84]'):] + ' ' + pages[-1].split('Page 51 of 51')[1]
    yield 'gu', 'executive.md', f"""# Guam · representation of executive agencies

[In re Request of Lourdes A. Leon Guerrero, 2024 Guam 18, CRQ24-001]({GU}), December 31, 2024. Conclusion only. This Supreme Court opinion explains a declaratory judgment under 7 GCA § 4104.

Establish who represents each agency, what triggered the asserted conflict, which safeguards are available and the source of any independent authority to hire counsel. Check the facts, exceptions and subsequent orders in the full decision. Compare [Crisostomo](imputation.md) for the distinct setting of a defense office.

{block(first.split('[85]')[0])}

{block(extract(first, '[85]', '/s/'))}"""


def main(src, dest):
    for name, expected in HASHES.items():
        if sha256((src / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'{name}: source changed')
    records = [*territorial(src), ('gu', 'opinions-full.md', federal(src / 'olc.pdf'))]
    dest.mkdir()
    for code, name, body in records:
        refs = dest / ('ethics-check-' + code) / 'references'
        refs.mkdir(parents=True, exist_ok=True)
        (refs / name).write_text(body.rstrip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))

"""Build the Northern Mariana Islands references from three local court PDFs.

Usage: python3 -I tools/build_mp.py <src dir> <out references dir>
See tools/README.md for the input layout. No network requests.
"""
from datetime import date
from pathlib import Path
import re
import subprocess
import sys
import textwrap

src, out = map(Path, sys.argv[1:])
saved = date.fromisoformat((src / 'retrieved.txt').read_text().strip()).isoformat()
discipline = 'https://cnmilaw.gov/docs/lrc-uploads/2015/court_rule-r07-u72.pdf'
notice = 'https://www.nmijudiciary.gov/news/supreme-court-issues-new-rule-on-lawyer-assistance-program'
admissions = 'https://www.nmijudiciary.gov/rulesofadmission'
admission_pdf = 'Rules of Admission. 2025.08.04.pdf'
order_url = 'https://www.nmijudiciary.gov/_files/ugd/71f2b5_265ea6cd46094871aef41d6b184c8c11.pdf'
aba = ('https://www.americanbar.org/groups/professional_responsibility/publications/'
       'model_rules_of_professional_conduct/model_rules_of_professional_conduct_table_of_contents/')


def extract(filename, count):
    pdf = src / filename
    pages = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], encoding='utf-8').rstrip('\f').split('\f')
    if len(pages) != count or any(not p.strip() or '\ufffd' in p for p in pages):
        raise ValueError(f'Check page count and text layer of {pdf}')
    return pages


def order(page, number):
    # The e-filing stamp overlaps only the first line of the caption.
    first = re.search(r'(?m)^ +IN THE +NoraV? Borja *$', page)
    if not first or number not in page or 'SO ORDERED' not in page:
        raise ValueError(f'Check caption and edition of {number}')
    return 'IN THE\n' + '\n'.join(l.strip() for l in page[first.end():].strip().splitlines())


def title_ix():
    """Reconcile the six divisions and 24 subrules against the printed TOC."""
    cover, *pages = extract(admission_pdf, 27)
    if 'Title IX Rules of Admission Effective August 4, 2025' not in ' '.join(cover.split()):
        raise ValueError('Check the Title IX edition')
    clean = []
    for page, folio in zip(pages, ['i', 'ii', *map(str, range(1, 25))], strict=True):
        head, title, amended, *lines, footer = page.strip().splitlines()
        if (not head.startswith('NORTHERN MARIANA ISLANDS SUPREME COURT RULES') or
                title.strip() != 'RULES OF ADMISSION' or amended.strip() != 'AMENDED AUGUST 4, 2025'
                or footer.strip() != folio):
            raise ValueError(f'Check Title IX running header or printed page {folio}')
        # The visible dash in the Rule 71 heading encodes as a soft hyphen.
        clean.append('\n'.join(line.rstrip() for line in lines).replace('Rule 71 \xad ', 'Rule 71 - '))

    toc = ' '.join('\n'.join(clean[:2]).split())
    entries = re.findall(r'Rule (\d+(?:-\d+)?)\.? (.*?)\.+ (\d+)', toc)
    printed = clean[2:]
    expected = []
    for number, title, page in entries:
        # Some headings span two lines and use a dash between number and title.
        heading = rf'Rule {number}\.? (?:[-–] )?' + re.escape(title.strip())
        if not re.search(heading, ' '.join(printed[int(page) - 1].split())):
            raise ValueError(f'Check Title IX Rule {number} title and page {page}')
        expected.append(number)

    body = textwrap.dedent('\n'.join(printed)).strip()
    pattern = r'(?m)^ *(Rule (\d+(?:-\d+)?)(?:\.|(?= )) +[^\n]+)$'
    found = [m[2] for m in re.finditer(pattern, body)]
    if (found != expected or [n for n in found if '-' not in n] != list(map(str, range(70, 76)))
            or len(set(found)) != 30 or not body.startswith('TITLE IX: RULES OF ADMISSION')):
        raise ValueError(f'Check Title IX contents against headings: {expected} / {found}')

    def marker(match):
        level = '###' if '-' in match[2] else '##'
        return f'\n{level} Rule {match[2]}\n\n{match[1]}'

    return re.sub(pattern, marker, body)


def write(name, title, status, content):
    text = f'# {title}\n\n<!-- MATERIALS STATUS ({saved}): {status} -->\n\n{content.strip()}\n'
    (out / f'{name}.md').write_text(re.sub(r'\n{3,}', '\n\n', text), encoding='utf-8')


pages = extract('court_rule-r07-u72.pdf', 21)
adoption = order(pages[1], '2015-ADM-0005-RUL')
if 'February 14, 2015' not in adoption:
    raise ValueError('Check the effective date of the discipline rules')
toc = re.findall(r'(?m)^ *Rule (\d+)\.', '\n'.join(pages[2:4]))
parts = []
for number, page in enumerate(pages[4:], 1):
    head, effective, *lines, footer = page.strip().splitlines()
    if (not head.startswith('ATTORNEY DISCIPLINE AND PROCEDURE') or
            effective.strip() != 'Effective February 14, 2015' or footer.strip() != str(number)):
        raise ValueError(f'Unexpected header or footer on printed page {number}')
    parts.append(textwrap.dedent('\n'.join(line.rstrip() for line in lines)).strip('\n'))
body = '\n'.join(parts)
headings = list(re.finditer(r'(?m)^Rule (\d+)\. +(.+)$', body))
numbers = [m[1] for m in headings]
if numbers != toc or numbers != list(map(str, range(1, 23))) or not body.lstrip().startswith('INTRODUCTION'):
    raise ValueError(f'Check printed headings against the table of contents: {numbers} / {toc}')
intro = body[:headings[0].start()].strip()
sections = {}
for i, m in enumerate(headings):
    end = headings[i+1].start() if i+1 < len(headings) else len(body)
    sections[m[1]] = f'## Rule {m[1]}\n\n' + body[m.start():end].strip()
if re.findall(r'(?m)^\((\d+)\)', sections['3']) != list('123456789') or '(d)' in sections['5']:
    raise ValueError('Review the conduct standard or Rule 5 amendment before rebuilding')

source = (f'**Source** — NMI Supreme Court, [NMI Rules of Attorney Discipline and Procedure]({discipline}), '
          f'public court text saved by hand from the Law Revision Commission on {saved}. '
          'Administrative Order 2015-ADM-0005-RUL records February 14, 2015 as the effective date. '
          'Extracted with `pdftotext -layout`. Page furniture and the filing stamp are omitted. '
          'Spacing and navigation headings are editorial. Check later orders for the date at issue.')
alert = (f'**Amendment alert.** The [Judiciary’s February 2026 notice]({notice}) reports that Rule 5(d) '
         'on the Lawyer Assistance Program took effect and that the Court issued the adoption order on '
         'February 12. The 2015 text below ends at Rule 5(c). Obtain the signed order or an updated '
         'compilation to verify the precise terms and effective date before advising on confidentiality or immunity.')
procedure = []
for num, section in sections.items():
    if num == '5':
        section = section.replace('## Rule 5\n\n', f'## Rule 5\n\n> {alert}\n\n', 1)
    procedure.append(section)
write('disciplinary-procedure', 'Northern Mariana Islands Rules of Attorney Discipline and Procedure',
      '2015 edition on file, including Rules 1–22. Missing the 2026 Rule 5(d) amendment text.',
      f'{source}\n\n{alert}\n\n## Adoption order\n\n{adoption}\n\n## Introduction\n\n{intro}\n\n'
      + '\n\n'.join(procedure))

write('rpc', 'Northern Mariana Islands conduct standard and grounds for discipline',
      'Local Rule 3 on file in the 2015 edition. Incorporated ABA text and comments are absent.',
      f"""{source} This excerpt reproduces printed page 2, Rule 3. See `disciplinary-procedure.md` for Rules 1–2 on coverage and limitations and the rest of this edition.

Rule 3(1) refers to the most recent ABA Model Rules. Determine which version governs the conduct and whether later local authority modifies its application. Check the [ABA publication]({aba}) or an authenticated copy for the relevant date. If inaccessible, disclose that gap. Do not supply the missing words from memory or presume that commentary and ABA opinions have the force of local rules. The remaining eight grounds are independent local provisions.

For admission issues, compare Rule 3(4)–(6) with Title IX in `admission-discipline.md`, particularly Rule 73 on appearance authority, Rule 74 on approval and ineligibility, and Rule 75-2 on the oath. Rule 73-3(a) also addresses an intern’s affidavit and the supervising attorney’s duties.

{sections['3']}""")

admission_rules = title_ix()
exam = order(extract('nextgen-order.pdf', 1)[0], '2025-ADM-0006-RUL')
if '2nd day of April, 2026' not in exam or '615' not in exam or '71-1(d)(2)' not in exam:
    raise ValueError('Check the examination order')
write('admission-discipline', 'Northern Mariana Islands admission and practice',
      'Title IX, Rules 70–75 and all 24 subrules, effective August 4, 2025. April 2, 2026 scoring order included. Separate forms and trust-account rules are absent.',
      f"""**Source** — Northern Mariana Islands Supreme Court Rules, [Title IX, Rules of Admission]({admissions}). The supplied browser copy, `{admission_pdf}`, was saved on {saved}. The cover gives August 4, 2025 as the effective date and the running headers identify it as the amendment date. Rule 70-1(b) retains its August 1, 2011 language. Verify later orders for the relevant date.

**Reading guide.** Rules 70 and 71 cover the Board and admission requirements. For examinations read Rule 72 with the April 2026 order below. Rule 73 covers admission without examination, including pro hac vice, limited admission and legal interns. Rules 74 and 75 address approval, licensure, ineligibility, review, hearings and the oath. Obtain current forms and fee schedules separately. For discipline see `disciplinary-procedure.md`.

**Citation check.** Paragraph 3 of the [April 2, 2026 scoring order]({order_url}) cites 72-1(d)(1) and then 71-1(d)(2). In this Title IX edition the local essay provision appears at 72-1(d)(2) on printed page 10. Rule 71-1 has only (a) and (b). The order is reproduced as printed. Verify any correction or later order before relying on the citation.

Extracted with `pdftotext -layout`. Cover, contents, running headers, page numbers and the order’s filing stamp are omitted. Numbered navigation headings and spacing are editorial. The visible Rule 71 heading dash is restored. Notes are preserved.

---

{admission_rules}

---

## April 2, 2026 order

**Source** — NMI Supreme Court, [Order Setting Passing Score for NextGen Uniform Bar Examination]({order_url}), retrieved {saved}. See the citation check above.

{exam}""")

for name, title in [('opinions-index', 'index'), ('opinions-full', 'texts')]:
    write(name, f'Northern Mariana Islands lawyer ethics opinions — {title}',
          'No verified public opinion series or opinion text on file.',
          f"""**Source leads** — [CNMI Bar Association](https://www.cnmibar.net/) and [NMI Judiciary](https://www.nmijudiciary.gov/). No public series was verified for this {saved} build. This leaves open whether relevant guidance exists. Confirm issuer, date, status and authority and read the original before relying on an opinion. Keep disciplinary decisions, judicial ethics and ABA materials separate.""")
print('NMI discipline: 22 rules and nine Rule 3 grounds. Title IX: six divisions and 24 subrules verified against contents. One scoring order.')

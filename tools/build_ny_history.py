"""Offline New York supplements from a 1919 scan, the Senate and the Board.
Run with a private source directory and a new output directory.
"""
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess
import sys

ARCHIVE = 'https://archive.org/details/lawbusinessorpro00coheiala'
BOLE = ('https://www.nybarexam.org/Rules/20260901%20Rules%20of%20the%20State%20Board'
        '%20of%20Law%20Examiners%20amended%20September%201,%202026.pdf')
SECTIONS = '53 90 460 467 468 468-A 476 478 484 485-A 486 487 488 492 497'.split()
TOPICS = {
    1: 'Business cards in trade journals', 3: 'Collection business recruitment',
    4: 'Procuring business by letter', 8: 'Soliciting work by mail',
    14: 'Communications by counsel for an association', 16: 'Solicitation letter',
    23: 'Announcement concerning foreign counsel', 24: 'Partnership with foreign counsel',
    25: 'Executors and communications to legatees', 29: 'Legal work for a periodical',
    32: 'Anonymous advertising', 36: 'Legal printing services',
    38: 'Law student employment', 42: 'Lawyer admitted in a different state',
    45: 'Advertisements in a newspaper', 46: 'Letter to other lawyers',
    47: 'Commercial practice and collection agencies', 48: 'Foreclosure sale and auction fees',
    49: 'Office clerk business cards', 50: 'Event program advertising',
    51: 'Collection agency referrals', 56: 'Division of fees with a receiver',
    57: 'Expert testimony solicitation', 58: 'Patent work advertisements',
    62: 'Professional advertising', 65: 'Patent attorney advertising',
    67: 'Continued use of firm name', 68: 'Real estate intermediary',
    69: 'Judgment collection offer', 72: 'Solicitation and regulatory approval',
    73: 'Probate and solicitation', 74: 'Collection agency and special counsel',
    79: 'Work before admission', 80: 'Clerk referrals',
    81: 'Business name and registration', 82: 'Private work by a federal prosecutor',
    83: 'Brief writing', 89: 'Offer to handle cases without fees',
    91: 'Unsatisfied judgments', 94: 'Bankruptcy and creditors',
    96: 'Attorney and accountant advertising', 98: 'Collection partnership with a nonlawyer',
    102: 'Blank summonses', 105: 'Consultation practice advertising',
    108: 'Association providing legal services',
}
CAUTION = """Historical research only. New York County Lawyers’ Association, Committee on Professional Ethics.
These are the questions and answers selected for Appendix B in Julius Henry Cohen,
[The Law, Business or Profession?](https://archive.org/details/lawbusinessorpro00coheiala/page/333/mode/1up)
(Banks Law Publishing Co., New York, 1919 printing), pp. 333–380. The copyright page dates to 1916.
The printing date does not date any individual answer. This is a historical reprint, not a current committee database.

Do not apply these answers as current authority. They predate both the former Code and today’s rules.
Check the scan and the issuing committee’s original record before quoting. OCR can misread numbers,
words and punctuation. Labels and page locators are editorial aids. No current status, subsequent
history or continued applicability is established. For modern advice retrieve the relevant NYCLA,
New York City Bar, NYSBA or local bar publication separately. Verify the department and operative rule."""


def checked(path, digest):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f'Check edition of {path.name}')
    return raw


def opinions(src):
    checked(src / 'nybook.pdf', '27478a23a97502f1c08c128859c4ce68b3f3eeff3ca63dee5293e8df3d6ab75e')
    raw = checked(src / 'nybook.txt', '41b8fda558d75790aee80afde07016076f4e59e6a34127a18bd73c8ded6f6e0b')
    body = raw.decode().split('APPENDIX  B \n\nSELECTED')[1].split('APPENDIX  C')[0]
    records = list(re.finditer(r'^Question  No[.,]  (\S+)', body, re.M))
    index = ['# New York · historical NYCLA questions', '', CAUTION, '',
             '| Question | Topic | First printed page |', '|---|---|---|']
    full = ['# New York · NYCLA historical answers', CAUTION]
    numbers = {'i': '1', '6g': '69', 'gi': '91', '04': '94', 'p6': '96'}
    for i, (match, (number, topic)) in enumerate(zip(records, TOPICS.items(), strict=True)):
        if int(numbers.get(match[1], match[1])) != number:
            raise ValueError(f'Check NYCLA question {number}')
        # The scan OCR omits the running title on printed page 368.
        page = 333 + body[:match.start()].count('APPENDIX  B') + int(number >= 74)
        end = records[i+1].start() if i+1 < len(records) else len(body)
        text = body[match.end():end]
        text = re.sub(r'^.*APPENDIX  B.*$|^333 *$', '', text, flags=re.M)
        text = re.sub(r'[ \t]+', ' ', text).replace(' \n', '\n')
        text = re.sub(r'\n{3,}', '\n\n', text.strip())
        if 'Answer' not in text:
            raise ValueError(f'Check NYCLA answer {number}')
        url = f'{ARCHIVE}/page/{page}/mode/1up'
        index.append(f'| {number} | {topic} | [p. {page}]({url}) |')
        full.append(f'## NYCLA Question {number} · {topic}\n\n[Scan, p. {page}]({url}) · historical OCR\n\n{text}')
    return {'opinions-index': '\n'.join(index), 'opinions-full': '\n\n'.join(full)}


def statutes(src):
    sections = ['# Selected New York Judiciary Law sections',
                'New York State Senate Open Legislation · retrieved December 16, 2026. '
                'Only the statutory text is extracted. Check the linked section’s revisions, '
                'effective dates and any alternative versions. These selected sections do not '
                'replace regulations, Appellate Division rules or court orders.']
    for number in SECTIONS:
        source = (src / f'nysenate{number}.html').read_text(encoding='utf-8')
        date = re.search(r'nys-openleg-history-published">[^<]*?(\d{4}-\d\d-\d\d)', source)[1]
        blocks = re.findall(r'class="nys-openleg-result-text">(.*?)</div>', source, re.S)
        if len(blocks) != 1:
            raise ValueError(f'Check versions for {number}')
        content = blocks[0].replace('<br />', '\n').strip()
        if '<' in content or not unescape(content).lower().startswith('§ ' + number.lower() + '.'):
            raise ValueError(f'Check NY Senate text for {number}')
        content = '\n'.join(line.rstrip() for line in unescape(content).splitlines())
        url = f'https://www.nysenate.gov/legislation/laws/JUD/{number}'
        sections.append(f'## § {number.lower()}\n\n[Senate revision dated {date}]({url})\n\n{content}')
    return '\n\n'.join(sections)


def board(src):
    path = src / 'nybole.pdf'
    checked(path, 'e59a6e9c9f5ac007a548c06f42c9def83037d78b3704bc43a9d748b224f1f20f')
    text = subprocess.check_output(['pdftotext', '-layout', path, '-'], encoding='utf-8')
    text = '\n'.join(line.rstrip() for line in text.splitlines())
    if re.findall(r'^6000\.(\d+) [A-Z]', text, re.M) != [str(i) for i in range(1, 16)]:
        raise ValueError('Reconcile Part 6000 sections')
    return (f'# New York · Board of Law Examiners\n\n[22 NYCRR Part 6000]({BOLE}) · '
            'effective September 1, 2026 · retrieved December 16, 2026. '
            'Confirm dates, application instructions, fees and forms with the Board. '
            'Read with [Part 520](https://www.nycourts.gov/CTAPPS/520rules10.htm), '
            'the relevant Appellate Division rules and [Judiciary Law](judiciary-law.md). '
            'The Board rules address examinations and certification. They do not determine '
            'all conditions of admission. Verify indentation and numbering in the PDF.\n\n' + text)


def build(src, out):
    texts = {**opinions(src), 'judiciary-law': statutes(src), 'board-examiners': board(src)}
    out.mkdir(parents=True, exist_ok=False)
    for name, body in texts.items():
        (out / f'{name}.md').write_text(body.rstrip() + '\n', encoding='utf-8')


if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]))

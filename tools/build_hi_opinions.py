"""Build Hawaiʻi formal opinions from a dated Board index, linked PDFs and checked OCR.

Usage: python3 -I tools/build_hi_opinions.py <src dir> <out references dir>
The first line of each ocr/<number>.txt is the reviewed scan's SHA-256.
See tools/README.md. A missing document must never be treated as a scan.
"""
from datetime import date
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urljoin

src, out = map(Path, sys.argv[1:])
saved = date.fromisoformat((src / 'retrieved.txt').read_text().strip()).isoformat()
page = 'https://dbhawaii.org/legal-ethics-advice-for-hawaii-lawyers/'
scans = {'31', '32', '36', '40', '44', '47', '48'}
deleted = {'35', '39', '49'}
expected = ['18 and 22', '24', '28', '31', '32'] + [str(n) for n in range(34, 51)]


def entries():
    html = (src / 'db_fo.html').read_text(encoding='utf-8')
    start = html.index('The following formal opinions are currently in effect')
    listing = html[start:html.index('INFORMAL OPINIONS', start)]
    if 'Formal opinions are binding on all members of the bar' not in html:
        raise ValueError('Review the Board statement on weight')
    for line in re.split(r'(?i)<br\s*/?>|</p>', listing):
        row = re.search(r'Number (\d+(?: and \d+)?):\s*(.*)', line, re.S)
        if not row:
            continue
        num, item = row.groups()
        title = ' '.join(unescape(re.sub(r'<[^>]+>', '', item)).split())
        link = re.search(r'href="([^"]+)"', item)
        if (num in deleted) != title.startswith('Deleted') or bool(link) == (num in deleted):
            raise ValueError(f'Review publication status of opinion {num}')
        url = urljoin(page, link[1]) if link else ''
        if url and not re.fullmatch(r'https://dbhawaii\.org/wp-content/uploads/[a-zA-Z0-9_-]+\.pdf', url):
            raise ValueError(f'Check the source of {num}: {url}')
        yield num, title, url


def opinion(num, url):
    pdf = src / 'fo' / url.rsplit('/', 1)[1]
    digest = sha256(pdf.read_bytes()).hexdigest()
    if num in scans:
        checksum, body = (src / 'ocr' / f'{num}.txt').read_text(encoding='utf-8').split('\n', 1)
        if checksum != digest:
            raise ValueError(f'Review OCR for new scan of {num}')
    else:
        text = subprocess.run(['pdftotext', '-layout', pdf, '-'], check=True,
                              capture_output=True, encoding='utf-8').stdout
        if any(not p.strip() for p in text.rstrip('\f').split('\f')):
            raise ValueError(f'Check for an image-only page in {num}')
        body = text[text.index('FORMAL OPINION'):].replace('\f', '\n')
        body = body.replace('Hawai#i', 'Hawaiʻi').replace('HAWAI#I', 'HAWAIʻI')
    caption = re.match(r'FORMAL OPINION NOS?\. (\d+(?: and \d+)?)\b', body)
    if not caption or caption[1] != num or len(body.strip()) < 250 or '\ufffd' in body:
        raise ValueError(f'Check caption and text of {num}')
    body = re.sub(r'\n{3,}', '\n\n', '\n'.join(line.rstrip() for line in body.splitlines())).strip()
    return body, digest


rows = list(entries())
if [r[0] for r in rows] != expected or len({url for _, _, url in rows if url}) != 19:
    raise ValueError('Reconcile the Board list with this edition before rebuilding')
index, texts = [], []
for num, title, url in rows:
    if num in deleted:
        index.append(f'| {num} | {title} | — | — | Deleted |')
        continue
    body, digest = opinion(num, url)
    dates = re.findall(r'(?m)^(?:\s*(?:DATED|UPDATED):)?[ \t]*Honolulu, Hawai.?(?:i|I),\s*'
                       r'([A-Z][a-z]+ \d+, \d{4}(?: \(No\. \d+\))?)', body)
    if not dates or ('amended March' in title and dates[-1] != 'March 19, 2015'):
        raise ValueError(f'Check dates on {num}: {dates}')
    numbers = sorted(set(re.findall(r'\b[1-8]\.\d+\b', body)), key=lambda x: tuple(map(int, x.split('.'))))
    rules = ', '.join('RCJC 3.13' if num == '24' and n == '3.13' else n for n in numbers) or '—'
    method = 'Reviewed OCR' if num in scans else 'PDF text'
    index.append(f'| {num} | {title} | {" / ".join(dates)} | {rules} | [{method}]({url}) |')
    texts.append(f'## Formal Opinion No. {num}\n\n{title}\n\n[{method}]({url}) · SHA-256 `{digest}`\n\n{body}')

(out / 'opinions-index.md').write_text(f"""# Disciplinary Board of the Hawaiʻi Supreme Court — formal opinion index

<!-- MATERIALS STATUS ({saved}): {len(rows)} Board list entries. All {len(texts)} linked documents on file. Nos. 35, 39 and 49 are deleted. -->

**Source** — [Board list of formal opinions in effect]({page}), retrieved {saved}. Titles and status notes follow the list. Dates come from the PDFs in order of issue and update. Numbers in the fourth column are search aids drawn from the documents, including embedded quotations and historical references. Check the actual source before assigning a rule or version. A dash means no extracted citation or no linked document.

**Weight.** RSCH 2.4(e)(7) and Disciplinary Board Rules 3(c) and 8(b) use advisory language. The Board’s publication says formal opinions bind bar members and that failure to observe one may support discipline. Report both points, verify controlling authority and distinguish informal Office of Disciplinary Counsel advice. The Board addresses issues of broad applicability. Its list does not establish the status of unlisted numbers.

Use `opinions-full.md` for the corresponding texts. Nos. 18 and 22 share one document. No. 47 records a December 18, 2003 adoption and a January 28, 2004 date. No. 50 prints “1.17” in its conflicts paragraph. Check HRPC 6.5(a)(1), which refers to 1.7 and 1.9(a), before applying it.

| Number | Subject and Board status | Dated / updated | Rule numbers as printed | Text and Board PDF |
|---|---|---|---|---|
""" + '\n'.join(index) + '\n', encoding='utf-8')
(out / 'opinions-full.md').write_text(f"""# Disciplinary Board of the Hawaiʻi Supreme Court — formal opinions

<!-- MATERIALS STATUS ({saved}): {len(texts)} linked documents on file, including seven checked OCR transcripts. No deleted or informal opinions. -->

**Source** — PDFs from the [Board list]({page}), retrieved {saved}. See `opinions-index.md` for status, revisions and the distinction between the Board’s statement on weight and the wording of the court and Board rules.

Twelve PDFs were extracted with `pdftotext -layout`. The text layer’s # in Hawaiʻi was restored to an ʻokina. Nos. 31, 32, 36, 40, 44, 47 and 48 were transcribed with OCR and checked against the scans. Letterhead above captions, handwritten signatures, typography and some spacing are omitted. Printed dates and typed signature blocks are retained. Compare columns, cross-references and quotations with the original and check later rules before relying on an opinion.

---

""" + '\n\n'.join(texts) + '\n', encoding='utf-8')
print(len(rows), 'list entries,', len(texts), 'linked opinions,', len(scans), 'OCR,', len(deleted), 'deleted')

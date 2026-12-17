"""Offline West Virginia opinion extraction. Run with the path to src/leo to
regenerate the OCR cache using Poppler and Tesseract, then run build_wv.py.
The reviewed list and numbered PDF hashes are pinned to avoid reassigning
an old scan to a new label after a publisher update.
"""
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

LIST = 'c2a32871105320631101f982f09cb8a3e445691157b3768239020f2e15ea3037'
SCANS = '7fb69b1698b028aadb39715af56e3cf584f77eb35ba52ee642a5185e4d775eae'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(scans):
    if hashlib.sha256(json.dumps(scans, sort_keys=True).encode()).hexdigest() != SCANS:
        raise ValueError('Review the changed scan inventory and update the source pin')


def regenerate(leo):
    scans = {}
    for i in range(112):
        pdf = leo / f'leo_{i}.pdf'
        info = subprocess.check_output(['pdfinfo', pdf], text=True)
        pages = int(re.search(r'Pages:\s+(\d+)', info)[1])
        scans[str(i)] = dict(pages=pages, sha256=digest(pdf))
    validate(scans)
    cache = leo / 'ocr'
    cache.mkdir(exist_ok=True)

    def render(pair):
        i, page = pair
        with tempfile.TemporaryDirectory() as d:
            png = Path(d) / 'page'
            subprocess.run(['pdftoppm', '-singlefile', '-gray', '-f', str(page), '-l', str(page),
                            '-r', '230', '-png', leo / f'leo_{i}.pdf', png], check=True)
            result = subprocess.check_output(['tesseract', png.with_suffix('.png'), 'stdout', '-l', 'eng'],
                                             env=dict(os.environ, OMP_THREAD_LIMIT='1'))
            (cache / f'{i}-{page}.txt').write_bytes(result)
    jobs = [(i, p) for i, s in scans.items() for p in range(1, s['pages'] + 1)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(render, jobs))
    (cache / 'scans.json').write_text(json.dumps(scans, indent=1))


INTRO = """**Source.** Office of Lawyer Disciplinary Counsel, [Legal Ethics Opinions](https://wvodc.org/Legal-Ethics-Opinion). The 112 links follow the chronological list captured December 9, 2026. The PDFs were retrieved that day except for L.E.O. 2009-02, obtained from the linked public file on December 16. WV numbers are local search keys only. Cite the publisher's identifier and the actual page.

**Use.** Search the OCR in `opinions-full.md` by identifier and topic. Check the linked page images before quoting, attributing a conclusion or stating a date. OCR can omit words or misread numbers and negatives. Some scans include pieces of neighboring decisions. Check the heading and boundaries. The collection includes notices and an order. Listing alone tells you nothing about present validity. Compare the current rules, the [subject list](https://wvodc.org/legal-ethics-opinion-by-subject-matter), later decisions and withdrawals before relying on any item.

**Weight.** Under Rules of Lawyer Disciplinary Procedure 2.16(c)–(d) a formal advisory opinion binds the Hearing Panel in subsequent disciplinary proceedings involving the requesting lawyer. It does not bind the Supreme Court of Appeals. Check Rule 2.15(d) separately for informal advice. Do not presume an older committee item has formal status under today's rule.

**Vacated.** WV-012, order pp. 1–2, vacates 90-02, 87-02, 86-2, 85-6, 84-01, 80-3, 78-9 and 78-8. Exclude these as current authority even if an older opinion cites them. The order's signature page records approval September 14 and entry September 24, 2012. The list calls September 14 the entry date. Preserve this discrepancy.

**Other status checks.** The list flags 78-10 as eliminated, 77-6 as withdrawn and 78-13, 77-5 and 76-6 as instances where the committee gave no opinion. See also the amendment label on 98-01. Read 98-02 together with L.E.O. 2015-03, especially p. 3 of the latter on adoption and additional guidance. Its cited appendix is absent from the three-page PDF. Check the separately indexed document.
"""

NOTES = {
    0: 'Search both 2024-01 (list) and 24-01 (scan).',
    7: 'Read with WV-027. See p. 3 on adoption and additional guidance.',
    11: 'Vacatur order. See the eight identifiers and date discrepancy above.',
    26: 'Read with WV-008, L.E.O. 2015-03.',
    27: 'Amended. Verify the operative version.',
    85: 'Committee declined to give an opinion. Check the date discrepancy between list and scan.',
    88: 'Eliminated. Do not rely.',
    99: 'Withdrawn. Do not rely.',
    100: 'No opinion issued.',
    101: 'File reference only. No holding in this scan.',
    106: 'Committee declined to give an opinion.',
}


def build(src, out, rows):
    leo = Path(src) / 'leo'
    cache = leo / 'ocr'
    manifest = leo / 'list.json'
    if digest(manifest) != LIST or json.loads(manifest.read_text()) != [[u, t] for t, u in rows]:
        raise ValueError('List changed. Reconcile each numbered PDF with the publisher before rebuilding')
    scans = json.loads((cache / 'scans.json').read_text())
    validate(scans)
    index = ['# West Virginia Legal Ethics Opinions — Index', '',
             '<!-- MATERIALS STATUS (2026-12-16): INDEX AND SEARCHABLE OCR OF ALL 112 LISTED FILES. -->',
             '', INTRO, '| Key | Publisher label and link | PDF pages | Review note |', '|---|---|---|---|']
    full = ['# West Virginia Legal Ethics Opinions — Searchable OCR', '',
            '<!-- MATERIALS STATUS (2026-12-16): 112 PDFs, 488 pages. Uncorrected search text. Verify images. -->',
            '', INTRO]
    for i, (label, url) in enumerate(rows):
        scan = scans[str(i)]
        if digest(leo / f'leo_{i}.pdf') != scan['sha256']:
            raise ValueError(f'Scan mismatch for {label}')
        key = f'WV-{i + 1:03}'
        note = NOTES.get(i, '')
        pages = scan['pages']
        title = label.replace('|', '/').replace('[', r'\[').replace(']', r'\]')
        index.append(f'| {key} | [{title}]({url}) | {pages} | {note or "Check current status."} |')
        full.extend([f'### {key} — {label}', '', f'[Source PDF]({url}) · SHA-256 `{scan["sha256"]}`', ''])
        if note:
            full.extend([f'**Review.** {note}', ''])
        for p in range(1, pages + 1):
            text = (cache / f'{i}-{p}.txt').read_text().strip()
            if not text or '```' in text:
                raise ValueError(f'Inspect {key} p. {p}')
            full.extend([f'**{key} · PDF p. {p}**', '', '```text', text, '```', ''])
    (Path(out) / 'opinions-index.md').write_text('\n'.join(index) + '\n')
    (Path(out) / 'opinions-full.md').write_text('\n'.join(full))


if __name__ == '__main__':
    regenerate(Path(sys.argv[1]))

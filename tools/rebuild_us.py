"""Verify a frozen court-source overlay and reproduce its state supplements offline.

Usage: python3 -I tools/rebuild_us.py ARCHIVE [ak ...] [--output EMPTY_DIRECTORY]
Use the replay input paths plus the files in us-rebuild.csv.
Never writes to the installed skills or the input directory.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from common import html_to_text
import replay

# The start is inclusive and the next heading is excluded. Use the last match
# for Maine because the contents repeat the exact heading on a separate line.
SECTIONS = {
    'ar-order': ('Administrative Order 25', 'Order 25. Artificial Intelligence.', None),
    'in-trial': ('Trial Rule 26', 'Indiana Rules of Trial Procedure', None),
    'in-waiver': ('Evidence Rule 502', 'Indiana Rules of Evidence', None),
    'ks-426': ('K.S.A. 60-426', '60-426.', 'Source or prior law:'),
    'ks-426a': ('K.S.A. 60-426a', '60-426a.', 'Cross References to Related Sections:'),
    'mo-check': ('RSMo 491.060', '491.060. Persons incompetent', 'CROSS REFERENCE:'),
    'ms-trial': ('Civil Rule 26(b)(6)', '(6) Claiming Privilege or Protecting Trial-Preparation Materials.', '(c) Discovery Conference.'),
    'ne2-check': ('Neb. Rev. Stat. § 27-503', 'Rule 503. Lawyer-client privilege;', 'Annotations'),
    'ne-326': ('Neb. Ct. R. § 6-326', '§ 6-326. General provisions governing discovery.', 'The State of Nebraska Judicial Branch'),
    'nm-check': ('Rule 16-804, approved markup effective December 31, 2026', '16-804. Misconduct.', None),
    'ok-title12': ('12 O.S. § 2502', '§12-2502. Attorney-client privilege.', '§12-2502.1. Communications'),

    'ak-civil': ('Civil Rule 26', 'Rule 26. General Provisions Governing Discovery;', 'Rule 26.1. Discovery and Disclosure'),
    'ak-evidence': ('Evidence Rule 503', 'Rule 503. Lawyer—Client Privilege.', 'Rule 504. Physician'),
    'al-civil': ('Civil Rule 26', 'Rule 26.', 'Committee Comments on 1973 Adoption'),
    'al-evidence': ('Evidence Rule 502', 'Rule 502.', 'Advisory Committee’s Notes'),
    'ia-civil': ('Civil Rule 1.503', 'Rule 1.503 Scope of discovery. Unless', 'Rule 1.504 Protective orders.'),
    'ia-evidence': ('Evidence Rules 5.501 and 5.502', 'Rule 5.501 Privilege in general. Nothing', 'ARTICLE VI'),
    'me-civil': ('Civil Rule 26', 'RULE 26. GENERAL PROVISIONS GOVERNING DISCOVERY', 'RULE 27. DISCOVERY BEFORE ACTION'),
    'me-evidence': ('Evidence Rule 502', 'RULE 502. LAWYER-CLIENT PRIVILEGE', 'RULE 503. HEALTH'),
    'mi-civil': ('Michigan Court Rule 2.302', 'Rule 2.302 Duty to Disclose; General Rules Governing Discovery', 'Rule 2.303 Depositions Before'),
    'mn-civil': ('Civil Rule 26.02', '26.02 Discovery Methods, Scope and Limits', '26.03 Protective Orders'),
    'mn-evidence': ('Evidence Rule 502', 'Rule 502. Attorney-Client Privilege', None),
    'mt-civil': ('Civil Rule 26', 'Rule 26. General Provisions Governing Discovery.', 'Rule 27. Depositions to Perpetuate'),
    'nd-civil': ('Civil Rule 26', 'RULE 26. GENERAL PROVISIONS GOVERNING DISCOVERY', None),
    'nd-evidence': ('Evidence Rule 502', 'RULE 502. LAWYER-CLIENT PRIVILEGE', None),
    'oh-civil': ('Civil Rule 26', 'RULE 26. General Provisions Governing Discovery.', 'RULE 27. Perpetuation'),
    'or-evidence': ('ORS 40.225 and 40.227, Evidence Rules 503 and 503-1', '40.225 Rule', '40.230 Rule'),
    'ri-civil': ('Superior Court Civil Rule 26', '26. General Provisions Governing Discovery;', '27. Depositions Before Action'),
    'ri-evidence': ('Evidence Rules 501 and 502', 'Rule 501. Existing Privileges Retained.', 'ARTICLE VI'),
    'sd-civil': ('SDCL 15-6-26(b)', '15-6-26(b). Scope of discovery.', '15-6-26(c). Protective orders.'),
    'sd-evidence': ('SDCL 19-19-502', '19-19-502.Lawyer-client privilege.', '19-19-503. Physician'),
    'il-previous': ('Rule 756 before January 1, 2027', 'Rule 756. Registration and Fees', 'Rule 757.'),
}


def read_text(key, path):
    if path.suffix == '.txt':
        return path.read_text(encoding='utf8')
    if key == 'nm-check':
        page = subprocess.check_output(['pdftotext', '-layout', '-l', '1', path, '-'], encoding='utf8')
        # Preserve the printed [or] deletion. Highlighting cannot survive text extraction.
        lines = re.findall(r'^ *([0-9]+) +(.+)$', page, re.M)
        if [int(n) for n, _ in lines] != list(range(1, 23)):
            raise ValueError('Check S-1-RCR-2026-00196, page 1')
        return '\n'.join(t for n, t in lines)
    if key.startswith(('ne', 'mo-', 'ks-')):
        return html_to_text(path.read_text(encoding='utf8'))
    if key.startswith('ak-'):
        pages = range(43, 50) if key.endswith('civil') else range(12, 16)
        return '\n'.join(subprocess.check_output(
            ['pdftotext', '-layout', '-f', str(i), '-l', str(i), '-x', str(x),
             '-y', '50', '-W', str(612-x if x else 308), '-H', '685', path, '-'],
            encoding='utf8') for i in pages for x in (0, 308))
    if path.suffix == '.pdf':
        return subprocess.check_output(['pdftotext', '-layout', path, '-'], encoding='utf8')
    if path.suffix == '.json':
        return html_to_text(json.loads(path.read_text(encoding='utf8'))['Html'])
    if key.startswith('nd-'):
        doc = path.read_text(encoding='utf8')
        return html_to_text(re.search(r'<article class="rule content-item".*?</article>', doc, re.S)[0])
    if key == 'or-evidence':
        return html_to_text(path.read_text(encoding='cp1252'))
    raise ValueError(key)


def section(key, path):
    title, start, end = SECTIONS[key]
    text = read_text(key, path).replace('\u200b', '').replace('\xad', '')
    lines = [' '.join(line.split()) for line in text.splitlines()]
    i = max(i for i, line in enumerate(lines) if line.startswith(start))
    j = next(k for k in range(i+1, len(lines)) if lines[k].startswith(end)) if end else len(lines)
    body = []
    for line in lines[i:j]:
        if not line or re.fullmatch(r'-?\d{1,4}-?', line):
            continue
        if re.fullmatch(r'Chapter 2. Civil Procedure Page [0-9]+ Chapter Updated December 16, 2026|Page [0-9]+ of 101 February 2024', line):
            continue
        if key == 'ok-title12' and line.startswith('Oklahoma Statutes - Title 12. Civil Procedure'):
            continue
        if key.startswith('ia-') and re.search(r'Ch [15], p\.\d+', line):
            continue
        if key.startswith('mn-') and re.fullmatch(
                r'MINNESOTA COURT RULES|(?:\d+ )?(?:CIVIL PROCEDURE|EVIDENCE)(?: \d+)?|Published by the Revisor of Statutes .*', line):
            continue
        body.append(line)
    value = '\n'.join(body)
    if len(value) < 900 or '\ufffd' in value or '......' in value:
        raise ValueError(f'{key}: inspect section boundaries and encoding')
    return title, value


def records():
    with (TOOLS / 'us-rebuild.csv').open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))


def verify(code, src, rows):
    if not any(r['role'] in ('primary', 'archive') for r in rows):
        raise ValueError(f'{code}: missing primary inputs')
    if len({row['file'] for row in rows}) != len(rows):
        raise ValueError(f'{code}: missing or duplicate source records')
    for row in rows:
        path = src / row['file']
        if (row['code'] != code or path.resolve() != src.resolve() / row['file'] or
                not path.resolve().is_relative_to(src.resolve()) or not path.is_file() or
                hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']):
            raise ValueError(f"{code}: review changed publication {row['file']}")


def render(code, src, rows, info):
    verify(code, src, rows)
    primary = [r for r in rows if r['role'] in ('primary', 'archive')]
    digest = hashlib.sha256(''.join(r['file'] + ' ' + r['sha256'] + '\n' for r in primary).encode()).hexdigest()
    basis = 'archived inputs' if primary[0]['role'] == 'archive' else 'fresh downloads'
    parts = [f"# {info['name']} source comparison · December 20, 2026", info['finding'],
             info['check'], '## Rebuild scope', info['scope'],
             'The retrieval date records this comparison. Dates inside unchanged extracts identify the earlier edition or acquisition. '
             'Check intervening orders and the law on the date in question. Opinion coverage retains its own dates and limits.',
             f'Primary source set ({basis}) · {len(primary)} files · SHA-256 of the ordered name and digest list\n\n`{digest}`',
             '## Publisher records']
    if code == 'or':
        parts.insert(1, (TOOLS / 'oregon-notice.md').read_text(encoding='utf8').rstrip())
    # For multi-page sites the state indexes and the per-file manifest supply the routes.
    links = [r for r in primary if len(primary) <= 15 or '/' not in r['file'] and
             (r['file'].endswith('-toh.html') or r['file'].startswith(('idx_', 'Rules')) or r['file'].endswith('__default.htm'))]
    if not links:
        links = primary  # Missouri has individual connector records without an index.
    parts.append('\n'.join(f"- [{r['file']}]({r['url']})" for r in links))
    parts.append('The repository manifest `tools/us-rebuild.csv` lists each primary file, URL and SHA-256. '
                 'The source set above excludes the additional publications below.')
    for row in rows:
        if row['role'] in ('primary', 'archive'):
            continue
        key = Path(row['file']).stem
        if key in SECTIONS:
            title, body = section(key, src / row['file'])
        else:
            title, body = info['checks'][key], None
        parts += ['## ' + title, f"[Publisher copy]({row['url']}) · {row['role']} · SHA-256 `{row['sha256']}`"]
        if key in ('mo-terms', 'mo-trust'):
            name = '4-1.145' if key == 'mo-terms' else '4-1.15'
            prior = (src / (name + '.txt')).read_text(encoding='utf8')
            current = (src / row['file']).read_text(encoding='utf8')
            if re.sub(r'(?m)^@@.*', '', prior).split() != current.split():
                raise ValueError(f'{code}: {name} text changed')
        if body:
            parts += ['Selected text with layout and spacing normalized. Check quotations and formatting against the original. '
                      'Read separately labeled commentary as commentary.', '```text\n' + body + '\n```']
    return '\n\n'.join(parts) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('codes', nargs='*')
    parser.add_argument('--output', type=Path, help='Stage source reviews instead of comparing them')
    args = parser.parse_args()
    info = json.loads((TOOLS / 'us-rebuild.json').read_text(encoding='utf8'))
    rows = records()
    if set(args.codes) - info.keys():
        parser.error('Unsupported state in this overlay')
    if args.output:
        args.output.mkdir(parents=True, exist_ok=True)
        if any(args.output.iterdir()):
            parser.error('Stage into an empty directory')
    for code in args.codes or sorted(info):
        archive = args.archive.resolve()
        review = render(code, archive / replay.inputs(code)[0][1], [r for r in rows if r['code'] == code], info[code])
        with tempfile.TemporaryDirectory() as tmp:
            count, diff = replay.compare(code, archive, Path(tmp))
        if diff:
            raise ValueError(f'{code}: base output differences {diff}')
        if args.output:
            (args.output / f'{code}.md').write_text(review, encoding='utf8')
        else:
            actual = replay.LIBRARY / f'ethics-check-{code}/references/source-review.md'
            if actual.read_text(encoding='utf8') != review:
                raise ValueError(f'{code}: supplement differs')
        print(f'{code}: {count} base files and source comparison checked', flush=True)


if __name__ == '__main__':
    main()

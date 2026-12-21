"""Rebuild the references emitted by the December builders in an isolated directory.

Usage: python3 -I tools/replay.py /path/to/December [ms ma ...]
Requires Poppler. Does not install, fetch or change the library or archived inputs.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
LIBRARY = TOOLS.parent / 'example-skills'
# Compare the legacy builders with just the files they produce. Virginia’s
# remaining references are regenerated separately by build_court_updates.
MANUAL = {
    'ct': set(), 'ma': set(), 'mt': set(),
    'nj': {'admission-discipline.md', 'disciplinary-procedure.md'},
    'nc': {'admission-discipline.md', 'disciplinary-procedure.md'},
    'or': set(),
    'pa': set(), 'va': {'admission-discipline.md'},
}
# Other builders take separate inputs for publications recovered later.
SUPPLEMENTS = {
    'as': {'trial-orders.md', 'multiple-clients.md', 'practice.md'}, 'gu': {'imputation.md', 'public-service.md', 'executive.md'},
    'ok': {'title-5.md', 'candidate.md'}, 'md': {'public-advisories.md', 'statutes.md'}, 'de': {'public-advisories.md'},
    'sc': {'state-ethics.md', 'amendment-orders.md'}, 'nh': {'chapter-311.md', 'court-rules.md', 'opinion-locators.md', 'court-review.md'},
    **{code: {'opinion-locators.md'} for code in ('ak', 'nd', 'nm', 'sd')},
    'al': {'ogc-letters.md'},
    'fl': {'court-advisories.md', 'court-admission.md', 'admission-orders.md'},
    'ct': {'bar-examiners.md'},
    'la': {'amendment-orders.md'},
    'tx': {'state-bar-rules.md', 'state-bar-act.md', 'amendment-orders.md'},
    'dc': {'upl-scans.md', 'rule-xi-2008.md', 'conduct-orders.md',
           'discipline-2016.md', 'conduct-2015.md'},
    'nj': {'court-review.md', 'acpe-747.md'},
    'mp': {'amendments.md', 'legal-aid-governance.md', 'screening.md', 'postemployment.md', 'ethics-ruling.md', 'discipline-2019.md'},
    'pr': {'servicio-publico.md', 'ethics-ruling.md', 'discipline-2026.md'},
    'vi': {'federal-prosecutors.md', 'multijurisdictional.md', 'ethics-ruling.md', 'territorial-rule.md'},
    'vt': {'ethics-ruling.md', 'public-advisories.md'},
    'ga': {'admission-rules.md', 'opinions-full.md', 'opinion-status.md'},
    'nc': {'opinions-2026.md'},
    'tn': {'prosecutor-disclosure.md'},
    'ma': {'board-rules.md'},
    'pa': {'court-orders.md'},
    'co': {'opinion-locators.md', 'order-review.md'},
    'hi': {'order-review.md'},
    'in': {'series-review.md'},
    'mi': {'series-review.md', 'temporary-admission.md'},
    'ri': {'series-review.md', 'numbered-2025-26.md', 'competence-order.md'},
    'ia': {'commission-regulations.md'},
    'ky': {'safekeeping.md', 'future-order-2027.md', 'court-review.md', 'recusal.md', 'transition.md'},
    'wy': {'county-client.md', 'public-defense.md', 'order-review.md'},
    'me': {'opinion-221.md', 'opinion-updates.md', 'assistance.md', 'client-protection.md'},
    'ar': {'advisory-leads.md'},
}
# The later builders replace these earlier placeholder files. Compare the
# other base outputs normally, including their separate opinion indexes.
REPLACED = {code: {'opinions-full.md'} for code in ('ar', 'il', 'ks', 'ms', 'wi', 'co', 'nd', 'ut')}
REPLACED['mo'] = {'admission-discipline.md', 'disciplinary-procedure.md', 'opinions-full.md'}
REPLACED['ky'] = {'admission-discipline.md', 'disciplinary-procedure.md', 'opinions-full.md'}
for code in ('ak', 'nh', 'nm', 'sd'):
    REPLACED[code] = {'opinions-full.md'}
for code in ('as', 'gu', 'mp', 'pr', 'vi', 'wy'):
    REPLACED[code] = {'opinions-index.md', 'opinions-full.md'}
BROWSER = {'ms', 'ma', 'dc', 'nh'}
# Older recoveries can contain search pages for a later build without any
# of its source documents. If any new marker is present, run the builder so
# damaged or incomplete inputs remain visible.
LATER_INPUTS = {
    'la': ('court-20261216',), 'tn': ('court-20261216',),
    'wv': ('leo/ocr/scans.json',), 'ut': ('ut15.pdf',),
    'nd': ('nd/advocate.html',), 'wy': ('rule10-2026.pdf',),
    'hi': ('hrpcond_ada.pdf', 'rsch_ada.pdf', 'rdb_ada.pdf', 'db_fo.html'),
    'mp': ('court_rule-r07-u72.pdf', 'Rules of Admission. 2025.08.04.pdf', 'nextgen-order.pdf'),
    'ok': ('trust.pdf', 'rules.pdf', 'post-sitemap*.xml'),
    'sc': ('manifest.json', 'rule-407-*'),
    'vi': ('212.pdf',),
    'vt': ('*.pdf', 'bar-conflicts.html'),
}


def inputs(code):
    if code == 'md':
        return [('md', None)]  # The reviewed notes live in the builder.
    if code == 'tx':
        return [('tx_rules', 'tx/src'), ('tx_opinions', 'tx/ops')]
    if code in {'hi', 'mi'}:
        return [(code, f'{code}/src'), (f'{code}_opinions', f'{code}/src')]
    if code == 'mo':
        return [('mo', 'mo-descrybe/src')]
    return [(code, code + ('/browser' if code in BROWSER else '/src'))]


def copy_input(src, dst):
    if src.resolve() != src or not src.is_dir() or any(p.is_symlink() for p in src.rglob('*')):
        raise ValueError(f'missing folder or symbolic link in {src}')
    shutil.copytree(src, dst)


def compare(code, archive, work):
    refs = LIBRARY / ('ethics-check-' + code) / 'references'
    out = work / 'references'
    if code not in {'md', 'sc', 'vi'}:
        out.mkdir()
    for script, folder in inputs(code):
        cmd = [sys.executable, '-I', '-B', TOOLS / f'build_{script}.py']
        if folder is not None:
            local = work / folder
            if not local.exists():
                copy_input(archive / folder, local)
            cmd.append(local)
        cmd.append(out)
        if code == 'fl':
            copy_input(archive / 'probe', work / 'probe')
            cmd.append(work / 'probe')
        subprocess.run(cmd, cwd=work, check=True, stdout=subprocess.DEVNULL, timeout=180)
    expected = {p.name for p in refs.glob('*.md')}
    # The release comparison report is rebuilt separately from its pinned source records.
    if 'source-review.md' in expected:
        import json
        if code in json.loads((TOOLS / 'us-rebuild.json').read_text(encoding='utf8')):
            expected.remove('source-review.md')
    expected -= SUPPLEMENTS.get(code, set())
    if code in MANUAL:
        expected -= MANUAL[code] | {'opinions-full.md', 'opinions-index.md'}
    actual = {p.name for p in out.glob('*.md')}
    expected -= REPLACED.get(code, set())
    actual -= REPLACED.get(code, set())
    matches = {n for n in expected & actual if (out / n).read_bytes() == (refs / n).read_bytes()}
    return len(matches), sorted((expected | actual) - matches)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('codes', nargs='*')
    args = parser.parse_args()
    codes = sorted(p.stem for p in (TOOLS / 'jurisdictions').glob('??.py')
                   if (LIBRARY / f'ethics-check-{p.stem}' / 'SKILL.md').is_file())
    if not codes or set(args.codes) - set(codes):
        parser.error('Use the repository checkout and a supported two-letter builder code.')
    total = failed = skipped = 0
    for code in args.codes or codes:
        if code in LATER_INPUTS:
            source = args.archive / code / 'src'
            if not any(path for pattern in LATER_INPUTS[code] for path in source.glob(pattern)):
                if args.codes:
                    print(f'{code}: missing inputs in {source}. See tools/README.md.', file=sys.stderr)
                    failed += 1
                else:
                    print(code, 'skipped (no inputs for later build)')
                    skipped += 1
                continue
        try:
            with tempfile.TemporaryDirectory() as tmp:
                count, problems = compare(code, args.archive.resolve(), Path(tmp))
            print(code, count, 'matched', *problems, flush=True)
            total += count
            failed += bool(problems)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            print(code, exc, file=sys.stderr)
            failed += 1
    print(f'{total} identical files, {skipped} skipped, {failed} jurisdictions with errors or differences')
    return int(bool(failed))


if __name__ == '__main__':
    sys.exit(main())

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
# Four early builders generated only source-bearing files. The other files
# are hand-written pointers. Compare only what those scripts actually produce.
MANUAL = {
    'nc': {'admission-discipline.md', 'disciplinary-procedure.md'},
    'pa': set(), 'ut': set(), 'va': {'admission-discipline.md'},
}
BROWSER = {'ms', 'ma', 'dc', 'nh'}


def inputs(code):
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
    out.mkdir()
    for script, folder in inputs(code):
        local = work / folder
        if not local.exists():
            copy_input(archive / folder, local)
        cmd = [sys.executable, '-I', '-B', TOOLS / f'build_{script}.py', local, out]
        if code == 'fl':
            copy_input(archive / 'probe', work / 'probe')
            cmd.append(work / 'probe')
        subprocess.run(cmd, cwd=work, check=True, stdout=subprocess.DEVNULL, timeout=180)
    expected = {p.name for p in refs.glob('*.md')}
    if code in MANUAL:
        expected -= MANUAL[code] | {'opinions-full.md', 'opinions-index.md'}
    actual = {p.name for p in out.glob('*.md')}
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
    total = failed = 0
    for code in args.codes or codes:
        # The original December recovery predates these two builds.
        if not args.codes and code in {'hi', 'mp'} and not (args.archive / code).exists():
            print(code, 'skipped (no local archive for December 12 build)')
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
    print(f'{total} identical files, {failed} jurisdictions with errors or differences')
    return int(bool(failed))


if __name__ == '__main__':
    sys.exit(main())

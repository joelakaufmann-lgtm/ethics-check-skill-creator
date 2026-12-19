"""Make each text edition manifest hold one row per reference file. Run from the repository root."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import international  # noqa: E402

MANY = {'title': None, 'publisher': 'several publishers, each named in the file',
        'url': None, 'edition': 'stated for each document in the file',
        'language': None, 'sha256_original': 'stated for each document in the file',
        'rights': None}


def merged(rows, path):
    first = dict(rows[0])
    if len(rows) > 1:
        for key, fallback in MANY.items():
            values = list(dict.fromkeys(str(r.get(key) or '').strip() for r in rows if r.get(key)))
            if len(values) <= 1:
                continue
            if key == 'title':
                heading = next((l[2:].strip() for l in path.read_text(encoding='utf-8').splitlines()
                                if l.startswith('# ')), '')
                first[key] = f'{heading or path.stem} ({len(rows)} documents)'
            elif key in ('url', 'language'):
                first[key] = values[0] if key == 'url' else ', '.join(values[:4])
            elif key == 'rights':
                first[key] = values[0] if all('no permission' in v.lower() for v in values) else '; '.join(values[:3])
            else:
                first[key] = ', '.join(values) if key == 'publisher' and len(values) <= 3 else fallback
        states = {r.get('status') for r in rows}
        first['status'] = 'bundled' if 'bundled' in states else rows[0].get('status', 'bundled')
    first['bytes'] = path.stat().st_size
    return first


def main():
    problems = []
    for manifest in sorted((ROOT / 'example-skills').glob('ethics-check-*/BUNDLE.json')):
        folder = manifest.parent
        code = folder.name.removeprefix('ethics-check-')
        roles = international.read_profile(international.PROFILES / f'{code}.md')[3]
        data = json.loads(manifest.read_text(encoding='utf-8'))
        groups = {}
        for row in data.get('files', []):
            name = str(row.get('file', ''))
            if not name.startswith('references/'):
                name = 'references/' + name.split('/')[-1]
            row['file'] = name
            groups.setdefault(name, []).append(row)
        files = []
        on_disk = sorted(p for p in (folder / 'references').glob('*') if p.is_file())
        for path in on_disk:
            name = f'references/{path.name}'
            if path.suffix != '.md' or not international.ROLE.fullmatch(path.stem):
                problems.append(f'{code}: unusable file name {path.name}')
                continue
            if path.stem in roles:
                continue
            if name in groups:
                files.append(merged(groups[name], path))
            else:
                heading = next((l[2:].strip() for l in path.read_text(encoding='utf-8').splitlines()
                                if l.startswith('# ')), path.stem)
                files.append({'file': name, 'category': re.sub(r'-\d+$', '', path.stem), 'title': heading,
                              'publisher': 'named in the file', 'edition': 'stated in the file',
                              'rights': 'no permission obtained; publisher terms not reviewed for redistribution',
                              'status': 'bundled', 'bytes': path.stat().st_size})
                problems.append(f'{code}: added unlisted file {path.name}')
        missing = sorted(set(groups) - {f['file'] for f in files} - {f'references/{k}.md' for k in roles})
        for name in missing:
            problems.append(f'{code}: dropped row for missing file {name}')
        data = {'profile': code, 'built': data.get('built') or '2026-12-18', 'files': files,
                'gaps': [g for g in data.get('gaps') or [] if isinstance(g, dict)]}
        manifest.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('\n'.join(problems) or 'No changes outside merging rows')


if __name__ == '__main__':
    main()

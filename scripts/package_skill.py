"""Package only the creator or one finished jurisdiction skill. Requires PyYAML."""
import argparse
import re
import sys
import tempfile
import zipfile
from pathlib import Path

import yaml

# Load only the helper shipped with this packager, never code from the target.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import international


def members(root):
    entry = root / 'SKILL.md'
    if entry.is_symlink() or not entry.is_file() or (root / 'STATUS.md').exists():
        raise ValueError('Expected a finished skill folder with SKILL.md')
    text = entry.read_text(encoding='utf-8')
    match = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    meta = yaml.safe_load(match.group(1)) if match else None
    if not isinstance(meta, dict) or meta.get('name') != root.name:
        raise ValueError('Frontmatter name must match the skill folder')
    desc = meta.get('description')
    if not isinstance(desc, str) or not 0 < len(desc.strip()) < 1024:
        raise ValueError('Expected a description of 1 to 1023 characters')
    creator = root.name == 'ethics-check-skill-creator'
    paths = [entry]
    for name in ['LICENSE.md', 'DISCLAIMER.md', 'BUILD-NOTES.md', 'README.md', 'agents/openai.yaml']:
        if (root / name).is_file():
            paths.append(root / name)
    ref = root / 'references'
    if creator:
        paths += [ref / n for n in ('source-materials-checklist.md', 'extraction-guide.md',
                  'output-skill-template.md', 'state-specific-notes.md', 'international.md',
                  'international-template.md', 'international-sources.csv')]
        profiles = sorted((ref / 'international').glob('*.md'))
        if not profiles:
            raise ValueError('Missing international profiles')
        for profile in profiles:
            international.read_profile(profile)
        paths += profiles
        paths += [root / 'scripts' / name for name in ('build_ethics_skill.sh', 'package_skill.py',
                                                        'international.py')]
        paths += [root / 'tools' / 'README.md', root / 'tools' / 'fetch.sh']
        # Bundle the public inputs used by the shipped builders. Keep the list
        # explicit so local captures and private inventories stay outside the ZIP.
        paths += [root / 'tools' / name for name in (
            'common.py', 'verify.py', 'replay.py', 'stubs_data.py',
            'rebuild_us.py', 'us_review.py', 'us-rebuild.csv', 'us-rebuild.json',
            'maine-attachments.csv', 'maine-marks.json', 'oregon-notice.md',
        )]
        paths += sorted((root / 'tools').glob('build_*.py'))
        paths += sorted((root / 'tools/jurisdictions').glob('*.py'))
    else:
        us = re.fullmatch(r'ethics-check-[a-z]{2}', root.name)
        if not us and not (root.name.startswith('ethics-check-') and
                           international.CODE.fullmatch(root.name.removeprefix('ethics-check-'))):
            raise ValueError('Expected an ethics-check jurisdiction or the creator')
        # The scope section may give the generic naming convention as an example.
        checked = text.replace('`ethics-check-<xx>`', '')
        if re.search(r'\b(?:STUB|TODO)\b|<[A-Z][A-Z0-9_-]+>|<xx>', checked):
            raise ValueError('Unresolved placeholder in SKILL.md')
        paths += sorted(ref.glob('*.md'))
        required = set()
        if us:
            required.update(['disciplinary-procedure.md', 'opinions-full.md', 'opinions-index.md'])
            required.update(['nrpc.md', 'scr.md'] if root.name == 'ethics-check-nv'
                            else ['rpc.md', 'admission-discipline.md'])
        else:
            international.check_guide(root, text)
        required.update(re.findall(r'`(?:references/)?([\w-]+\.md)`', text))
        missing = required - {p.name for p in paths}
        if missing:
            raise ValueError(f'Missing files: {sorted(missing)}')
    for p in paths:
        if p.resolve() != p or not p.is_file() or p.name.startswith('.'):
            raise ValueError(f'Unexpected file or symlink: {p}')
        if p.suffix == '.md':
            body = p.read_text(encoding='utf-8').strip()
            if not body or (p.parent == ref and re.match(r'^#\s+(TODO|STUB)\b', body)):
                raise ValueError(f'Empty or unfinished file: {p}')
    return paths


def package(root, output):
    root = root.resolve()
    paths = members(root)
    output.mkdir(parents=True, exist_ok=True)
    dest = output.resolve() / (root.name + '.skill')
    # Create and test the ZIP before exposing it. Never overwrite a prior build.
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        archive = Path(tmp) / dest.name
        with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as z:
            for p in paths:
                z.write(p, p.relative_to(root.parent))
        with zipfile.ZipFile(archive) as z:
            if z.testzip() or len(z.namelist()) != len(paths):
                raise ValueError('Archive verification failed')
        dest.hardlink_to(archive)
    return dest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('skill', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        print(package(args.skill, args.output))
    except (OSError, ValueError, yaml.YAMLError) as exc:
        parser.error(str(exc))

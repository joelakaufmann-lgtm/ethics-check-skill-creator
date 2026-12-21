"""List or build international lawyer-ethics source guides without network access."""
import argparse
import csv
import datetime
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

REF = Path(__file__).resolve().parents[1] / 'references'
PROFILES = REF / 'international'
CODE = re.compile(r'[a-z]{3}(?:-[a-z0-9]{2,8})?')
ROLE = re.compile(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*')
LINK = re.compile(r'\[[^\]\n]+\]\(([^)\n]+)\)')
ACCESS = {
    'opened': 'Page or document opened',
    'portal': 'Portal only, obtain the text',
    'limited': 'Access limited during review',
    'lead': 'Locator only, direct access unconfirmed',
}


def source_log():
    log = {}
    with (REF / 'international-sources.csv').open(encoding='utf-8', newline='') as fp:
        for row in csv.DictReader(fp):
            url = row['url']
            if url in log or row['access'] not in ACCESS:
                raise ValueError(f'Invalid or repeated source record: {url}')
            log[url] = (datetime.date.fromisoformat(row['reviewed']), row['access'])
    return log


def storage_notes(scope):
    return [p for p in scope.split('\n\n') if p.startswith(('**Storage.**', '**Rights.**'))]


def validate_urls(text, path):
    for url in LINK.findall(text):
        parsed = urlsplit(url)
        if (parsed.scheme != 'https' or not parsed.hostname or parsed.username is not None
                or re.search(r'\s', url)):
            raise ValueError(f'Expected public HTTPS source in {path}: {url}')


def read_profile(path):
    if not CODE.fullmatch(path.stem) or path.is_symlink():
        raise ValueError(f'Invalid profile path {path}')
    header, *parts = path.read_text(encoding='utf-8').strip().split('\n## ')
    title, stamp, scope = header.strip().split('\n\n', 2)
    if (not title.startswith('# ') or not title[2:].strip() or '\n' in title
            or not stamp.startswith('Source review: ') or not scope.strip()):
        raise ValueError(f'Invalid scope in {path}')
    review = datetime.date.fromisoformat(stamp.removeprefix('Source review: '))
    validate_urls(scope, path)
    roles = {}
    for part in parts:
        heading, body = part.strip().split('\n\n', 1)
        key, label = heading.split(' | ', 1)
        urls = LINK.findall(body)
        if not ROLE.fullmatch(key) or key in roles or '\n' in label or not label.strip() or not urls:
            raise ValueError(f'Invalid, duplicate or unsourced role in {path}: {key}')
        validate_urls(body, path)
        roles[key] = (label, body)
    if not roles:
        raise ValueError(f'No professions in {path}')
    return title[2:], review, scope.strip(), roles


def load_bundle(folder):
    """Read the manifest of bundled source texts in a skill folder, if there is one."""
    folder = Path(folder)
    path = folder / 'BUNDLE.json'
    if not path.is_file():
        return None
    data = json.loads(path.read_text(encoding='utf-8'))
    files = data.get('files') if isinstance(data, dict) else None
    if not isinstance(files, list) or not files:
        raise ValueError(f'Empty or invalid bundle manifest: {path}')
    datetime.date.fromisoformat(data.get('built', ''))
    seen = set()
    for row in files:
        name = row.get('file', '') if isinstance(row, dict) else ''
        target = folder / name
        if (not name.startswith('references/') or target.parent != folder / 'references'
                or target.suffix != '.md' or not ROLE.fullmatch(target.stem) or name in seen
                or target.is_symlink() or not target.is_file()):
            raise ValueError(f'Invalid, repeated or missing bundled file in {path}: {name!r}')
        seen.add(name)
    return data


def cell(value):
    """One line of manifest text, safe inside a Markdown list or table."""
    text = re.sub(r'\s+', ' ', str(value or '')).strip()
    text = text.replace('[', '(').replace(']', ')')
    return re.sub(r'([|<>])', r'\\\1', text) or 'not stated'


def bundle_sections(bundle, taken):
    listing, table = [], []
    for row in bundle['files']:
        if row['file'] in taken:
            raise ValueError(f"Bundled file would replace a profession file: {row['file']}")
        scope = ' · '.join(cell(row.get(k)) for k in ('category', 'profession') if row.get(k))
        note = 'status note, no text' if row.get('status') == 'status-note' else cell(row.get('edition'))
        listing.append(f"- [{cell(row.get('title'))}]({row['file']}) · {scope or 'uncategorised'} · "
                       f"{cell(row.get('publisher'))} · {note}")
        table.append(f"| [{cell(row.get('title'))}]({row['file']}) | {scope or 'uncategorised'} | "
                     f"{cell(row.get('publisher'))} | {cell(row.get('edition'))} | "
                     f"{cell(row.get('status'))} | {cell(row.get('rights'))} |")
    gaps = [f"- {' · '.join(cell(g.get(k)) for k in ('category', 'profession') if g.get(k))}: "
            f"{cell(g.get('what'))} Published at: {cell(g.get('where'))}"
            for g in bundle.get('gaps') or [] if isinstance(g, dict)]
    return listing, table, gaps


def render(path, license_text=None, bundle=None):
    title, review, scope, roles = read_profile(path)
    refs = {}
    links = []
    records = {}
    log = source_log()
    for source in (scope, *(body for _, body in roles.values())):
        for citation in LINK.finditer(source):
            url = citation[1]
            if url in log:
                date, state = log[url]
                status = f'{date} | {ACCESS[state]}'
            else:
                status = '— | Unchecked'
            records.setdefault(url, f'| {citation[0]} | {status} |')
    for key, (label, body) in roles.items():
        name = f'references/{key}.md'
        links.append(f'- [{label}]({name})')
        refs[name] = f"""# {title} · {label}

Source review on {review} by web search of official publications and inspection where accessible. These are research leads. No source text was retrieved for redistribution. Edition, effective dates, later changes and completeness remain to be verified at the cited publishers.

{body}
"""
    template = (REF / 'international-template.md').read_text(encoding='utf-8')
    has_lessons = any('### Lessons from decisions' in body for _, body in roles.values())
    decision_note = (' Use the selected practice lessons to frame questions. Check each finding, '
                     'its limits and any appeal before relying on it.' if has_lessons else '')
    contents = ('original research instructions, selected practice lessons and citations'
                if has_lessons else 'original instructions and bibliographic pointers only')
    coverage = ('Selected decisions inform the research questions. No publisher text is bundled.'
                if has_lessons else 'No substantive text is bundled.')
    disclosure = ('It includes selected practice lessons and publication leads.'
                  if has_lessons else 'It contains publication leads only.')
    storage = ''.join(part + '\n\n' for part in storage_notes(scope))
    directory = '\n'.join(links)
    checks = '\n'.join(records.values())
    skill = template.format(code=path.stem, title=title, review=review, scope=scope,
                            roles=', '.join(label for label, _ in roles.values()),
                            links=directory, decision_note=decision_note)
    reuse = f"""{coverage} Confidentiality, current-client conflicts, safekeeping, admission, discipline, decisions, guidance, privilege and anti-money-laundering coverage all require live verification. No decision series has been indexed. Pinpoints are search aids. An instrument year, consolidation or announcement does not establish the applicable edition or commencement.

Access and reproduction rights have not been cleared for copying any publisher’s text. This build contains {contents}. Check each publisher’s terms, access restrictions and attribution requirements before collecting or redistributing material. Record any later verification separately for each source and language."""
    if bundle is not None:
        built = bundle['built']
        collection = f'on {built}'
        update = ''
        if bundle.get('updated'):
            date = datetime.date.fromisoformat(bundle['updated'])
            collection = f'on {built} and updated on {date}'
            update = f"\n\n**{date} update.** {bundle['update_note']} Earlier access results describe the original review."
        listing, table, gaps = bundle_sections(bundle, refs)
        open_items = '\n'.join(gaps) or '- None recorded.'
        swaps = [
            (f'**Source guide only.** This skill contains official publication leads and research instructions.{decision_note} It includes no rule text or decisions. [Build notes](BUILD-NOTES.md) record the limits of the {review} source review.',
             f'**Text edition.** This skill bundles source texts collected {collection}, with publication leads and research instructions.{decision_note} Each bundled file states its publisher, edition, retrieval date and rights status. A bundled text is a dated copy. It does not establish the law in force. [Build notes](BUILD-NOTES.md) record coverage, gaps and the limits of the {review} source review.{update}'),
            ('If offline without verified primary text, give only the scope, missing sources and research steps. Withhold conclusions until the relevant authority is available.',
             'Quote a bundled text with its edition and retrieval date, and check the official publication for later changes before giving a conclusion. Where a category is not bundled, give only the scope, missing sources and research steps.'),
            ('\n## Research and answer\n',
             '\n## Bundled texts\n\n' + '\n'.join(listing) + '\n\nNot bundled:\n\n' + open_items
             + '\n\nDisciplinary decisions that name individuals are indexed without their text.\n\n## Research and answer\n'),
        ]
        for old, new in swaps:
            if skill.count(old) != 1:
                raise ValueError('The international template no longer matches the text edition wording')
            skill = skill.replace(old, new)
        lead = 'These are research leads. No source text was retrieved for redistribution.'
        refs = {name: body.replace(lead, 'These are research leads. Bundled texts are listed in the skill instructions.')
                for name, body in refs.items()}
        disclosure = f'It includes source texts collected {collection}, which may be incomplete or out of date.'
        reuse = f"""Source texts collected {collection} are bundled as listed below.{update} Each file records its publisher, address, edition as printed, retrieval date, method and the SHA-256 of the original. Collection was automated and the text was converted mechanically. Compare any passage with the official publication before relying on it. An instrument year, consolidation or announcement does not establish the applicable edition or commencement.

| Bundled file | Category | Publisher | Edition as printed | Status | Rights |
|---|---|---|---|---|---|
{chr(10).join(table)}

Not bundled:

{open_items}

No publisher permission has been obtained for a bundled text unless its file quotes an open licence. The project owner decided on {built} to include these texts in a free public research library and to seek permissions afterwards. Third-party text remains the property of its publisher and is outside the library licence. Disciplinary decisions that name individuals are indexed without their text."""
        if update:
            reuse = reuse.replace(
                'No publisher permission has been obtained for a bundled text unless its file quotes an open licence.',
                'Check each source for an open licence or statutory exclusion. No individual permissions are recorded.')
            reuse = reuse.replace('Third-party text remains the property of its publisher and is outside the library licence.',
                                  'The library licence does not restrict reuse of legislation or third-party works.')
    files = {
        'SKILL.md': skill,
        **refs,
        'BUILD-NOTES.md': f"""# {title} · Source guide

Source review on {review}. Web searches identified official publications or official directories. See the following records for publishers, identifiers, links and local limitations.

{storage}{directory}

| Publication or directory | Review date | Access |
|---|---|---|
{checks}

Opening a page confirms only that it returned content during review. It may be an index or an older version. A limited result may reflect a restriction on automated access. Use a permitted official route to verify the original.

## Coverage and reuse

{reuse}
""",
        'DISCLAIMER.md': f"""# {title} · Disclaimer

This research aid provides no legal advice and creates no lawyer-client relationship. {disclosure} Sources may be incomplete, inaccessible, amended or superseded. Verify the original authority and consult qualified local counsel before acting. Never submit client information or privileged material.

The authors and contributors disclaim warranties and liability for reliance on this tool to the extent permitted by law. Third-party content remains subject to its publisher’s terms.
""",
    }
    if license_text is not None:
        if not license_text.strip():
            raise ValueError('A licence file cannot be empty')
        files['LICENSE.md'] = license_text
    return files


def check_guide(root, text):
    """Check the profile's profession boundaries as well as links in an edited guide."""
    root = root.resolve()
    refs = root / 'references'
    code = root.name.removeprefix('ethics-check-')
    if not CODE.fullmatch(code) or ('-' not in code and any(PROFILES.glob(f'{code}-*.md'))):
        raise ValueError(f'Bad international code {code}')
    linked = {url for url in LINK.findall(text) if url.startswith('references/')}
    if not linked:
        raise ValueError('Expected at least one linked profession file')
    extras = {f'references/{p.name}' for p in refs.glob('*.md')} - linked
    if extras:
        raise ValueError(f'Unlinked references would be packaged: {sorted(extras)}')
    profile = PROFILES / f'{code}.md'
    required = {'BUILD-NOTES.md', 'DISCLAIMER.md'}
    bodies = {}
    # Bundled publisher text may print angle-bracket tokens of its own.
    bundle = load_bundle(root)
    verbatim = {row['file'] for row in bundle['files']} if bundle else set()
    for link in required | linked:
        p = root / link
        if (link in linked and (p.parent != refs or p.suffix != '.md' or not ROLE.fullmatch(p.stem))
                or not p.is_file() or p.resolve() != p):
            raise ValueError(f'Invalid or missing file {link}')
        body = p.read_text(encoding='utf-8').strip()
        unfinished = r'^#+\s*(?:TODO|STUB)\b' if link in verbatim else r'^(?:#+\s*)?(?:TODO|STUB)\b|<[A-Z][A-Z0-9_-]+>'
        if not body or re.search(unfinished, body, re.M):
            raise ValueError(f'Empty or unfinished file {link}')
        bodies[link] = body
    if profile.exists():
        title, _, scope, roles = read_profile(profile)
        for note in storage_notes(scope):
            if note not in text or note not in bodies['BUILD-NOTES.md']:
                raise ValueError(f'Missing storage or rights notice for {code}')
        notes = set(LINK.findall(bodies['BUILD-NOTES.md']))
        for key, (label, _) in roles.items():
            name = f'references/{key}.md'
            if name not in linked:
                raise ValueError(f'Missing profession link: {name}')
            if bodies[name].splitlines()[0] != f'# {title} · {label}':
                raise ValueError(f'Wrong jurisdiction or profession in {name}')
            sources = set(LINK.findall(bodies[name]))
            if not sources or not sources <= notes or name not in notes:
                raise ValueError(f'Missing publication records for {name}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    listing = sub.add_parser('list', help='List supported codes, optionally by three-letter prefix')
    listing.add_argument('market', nargs='?')
    build = sub.add_parser('build', help='Write new skills without overwriting existing ones')
    build.add_argument('output', type=Path)
    build.add_argument('codes', nargs='*')
    build.add_argument('--all', action='store_true')
    build.add_argument('--license', type=Path, help='Licence chosen for the output')
    refresh = sub.add_parser('refresh', help='Regenerate the instructions of existing library guides in place')
    refresh.add_argument('library', type=Path)
    refresh.add_argument('codes', nargs='+')
    refresh.add_argument('--license', type=Path, help='Licence chosen for the output')
    args = parser.parse_args()
    profiles = {p.stem: p for p in sorted(PROFILES.glob('*.md'))}
    try:
        if args.action == 'list':
            selected = [c for c in profiles if not args.market or c.split('-')[0] == args.market]
            if not selected:
                parser.error('Unknown market. Use list without a filter to see supported codes.')
            for code in selected:
                title, review, _, roles = read_profile(profiles[code])
                print(f"{code:10} {title} ({', '.join(roles)})  {review}")
            return
        if args.action == 'refresh':
            license_text = args.license.read_text(encoding='utf-8') if args.license else None
            for code in args.codes:
                folder = args.library / f'ethics-check-{code}'
                if code not in profiles or folder.is_symlink():
                    parser.error(f'Unknown code or unusable folder for {code!r}')
                files = render(profiles[code], license_text, load_bundle(folder))
                (folder / 'references').mkdir(parents=True, exist_ok=True)
                for name, content in files.items():
                    (folder / name).write_text(content, encoding='utf-8')
                print(folder)
            return
        if bool(args.codes) == args.all:
            parser.error('Specify one or more exact codes or --all.')
        codes = list(profiles) if args.all else args.codes
        if len(set(codes)) != len(codes) or not codes:
            parser.error('Select distinct codes from the list.')
        license_text = args.license.read_text(encoding='utf-8') if args.license else None
        builds = {}
        for code in codes:
            if code not in profiles:
                parser.error(f'Unknown or ambiguous code {code!r}. See list for exact codes.')
            folder = args.output / f'ethics-check-{code}'
            if folder.exists() or folder.is_symlink():
                parser.error(f'Already exists: {folder}')
            builds[folder] = render(profiles[code], license_text)
        for folder, files in builds.items():
            folder.mkdir(parents=True)
            (folder / 'references').mkdir()
            for name, content in files.items():
                (folder / name).write_text(content, encoding='utf-8')
            print(folder)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()

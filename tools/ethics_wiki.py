"""Check the project wiki, refresh its offline reader, or build GitHub Pages.

Run from the checkout with Python 3.10+ and PyYAML. Rendering also needs Pandoc.
Build the reader and its downloadable .skill archives together. The notes,
example skills and append-only LegalQuants history are inputs.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import package_skill

WIKI = ROOT / 'wiki'
LIB = ROOT / 'example-skills'
OUTPUT = ROOT / 'outputs' / 'ethics-wiki.html'
LINK = re.compile(r'\[([^\]\n]+)\]\(([^)\n]+)\)')
OPEN = '> **Open question.** '
META = re.compile(r'^---\n(.*?)\n---\n', re.S)


def read_notes():
    notes = {}
    for file in sorted(WIKI.rglob('*.md')):
        path = file.relative_to(WIKI).as_posix()
        if file.name in ('index.md', 'log.md') or path.startswith('.'):
            continue
        text = file.read_text(encoding='utf-8')
        header = META.match(text)
        if not header:
            raise ValueError(f'Missing metadata in {path}')
        info = yaml.safe_load(header[1])
        if (info['type'] == 'Position' or info.get('pending') or
                info.get('status') == 'deprecated' or 'positions' in file.parts):
            continue
        if file.is_symlink() or not file.resolve().is_relative_to(WIKI):
            raise ValueError(f'Unexpected note path {path}')
        notes[path] = dict(info, path=path, body=text[header.end():].strip())
    return notes


def listing(notes, prefix):
    return sorted((n for path, n in notes.items() if path.startswith(prefix + '/')),
                  key=lambda n: n['title'].casefold())


def change_log(notes):
    """Group entries from the append-only record without including private notes."""
    dates = defaultdict(lambda: defaultdict(list))
    labels = {'create_note': 'Added', 'update_note': 'Updated'}
    for line in (WIKI / '.wiki/history.jsonl').read_text(encoding='utf-8').splitlines():
        record = json.loads(line)
        path = record.get('note')
        if path in notes:
            label = labels.get(record['op'], 'Changed')
            bucket = dates[record['ts'][:10]][label]
            if path not in bucket:
                bucket.append(path)
    result = ['# Wiki history', '', '[Home](index.md) · [Open questions](review/index.md)', '',
              'Changes to published notes, grouped by UTC date. The dates describe edits to '
              'the wiki. Use the underlying records for edition and effective dates.', '']
    for day, groups in sorted(dates.items(), reverse=True):
        result.extend([f'## {day}', ''])
        for label, paths in groups.items():
            result.extend([f'### {label} ({len(paths)})', ''])
            for path in paths:
                note = notes[path]
                result.append(f"- [{note['title']}]({path}) — {note['description']}")
            result.append('')
    return result


INTERNATIONAL = ('Source guide', 'Text edition')


def render_indexes(notes):
    places = listing(notes, 'jurisdictions')
    topics = listing(notes, 'topics')
    us = [n for n in places if n['coverage'] not in INTERNATIONAL]
    intl = [n for n in places if n['coverage'] in INTERNATIONAL]
    counts = Counter(n['coverage'] for n in us)
    stubs = [n for n in us if n['coverage'] == 'Stub']
    markets = len({n['code'].split('-')[0] for n in intl})
    roles = sum(int(n['roles']) for n in intl)
    lessons = sum(int(n['lessons']) for n in intl)

    def entry(n, prefix='../'):
        return f"[{n['title']}]({prefix}{n['path']})"

    def links(group, prefix='../'):
        return ' · '.join(entry(n, prefix) for n in group)

    home = ['---', 'okf_version: "0.2"', '---', '', '# Lawyer ethics wiki', '',
            f"Find a skill, see what it contains and follow the evidence behind a citation. "
            f"Start with **{len(us)} U.S. entries** or **{len(intl)} international guides** "
            f"covering {markets} markets and {roles} professional references.", '',
            '[Jurisdiction directory](jurisdictions/index.md) · [Research topics](topics/index.md) · '
            '[Open questions](review/index.md) · [Sources](sources/index.md) · [History](log.md)', '',
            '> **Coverage is a snapshot.** Verify the governing authority, forum and edition for the '
            'date of conduct. The labels below describe the library. '
            'A complete skill can include only a single, narrowly scoped advisory.', '']
    # Each audited note carries a source link and a specific research check.
    def checks(heading):
        pattern = re.compile(r'^## ' + re.escape(heading) + r'\n\n(.+)$', re.M)
        return [(n, point[1]) for n in us if (point := pattern.search(n['body']))]

    reviewed = checks('December 16, 2026 source check')
    opinions = checks('Opinion reuse review')
    authority = checks('Authority and scope review')
    advisories = checks('Advisory opinion review')
    provenance = checks('Opinion source review')
    reconciled = checks('Coverage reconciliation')
    recovery = checks('Source recovery')
    december = checks('December 20, 2026 source review')
    state_checks = checks('U.S. rebuild')
    home.extend(['**[50-state rebuilds](rebuild/index.md)** · [First-pass review of all 56 U.S. skills](us-review/index.md)', '',
                 'Compare rule editions, publication dates and the remaining limits for each state.', ''])
    rebuilds = ['# U.S. state rebuilds · December 20, 2026', '',
                '[Home](../index.md) · [First pass](../us-review/index.md) · '
                '[Choosing an edition](../topics/editions.md) · [How to reproduce the builds](../../tools/README.md)', '',
                'Start with Nevada, then choose a state. The middle column identifies the sources used. '
                'A rebuild can combine a freshly downloaded rulebook, a saved edition, selected orders and older opinions. '
                'Check amendments, the forum and the conduct date before citing any provision.', '',
                'The District of Columbia and the five territories remain in the [first-pass review](../us-review/index.md).', '',
                '| State | Rebuild scope | Finding and next check |', '|---|---|---|']
    for note, point in sorted(state_checks, key=lambda x: (x[0]['code'] != 'nv', x[0]['title'])):
        basis = re.search(r'^\*\*Source basis\.\*\* (.+)$', note['body'], re.M)
        if not basis:
            raise ValueError(f"{note['code']}: missing rebuild scope")
        rebuilds.append(f'| {entry(note)} | {basis[1]} | {point} |')
    review_us = ['# U.S. source review · December 20, 2026', '',
                 '[Home](../index.md) · [Nevada](../jurisdictions/nv.md) · [Review methods](../../docs/us-source-review.md)', '',
                 'Rebuild identifies regenerated sources. Comparison identifies a specific match or discrepancy. '
                 'Publication identifies a targeted publisher check. Open each skill’s build notes for local rule locations. '
                 'Verify later orders and the dates in question before relying on a provision.', '',
                 '| Jurisdiction | Finding and next check |', '|---|---|']
    review_us[2] += ' · [Later state rebuilds](../rebuild/index.md)'
    review_us.extend(f"| {entry(n)} | {point} |" for n, point in december)
    home.extend(['**[Source recovery](recovery/index.md)** · [Search Maine’s opinion archive](maine/index.md)', '',
                 'Read the recovered text of Opinion 221, trace the adoption of Rule 5(d) in the '
                 'Northern Mariana Islands or check Kentucky’s rules on client property.', '',
                 links((n for n, _ in recovery), ''), '',
                 '[Coverage reconciliation](reconciliation/index.md) · [Opinion source review](provenance/index.md) · '
                 '[Advisory opinion review](advisories/index.md) · [Authority and scope review](authority/index.md) · '
                 '[Opinion reuse review](reuse/index.md) · [U.S. coverage review](coverage/index.md)', ''])
    recovered = ['# Source recovery', '',
                 '[Home](../index.md) · [Maine opinion archive](../maine/index.md) · '
                 '[Remaining research](../../docs/jurisdictions-needed.md)', '',
                 'December 17, 2026 · Download the updated skills here. Check the edition and the '
                 'issuer’s treatment of older material before relying on a text.', '',
                 '## Three updated jurisdictions', '',
                 '| Jurisdiction | Source and next check |', '|---|---|']
    recovered.extend(f"| {entry(n)} | {point} |" for n, point in recovery)
    guide = (LIB / 'ethics-check-me/references/opinion-updates.md').read_text(encoding='utf-8')
    title, _, body = guide.partition('\n\n')
    archive = [title, '', '[Maine](../jurisdictions/me.md) · [Source recovery](../recovery/index.md) · '
               '[Opinion 221 research notes](../../example-skills/ethics-check-me/references/opinion-221.md)', '',
               body.strip()]
    additions = [(n, p) for n, p in reconciled if n['code'] != 'me']
    maine = [(n, p) for n, p in reconciled if n['code'] == 'me']
    reconciliation = ['# Coverage reconciliation', '',
                      '[Home](../index.md) · [All jurisdictions](../jurisdictions/index.md) · '
                      '[Remaining research](../../docs/jurisdictions-needed.md)', '',
                      f'December 17, 2026 · **{counts["Complete"]} complete** by category · '
                      f'**{counts["Partial"]} partial** across {len(us)} U.S. jurisdictions.', '',
                      'Each package has material on conduct, admission, discipline and opinions. '
                      'Three additions concern Legal Services Corporation funding or governance. '
                      'The Virgin Islands opinion concerns federal prosecutors in 1977. '
                      'None supplies a local bar opinion series. Check the issuer, role and date before relying on advice.', '',
                      '[How to read an opinion](../topics/opinions.md) · '
                      '[Reuse conditions](../../example-skills/TERMS-AUDIT.md) · '
                      '[Previous review](../provenance/index.md)']
    reconciliation.extend(['', '[Newer source checks and downloads](../recovery/index.md) · '
                           '[Maine opinion archive](../maine/index.md)'])
    for title, rows in [('New advisory coverage', additions), ('Maine coverage audit', maine)]:
        reconciliation.extend(['', f'## {title} · {len(rows)}', '',
                               '| Jurisdiction | Source and next check |', '|---|---|'])
        reconciliation.extend(f"| {entry(n)} | {point} |" for n, point in rows)
    source_review = ['# Opinion source review', '',
                     '[Home](../index.md) · [All jurisdictions](../jurisdictions/index.md) · '
                     '[Remaining research](../../docs/jurisdictions-needed.md)', '',
                     f'December 17, 2026 · **{len(provenance)} previously partial skills** reviewed. '
                     f'The U.S. directory lists **{counts["Complete"]} complete** and **{counts["Partial"]} partial**. '
                     'These earlier findings are grouped by current status. See the [coverage reconciliation](../reconciliation/index.md) for updates.', '',
                     'Complete means the package has some material on conduct, admission, discipline and opinions. '
                     'Check each opinion’s issuer, date, client and later history. '
                     'A court decision alone or an index leaves the advisory category open.', '',
                     '[How to read an opinion](../topics/opinions.md) · '
                     '[Reuse conditions](../../example-skills/TERMS-AUDIT.md) · '
                     '[Previous review](../advisories/index.md)']
    latest = ['# Advisory opinion review', '',
              '[Home](../index.md) · [All jurisdictions](../jurisdictions/index.md) · '
              '[Remaining research](../../docs/jurisdictions-needed.md)', '',
              f'December 17, 2026 · **{len(advisories)} previously partial skills** reviewed. '
              f'The U.S. directory now lists **{counts["Complete"]} complete** and **{counts["Partial"]} partial**.', '',
              'Earlier findings are grouped by current coverage. See the [coverage reconciliation](../reconciliation/index.md).', '',
              'Complete means the skill has some conduct, admission, discipline and advisory material. '
              'Check the role, date and issuer. Public employment and judicial ethics can impose duties '
              'separate from a lawyer’s obligations to a client.', '',
              '[How to read an opinion](../topics/opinions.md) · [Reuse conditions](../../example-skills/TERMS-AUDIT.md) · '
              '[Previous review](../authority/index.md)']
    scope = ['# Authority and scope review', '',
             '[Home](../index.md) · [All jurisdictions](../jurisdictions/index.md) · '
             '[Remaining research](../../docs/jurisdictions-needed.md)', '',
             f'December 16, 2026 · **{len(authority)} previously partial skills** reviewed. '
             'Earlier findings are grouped by current coverage. See the [latest review](../reconciliation/index.md) for updates.', '',
             'Complete means at least some conduct, admission, discipline and advisory material is included. '
             'For public lawyers, check statutory restrictions separately from professional conduct rules. '
             'Confirm the date, issuer, scope and [reuse conditions](../../example-skills/TERMS-AUDIT.md).']
    reuse = ['# Opinion reuse review', '',
             '[Home](../index.md) · [Latest review](../reconciliation/index.md) · '
             '[Remaining research](../../docs/jurisdictions-needed.md)', '',
             f'December 16, 2026 · **{len(opinions)} previously partial skills** reviewed. '
             'These earlier findings are grouped by current coverage. Open a jurisdiction for subsequent recoveries.', '',
             'Complete means the download includes some material in each of four categories. '
             'Check the issuer and time period before using an opinion. Court decisions discussing advice '
             'and links to an index alone do not fill the opinion category.', '',
             'Check [publisher restrictions](../../example-skills/TERMS-AUDIT.md) before sharing. '
             'Retain the entire Oregon notice for informational, noncommercial use. '
             'Credit the North Carolina State Bar when reprinting its adopted opinions.']
    coverage = ['# U.S. coverage review', '', '[Home](../index.md) · [All jurisdictions](../jurisdictions/index.md) · '
                '[Opinion reuse review](../reuse/index.md) · [Remaining research](../../docs/jurisdictions-needed.md)', '',
                f'December 16, 2026 · Reviewed **{len(reviewed)} previously partial skills**. '
                f'The full directory now lists {counts["Complete"]} complete and {counts["Partial"]} partial.', '',
                'Earlier findings are grouped by current status. See the [coverage reconciliation](../reconciliation/index.md) for updates.', '',
                'A complete skill has material for conduct, admission, discipline and opinions. '
                'An index alone leaves a gap. Check the date, issuing body, amendments and any limits on reuse. '
                'Select the jurisdiction to inspect its references or download the package directly.']
    for status, heading in [('Complete', 'Now complete by category'), ('Partial', 'Still partial')]:
        for page, rows in [(coverage, reviewed), (reuse, opinions), (scope, authority), (latest, advisories),
                           (source_review, provenance)]:
            group = [(n, point) for n, point in rows if n['coverage'] == status]
            if not group:
                continue
            page.extend(['', f'## {heading} · {len(group)}', '',
                         '| Jurisdiction | Source and next check |', '|---|---|'])
            page.extend(f"| {entry(n)} | {point} |" for n, point in group)
    home.extend(['## Start with a question', ''])
    guides = ['# Research topics', '', '[Home](../index.md) · [Jurisdictions](../jurisdictions/index.md)', '']
    for n in topics:
        home.append(f"- {entry(n, '')} — {n['description']}")
        guides.extend([f"## {entry(n)}", '', n['description'], '',
                       links(p for p in places if '../' + p['path'] in n['body']), ''])
    home.extend(['', '## United States', '',
                 f"**{counts['Complete']} complete** by category · **{counts['Partial']} partial** · "
                 f"**{len(us)-len(stubs)} installable**. Check edition limits even when every category has material.", ''])
    directory = ['# Jurisdiction and skill directory', '',
                 '[Home](../index.md) · [Source recovery](../recovery/index.md) · [Coverage reconciliation](../reconciliation/index.md) · [Opinion source review](../provenance/index.md) · [Advisory opinion review](../advisories/index.md) · [Authority and scope review](../authority/index.md) · [Opinion reuse review](../reuse/index.md) · [Open questions](../review/index.md) · [Source records](../sources/index.md)', '',
                 '## United States', '',
                 'Choose a jurisdiction to see its files. “Texts” means at least some opinion material '
                 'is present, possibly for a specialist committee only. Check revisions and gaps. '
                 '“Index only” includes number lists and links to the original publications.', '',
                 '| Jurisdiction | Code | Coverage | Opinions | Research check |',
                 '|---|---|---|---|---|']
    for n in us:
        home.append(f"- {entry(n, '')} · {n['coverage']} — {n['description']}")
        directory.append(f"| {entry(n)} | `{n['code']}` | {n['coverage']} | "
                         f"{n.get('opinions','—')} | {n['description']} |")
    home.extend(['', '## International guides', '',
                 'Select the legal system and professional role first. A text edition bundles dated copies '
                 'of source texts. Check the official publication before relying on one. Bundled texts have '
                 'no publisher permission unless a file quotes an open licence.', ''])
    directory.extend(['', '## International guides', '',
                      f'{roles} role references and {lessons} selected practice lessons. A zero means '
                      'the guide contains no selected lessons. It says nothing about the existence of decisions.', '',
                      '| Forum | Code | Roles | Lessons | Research check |', '|---|---|---|---|---|'])
    for n in intl:
        home.append(f"- {entry(n, '')} — {n['description']}")
        directory.append(f"| {entry(n)} | `{n['code']}` | {n['roles']} | "
                         f"{n['lessons']} | {n['description']} |")
    home.extend(['', '## About the collection', '',
                 '[Creator skill](../SKILL.md) · [Maintaining the wiki](AGENTS.md) · '
                 '[Project disclaimer](../DISCLAIMER.md) · [Library licence](../example-skills/LICENSE.md)'])

    review = ['# Open questions', '', '[Home](../index.md) · [All source records](../sources/index.md)', '',
              'Start here before quoting from a snapshot. Each entry links to the files needed to '
              'resolve the question.', '', '## Conflicting or incomplete records', '']
    for n in places:
        for line in n['body'].splitlines():
            if line.startswith(OPEN):
                review.append(f"- **{entry(n)}** — {line[len(OPEN):]}")
    review.extend(['', '## Where a source is missing', ''])
    if stubs:
        review.extend(['**Stubs** — ' + links(stubs), ''])
    review.extend(['**U.S. coverage** — [Source recovery](../recovery/index.md) · [Coverage reconciliation](../reconciliation/index.md) · [Opinion source review](../provenance/index.md) · [Advisory opinion review](../advisories/index.md) · [Authority and scope review](../authority/index.md) · [Opinion reuse review](../reuse/index.md) · [Review 47 updated skills](../coverage/index.md) · [Remaining work by jurisdiction](../../docs/jurisdictions-needed.md) · [Source collection plan](../../docs/us-completion-plan.md)', '',
                   '**Unconfirmed connector copies** — [Kentucky](../jurisdictions/ky.md), '
                   '[Missouri](../jurisdictions/mo.md) and [New Jersey](../jurisdictions/nj.md) '
                   'have conduct text awaiting confirmation. Also verify the Kentucky and Missouri admission and discipline excerpts, New Jersey’s Part I rules '
                   'and [New Hampshire’s](../jurisdictions/nh.md) discipline and admission rules against the courts. '
                   '[Georgia](../jurisdictions/ga.md) flags five judicial research copies. '
                   'See the [library warnings](../../example-skills/README.md).', '',
                   '**International gaps** — each text edition lists the categories it does not bundle in its '
                   'build notes. Sources that refused automated access are in the '
                   '[hand-download list](../../docs/international-hand-downloads.md).', '',
                   '**Hong Kong** — the [Hong Kong record](../jurisdictions/hkg.md) bundles texts without '
                   'publisher permission. The Bar’s notice prohibits permanent storage of its website material.', '',
                   '## Which U.S. skills contain some opinion text?', '',
                   'The file name alone is unreliable. [Check the issuer, date and revision](../topics/opinions.md).', ''])
    for category in ('Texts', 'Index only', 'No texts'):
        rows = [n for n in us if n.get('opinions') == category]
        if rows:
            review.extend([f"**{category} ({len(rows)})** — {links(rows)}", ''])

    sources = ['# Source catalogue', '', '[Home](../index.md) · [Review queue](../review/index.md) · '
               '[How to maintain the wiki](../AGENTS.md)', '',
               'Use the build or status record to see the publisher, edition, omissions and access history. '
               'Each jurisdiction page links to the underlying files. The verification date in note '
               'metadata records a check of local files only.', '',
               '## Library records', '',
               '- [U.S. coverage](../../example-skills/README.md) · [Outstanding sources](../../example-skills/DOWNLOADS-NEEDED.md) · [Terms audit](../../example-skills/TERMS-AUDIT.md)',
               '- [International directory](../../example-skills/INTERNATIONAL.md) · [Publication access](../../references/international-sources.csv) · [Instrument inventory](../../example-skills/international-instruments.csv)',
               '- [Private collection summary](../../example-skills/INTERNATIONAL-COLLECTION.md) · [Reuse and edition review](../../example-skills/INTERNATIONAL-REVIEW.md) · [Decision lessons](../../example-skills/INTERNATIONAL-PRINCIPLES.md)',
               '- [Creator](../../SKILL.md) · [Source checklist](../../references/source-materials-checklist.md) · [Builder documentation](../../tools/README.md)', '',
               '## Records by page', '', '| Wiki page | Evidence |', '|---|---|']
    for n in topics + places + [notes['AGENTS.md']]:
        records = ' · '.join(f"[{s['title']}]({s['resource'] if s['resource'].startswith('https://') else '../'+s['resource']})"
                              for s in n['sources'])
        sources.append(f'| {entry(n)} | {records} |')
    return {key: '\n'.join(value).strip()+'\n' for key,value in {
        'index.md':home, 'topics/index.md':guides, 'jurisdictions/index.md':directory,
        'coverage/index.md':coverage, 'reuse/index.md':reuse, 'authority/index.md':scope,
        'advisories/index.md':latest,
        'provenance/index.md':source_review, 'reconciliation/index.md':reconciliation,
        'us-review/index.md':review_us, 'rebuild/index.md':rebuilds,
        'recovery/index.md':recovered, 'maine/index.md':archive, 'review/index.md':review,
        'sources/index.md':sources, 'log.md':change_log(notes)}.items()}


def resolve(path, target):
    """Resolve project links from the containing note, never from the reader."""
    url = urlsplit(target)
    if url.scheme == 'https' and url.netloc:
        return target
    if url.scheme or url.netloc or target.startswith('/') or not url.path:
        raise ValueError(f'{path}: unsupported link {target}')
    dest = (WIKI / path).parent / url.path
    if not dest.resolve().is_relative_to(ROOT):
        raise ValueError(f'{path}: link outside project {target}')
    return os.path.relpath(dest, WIKI)


def validate(notes, pages):
    errors = []
    graph = defaultdict(set)
    for path, text in pages.items():
        for _, target in LINK.findall(text):
            name = resolve(path, target)
            if name in pages:
                graph[path].add(name)
            elif not name.startswith('https://') and not (
                    name.startswith('../') and (WIKI / name).is_file()):
                errors.append(f'{path}: broken link {target}')
    seen = set()
    todo = ['index.md']
    while todo:
        path = todo.pop()
        if path not in seen:
            seen.add(path)
            todo.extend(graph[path] - seen)
    if missing := pages.keys() - seen:
        errors.append(f'Unreachable pages: {sorted(missing)}')
    for path, note in notes.items():
        if not note.get('sources') or not note['body'].startswith('# ' + note['title'] + '\n'):
            errors.append(f'{path}: check heading and sources')
        for source in note['sources']:
            if source.get('kind') == 'authorised-local':
                file = WIKI / resolve('index.md', source['resource'])
                if not file.is_file() or sha256(file.read_bytes()).hexdigest() != source.get('sha256'):
                    errors.append(f"{path}: review changed source {source['resource']}")
    statuses = dict(re.findall(r'\(ethics-check-([a-z]{2})/[^)]*\) \| (Complete|Partial|Stub) \|',
                               (LIB / 'README.md').read_text(encoding='utf-8')))
    for profile in (ROOT / 'references/international').glob('*.md'):
        statuses[profile.stem] = ('Text edition' if (LIB / f'ethics-check-{profile.stem}' / 'BUNDLE.json').is_file()
                                  else 'Source guide')
    folders = {folder.name.removeprefix('ethics-check-'): folder for folder in
               LIB.glob('ethics-check-*') if folder.is_dir()}
    if set(statuses) != set(folders):
        errors.append(f'Undocumented or missing skill folders: {sorted(statuses.keys() ^ folders.keys())}')
    actual = {n['code']:n['coverage'] for n in listing(notes, 'jurisdictions')}
    if statuses != actual:
        errors.append(f'Review coverage: {sorted(set(actual.items()) ^ set(statuses.items()))}')
    for code, folder in folders.items():
        path = f'jurisdictions/{code}.md'
        note = notes.get(path, {})
        links = {resolve(path, target) for _,target in LINK.findall(note.get('body', ''))}
        stub = statuses.get(code) == 'Stub'
        expected = [folder / 'STATUS.md'] if stub else [
            folder / 'SKILL.md', folder / 'BUILD-NOTES.md', *(folder / 'references').glob('*.md')]
        for file in expected:
            if os.path.relpath(file, WIKI) not in links:
                errors.append(f'{path}: missing direct link to {file.name}')
        if stub == (folder / 'SKILL.md').exists():
            errors.append(f'{path}: installation status differs from library')
        if statuses.get(code) in INTERNATIONAL:
            profile = ROOT / f'references/international/{code}.md'
            text = profile.read_text(encoding='utf-8')
            if (len(re.findall(r'^## .+ \| ', text, re.M)) != int(note.get('roles', -1))
                    or len(re.findall(r'^- \*\*', text, re.M)) != int(note.get('lessons', -1))):
                errors.append(f'{path}: review professional roles or lessons')
    if errors:
        raise ValueError('\n'.join(errors))


def github_root(repository, revision):
    """Keep the online reader and its linked documents on the same revision."""
    if not re.fullmatch(r'[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+', repository):
        raise ValueError('Set GITHUB_REPOSITORY to owner/repository')
    if not re.fullmatch(r'[a-f0-9]{40}', revision):
        raise ValueError('Set GITHUB_SHA to the full commit ID')
    return f'https://github.com/{repository}/blob/{revision}/'


def package_downloads(notes, directory):
    """Use the same validated packages as the standalone .skill command."""
    roots = {'topics/using-the-skills.md': ROOT}
    for note in listing(notes, 'jurisdictions'):
        if note['coverage'] == 'Stub':
            continue
        folder = LIB / ('ethics-check-' + note['code'])
        if folder.is_symlink() or folder.resolve().parent != LIB:
            raise ValueError(f'Unexpected skill directory {folder}')
        roots[note['path']] = folder
    downloads = {}
    for path, folder in roots.items():
        archive = package_skill.package(folder, directory)
        downloads[path] = dict(file=archive.name, size=archive.stat().st_size,
                               sha256=sha256(archive.read_bytes()).hexdigest())
    checksums = sorted(f"{item['sha256']}  {item['file']}\n" for item in downloads.values())
    (directory / 'SHA256SUMS.txt').write_text(''.join(checksums), encoding='utf-8')
    return downloads


def reader(notes, pages, source_root, downloads):
    """Use a single offline Pandoc pass. The HTML contains notes, never reference texts."""
    def markup(path, body):
        def replace(m):
            link = resolve(path, m[2])
            if link in pages:
                link = '#/' + link
            elif link.startswith('../'):
                link = source_root + quote(link[3:])
                fragment = urlsplit(m[2]).fragment
                if fragment:
                    link += '#' + fragment
            return f'[{m[1]}]({link})'
        return LINK.sub(replace, META.sub('', body)).strip()

    separator = 'ETHICSWIKIPAGEBREAK'
    content = ('\n\n' + separator + '\n\n').join(markup(p, body) for p,body in pages.items())
    rendered = subprocess.run(['pandoc','--from=gfm-raw_html','--to=html5','--wrap=none'],
                              input=content, text=True, check=True, capture_output=True).stdout
    parts = rendered.split(f'<p>{separator}</p>')
    payload = {}
    for (path, body), html in zip(pages.items(), parts, strict=True):
        info = notes.get(path, {})
        payload[path] = dict(title=re.search(r'^# (.+)$', body, re.M)[1], html=html.strip(),
                             code=info.get('code',''), summary=info.get('description',''),
                             category=info.get('coverage') or ('Topic' if path.startswith('topics/') else 'Method'),
                             opinions=info.get('opinions'), note=bool(info))
    template = Path(__file__).with_name('ethics_reader.html').read_text(encoding='utf-8')
    data = json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    return (template.replace('/*SOURCE_ROOT*/', json.dumps(source_root))
            .replace('/*DOWNLOADS*/', json.dumps(downloads))
            .replace('/*WIKI_DATA*/', data))


def build_reader(notes, pages, target, source_root='../'):
    """Stage a complete set before updating generated files, never historic archives."""
    directory = target.parent / 'skills'
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink() or directory.is_symlink():
        raise ValueError('Unexpected symlink in reader output')
    if source_root != '../' and set(target.parent.iterdir()) - {directory, target}:
        raise ValueError('Unexpected files in the Pages output')
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        stage = Path(tmp)
        downloads = package_downloads(notes, stage)
        html = reader(notes, pages, source_root, downloads)
        directory.mkdir(exist_ok=True)
        files = list(stage.iterdir())
        allowed = {p.name for p in files}
        if any(p.name not in allowed or p.is_symlink() or not p.is_file()
               for p in directory.iterdir()):
            raise ValueError(f'Unexpected or stale downloads in {directory}. Use a clean build directory.')
        for file in files:
            file.replace(directory / file.name)
        (stage / target.name).write_text(html, encoding='utf-8')
        (stage / target.name).replace(target)
    print(f'{len(downloads)} verified skill packages in {directory.name}/')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action',choices=('check','refresh','pages'))
    cli.add_argument('--markdown-only',action='store_true',help='skip the optional Pandoc reader')
    args = cli.parse_args()
    if args.markdown_only and args.action != 'refresh':
        cli.error('--markdown-only is for refresh')
    notes = read_notes()
    indexes = render_indexes(notes)
    pages = {**indexes, **{key:n['body'] for key,n in notes.items()}}
    validate(notes, pages)
    if args.action == 'refresh':
        if not args.markdown_only:
            build_reader(notes, pages, OUTPUT)
            print(f'Reader: {OUTPUT.relative_to(ROOT)}')
        for key, text in indexes.items():
            (WIKI / key).parent.mkdir(exist_ok=True)
            (WIKI / key).write_text(text,encoding='utf-8')
    for key,text in indexes.items():
        if not (WIKI/key).is_file() or (WIKI/key).read_text(encoding='utf-8') != text:
            raise ValueError(f'{key}: stale navigation, run refresh')
    if args.action == 'pages':
        base = github_root(os.getenv('GITHUB_REPOSITORY', ''), os.getenv('GITHUB_SHA', ''))
        target = OUTPUT.parent / 'pages' / 'index.html'
        build_reader(notes, pages, target, base)
        print(f'GitHub Pages: {target.relative_to(ROOT)}')
    print(f"{len(notes)} notes, {len(pages)} pages, {sum(len(LINK.findall(t)) for t in pages.values())} links checked")


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc)) from exc

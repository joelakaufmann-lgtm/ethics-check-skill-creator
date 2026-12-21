"""Offline wiki checks. Rendering tests run when Pandoc is available."""
from copy import deepcopy
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import ethics_wiki as wiki
sys.path.pop(0)


FINAL_UPGRADES = {'as', 'mp', 'vi', 'wy'}
SOURCE_UPGRADES = set('ak gu ky nh nm pa pr sd'.split()) | FINAL_UPGRADES
ADVISORY_UPGRADES = set('ar az co de il ks md mo ms nd ok ut vt wi'.split())


class EthicsWiki(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notes = wiki.read_notes()
        cls.navigation = wiki.render_indexes(cls.notes)
        cls.pages = {**cls.navigation, **{p: n['body'] for p, n in cls.notes.items()}}

    def test_navigation_and_coverage(self):
        wiki.validate(self.notes, self.pages)
        for path, text in self.navigation.items():
            with self.subTest(path=path):
                self.assertEqual(text, (wiki.WIKI / path).read_text(encoding='utf-8'))
        for note in wiki.listing(self.notes, 'jurisdictions'):
            if note['coverage'] == 'Stub':
                self.assertNotIn('/SKILL.md)', note['body'])

    def test_history_agrees_with_published_notes_and_snapshots(self):
        # Keep this check independent of the optional local wiki editor.
        sidecar = wiki.WIKI / '.wiki'
        latest = {}
        snapshots = {}
        for path in (sidecar / 'versions').glob('*/*.mdv'):
            header, text = path.read_text(encoding='utf-8').split('\n', 1)
            name = re.fullmatch(r'# wiki-version: (.+) @ \S+', header)
            self.assertIsNotNone(name, path)
            snapshots[path.relative_to(sidecar).as_posix()] = (name[1], sha256(text.encode()).hexdigest())
        available = set(snapshots.values())
        # These edits landed in Git between recorded versions. Require the exact
        # two snapshots, including the first appearance of five new guides.
        with (ROOT / 'tools' / 'wiki-history-recovery.csv').open(encoding='utf-8') as stream:
            recovered = list(csv.reader(stream))[1:]
        transitions = []
        previous = None
        for seq, line in enumerate((sidecar / 'history.jsonl').read_text(encoding='utf-8').splitlines(), 1):
            record = json.loads(line)
            self.assertEqual(record['seq'], seq)
            self.assertEqual(record['prev_checksum'], previous)
            previous = record.pop('checksum')
            data = json.dumps(record, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
            self.assertEqual(sha256(data.encode()).hexdigest(), previous, seq)
            name = record['note']
            prior = record['prior_content_sha256']
            if record['op'] == 'update_note':
                self.assertEqual(snapshots[record['version_file']], (name, prior))
                if prior != latest.get(name):
                    transitions.append([str(seq), name, latest.get(name, ''), prior])
                    if name in latest:
                        self.assertIn((name, latest[name]), available, f'Missing earlier version of {name}')
            elif record['op'] == 'create_note':
                self.assertNotIn(name, latest)
                self.assertIsNone(prior)
            else:
                self.fail(f"Extend the history check for {record['op']}")
            latest[name] = record['content_sha256']
        self.assertEqual(transitions, recovered, 'Unaccounted change between recorded wiki versions')
        self.assertEqual(latest.keys(), self.notes.keys())
        for name, expected in latest.items():
            content = (wiki.WIKI / name).read_text(encoding='utf-8')
            self.assertEqual(sha256(content.encode()).hexdigest(), expected, f'Unrecorded wiki edit to {name}')

    def test_broken_link_and_orphan(self):
        for path, expected in [('topics/missing.md', 'broken link'),
                               ('topics/orphan.md', 'Unreachable pages')]:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, expected):
                pages = self.pages.copy()
                if 'missing' in path:
                    pages['index.md'] += f'\n[Missing]({path})'
                else:
                    pages[path] = '# Unlisted'
                wiki.validate(self.notes, pages)

    def test_changed_source(self):
        notes = deepcopy(self.notes)
        notes['jurisdictions/hi.md']['sources'][0]['sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'review changed source'):
            wiki.validate(notes, self.pages)

    def test_coverage_review_reaches_all_updated_packages(self):
        review = self.pages['coverage/index.md']
        codes = re.findall(r'^\| \[.+?\]\(\.\./jurisdictions/([a-z]{2})\.md\)', review, re.M)
        self.assertEqual(len(codes), 47)
        self.assertEqual(len(set(codes)), len(codes))
        for code in codes:
            with self.subTest(code=code):
                page = self.notes[f'jurisdictions/{code}.md']
                check = page['body'].split('## December 16, 2026 source check\n\n')[1].split('\n')[0]
                folder = wiki.LIB / f'ethics-check-{code}'
                self.assertIn(check, review)
                self.assertIn(check, (folder / 'BUILD-NOTES.md').read_text(encoding='utf-8'))
                self.assertIn('[the build notes](BUILD-NOTES.md)',
                              (folder / 'SKILL.md').read_text(encoding='utf-8'))
                if page['coverage'] == 'Complete':
                    self.assertEqual(page['opinions'], 'Texts')
        self.assertIn('[U.S. coverage review](coverage/index.md)', self.pages['index.md'])

    def test_unlinked_reference(self):
        notes = deepcopy(self.notes)
        page = notes['jurisdictions/nv.md']
        page['body'] = page['body'].replace('references/nrpc.md', 'references/scr.md')
        with self.assertRaisesRegex(ValueError, 'missing direct link to nrpc.md'):
            wiki.validate(notes, {**self.pages, page['path']: page['body']})

    def test_opinion_reuse_review_matches_packaged_checks(self):
        review = self.pages['reuse/index.md']
        rows = re.findall(r'^\| \[.+?\]\(\.\./jurisdictions/([a-z]{2})\.md\) \| (.+) \|$', review, re.M)
        self.assertEqual(len(rows), 38)
        self.assertEqual(len(dict(rows)), 38)
        completed = set()
        for code, finding in rows:
            with self.subTest(code=code):
                page = self.notes[f'jurisdictions/{code}.md']
                skill = wiki.LIB / f'ethics-check-{code}'
                self.assertIn('## Opinion reuse review\n\n' + finding,
                              (skill / 'BUILD-NOTES.md').read_text(encoding='utf-8'))
                self.assertIn('**Opinion coverage.**', (skill / 'SKILL.md').read_text(encoding='utf-8'))
                self.assertIn(finding, page['body'])
                if page['coverage'] == 'Complete':
                    self.assertEqual(page['opinions'], 'Texts')
                    completed.add(code)
        # The earlier findings remain available, grouped by current coverage.
        self.assertEqual(completed, {'al', 'fl', 'ny', 'nc', 'or',
                                     'ct', 'dc', 'ia', 'ma', 'mt', 'nj', 'sc'} | ADVISORY_UPGRADES | SOURCE_UPGRADES)
        self.assertIn('[Opinion reuse review](reuse/index.md)', self.pages['index.md'])
        self.assertEqual(self.notes['jurisdictions/az.md']['opinions'], 'Texts')

    def test_scope_review_matches_packages(self):
        review = self.pages['authority/index.md']
        rows = re.findall(r'^\| \[.+?\]\(\.\./jurisdictions/([a-z]{2})\.md\) \| (.+) \|$', review, re.M)
        self.assertEqual(len(rows), 33)
        upgrades = {'ct', 'dc', 'ia', 'ma', 'mt', 'nj', 'sc'}
        partial = {p['code'] for p in self.notes.values() if p.get('coverage') == 'Partial'}
        self.assertEqual(len(partial), 0)
        self.assertEqual(set(dict(rows)), partial | upgrades | ADVISORY_UPGRADES | SOURCE_UPGRADES)
        self.assertIn('[Authority and scope review](authority/index.md)', self.pages['index.md'])
        for code, finding in rows:
            with self.subTest(code=code):
                folder = wiki.LIB / f'ethics-check-{code}'
                record = '## Authority and scope review\n\n' + finding
                self.assertIn(record, self.notes[f'jurisdictions/{code}.md']['body'])
                self.assertIn(record, (folder / 'BUILD-NOTES.md').read_text(encoding='utf-8'))
                self.assertIn('[authority review](BUILD-NOTES.md)',
                              (folder / 'SKILL.md').read_text(encoding='utf-8'))

    def test_opinion_source_review_matches_packages(self):
        review = self.pages['provenance/index.md']
        rows = re.findall(r'^\| \[.+?\]\(\.\./jurisdictions/([a-z]{2})\.md\) \| (.+) \|$', review, re.M)
        self.assertEqual(len(rows), 12)
        self.assertEqual(set(dict(rows)), SOURCE_UPGRADES)
        self.assertIn('[Opinion source review](provenance/index.md)', self.pages['index.md'])
        for code, finding in rows:
            with self.subTest(code=code):
                folder = wiki.LIB / f'ethics-check-{code}'
                record = '## Opinion source review\n\n' + finding
                page = self.notes[f'jurisdictions/{code}.md']
                self.assertIn(record, page['body'])
                self.assertIn(record, (folder / 'BUILD-NOTES.md').read_text(encoding='utf-8'))
                self.assertIn('[opinion source review](BUILD-NOTES.md)',
                              (folder / 'SKILL.md').read_text(encoding='utf-8'))
                self.assertEqual(page['coverage'], 'Complete')
                self.assertEqual(page['opinions'], 'Texts')
                self.assertIn(f"{code}:'", (ROOT / 'tools/ethics_reader.html').read_text())

    def test_recovery_matches_packaged_findings(self):
        self.assertIn('[Source recovery](recovery/index.md)', self.pages['index.md'])
        rows = re.findall(r'^\| \[.+?\]\(\.\./jurisdictions/([a-z]{2})\.md\) \| (.+) \|$',
                          self.pages['recovery/index.md'], re.M)
        self.assertEqual([code for code, _ in rows], ['ky', 'me', 'mp'])
        for code, finding in rows:
            record = '## Source recovery\n\n' + finding
            self.assertIn(record, self.notes[f'jurisdictions/{code}.md']['body'])
            self.assertIn(record, (wiki.LIB / f'ethics-check-{code}/BUILD-NOTES.md').read_text())
        self.assertIn('Signed text still missing', (ROOT / 'tools/ethics_reader.html').read_text())
        self.assertIn('[#221]', self.pages['maine/index.md'])
        self.assertEqual(56, self.pages['maine/index.md'].count('https://web.archive.org/web/'))

    def test_coverage_reconciliation_matches_packages(self):
        review = self.pages['reconciliation/index.md']
        rows = re.findall(r'^\| \[.+?\]\(\.\./jurisdictions/([a-z]{2})\.md\) \| (.+) \|$', review, re.M)
        self.assertEqual(len(rows), 5)
        self.assertEqual(set(dict(rows)), FINAL_UPGRADES | {'me'})
        self.assertIn('[Coverage reconciliation](reconciliation/index.md)', self.pages['index.md'])
        self.assertIn('New advisory coverage · 4', review)
        self.assertIn('Maine coverage audit · 1', review)
        for index in self.navigation.values():
            self.assertNotIn('has conflicting coverage labels', index)
            self.assertNotIn('has conflicting labels', index)
            self.assertNotIn('Still partial · 0', index)
        for code, finding in rows:
            with self.subTest(code=code):
                folder = wiki.LIB / f'ethics-check-{code}'
                page = self.notes[f'jurisdictions/{code}.md']
                record = '## Coverage reconciliation\n\n' + finding
                self.assertEqual((page['coverage'], page['opinions']), ('Complete', 'Texts'))
                self.assertIn(record, page['body'])
                self.assertIn(record, (folder / 'BUILD-NOTES.md').read_text(encoding='utf-8'))
                self.assertIn('**Coverage reconciliation.**', (folder / 'SKILL.md').read_text(encoding='utf-8'))
                self.assertIn(f"{code}:'", (ROOT / 'tools/ethics_reader.html').read_text())
        samoa = (wiki.LIB / 'ethics-check-as/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('**Apply HCR 104.**', samoa)
        self.assertNotIn('Flag every ABA reference as interpretive', samoa)

    def test_advisory_review_matches_packages(self):
        review = self.pages['advisories/index.md']
        rows = re.findall(r'^\| \[.+?\]\(\.\./jurisdictions/([a-z]{2})\.md\) \| (.+) \|$', review, re.M)
        partial = {p['code'] for p in self.notes.values() if p.get('coverage') == 'Partial'}
        self.assertEqual(len(rows), 26)
        self.assertEqual(set(dict(rows)), partial | ADVISORY_UPGRADES | SOURCE_UPGRADES)
        self.assertIn('[Advisory opinion review](advisories/index.md)', self.pages['index.md'])
        for code, finding in rows:
            with self.subTest(code=code):
                folder = wiki.LIB / f'ethics-check-{code}'
                record = '## Advisory opinion review\n\n' + finding
                page = self.notes[f'jurisdictions/{code}.md']
                self.assertIn(record, page['body'])
                self.assertIn(record, (folder / 'BUILD-NOTES.md').read_text(encoding='utf-8'))
                self.assertIn('[advisory opinion review](BUILD-NOTES.md)',
                              (folder / 'SKILL.md').read_text(encoding='utf-8'))
                if code in ADVISORY_UPGRADES:
                    self.assertEqual(page['opinions'], 'Texts')
                    self.assertEqual(page['coverage'], 'Complete')
                    self.assertIn(f"{code}:'", (ROOT / 'tools/ethics_reader.html').read_text())

    def test_downloads_match_installable_skills(self):
        expected = {'topics/using-the-skills.md': ROOT}
        for entry in wiki.LIB.glob('ethics-check-*/SKILL.md'):
            code = entry.parent.name.removeprefix('ethics-check-')
            expected[f'jurisdictions/{code}.md'] = entry.parent
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            downloads = wiki.package_downloads(self.notes, folder)
            self.assertEqual(downloads.keys(), expected.keys())
            sums = []
            for path, source in expected.items():
                with self.subTest(path=path):
                    item = downloads[path]
                    self.assertEqual(item['file'], source.name + '.skill')
                    file = folder / item['file']
                    self.assertEqual(item['size'], file.stat().st_size)
                    self.assertEqual(item['sha256'], sha256(file.read_bytes()).hexdigest())
                    sums.append(f"{item['sha256']}  {file.name}")
                    with ZipFile(file) as archive:
                        names = archive.namelist()
                        required = ['SKILL.md', 'LICENSE.md', 'DISCLAIMER.md']
                        if source == ROOT:
                            required.extend([
                                'tools/rebuild_us.py', 'tools/us_review.py',
                                'tools/us-rebuild.csv', 'tools/us-rebuild.json',
                                'tools/maine-attachments.csv', 'tools/maine-marks.json',
                                'tools/oregon-notice.md',
                            ])
                            self.assertFalse(any(name.startswith(f'{source.name}/outputs/') for name in names))
                        else:
                            required.append('BUILD-NOTES.md')
                        for name in required:
                            self.assertIn(f'{source.name}/{name}', names)
                        for name in names:
                            self.assertEqual(Path(name).parts[0], source.name)
                            self.assertNotIn('..', Path(name).parts)
                            self.assertEqual(archive.read(name), (source.parent / name).read_bytes())
            self.assertEqual((folder / 'SHA256SUMS.txt').read_text().splitlines(), sorted(sums))
            self.assertEqual(len(list(folder.iterdir())), len(expected) + 1)

    @unittest.skipUnless(shutil.which('pandoc'), 'reader requires Pandoc')
    def test_pages_and_offline_links(self):
        base = wiki.github_root('owner/example', 'a' * 40)
        downloads = {'jurisdictions/nv.md': {'file': 'ethics-check-nv.skill', 'size': 10}}
        for root in ('../', base):
            with self.subTest(root=root):
                html = wiki.reader(self.notes, self.pages, root, downloads)
                self.assertIn('const sourceRoot=' + json.dumps(root), html)
                metadata, _ = json.JSONDecoder().raw_decode(html.split('const downloads=', 1)[1])
                self.assertEqual(metadata, downloads)
                payload, _ = json.JSONDecoder().raw_decode(html.split('const pages=', 1)[1])
                self.assertEqual(payload.keys(), self.pages.keys())
                self.assertIn('#/jurisdictions/nv.md', payload['index.md']['html'])
                self.assertIn(root + 'example-skills/ethics-check-nv/SKILL.md',
                              payload['jurisdictions/nv.md']['html'])
                for code in (n['code'] for n in self.notes.values() if len(n.get('code', '')) == 2):
                    self.assertIn(root + f'example-skills/ethics-check-{code}/BUILD-NOTES.md#december-20-2026-source-review',
                                  payload[f'jurisdictions/{code}.md']['html'])
                self.assertIn('BUILD-NOTES.md#orders-and-conflicting-dates', payload['jurisdictions/nv.md']['html'])
                self.assertIn('value="International"', html)
                self.assertIn("international(pages[current])?'INTERNATIONAL-REVIEW.md'", html)
                for page in payload.values():
                    for link in re.findall(r'href="([^"]+)"', page['html']):
                        if link.startswith('#/'):
                            self.assertIn(link[2:], payload)
                        else:
                            self.assertTrue(link.startswith((root, 'https://')), link)

    def test_pages_needs_a_commit(self):
        with self.assertRaises(ValueError):
            wiki.github_root('owner/example', 'main')

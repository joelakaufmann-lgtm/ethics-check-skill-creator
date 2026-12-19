"""Offline integration checks for the creator archive and its international guides."""
import csv
import datetime
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CODES = set("""
are-adgm are-difc are-onshore aus-act aus-nsw aus-nt aus-qld aus-sa aus-tas aus-vic aus-wa
bel bra can-ab can-bc can-mb can-nb can-nl can-ns can-nt can-nu can-on can-pe can-qc can-sk
can-yt che chn cym deu fra gbr-ew gbr-nir gbr-sct hkg jpn lux nld sgp vgb
""".split())
# The 12 December collection record predates the five profiles added on 18 December.
DECEMBER_12 = frozenset(CODES)
CODES |= {'ind', 'irl', 'kor', 'nzl', 'zaf'}


class International(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.builder = ROOT / 'scripts/international.py'
        self.packager = ROOT / 'scripts/package_skill.py'

    def tool(self, *args, success=True):
        result = subprocess.run([sys.executable, *args], cwd=self.tmp, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stderr + result.stdout)
        return result.stdout

    def test_standalone_creator_round_trip(self):
        self.tool(self.packager, ROOT, self.tmp)
        creator = self.tmp / ROOT.name
        with zipfile.ZipFile(creator.with_suffix('.skill')) as archive:
            self.assertIsNone(archive.testzip())
            self.assertFalse(any('/example-skills/' in n or '/outputs/' in n for n in archive.namelist()))
            archive.extractall(self.tmp)
        script = creator / 'scripts/international.py'
        rows = self.tool('-I', script, 'list').splitlines()
        self.assertEqual({row.split()[0] for row in rows}, CODES)
        self.assertEqual(len({code.split('-')[0] for code in CODES}), 22)
        self.assertEqual(len(self.tool('-I', script, 'list', 'can').splitlines()), 13)
        self.tool('-I', script, 'build', 'build', '--all')
        out = self.tmp / 'build'
        self.assertEqual({p.name for p in out.iterdir()}, {'ethics-check-' + c for c in CODES})
        log = creator / 'references/international-sources.csv'
        with log.open(encoding='utf-8') as fp:
            sources = [row['url'] for row in csv.DictReader(fp)]
        self.assertEqual(len(sources), len(set(sources)))
        used = set()
        for folder in out.iterdir():
            text = (folder / 'SKILL.md').read_text()
            self.assertEqual(yaml.safe_load(text.split('---')[1])['name'], folder.name)
            self.assertNotIn('ABA Model', text)
            library = ROOT / 'example-skills' / folder.name
            for file in folder.rglob('*.md'):
                original = library / file.relative_to(folder)
                # A text edition regenerates these files from its manifest. tools/verify.py compares them.
                if not (library / 'BUNDLE.json').is_file():
                    self.assertEqual(file.read_bytes(), original.read_bytes(), file)
                self.assertTrue(original.is_file(), original)
                for link in re.findall(r'\]\(([^)\n]+)\)', file.read_text()):
                    if link.startswith('https://'):
                        used.add(link)
                    else:
                        self.assertTrue((file.parent / link).is_file(), link)
            self.tool(creator / 'scripts/package_skill.py', folder, 'packages')
            with zipfile.ZipFile(self.tmp / 'packages' / (folder.name + '.skill')) as archive:
                self.assertEqual(set(archive.namelist()), {f.relative_to(out).as_posix()
                                                         for f in folder.rglob('*.md')})
                self.assertIsNone(archive.testzip())
        self.assertEqual(set(sources), used)

    def test_public_collection_matches_instrument_inventory(self):
        examples = ROOT / 'example-skills'
        report = (examples / 'INTERNATIONAL-COLLECTION.md').read_text(encoding='utf-8')
        with (examples / 'international-instruments.csv').open(encoding='utf-8-sig') as fp:
            reader = csv.DictReader(fp)
            self.assertEqual(reader.fieldnames, [
                'profile', 'category', 'language', 'title', 'official_source', 'date_retrieved',
                'edition_or_publication', 'file_count', 'reuse_review', 'publisher_conditions',
                'source_key', 'reviewed_on', 'link_treatment', 'rights_basis', 'edition_review',
                'format_review'])
            instruments = list(reader)
        core = {'Law', 'Rules', 'Procedure', 'Rules as issued'}
        other = {'Amendment', 'Historical', 'Compilation', 'Comparison', 'Language edition',
                 'Guidance', 'Practice material', 'Background'}
        counts = Counter()
        for row in instruments:
            self.assertNotIn(None, row)
            self.assertIn(row['profile'], DECEMBER_12 | {'can'})
            self.assertIn(row['category'], core | other)
            if row['link_treatment'].startswith('Citation only'):
                self.assertFalse(row['official_source'] or row['publisher_conditions'])
            else:
                self.assertIn(row['link_treatment'], {'Source URL', 'Home page'})
                self.assertTrue(row['official_source'].startswith('https://'))
            self.assertIn(row['reuse_review'], {'Open terms', 'Official text', 'Confirm scope',
                                               'Limited terms', 'No grant found'})
            if row['reuse_review'] in {'Open terms', 'Official text'}:
                self.assertTrue(row['publisher_conditions'].startswith('https://'))
            self.assertGreaterEqual(datetime.date.fromisoformat(row['reviewed_on']),
                                    datetime.date.fromisoformat(row['date_retrieved']))
            for key in ('source_key', 'title', 'rights_basis', 'edition_review', 'format_review'):
                self.assertTrue(row[key].strip(), key)
            if row['profile'] == 'hkg':
                self.assertIn(row['source_key'], {'hkg-bar', 'hkg-solicitors'})
                self.assertEqual(row['file_count'], '0')
                self.assertIn('Web only', row['format_review'])
                self.assertNotIn('.pdf', row['official_source'].lower())
            else:
                self.assertGreater(int(row['file_count']), 0)
            self.assertFalse(any(v.lstrip().startswith(('=', '+', '-', '@')) for v in row.values()))
            counts[row['profile'], row['category'] in core] += 1
        self.assertEqual(len(instruments), len({r['source_key'] for r in instruments}))
        direct = [r['official_source'] for r in instruments if r['link_treatment'] == 'Source URL']
        self.assertEqual(len(direct), len(set(direct)))
        review = (examples / 'INTERNATIONAL-REVIEW.md').read_text(encoding='utf-8')
        for status, count in Counter(r['reuse_review'] for r in instruments).items():
            self.assertIn(f'| {status} | {count} |', review)
        seen = set()
        totals = [0] * 4
        for line in report.splitlines():
            if not line.startswith('| ['):
                continue
            label, *values = line.strip('|').split('|')
            target = label.split('](')[1].split(')')[0]
            self.assertTrue((examples / target).is_file(), target)
            code = 'can' if target == 'INTERNATIONAL.md' else target.split('/')[0].removeprefix('ethics-check-')
            self.assertNotIn(code, seen)
            seen.add(code)
            numbers = list(map(int, values[:4]))
            self.assertEqual((numbers[0], numbers[2]), (counts[code, True], counts[code, False]), code)
            totals = [x + y for x, y in zip(totals, numbers)]
        self.assertEqual(seen, DECEMBER_12 | {'can'})
        self.assertIn('| **Total** | ' + ' | '.join(f'**{n}**' for n in totals) + ' |', report)

    def test_international_review_keeps_private_material_out(self):
        examples = ROOT / 'example-skills'
        files = [examples / name for name in ('INTERNATIONAL.md', 'INTERNATIONAL-REVIEW.md',
                                               'INTERNATIONAL-PRINCIPLES.md',
                                               'INTERNATIONAL-COLLECTION.md', 'international-instruments.csv')]
        files.append(ROOT / 'references/international-sources.csv')
        files.extend((ROOT / 'references/international').glob('*.md'))
        # The four reviewed, anonymised Dutch rulings have a neutral ECLI in the official URL.
        # Continue rejecting private register identifiers and references outside these links.
        reviewed = {
            'https://tuchtrecht.overheid.nl/ECLI:NL:' + case for case in
            ['TADRSHE:2026:117', 'TADRSHE:2026:144', 'TAHVD:2026:405', 'TADRAMS:2026:217']
        }
        seen = set()
        editions = set()
        for code in CODES:
            folder = examples / ('ethics-check-' + code)
            manifest = folder / 'BUNDLE.json'
            if manifest.is_file():
                # Text editions hold publisher text and its own identifiers and links.
                # Their generated files must still be free of local paths.
                bundled = {row['file'] for row in json.loads(manifest.read_text(encoding='utf-8'))['files']}
                for path in folder.rglob('*.md'):
                    if path.relative_to(folder).as_posix() not in bundled:
                        editions.add(path)
                        self.assertNotRegex(path.read_text(encoding='utf-8'), r'file:///|/Users/|/private/', path)
            else:
                files.extend(folder.rglob('*.md'))
        for path in files:
            data = path.read_text(encoding='utf-8')
            for url in re.findall(r'https://tuchtrecht\.overheid\.nl/ECLI:NL:[^"\s)]+', data):
                self.assertIn(url, reviewed)
                seen.add(url)
                data = data.replace(url, '')
            self.assertNotRegex(data, r'(?i)(file:///|/Users/|/private/|judgment-(ew|sct)-|ECLI:NL:|view-sct-|belcase-|lux-dec-|chn-sfj-ln-|bctrib-\d{4})', path)
            self.assertNotRegex(data, r'https?://(?:www\.)?(?:barstandardsboard\.org\.uk|lawsociety\.org\.sg|barreau\.lu|nichibenren\.or\.jp)/', path)
            if path.suffix == '.md':
                for link in re.findall(r'\]\(([^)\n]+)\)', data):
                    if not link.startswith('https://'):
                        self.assertTrue((path.parent / link).is_file(), (path, link))
        self.assertEqual(seen, reviewed)

    def test_decision_lessons_stay_in_the_correct_profession(self):
        examples = ROOT / 'example-skills'
        index = (examples / 'INTERNATIONAL-PRINCIPLES.md').read_text()
        rows = re.findall(r'^\| \[[^]]+\]\((ethics-check-[^)/]+/references/[^)]+)\) '
                          r'\| (\d+)[^|]*\| (\d+) \|', index, re.M)
        expected = {path: int(count) for path, _, count in rows}
        self.assertEqual(len(expected), 11)
        self.assertEqual(sum(expected.values()), 39)
        self.assertEqual(sum(int(n) for path, n, _ in rows if 'ethics-check-hkg/' not in path), 34)
        actual = {}
        for code in CODES:
            folder = examples / ('ethics-check-' + code)
            for ref in (folder / 'references').glob('*.md'):
                _, sep, lessons = ref.read_text().partition('### Lessons from decisions')
                if sep:
                    self.assertIn('https://', lessons)
                    self.assertIn('selected practice lessons', (folder / 'SKILL.md').read_text())
                    actual[ref.relative_to(examples).as_posix()] = lessons.count('\n- **')
        self.assertEqual(actual, expected)
        ew = (examples / 'ethics-check-gbr-ew/references/solicitors.md').read_text()
        self.assertIn('set aside the decision and dismissed the allegation', ew)
        self.assertIn('appeal pending', ew)

    def test_hong_kong_rights_notice_survives_build_and_is_required_for_packaging(self):
        self.tool('-I', self.builder, 'build', '.', 'hkg')
        guide = self.tmp / 'ethics-check-hkg'
        bar = (guide / 'references/barristers.md').read_text()
        self.assertGreaterEqual(bar.count('hkba.org/'), 10)
        self.assertIn('register', bar)
        self.assertIn('summaries', (guide / 'references/solicitors.md').read_text())
        for name in ['SKILL.md', 'BUILD-NOTES.md']:
            path = guide / name
            original = path.read_text()
            self.assertIn('https://www.hkba.org/content/legal-notice', original)
            self.assertIn('prohibits permanent storage', original)
            self.assertIn('No permission has been obtained.', original)
            self.assertNotIn('**Storage.**', original)
            path.write_text(original.replace('No permission has been obtained.', 'Permission was obtained.', 1))
            self.tool(self.packager, guide, self.tmp, success=False)
            path.write_text(original)
        self.tool(self.packager, guide, self.tmp)
        with zipfile.ZipFile(guide.with_suffix('.skill')) as archive:
            self.assertTrue(all(name.endswith('.md') for name in archive.namelist()))
            self.assertIn('No permission has been obtained.'.encode(), archive.read(guide.name + '/BUILD-NOTES.md'))

    def test_revised_law_preserves_prior_article_numbers(self):
        china = (ROOT / 'references/international/chn.md').read_text(encoding='utf-8')
        current, prior = china.split('For earlier conduct,')
        for marker in ['1 September 2026', '第二十八条', '第四十一条', '第四十二条']:
            self.assertIn(marker, current)
        for marker in ['第二十五条', '第三十八条', '第三十九条']:
            self.assertIn(marker, prior)

    def test_profession_sources_and_original_script(self):
        self.tool('-I', self.builder, 'build', '.', 'gbr-ew', 'hkg', 'chn', 'are-onshore', 'can-qc')
        for code, first, second, first_host, second_host in [
            ('gbr-ew', 'solicitors', 'barristers', 'sra.org.uk', 'Bar Standards Board Handbook'),
            ('hkg', 'solicitors', 'barristers', 'hklawsoc.org.hk', 'hkba.org'),
        ]:
            refs = self.tmp / ('ethics-check-' + code) / 'references'
            a, b = [(refs / f'{name}.md').read_text() for name in (first, second)]
            self.assertIn(first_host, a)
            self.assertNotIn(second_host, a)
            self.assertIn(second_host, b)
            self.assertNotIn(first_host, b)
        for code, label in [('chn', '中华人民共和国律师法'), ('are-onshore', 'المحاماة'), ('can-qc', 'déontologie')]:
            self.assertIn(label, (self.tmp / ('ethics-check-' + code) / 'BUILD-NOTES.md').read_text())

    def test_refuses_ambiguous_names_and_overwrites(self):
        for name in ('ca', 'de', 'vi', 'ky', 'can', 'aus', 'are', 'gbr', 'CAN-ON', '../can-bc'):
            self.tool('-I', self.builder, 'build', 'out', 'bel', name, success=False)
        self.assertFalse((self.tmp / 'out').exists())
        self.tool('-I', self.builder, 'build', 'out', 'bel')
        before = self.tmp / 'out/ethics-check-bel/SKILL.md'
        before.write_text('previous build')
        self.tool('-I', self.builder, 'build', 'out', 'fra', 'bel', success=False)
        self.assertEqual(before.read_text(), 'previous build')
        self.assertFalse((before.parent.parent / 'ethics-check-fra').exists())

    def test_packager_rejects_damaged_or_stray_references(self):
        original = ROOT / 'example-skills/ethics-check-hkg'
        for fault in ('missing', 'swapped', 'todo', 'notes', 'draft', 'symlink', 'removed-link'):
            with self.subTest(fault=fault):
                folder = self.tmp / fault / original.name
                shutil.copytree(original, folder)
                barristers = folder / 'references/barristers.md'
                if fault == 'missing':
                    barristers.unlink()
                elif fault == 'swapped':
                    shutil.copyfile(folder / 'references/solicitors.md', barristers)
                elif fault == 'todo':
                    barristers.write_text('TODO')
                elif fault == 'notes':
                    (folder / 'BUILD-NOTES.md').write_text('No records.')
                elif fault == 'draft':
                    (folder / 'references/private-draft.md').write_text('unrelated')
                elif fault == 'symlink':
                    barristers.unlink()
                    barristers.symlink_to(original / 'references/barristers.md')
                else:
                    entry = folder / 'SKILL.md'
                    entry.write_text(entry.read_text().replace('references/barristers.md', 'references/solicitors.md'))
                self.tool(self.packager, folder, folder.parent, success=False)
                self.assertFalse(folder.with_suffix('.skill').exists())

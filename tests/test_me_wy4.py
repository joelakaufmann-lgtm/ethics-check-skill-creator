"""Check Maine inventory reconciliation and the Wyoming legal aid supplement offline."""
from pathlib import Path
import re
import runpy
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
BUILD = runpy.run_path(str(ROOT / 'tools/build_me_wy4.py'))


def reference(code, name):
    path = ROOT / 'example-skills' / f'ethics-check-{code}' / 'references' / f'{name}.md'
    return path.read_text(encoding='utf-8')


class MaineCoverageTests(unittest.TestCase):
    def test_index_dates_identifiers_and_only_missing_body(self):
        rows = [line[2:-2].split(' | ') for line in reference('me', 'opinions-index').splitlines()
                if line.startswith('| #')]
        self.assertEqual([r[0] for r in rows], [f'#{i}' for i in range(1, 230)])
        urls = [r[5] for r in rows]
        self.assertEqual(229, len(set(urls)))
        for url in urls:
            self.assertRegex(url, r'^https://www\.mebaroverseers\.org/attorney_services/opinion\.html\?id=\d+$')

        text = reference('me', 'opinions-full')
        headings = re.findall(r'^## Opinion (#\d+) \((.+)\)$', text, re.M)
        self.assertEqual([(r[0], r[2]) for r in rows], headings)
        bodies = re.split(r'^## Opinion #\d+ .+\n', text, flags=re.M)[1:]
        missing = []
        for (number, _), body in zip(headings, bodies):
            _, marker, contents = body.partition('Date Issued:')
            self.assertTrue(marker, number)
            contents = contents.partition('\n')[2].strip().removesuffix('---').strip()
            self.assertTrue(contents, number)
            if contents.startswith("[The Board's page for this opinion carries no text"):
                missing.append(number)
                self.assertTrue(contents.endswith('obtain the opinion from the Board.]'))
        self.assertEqual(['#221'], missing)
        self.assertEqual(missing, [r[0] for r in rows if 'no opinion text' in r[4]])
        self.assertEqual(54, sum(bool(r[4]) and r[0] not in missing for r in rows))
        vacated = {r[0]: r[3].split()[3] for r in rows if r[3].startswith('Vacated by Opinion')}
        self.assertEqual({'#121': '#203', '#126': '#218', '#146': '#172',
                          '#206': '#211', '#214': '#215'}, vacated)

    def test_rule_inventories_and_supplements(self):
        conduct = re.findall(r'^## Rule (\S+)$', reference('me', 'rpc'), re.M)
        self.assertEqual(61, len(conduct))
        self.assertEqual(61, len(set(conduct)))
        self.assertTrue({'1.17A', '7.2-A', '8.3'}.issubset(conduct))
        admissions = re.findall(r'^## Maine Bar Admission Rule (\S+)$',
                                reference('me', 'admission-discipline'), re.M)
        self.assertEqual('1 2 3 4 5 6 6A 7 8 9 9A 10 11 11A 11B 11C 12 13 14 15'.split(), admissions)
        self.assertEqual(list(range(1, 34)), list(map(int, re.findall(
            r'^## Maine Bar Rule (\d+)$', reference('me', 'disciplinary-procedure'), re.M))))
        for name, count, start, end in [('assistance', 10, 2, 9), ('client-protection', 18, 3, 13)]:
            text = reference('me', name)
            self.assertEqual(list(range(1, count + 1)),
                             list(map(int, re.findall(r'^\s*RULE\s+(\d+)\.', text, re.M))))
            self.assertEqual(list(range(start, end + 1)),
                             list(map(int, re.findall(r'^### PDF page (\d+)$', text, re.M))))
        self.assertIn('RULE 16. [RESERVED]', reference('me', 'client-protection'))


class WyomingCoverageTests(unittest.TestCase):
    def test_safekeeping_editions(self):
        _, earlier, later = reference('wy', 'rpc').split('\n## Rule 1.15\n')
        later = later.split('\n## Rule 1.15A\n')[0]
        old = 'Equal Justice Wyoming Foundation'
        new = 'Wyoming Foundation for Civil Justice'
        for edition, when, present, absent in [(earlier, 'Effective until', old, new),
                                               (later, 'Effective', new, old)]:
            normalized = ' '.join(edition.split())
            self.assertIn(f'[{when} September 21, 2026]', normalized)
            self.assertEqual(9, normalized.count(present))
            self.assertNotIn(absent, normalized)

    def test_opinion_attribution_and_license_survive_rebuild(self):
        text = reference('wy', 'opinions-full')
        for marker in [BUILD['LSC'], 'Office of Legal Affairs', 'Ronald S. Flagg',
                       'Stefanie K. Davis', 'Blair L. Gilbert', 'https://www.lsc.gov/terms-use',
                       'https://creativecommons.org/licenses/by-sa/4.0/', '**Changes.**',
                       'including for commercial reuse', 'noncommercial tool license does not restrict']:
            self.assertIn(marker, text)
        body = text.split('~~~text\n')[1].split('\n~~~')[0]
        self.assertIn('Legal Aid of Wyoming', body)
        self.assertEqual(1, body.count('[fn]'))
        self.assertEqual(1, body.count('[/fn]'))
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / 'ao17.html.txt'
            fixture = f'Menu\n{body}\nContact Information\nFooter'
            source.write_text(fixture, encoding='utf-8')
            self.assertEqual(text.strip(), BUILD['lsc'](source))
            source.write_text(fixture.replace('[/fn]', ''), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'incomplete LSC opinion'):
                BUILD['lsc'](source)

    def test_public_defender_exception_and_changed_sources(self):
        text = reference('wy', 'public-defense')
        self.assertIn(BUILD['CFR'], text)
        self.assertIn('separately funded public defender program', text)
        self.assertEqual([('a', '1613'), ('b', '1615'), ('c', '1626'), ('d', '1637')],
                         re.findall(r'^> \(([a-d])\) .*? part (\d+);$', text, re.M))
        self.assertNotIn('§ 1610.7', text)
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / 'map.pdf').write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError, 'changed source'):
                BUILD['main'](folder, folder / 'stage')
            self.assertFalse((folder / 'stage').exists())
        with patch('subprocess.check_output', return_value=b'PREAMBLE\nRULE 1.\nRULE 3.'):
            with self.assertRaisesRegex(ValueError, 'rule sequence changed'):
                BUILD['maine'](Path('map.pdf'), 1, 2)

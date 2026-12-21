"""Checks on December 20 official decisions, changes in status and rule locators."""
from pathlib import Path
import re
import tempfile
import unittest

from tools import build_southeast_refresh as release

LIBRARY = Path(__file__).resolve().parents[1] / 'example-skills'


def read(code, name):
    return (LIBRARY / f'ethics-check-{code}' / 'references' / (name + '.md')).read_text(encoding='utf-8')


class SoutheastRefresh(unittest.TestCase):
    def test_editions_include_paths_and_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            p = base / 'source'
            p.write_text('original')
            original = release.fingerprint(base)
            p.write_text('changed')
            changed = release.fingerprint(base)
            p.rename(base / 'other')
            self.assertEqual(len({original, changed, release.fingerprint(base)}), 3)

    def test_north_carolina_status_beats_slug(self):
        first = read('nc', 'opinions-full')
        extra = read('nc', 'opinions-2026')
        keys = re.findall(r'^## (\d{4} FEO \d+)', first + '\n' + extra, re.M)
        self.assertEqual(len(set(keys)), 49)
        self.assertNotIn('2026 FEO 2', keys)
        self.assertIn('2026 FEO 3', keys)
        self.assertEqual(extra.count('| Published for comment |'), 4)
        self.assertRegex(extra, r'proposed-2026-formal-ethics-opinion-3/\) \| Adopted \| July 24, 2026')
        self.assertRegex(extra, r'proposed-2026-formal-ethics-opinion-2/\) \| Withdrawn')
        self.assertRegex(extra, r'proposed-2026-formal-ethics-opinion-2-1/\) \| Published for comment')
        self.assertIn('metadata', extra)
        self.assertIn('property of the North Carolina State Bar', extra)

    def test_kentucky_crosswalk(self):
        rows = read('ky', 'transition')
        matches = re.findall(r'^\| 3\.130\(([^)]+)\) \| (\S+) \| (\d+) \|', rows, re.M)
        self.assertEqual([int(m[2]) for m in matches], list(range(20, 86)))
        earlier = set(re.findall(r'^## SCR 3\.130\(([^)]+)\)', read('ky', 'rpc'), re.M))
        self.assertEqual({m[0] for m in matches}, earlier | {'1.15', '5.8'})
        self.assertEqual(matches[0][1], '3.01.030')
        for old, new, item in matches[1:]:
            self.assertEqual(new, f'3.06({old})', item)
        self.assertNotIn('3.130(2.2)', rows)

    def test_georgia_official_copies(self):
        doc = read('ga', 'opinion-status')
        self.assertEqual(doc.count('\n## FAO '), 4)
        self.assertEqual(doc.count('\n### PDF page '), 31)
        for cite in ['325 Ga. 195', '319 Ga. 306', '313 Ga. 803', 'April 16, 2018']:
            self.assertIn(f'[{cite}](https://www.gasupreme.gov/', doc)
        self.assertIn('16-2 attachment on PDF pages 3–7 is scanned', doc)
        self.assertEqual(len(re.findall(r'^\| \d', read('ga', 'opinions-index'), re.M)), 90)

    def test_tennessee_court_disposition(self):
        full = read('tn', 'opinions-full')
        self.assertEqual(full.count('\n## Formal Ethics Opinion '), 204)
        self.assertEqual(full.count('\n## Formal Ethics Opinion 2017-F-163'), 2)
        court = read('tn', 'prosecutor-disclosure')
        self.assertEqual(court.count('\n## PDF page '), 14)
        conclusion = court.split('## PDF page 14')[1]
        self.assertIn('we vacate', conclusion)
        self.assertIn('except as provided otherwise', conclusion)

    def test_south_carolina_orders(self):
        for key, count in [('rpc', 62), ('disciplinary-procedure', 35), ('admission-discipline', 54)]:
            self.assertEqual(read('sc', key).count('\n## '), count)
        doc = read('sc', 'amendment-orders')
        self.assertEqual(doc.count('\n### PDF page '), 8)
        self.assertIn('January 2, 2027', doc)
        self.assertIn('450 days', doc)
        comment, = [line for line in read('sc', 'rpc').splitlines() if 'charging lien' in line.lower()]
        texts = re.findall(r'~~~text\n(.*?)\n~~~', doc, re.S)
        self.assertIn(release.flat(comment), release.flat(' '.join(texts)))

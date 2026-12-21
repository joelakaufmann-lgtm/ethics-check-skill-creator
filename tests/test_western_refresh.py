"""Offline regressions for the December 20 order reviews."""
from pathlib import Path
import re
import tempfile
import unittest

from tools import build_arizona_refresh as az
from tools import build_western_refresh as west


def read(code, name):
    refs = Path(__file__).resolve().parents[1] / 'example-skills' / ('ethics-check-' + code) / 'references'
    return (refs / (name + '.md')).read_text(encoding='utf-8')


class WesternRefresh(unittest.TestCase):
    def test_all_rule_lines_and_sources(self):
        for code, publications in west.PUBLICATIONS.items():
            with self.subTest(code=code):
                review = read(code, 'order-review')
                rules = west.conduct_index(code, read(code, 'rpc'))
                actual = re.findall(r'^\| ([\d.A-E]+) \| (\d+) \|', review, re.M)
                self.assertEqual(actual, [(n, str(i)) for n, _, i in rules])
                self.assertEqual(len(re.findall(r'`[a-f0-9]{64}`', review)), len(publications))
                for f, url in publications.items():
                    self.assertIn(f'[{f}]({url})', review)

    def test_wrong_duplicate_rejected(self):
        rpc = read('wy', 'rpc').replace('## Rule 6.1\n', '## Rule 6.2\n', 1)
        with self.assertRaisesRegex(ValueError, 'versions'):
            west.conduct_index('wy', rpc)

    def test_order_scope(self):
        co = read('co', 'order-review')
        self.assertEqual(len(re.findall(r'^\| \[20\d\d\(\d+\)\]', co, re.M)), 13)
        self.assertIn('January 15, 2027', co)
        self.assertIn('October 12, 2026', co)
        hi = read('hi', 'order-review')
        for token in ('June 26, 2025', 'October 23', 'struck through', '35, 39 and 49'):
            self.assertIn(token, hi)
        wy = read('wy', 'order-review')
        for number in ('1.15', '6.1'):
            self.assertEqual(re.findall(rf'^\| {re.escape(number)} \| \d+ \| (.+?) \|$', wy, re.M),
                             ['Earlier text', 'Later text'])

    def test_az_order_and_opinion_sources(self):
        report = read('az', 'conduct-orders')
        self.assertEqual(len(az.ORDERS), 16)
        self.assertEqual(len(az.OPINIONS), 10)
        self.assertEqual(set(az.INPUTS), set(az.ORDERS) | set(az.OPINIONS) | {'R-23-0056'})
        for name, (url, sha) in az.INPUTS.items():
            self.assertIn(f'[{name}.pdf]({url})', report)
            self.assertIn(sha, report)
        self.assertEqual(report.count('### '), 12)
        self.assertEqual(report.count('### ER 1.4(d)'), 2)
        self.assertIn('ER 1.15(g)', report)
        self.assertIn('EO-19-0005 and EO-19-0007', report)

    def test_az_amendment_marks(self):
        report = read('az', 'conduct-orders')
        self.assertIn('confirmed in writing, and:', report)
        self.assertIn('otherwise protected by ER 1.6.', report)
        self.assertIn('represent the client;\n\n(3) the lawyer is discharged; or', report)
        self.assertIn('open for public comment for at least 90 days', report)
        self.assertIn('the Committee chair must file the proposed opinion', report)
        for deleted in ('writing.,', 'or information gained by a lawyer', 'submit file',
                        'Committee staff The Supreme Court clerk', 'The clerk must then forward'):
            self.assertNotIn(deleted, report)
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / 'R200034.pdf').write_bytes(b'unreviewed order')
            with self.assertRaisesRegex(ValueError, 'new edition'):
                az.read(Path(temp), 'R200034')

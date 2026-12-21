"""Release checks for the three December 20 southern packages. No downloads."""
from pathlib import Path
import re
import tempfile
import unittest

from tools import build_southern_refresh as rebuild

ROOT = Path(__file__).resolve().parents[1]


def read(code, name):
    return (ROOT / 'example-skills' / f'ethics-check-{code}' / 'references' /
            f'{name}.md').read_text(encoding='utf-8')


class SouthernRefresh(unittest.TestCase):
    def test_changed_source_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            (path / 'ch1.pdf').write_bytes(b'new edition')
            with self.assertRaisesRegex(ValueError, 'ch1.pdf changed'):
                rebuild.verify('fl', path)

    def test_rule_inventories(self):
        for code, count in [('tx', 54), ('fl', 77), ('la', 62)]:
            with self.subTest(code=code):
                rules = re.findall(r'^## Rule (\S+)', read(code, 'rpc'), re.M)
                self.assertEqual(len(rules), count)
                self.assertEqual(len(set(rules)), count)

    def test_texas_act_and_orders(self):
        act = read('tx', 'state-bar-act')
        sections = re.findall(r'^Sec\. (81\.\w+)\.', act, re.M)
        self.assertEqual(len(set(sections)), 104)
        self.assertIn('81.092', sections)
        self.assertIn('81.101', sections)
        self.assertEqual(act.count('\n## SUBCHAPTER '), 12)
        self.assertEqual(read('tx', 'state-bar-rules').count('\n## ARTICLE '), 14)
        orders = read('tx', 'amendment-orders')
        self.assertEqual(orders.count('\n| ['), 11)
        self.assertRegex(orders, r'26-9084.*Proposal only.*Rule 22')
        self.assertRegex(orders, r'26-9074.*XIV')
        self.assertRegex(orders, r'26-9042.*2027')

    def test_opinion_alignment(self):
        for code, pattern, count in [('tx', r'\d+(?: Revised)?', 710),
                                     ('la', r'\d+-LSBA-RPCC-\d+', 22)]:
            with self.subTest(code=code):
                index = re.findall(r'^\| (' + pattern + r') \|', read(code, 'opinions-index'), re.M)
                full = re.findall(r'^## Opinion (' + pattern + ')', read(code, 'opinions-full'), re.M)
                self.assertEqual(len(set(index)), count)
                self.assertEqual(index, full)
                if code == 'tx':
                    self.assertIn('642 Revised', full)
                    self.assertIn('644 Revised', full)

    def test_florida_coverage_and_redlines(self):
        links = re.findall(r'^\| Opinion [^|]+\| [^|]+\| (https://www\.floridabar\.org/\S+)',
                           read('fl', 'opinions-index'), re.M)
        self.assertEqual(len(set(links)), 558)
        self.assertEqual(read('fl', 'court-advisories').count('\n## SC'), 3)
        orders = read('fl', 'admission-orders')
        self.assertEqual(len(re.findall(r'^\| \d-', orders, re.M)), 12)
        self.assertIn('December 21, 2026', orders)
        self.assertRegex(orders, r'4-46\(a\).*7 days \$100.*14 days \$150')
        self.assertNotIn('$325450', orders)

    def test_louisiana_signed_record_warning(self):
        orders = read('la', 'amendment-orders')
        self.assertIn('Rule 1.15(d)', orders)
        self.assertIn('Rule 9(e)', orders)
        self.assertIn('September 30, 2026', orders)
        self.assertIn('blank signature and day', orders)

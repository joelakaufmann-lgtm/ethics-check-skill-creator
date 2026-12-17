"""Keep publication status, scope and subsequent action with primary texts."""
from pathlib import Path
import re
import unittest


SKILLS = Path(__file__).resolve().parents[1] / 'example-skills'


def reference(code, name):
    return (SKILLS / f'ethics-check-{code}' / 'references' / f'{name}.md').read_text(encoding='utf-8')


class PublicEthicsTests(unittest.TestCase):
    def test_sc_separate_series_and_revision(self):
        rulings = reference('sc', 'state-ethics')
        self.assertEqual(re.findall(r'^## SEC (AO\d+-\d+)', rulings, re.M),
                         ['AO92-008', 'AO92-169', 'AO92-217', 'AO93-002', 'AO93-048'])
        self.assertIn('REVISED', rulings.split('## SEC AO93-048')[1])
        self.assertIn('8-13-320(11)', rulings)
        pointer = reference('sc', 'opinions-full')
        self.assertIn('Bar · no full opinion texts', pointer)
        self.assertIn('(state-ethics.md)', pointer)

    def test_dc_rule_xi_and_deletion(self):
        text = reference('dc', 'discipline-2016')
        before, earlier = text.split('## Earlier Rule XI')
        for fragment in ('Historical only', 'March 1, 2016', 'M-251-15', 'Section 19 (f)'):
            self.assertIn(fragment, before)
        sections = re.findall(r'^\s*Section (\d+(?:\.\d+)?)\.', earlier, re.M)
        expected = [str(i) for i in range(1, 21)] + ['8.1', '12.1']
        self.assertEqual(sections, sorted(expected, key=float))
        self.assertNotIn('Rule XII. Clients', earlier)
        rules = reference('dc', 'conduct-2015')
        for n in ('1.10', '1.15', '7.1'):
            self.assertIn(f'Rule {n}-', rules)

    def test_historical_limits(self):
        mp = reference('mp', 'discipline-2019')
        self.assertRegex(mp, r'Rule 22\.\s+Suspending Rules')
        self.assertIn('obtain the signed order', mp)
        self.assertIn('Rule 5(d)', mp)
        vi = reference('vi', 'territorial-rule')
        self.assertIn('historical Territorial Court Rule 303', vi)
        self.assertIn('Supreme Court Rule 207', vi)
        self.assertNotIn('Case Notes', vi)
        ok = reference('ok', 'title-5')
        self.assertIn('No official byte match', ok)
        self.assertEqual(re.findall(r'^§5-(\d+)\.\s', ok, re.M), [str(i) for i in range(2, 14)])

    def test_order_boundaries(self):
        pr = reference('pr', 'discipline-2026')
        self.assertEqual(re.findall(r'^## 2026 TSPR (\d+)', pr, re.M), ['21', '114'])
        gu = reference('gu', 'imputation')
        self.assertEqual(re.findall(r'^\[(\d+)\]', gu, re.M), [str(i) for i in range(30, 55)])
        samoa = reference('as', 'trial-orders')
        self.assertEqual(samoa.count('[High Court order]('), 2)
        self.assertEqual(samoa.count('It is so ordered.'), 2)
        self.assertNotIn('Legal Resources Search All Cases', samoa)
        self.assertNotIn('All Rights Reserved', samoa)

"""Regression checks for the court rule repair and historical advisory series."""
from pathlib import Path
from hashlib import sha256
import re
import unittest

LIB = Path(__file__).resolve().parents[1] / 'example-skills'


def read(code, name='opinion-locators'):
    return (LIB / f'ethics-check-{code}/references/{name}.md').read_text(encoding='utf-8')


class WestResearch(unittest.TestCase):
    def test_arizona_historical_inventory_stays_separate(self):
        index = read('az', 'opinions-index')
        rows = re.findall(r'^\| (\d{2}-\d{2}) \| (\d{4}) \|$', index, re.M)
        self.assertEqual(len(rows), 297)
        self.assertEqual(len({number for number, year in rows}), 297)
        pairs = '\n'.join(number + ' ' + year for number, year in sorted(rows))
        self.assertEqual(sha256(pairs.encode()).hexdigest(),
                         '6578aac267043fe23c383dcef805cfafded59e315573787c9e09027f7a9928fd')
        self.assertIn('**Index only.**', index)
        self.assertEqual(re.findall(r'^## (.+)$', read('az', 'opinions-full'), re.M),
                         ['County attorney advice · June 17, 1920'])
        for name in ('opinions-index', 'opinions-full', 'opinion-locators'):
            self.assertNotIn('azbar.org', read('az', name).lower())

    def test_historical_public_lawyer_opinions(self):
        index = read('mt', 'opinions-index')
        texts = read('mt', 'opinions-full')
        ids = ['8-266', '10-175', '11-247']
        self.assertEqual(re.findall(r'^\| (\d+-\d+) \|', index, re.M), ids)
        self.assertEqual(re.findall(r'^## Montana AG (\d+-\d+) · ', texts, re.M), ids)
        self.assertEqual(re.findall(r'^### Printed page (\d+)$', texts, re.M),
                         '266 267 268 175 176 177 247 248'.split())
        self.assertIn('Historical research only', texts)
        self.assertIn('represents adverse parties', texts)
        self.assertIn('the legal interests of the county or state and the company', texts)
        self.assertIn('disqualified from appearing on either side', texts)
        self.assertIn('year unclear in scan', texts)

    def test_signed_order_completes_utah_fee_rule(self):
        body = read('ut', 'rpc').split('## Rule 3-5.8\n', 1)[1].split('## Rule 3-6.1')[0]
        body = ' '.join(body.split())
        self.assertIn('include the factors listed in Rule 1.5', body)
        self.assertIn('anticipated versus the amount of work the lawyer actually performed.', body)
        self.assertEqual(re.findall(r'\[(\d+)\]', body), list('123456'))
        self.assertIn('July 31, 2026', body)
        self.assertIn('effective November 1, 2026', body)

    def test_directory_cross_checks(self):
        self.assertIn('76-4 (cross-reference in 89-2)', read('ak'))
        self.assertIn('Communications with Retained Experts', read('ak'))
        self.assertEqual(len(re.findall(r'^\| EO-', read('az'), re.M)), 10)
        self.assertEqual(len(re.findall(r'^\| \d+ \|', read('co'), re.M)), 124)
        self.assertIn('| 65 | withdrawn | 3/17/84, 10/10/2020 |', read('co'))
        self.assertEqual(read('co').count('| withdrawn'), 12)
        self.assertIn('15-02, 2015-02', read('nd'))
        pairs = re.findall(r'^\| (\d+-\d+) \| [^|]+ \| <([^>]+)>', read('nm'), re.M)
        self.assertEqual(len(set(pairs)), 102)
        self.assertEqual(len({p[0] for p in pairs}), 100)
        self.assertEqual(len({p[1] for p in pairs}), 97)
        tabs = re.findall(r'^\| (\d{4}) \| (\d+-\d+) ', read('sd'), re.M)
        self.assertEqual((len(tabs), len(set(t[0] for t in tabs))), (148, 34))


if __name__ == '__main__':
    unittest.main()

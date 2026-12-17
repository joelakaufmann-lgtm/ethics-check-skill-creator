"""Offline consistency checks for selected advisory publications and court orders."""
from pathlib import Path
import re
import unittest


def read(code, name):
    base = Path(__file__).resolve().parents[1] / 'example-skills'
    return (base / f'ethics-check-{code}' / 'references' / f'{name}.md').read_text(encoding='utf-8')


class AdvisoryTests(unittest.TestCase):
    def test_carolina_adoptions(self):
        index = read('nc', 'opinions-index')
        full = read('nc', 'opinions-full')
        entries = re.findall(r'^\| \[(\d{4} FEO \d+)\]\((https://www.ncbar.gov/[^)]+)\) \| ([^|]+) \|', index, re.M)
        self.assertEqual(len(entries), 48)
        self.assertEqual(len({key for key, *_ in entries}), 48)
        self.assertEqual([key for key, *_ in entries], re.findall(r'^## (.+)$', full, re.M))
        for key, url, date in entries:
            section = full.split(f'## {key}\n', 1)[1].split('\n## ', 1)[0]
            self.assertIn(f']({url}) · Adopted {date}', section)
            self.assertGreater(len(section), 350)
        self.assertIn('2024 FEO 1', full)
        self.assertIn('2026 FEO 1', full)

    def test_carolina_rules_and_credit(self):
        for name, total in [('admission-discipline', 29), ('disciplinary-procedure', 54)]:
            body = read('nc', name)
            keys = re.findall(r'^## (1[A-Z]\.\d{4}) ', body, re.M)
            self.assertEqual(len(keys), total)
            self.assertEqual(len(set(keys)), total)
        for name in ['opinions-full', 'opinions-index', 'admission-discipline', 'disciplinary-procedure']:
            body = read('nc', name)
            self.assertIn('property of the North Carolina State Bar', body)
            self.assertIn('/reprint-permission/', body)

    def test_florida_advisories_and_admission_dates(self):
        body = read('fl', 'court-advisories')
        self.assertEqual(re.findall(r'^## (SC\d+-\d+)', body, re.M),
                         ['SC20-1220', 'SC14-211', 'SC13-889'])
        self.assertEqual(len(re.findall(r'SHA-256 `[a-f0-9]{64}`', body)), 3)
        self.assertIn('index only', body)
        admission = read('fl', 'court-admission')
        for text in ['October 1, 2026', 'SC2026-0249', 'December 21, 2026', '5-15 Bar Jurisdiction']:
            self.assertIn(text, admission)

    def test_court_reviews_are_distinct(self):
        for code, identifiers in [('ky', ['E-423', 'E-435']), ('nj', ['Opinion 635', 'ACPE Docket 22-95'])]:
            body = read(code, 'court-review')
            self.assertIn('original committee texts remain missing', body)
            self.assertEqual(len(re.findall(r'Descrybe `c\d+` · SHA-256 `[a-f0-9]{64}`', body)), 2)
            for subject in identifiers:
                self.assertIn('## ' + subject + ' ·', body)

    def test_dc_scans_and_historical_amendments(self):
        scans = read('dc', 'upl-scans')
        self.assertEqual(scans.count('**Unverified OCR · PDF page '), 41)
        self.assertEqual(scans.count('## Opinion '), 7)
        self.assertEqual(scans.count('[Original scan]('), 8)
        self.assertIn('Executive branch lobbying letter', scans)
        self.assertEqual(read('dc', 'rule-xi-2008').count('**PDF page '), 35)
        conduct = read('dc', 'conduct-orders')
        self.assertEqual(conduct.count('### Rule '), 5)
        self.assertIn('July 21, 2025', conduct)
        self.assertIn('September 15, 2025', conduct)
        self.assertNotIn('Redlined versions', conduct)


if __name__ == '__main__':
    unittest.main()

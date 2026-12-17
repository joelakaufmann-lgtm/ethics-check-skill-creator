"""Coverage and source boundaries for the western public-lawyer review."""
import re
import unittest
from pathlib import Path


BASE = Path(__file__).resolve().parents[1] / 'example-skills'


def read(code, text='references/opinions-full'):
    return (BASE / ('ethics-check-' + code) / (text + '.md')).read_text(encoding='utf-8')


class WesternPublicLawyerTests(unittest.TestCase):
    def test_arizona_adopted_order_boundaries(self):
        text = read('az', 'references/authorization')
        self.assertIn('Rule 31.3. Exceptions to Rule 31.2.', text)
        self.assertIn('Rule 35. Bar Examination', text)
        self.assertNotIn('Rule 34. Application for Admission', text)
        screening = read('az', 'references/screening').split('**PDF page 75**')[1]
        self.assertIn('the respondent is under investigation', screening)
        self.assertNotIn('he or she is', screening)
        self.assertIn('[[No change]]', screening)

    def test_arizona_letter_excludes_private_series(self):
        letter = read('az')
        self.assertIn('June 17, 1920', letter)
        self.assertIn('Yuma County.', letter)
        self.assertNotIn('June 18', letter)
        self.assertNotIn('azbar.org', letter)
        self.assertEqual(297, len(set(re.findall(r'^\| (\d{2}-\d{2}) \| \d{4} \|$',
                                                read('az', 'references/opinions-index'), re.M))))

    def test_judicial_and_ag_series(self):
        for code, labels, scope in [
                ('ut', ['07-2', '96-1'], 'UCJA 3-109(9)'),
                ('co', ['2025-02', '2023-01', '2022-04'], 'XIII(A)'),
                ('nd', ['95-L-154', '2001-L-37', '2002-L-10'], 'statutory limits')]:
            full = read(code)
            self.assertIn(scope, full)
            self.assertEqual(labels, re.findall(r'^## ([\dL-]+) · ', full, re.M))
            self.assertEqual(len(labels), full.count('[Original publication]('))
            self.assertNotIn('Website Comments', full)
        self.assertIn('Do not apply lawyer Rule 1-522', read('ut'))
        self.assertIn('nor the Commission on Judicial Discipline is bound', read('co'))

    def test_external_sources_and_later_official_texts(self):
        for code, marker in [('ak', '2022-1-1.pdf'), ('sd', '7-16-19'),
                             ('nm', '2024-01'), ('wy', 'AGO 1983-008')]:
            self.assertIn(marker, read(code, 'BUILD-NOTES'))
            if code == 'wy':
                self.assertIn('AO-2017-003', read(code))
                self.assertNotIn('AGO 1983-008', read(code))
            elif code == 'sd':
                self.assertIn('Printed citation discrepancy', read(code))
                self.assertIn('7-16-19', read(code))
                self.assertIn('## 24-01 ·', read(code))
            else:
                self.assertNotIn(marker, read(code))

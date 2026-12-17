"""Guard the distinction between statutory conflicts, published ACPE text and bar advice."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'example-skills'


def ref(code, stem):
    return (ROOT / f'ethics-check-{code}' / 'references' / f'{stem}.md').read_text(encoding='utf-8')


class EastAdvisories(unittest.TestCase):
    def test_public_service_scope(self):
        ct = ref('ct', 'opinions-full')
        ma = ref('ma', 'opinions-full')
        self.assertEqual(re.findall(r'^## CEAB (\S+)', ct, re.M), ['2025-3', '2014-7', '2013-2'])
        self.assertEqual(ct.count('### Source page '), 23)
        self.assertEqual(ct.count('By order of the Board'), 3)
        self.assertIn('§ 1-81(a)(3)', ct)
        self.assertIn('No Connecticut Bar Association opinions', ct)
        self.assertEqual(re.findall(r'^## EC-COI-(\S+)', ma, re.M), ['88-21', '87-34', '80-45'])
        self.assertIn('§ 3(g)', ma)
        self.assertIn('former state employee', ma)
        self.assertNotIn('Help Us Improve', ma)

    def test_acpe_versions(self):
        full = ref('nj', 'opinions-full')
        self.assertEqual(re.findall(r'^## ACPE (.+?) · ', full, re.M),
                         ['735', '735 Supplement', '740', '741', '742'])
        self.assertIn('735 was modified', full)
        self.assertIn('landing page', full)
        self.assertEqual(full.count('### PDF page '), 18)
        self.assertEqual(full.count('https://dspace.njstatelib.org/server/api/'), 5)

    def test_unconfirmed_rules(self):
        court = ref('nj', 'admission-discipline')
        disc = ref('nj', 'disciplinary-procedure')
        for content, size in [(court, 7), (disc, 25)]:
            self.assertIn('Unconfirmed court rule copies', content)
            self.assertEqual(len(set(re.findall(r'^## R. (.+)$', content, re.M))), size)
            self.assertEqual(content.count('Descrybe version'), size)
        self.assertIn('## R. 1:21-6', court)
        self.assertIn('## R. 1:20-15A', disc)
        self.assertIn('## R. 1:20-23', disc)

    def test_new_hampshire_research_copies(self):
        supplement = ref('nh', 'court-rules')
        self.assertIn('Unconfirmed research copies', supplement)
        self.assertEqual(re.findall(r'^## Supreme Court Rule (.+)$', supplement, re.M),
                         ['37', '37A', '42', '42A', '42B', '42C', '42D', '42E'])
        self.assertEqual(supplement.count('Descrybe version'), 8)
        for stem in ('admission-discipline', 'disciplinary-procedure'):
            self.assertIn('](court-rules.md)', ref('nh', stem))


if __name__ == '__main__':
    unittest.main()

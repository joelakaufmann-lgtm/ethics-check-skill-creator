"""Check the narrow scope of the Virgin Islands public lawyer advisory."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / 'example-skills' / 'ethics-check-vi' / 'references'


class VirginIslandsAdvice(unittest.TestCase):
    def test_complete_memorandum(self):
        full = (REFS / 'opinions-full.md').read_text()
        self.assertEqual(re.findall(r'^### Printed page (\d+)$', full, re.M), ['123', '124'])
        first, second = re.findall(r'~~~text\n(.*?)\n~~~', full, re.S)
        self.assertTrue(first.startswith('May 31, 1977\n\n77-31 MEMORANDUM'))
        for phrase in ('posed by the United States Attorney for the Virgin Islands',
                       'the attorney and his or her assistants', 'Pub. L. No. 94-584',
                       'no political party symbols', 'Section 7326(b)'):
            self.assertIn(phrase, first)
        self.assertTrue(first.endswith('territory or'))
        self.assertTrue(second.startswith('possession of the United States.'))
        for phrase in ('efficient discharge', 'leave without pay', 'Leon Ulman',
                       'Office of Legal Counsel', '¹ It should be noted that in 1966'):
            self.assertIn(phrase, second)
        self.assertTrue(second.endswith('political parties and run under the party name and emblem.'))
        self.assertNotIn('\xad', full)

    def test_present_law_and_missing_territorial_series(self):
        index = (REFS / 'opinions-index.md').read_text()
        for phrase in ('Opinion 77-31', '1993 revision', '§ 7323', '§ 7324',
                       '28 CFR § 45.2', '211.1.11(d)', '211.1.7(a)(2)', 'Rule 212.1(b)',
                       'No Virgin Islands Bar or territorial disciplinary advisory series',
                       'addresses investigative authority only'):
            self.assertIn(phrase, index)
        for name in re.findall(r'\]\(([\w-]+\.md)\)', index):
            self.assertTrue((REFS / name).is_file(), name)
        self.assertIn('no lawyer ethics advice', (REFS / 'federal-prosecutors.md').read_text())


if __name__ == '__main__':
    unittest.main()

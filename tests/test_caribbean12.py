"""Protect the local, federal and historical limits of the Caribbean sources."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


def reference(code, stem):
    path = ROOT / 'example-skills' / f'ethics-check-{code}' / 'references' / f'{stem}.md'
    return path.read_text(encoding='utf-8')


class CaribbeanAdvice(unittest.TestCase):
    def test_harlan_documents_are_distinct(self):
        text = reference('pr', 'opinions-full')
        first, second, federal = text.split('\n## ')[1:]
        for fragment in ('#page=108', 'December 16, 1901', 'Acting Governor',
                         'article 427', 'incompatible', 'professional rewards'):
            self.assertIn(fragment, first)
        self.assertTrue(first.strip().endswith('JAMES S. HARLAN.'))
        for fragment in ('#page=195', 'July 19, 1902', 'approved the petition',
                         'admitted to the bar', 'JAMES S. HARLAN.'):
            self.assertIn(fragment, second)
        self.assertTrue(second.strip().endswith('The Chief Justice.'))
        self.assertNotIn('JAMES S. HARLAN.', federal)
        self.assertIn('neither a finding of misconduct nor the final outcome',
                      reference('pr', 'opinions-index'))

    def test_federal_pr_excerpts_retain_local_nexus_and_omissions(self):
        text = reference('pr', 'opinions-full').split('\n## ')[-1]
        self.assertEqual(re.findall(r'### Printed page (\d+)', text), ['318', '319', '320', '321', '322'])
        for fragment in ('District of Puerto Rico', 'Acosta Letter', 'November 2, 1981',
                         '[ABA quotation omitted.]', '[ABA discussion omitted.]', '[Notes 6–10 omitted.]',
                         'Larry L. Simms', 'three alternatives', 'outside counsel'):
            self.assertIn(fragment, text)
        self.assertNotIn('part-time, should not engage', text)

    def test_virgin_islands_authority_is_distinct_from_ethics_advice(self):
        text = reference('vi', 'federal-prosecutors')
        self.assertEqual(re.findall(r'### Printed page (\d+)', text), ['795', '796'])
        for fragment in ('October 2, 1980', 'Leon Ulman', 'authorized', 'investigative jurisdiction',
                         'no lawyer ethics advice', '211.3.8', '211.8.5', '§ 530B', '§ 77.2',
                         'Section 1617 was amended in 1984'):
            self.assertIn(fragment, text)
        self.assertIn('No lawyer ethics advisory opinions', reference('vi', 'opinions-full'))


if __name__ == '__main__':
    unittest.main()

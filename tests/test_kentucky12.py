"""Test provenance and disposition boundaries in Kentucky ethics advice."""
from pathlib import Path
import unittest


FILES = Path(__file__).resolve().parents[1] / 'example-skills' / 'ethics-check-ky' / 'references'


class KentuckyJudicialAdvice(unittest.TestCase):
    def test_link_to_lawyer_candidates(self):
        opinions = (FILES / 'opinions-full.md').read_text()
        self.assertIn('SCR 3.130(8.2)(b)', opinions)
        self.assertIn('No KBA text is reproduced', opinions)
        self.assertIn('A lawyer who is a candidate for judicial office', (FILES / 'rpc.md').read_text())

    def test_adoption_and_vacatur(self):
        _, adopted, vacated = (FILES / 'opinions-full.md').read_text().split('\n## JE-')
        for term in ('98 · fundraiser', 'food and drink', 'KRS 121.015(6), and by KRS 121.180(3)(a)',
                     'must be reported individually.', 'is hereby adopted', 'JE-100 is hereby vacated',
                     'Winter v. Wolnitzek', 'Carey v. Wolnitzek', 'Rule 4.1(A)(4)–(5)'):
            self.assertIn(term, adopted)
        for term in ('95 · retired', 'VACATED', 'Question: May retired judges',
                     'Answer: No.', 'subjective one.', 's/ Chairman', 'JE-95 is hereby vacated'):
            self.assertIn(term, vacated)
        self.assertNotIn('is hereby adopted', vacated)
        self.assertNotIn('Movant requests', adopted)


if __name__ == '__main__':
    unittest.main()

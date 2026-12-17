"""Keep distinct public authorities and the limits attached to their copies."""
from pathlib import Path
import re
import unittest


def read(code, name='opinions-full'):
    return (Path(__file__).resolve().parents[1] / 'example-skills' /
            f'ethics-check-{code}' / 'references' / f'{name}.md').read_text()


class CentralPublicAuthorities(unittest.TestCase):
    def test_missouri_official_scope(self):
        s = read('mo')
        self.assertEqual(re.findall(r'^## Formal Opinion (\d+)', s, re.M),
                         [str(i) for i in [115, *range(122, 129)]])
        for fragment in ('et_pb_', 'Reference Note:', 'All Rights Reserved', 'exceed S2,000'):
            self.assertNotIn(fragment, s)
        self.assertIn('As Amended, October 24, 2018', s)
        self.assertIn('Formal opinions shall be binding', read('mo', 'disciplinary-procedure'))

    def test_public_ethics_copies(self):
        for code, count in [('ar', 1), ('ks', 2), ('ms', 3), ('wi', 2)]:
            self.assertEqual(len(re.findall(r'^## ', read(code), re.M)), count)
        self.assertIn('89-E-19', read('ar'))
        self.assertIn('April 10, 1997', read('ks'))
        self.assertIn('February 15, 2001', read('ks'))
        self.assertEqual(read('ms').count('Section II omitted'), 3)
        self.assertNotIn('II. FACTS', read('ms'))
        self.assertNotIn('From:', read('wi'))

    def test_rule_records(self):
        for code, discipline, admission in [('mo', 31, 17), ('ky', 5, 7)]:
            for name, count in [('disciplinary-procedure', discipline), ('admission-discipline', admission)]:
                s = read(code, name)
                self.assertIn('Unconfirmed Descrybe', s)
                ids = re.findall(r'Descrybe `([0-9a-f-]+)`', s)
                self.assertEqual(len(ids), count)
                self.assertEqual(len(set(ids)), count)
                self.assertNotIn('Official linked materials:', s)

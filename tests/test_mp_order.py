"""Keep the CNMI order dates, source identities and historical snapshots separate."""
import datetime as dt
from pathlib import Path
import re
import unittest

MP = Path(__file__).resolve().parents[1] / 'example-skills' / 'ethics-check-mp'


def reference(name):
    return (MP / 'references' / (name + '.md')).read_text(encoding='utf-8')


class NmiOrders(unittest.TestCase):
    def test_assistance_has_a_legislative_record_but_no_rule_text(self):
        guide = reference('amendments').split('## Rule 3(1)')[0]
        evidence = {
            '24-8': 'house/agenda/24/1560.pdf#page=6',
            '24-07': 'senate/agenda/24/1562.pdf#page=3',
            '24-18': 'senate/journal/24/1562.pdf#page=4',
            '24-43': 'house/agenda/24/1570.pdf#page=8',
            '18 members': 'house/journal/24/1570.pdf#page=13',
        }
        for record, path in evidence.items():
            row, = [line for line in guide.splitlines() if path in line]
            self.assertIn(record, row)
        self.assertEqual(dt.date(2025, 12, 12) + dt.timedelta(days=60), dt.date(2026, 2, 10))
        for fact in ('February 10, 2026', 'February 12, 2026', '2026-PR-07',
                     'art. IV, § 9(a)', 'The operative text is missing'):
            self.assertIn(fact, guide)
        for file in ('discipline-2019', 'disciplinary-procedure'):
            text = ' '.join(reference(file).split())
            rule = text.split('Rule 5. Confidentiality')[-1].split('Rule 6. Immunity')[0]
            self.assertIn('(c) Disclosure of Allegations', rule)
            self.assertNotIn('(d)', rule)

    def test_local_rule_exception_and_its_own_effective_date(self):
        old = ' '.join(reference('rpc').split())
        later = ' '.join(reference('discipline-2019').split())
        self.assertIn('Association. (2) The commission', old)
        self.assertNotIn('cannabis-related laws', old)
        self.assertIn('cannabis-related laws. If CNMI law differs from federal law', later)
        self.assertIn('shall also advise the client regarding federal law and policy', later)
        guide = reference('amendments')
        self.assertIn('2019-ADM-0013-RUL', guide)
        self.assertIn('September 9, 2019** as the effective date', guide)
        self.assertIn('signed September 17 and e-filed September 18', guide)
        self.assertIn('September 9, 2019', (MP / 'SKILL.md').read_text(encoding='utf-8'))

    def test_guam_reciprocity_application_is_a_separate_route(self):
        guide = reference('amendments').split('## Guam lawyers seeking admission in the CNMI')[1]
        for fact in ('2026-ADM-0027-RUL', 'June 24, 2026', '79856982', '71-1(a)(4)',
                     'temporary admission', 'local-content attestation', 'certificates of admission',
                     '71-1(d)(2)', '72-1(d)(2)'):
            self.assertIn(fact, guide)
        packet, = re.findall(r'\((https://[^)]+\.usrfiles\.com/[^)]+\.pdf#page=4)\)', guide)
        self.assertIn('739e30_54e8fba1ab5a42be8778eda60674478d', packet)
        self.assertIn('2026-ADM-0027-RUL', (MP / 'SKILL.md').read_text(encoding='utf-8'))

"""Prevent silent truncation or reintroduction of private New York commentary."""
from hashlib import sha256
from pathlib import Path
import re
import unittest


REFS = Path(__file__).resolve().parents[1] / 'example-skills/ethics-check-ny/references'


class NewYorkRules(unittest.TestCase):
    def test_historical_answers_and_official_supplements(self):
        answers = (REFS / 'opinions-full.md').read_text(encoding='utf-8')
        self.assertIn('Historical research only', answers)
        questions = re.split(r'^## NYCLA Question \d+ · ', answers, flags=re.M)[1:]
        self.assertEqual(len(questions), 45)
        for item in questions:
            self.assertIn('Answer', item)
        law = (REFS / 'judiciary-law.md').read_text(encoding='utf-8')
        sections = re.findall(r'^## § (\S+)$', law, re.M)
        self.assertEqual(len(set(sections)), 15)
        self.assertTrue({'90', '468-a', '478', '484', '497'}.issubset(sections))
        rules = (REFS / 'board-examiners.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'^6000\.(\d+) [A-Z]', rules, re.M), [str(n) for n in range(1, 16)])
        orders = (REFS / 'joint-orders.md').read_text(encoding='utf-8')
        self.assertEqual(orders.count('nycourts.gov/LegacyPDFS/'), 4)

    def setUp(self):
        self.rpc = (REFS / 'rpc.md').read_text(encoding='utf-8')
        headings = re.split(r'^## Rule (\d+\.\d+) - ', self.rpc, flags=re.M)
        self.numbers = headings[1::2]
        self.rules = dict(zip(self.numbers, headings[2::2]))

    def test_all_rule_bodies_and_three_reservations(self):
        expected = [f'{chapter}.{item}' for chapter, end in enumerate([18, 4, 9, 5, 8, 5, 5, 5], 1)
                    for item in range(0 if chapter == 1 else 1, end + 1)]
        self.assertEqual(self.numbers, expected)
        for number, part in self.rules.items():
            heading, _, body = part.partition('\n')
            if number in ('2.2', '6.2', '7.4'):
                self.assertIn('[Reserved', heading)
                self.assertFalse(body.strip())
            else:
                self.assertGreater(len(body.strip()), 100, number)
        self.assertNotRegex(self.rpc, r'(?m)^#{2,} (Comment|Preamble|Scope|Index|Table of Contents)')
        adopted = self.rpc[self.rpc.index('## Rule 1.0 -'):].strip()
        self.assertEqual(sha256(adopted.encode()).hexdigest(),
                         '81d6995a9cedb1d8bdaebbb7967ef0b561673d87812fcb5d132fb07722a0eeeb')

    def test_july_edition(self):
        self.assertIn('July 1, 2026', self.rpc)
        self.assertIn('A lawyer shall make reasonable efforts to inquire into', self.rules['1.16'])
        self.assertIn('A lawyer shall not:', self.rules['3.4'])
        self.assertIn('Lawyers are strongly encouraged', self.rules['6.1'])
        self.assertIn('A lawyer may serve as a director', self.rules['6.3'])
        self.assertIn('A lawyer or law firm shall not:', self.rules['8.4'])
        self.assertIn('pregnancy outcomes, and reproductive healthcare and autonomy', self.rules['8.4'])

    def test_part_1215_order_only(self):
        text = (REFS / 'admission-discipline.md').read_text(encoding='utf-8')
        self.assertIn('https://www.nycourts.gov/legal-professional/letters-engagement', text)
        self.assertNotIn('[Name of Law Firm]', text)
        self.assertNotIn('New Court Rule Requires Lawyers', text)
        order = text.split('Order Adopted by the Appellate Divisions')[1].strip()
        self.assertIn('§1215.1 Requirements', order)
        self.assertIn('§1215.2 Exceptions', order)
        self.assertTrue(order.endswith('are to be rendered in New York.'))
        self.assertEqual(sha256(order.encode()).hexdigest(),
                         'a0cbe24e45559396d7658d57522fff1c70f20678abf395531cbd81e02cfd69e6')

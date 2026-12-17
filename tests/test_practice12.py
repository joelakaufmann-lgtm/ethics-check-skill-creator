"""Boundaries of the federal advisory, court texts and research-only material."""
from pathlib import Path
import re
import unittest


LIB = Path(__file__).resolve().parents[1] / 'example-skills'


def ref(code, name):
    return (LIB / f'ethics-check-{code}/references/{name}.md').read_text(encoding='utf-8')


class PracticeSources(unittest.TestCase):
    def test_guam_federal_advisory_and_declaratory_judgment(self):
        text = ref('gu', 'opinions-full')
        self.assertEqual(['326', '327', '328', '329', '330'], re.findall(r'^### Page (\d+)$', text, re.M))
        self.assertIn('We conclude that the statute forbids the representation.', text)
        self.assertIn('RICHARD L. SHIFFRIN', text)
        self.assertIn('No Guam Bar advice', text)
        source = re.search(r'\]\((https://www.justice.gov/[^)]+)\)', text)[1]
        self.assertIn(source, ref('gu', 'opinions-index'))
        court = ref('gu', 'executive')
        self.assertEqual(['84', '85'], re.findall(r'^> \[(\d+)\]', court, re.M))
        self.assertIn('must implement conflict protocols', court)
        self.assertNotIn('2024 Guam 18', text)

    def test_torres_screening_distinguishes_lawyer_from_office(self):
        text = ref('mp', 'screening')
        self.assertEqual(['28', '29', '35'], re.findall(r'^> ¶ (\d+) ', text, re.M))
        self.assertIn('REVERSE the disqualification of the entire OAG', text)
        self.assertIn('AFFIRM the disqualification of Kingman', text)
        self.assertIn('certified version controls', text)

    def test_american_samoa_practice_without_publisher_notes(self):
        text = ref('as', 'practice')
        self.assertIn('class A misdemeanor.', text)
        self.assertIn('Our answer to the question of pro se appearances', text)
        self.assertIn('Appellant contends that the crime of unauthorized', text)
        self.assertNotIn('Search All Cases', text)
        self.assertNotIn('III. Respondent', text)
        self.assertNotIn('Evidence was sufficient to convict defendant', text)

    def test_kentucky_recusal_is_separate(self):
        text = ref('ky', 'recusal')
        self.assertIn('2021-SC-000134-RR', text)
        self.assertIn('ENTERED: June 17, 2021.', text)
        self.assertEqual(6, text.count('### Page '))
        self.assertIn('JE-101', text)
        self.assertNotIn('JE-101', ref('ky', 'opinions-full'))

    def test_research_aids_separate_from_subsequent_advice(self):
        wy = ref('wy', 'county-client')
        self.assertIn('Weed and pest control district', wy)
        self.assertIn('blank eighth page', wy)
        for code, label, excluded in [('as', '2014-008', 'Parisi v. Parisi'),
                                      ('mp', '2013-007', '2025 MP 6'),
                                      ('vi', '77-31', '4B Op. O.L.C. 795'),
                                      ('wy', '2017-003', 'AGO 1983-008')]:
            with self.subTest(code=code):
                self.assertIn(label, ref(code, 'opinions-full'))
                self.assertNotIn(excluded, ref(code, 'opinions-full'))

"""Guard role, issuer, date and excerpt limits for the newest supplements."""
from pathlib import Path
import unittest


LIBRARY = Path(__file__).resolve().parents[1] / 'example-skills'


class TerritorialResearch(unittest.TestCase):
    def document(self, code, name):
        root = LIBRARY / f'ethics-check-{code}'
        self.assertIn(f'references/{name}.md', (root / 'SKILL.md').read_text())
        return (root / 'references' / f'{name}.md').read_text()

    def test_candidate_replacement_and_scope(self):
        text = self.document('ok', 'candidate')
        for phrase in ('98-16 has been superseded', '¶ 6 As a practical matter',
                       'Paragraphs 1–5 only', 'We decline to answer', 'Rule 6.2A(1)',
                       '2023 OK 38', '§10.3.', 'Rule 8.2'):
            self.assertIn(phrase, text)
        self.assertNotIn('{6 Discussion', text)
        self.assertNotIn('¶ 6 Discussion', text)

    def test_statutes_and_reliance(self):
        text = self.document('gu', 'public-service')
        for section in ('15203', '15204', '15205', '15210', '15401(a)(2)'):
            self.assertIn('§ ' + section, text)
        self.assertIn('acted in reliance on it in good faith', text)
        self.assertIn('omitted or misstated', text)
        self.assertNotIn('2021 NOTE:', text)
        mp = self.document('mp', 'postemployment')
        for phrase in ('2015-03', '§ 8543', '§ 8561(j)', 'shall be confidential', 'unconfirmed'):
            self.assertIn(phrase, mp)

    def test_territorial_cases_and_consultations(self):
        samoa = self.document('as', 'multiple-clients')
        self.assertIn('motion to withdraw is granted', samoa)
        self.assertIn('motion to withdraw is denied', samoa)
        self.assertIn('[12]', samoa)
        self.assertNotIn('Search All Cases', samoa)
        pr = self.document('pr', 'servicio-publico')
        self.assertIn('Regla 1.11', pr)
        self.assertIn('respuestas individuales quedan fuera', pr)
        vi = self.document('vi', 'multijurisdictional')
        self.assertIn('2021 VI 24', vi)
        self.assertIn('paragraphs 13–15', vi)
        self.assertIn('declined to add Model Rule 5.5(c)', vi)

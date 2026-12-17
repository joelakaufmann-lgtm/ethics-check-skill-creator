"""Regression checks for the December 16 Louisiana and Tennessee court captures."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
LA, TN = [ROOT / 'example-skills' / f'ethics-check-{code}' for code in ('la', 'tn')]


def ref(folder, name):
    return (folder / 'references' / f'{name}.md').read_text(encoding='utf-8')


class SouthernRules(unittest.TestCase):
    def test_instructions_and_conduct(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-I', '-B', 'tools/build_skillmd.py', tmp, 'la', 'tn'],
                           cwd=ROOT, capture_output=True, check=True)
            for folder, marker, count in [(LA, '## Rule', 62), (TN, '### RPC', 59)]:
                self.assertEqual((Path(tmp) / folder.name / 'SKILL.md').read_bytes(),
                                 (folder / 'SKILL.md').read_bytes())
                rpc = ref(folder, 'rpc')
                self.assertEqual(len(re.findall(rf'^{marker} [0-9.]+$', rpc, re.M)), count)
                for rule, clause in [('1.6', 'shall not reveal information relating to the representation'),
                                     ('1.7', 'representation involves a concurrent conflict'),
                                     ('1.15', 'in connection with a representation separate')]:
                    body = rpc.split(f'\n{marker} {rule}\n', 1)[1].split(f'\n{marker} ', 1)[0]
                    self.assertIn(clause, ' '.join(body.split()))
        self.assertIn('May 10, 2023', (LA / 'SKILL.md').read_text())
        self.assertNotIn('connector', ref(TN, 'rpc'))
        self.assertIn('tncourts.gov/', ref(TN, 'rpc'))

    def test_louisiana_motion_and_missing_form(self):
        admission = ref(LA, 'admission-discipline')
        discipline = ref(LA, 'disciplinary-procedure')
        for tag, n in [('XVII §', 16), ('XVIII §', 6), ('XXX rule', 7)]:
            self.assertEqual(admission.count(f'\n### {tag} '), n)
        self.assertIn('The linked Part C form is separate', admission)
        self.assertIn('Obtain the linked form', (LA / 'SKILL.md').read_text())
        self.assertIn('Requisites for Admission to the Bar', admission)
        self.assertEqual(discipline.count('\n### XIX § '), 39)
        self.assertEqual(re.findall(r'^## Rule XIX · Appendix (.)$', discipline, re.M), list('ABCDE'))
        self.assertIn('certificate of counsel for the moving party', discipline)
        self.assertIn('Amended effective September 30, 2026', discipline)
        self.assertIn('Overdraft Notification Authorization', discipline)
        self.assertEqual(ref(LA, 'opinions-full').count('\n## Opinion '), 22)

    def test_tennessee_registration_and_vacatur(self):
        admission = ref(TN, 'admission-discipline')
        discipline = ref(TN, 'disciplinary-procedure')
        self.assertEqual(admission.count('\n### Rule 7 article '), 17)
        self.assertEqual(admission.count('\n### Rule 21 § '), 9)
        self.assertIn('November 13, 2026', admission)
        self.assertEqual(discipline.count('\n### Rule 9 § '), 37)
        self.assertIn('order filed December 4, 2026', discipline)
        self.assertIn('Effective during the 2027 registration year', discipline)
        self.assertIn('Effective beginning with the 2028 registration year', discipline)
        self.assertIn('shall bind the Board and the person requesting the opinion', discipline)
        self.assertIn('advisory opinion shall not be binding on the Board', discipline)
        self.assertIn('Verify the referenced statutes separately', (TN / 'SKILL.md').read_text())
        full = ref(TN, 'opinions-full').split('\n## Formal Ethics Opinion ')[1:]
        self.assertEqual(len(full), 204)
        affected = [entry for entry in full if entry.startswith('2017-F-163')]
        self.assertEqual(len(affected), 2)
        for entry in affected + [ref(TN, 'opinions-index')]:
            self.assertIn('M2018-01932-SC-BAR-BP', entry)
            self.assertIn('vacated opinion', entry)

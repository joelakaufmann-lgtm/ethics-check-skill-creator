"""Check the four decisions independently from bar advisory coverage."""
from hashlib import sha256
from pathlib import Path
import re
import runpy
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
BUILDER = runpy.run_path(str(ROOT / 'tools/build_ethics_rulings.py'))
CASES = BUILDER['CASES']


def reference(code):
    path = ROOT / 'example-skills' / f'ethics-check-{code}' / 'references' / 'ethics-ruling.md'
    return path.read_text(encoding='utf-8')


class JudicialRulings(unittest.TestCase):
    def test_all_retained_pages_and_digests(self):
        limits = {'mp': (1, 17), 'pr': (2, 15), 'vi': (1, 49), 'vt': (1, 17)}
        self.assertEqual(set(limits), set(CASES))
        for code, (first, last) in limits.items():
            with self.subTest(code=code):
                text = reference(code)
                case = CASES[code]
                self.assertIn(case.url, text)
                self.assertIn(case.digest, text)
                self.assertIn('separate from advisory ethics opinions', text)
                pages = re.findall(r'^## PDF page (\d+)\n\n~~~text\n(.+?)\n~~~$', text, re.M | re.S)
                self.assertEqual([int(n) for n, _ in pages], list(range(first, last + 1)))
                body = '\f'.join(' '.join(p.split()) for _, p in pages)
                self.assertEqual(sha256(body.encode('utf-8')).hexdigest(), case.text_digest)
                instructions = (ROOT / 'tools/jurisdictions' / f'{code}.py').read_text(encoding='utf-8')
                self.assertIn('ethics-ruling.md', instructions)

    def test_reject_unreviewed_pdf_before_extraction(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            (source / CASES['pr'].filename).write_bytes(b'different source')
            with self.assertRaisesRegex(ValueError, 'changed source'):
                BUILDER['extract'](source, CASES['pr'])

    def test_judgment_and_former_canons_in_spanish(self):
        text = reference('pr')
        self.assertIn('Canon 25 en lugar del 35', text)
        body = ' '.join(text.split('## PDF page 2\n')[1].split())
        self.assertNotIn('Materia:', body)
        self.assertIn('Cánones 18, 19, 20, 23 y 35', body)
        self.assertIn('SENTENCIA', body)
        self.assertIn('Secretario del Tribunal Supremo', body)

    def test_scope_and_separate_opinions(self):
        mp = ' '.join(reference('mp').split())
        self.assertIn('We deny the petition in its entirety.', mp)
        self.assertIn('Conflicts Disqualifying a Law Firm', mp)
        majority, swan = reference('vi').split('## PDF page 16\n')
        self.assertIn('Rule 211.1.7', majority.split('## PDF page 9\n')[1])
        self.assertIn('SWAN, Associate Justice, concurring in part and dissenting in part', ' '.join(swan.split()))
        self.assertIn('Rule 211.1.7', swan)
        vt = ' '.join(reference('vt').split())
        self.assertIn('BURGESS, J., concurring', vt)
        self.assertIn('REIBER, C.J., concurring in part and dissenting in part', vt)
        self.assertIn('reprimand respondents for violating Rule 4.1', vt)

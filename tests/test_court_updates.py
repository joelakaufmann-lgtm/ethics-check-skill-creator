"""Release checks for the December 16 court supplements. No source downloads."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'example-skills'


def ref(code, name):
    path = LIB / f'ethics-check-{code}' / 'references' / (name + '.md')
    return path.read_text(encoding='utf-8')


class CourtUpdates(unittest.TestCase):
    def test_california_books(self):
        for book, size in [('rpc', 69), ('state-bar-act', 134),
                           ('admission-discipline', 62), ('disciplinary-procedure', 232)]:
            with self.subTest(book=book):
                text = ref('ca', book)
                self.assertEqual(text.count('**PDF page '), size)
                hashes = set(re.findall(r'original SHA-256 `([a-f0-9]{64})`', text))
                self.assertEqual(len(hashes), 5 if book == 'admission-discipline' else 1)
        self.assertIn('§ 6068 Duties of Attorney', ref('ca', 'state-bar-act'))
        rpc = ref('ca', 'rpc')
        for heading in ('Rule 1.6 Confidential', 'Rule 1.7 Conflict', 'Rule 1.15 Safekeeping',
                        'Rule 8.3 Reporting'):
            self.assertIn(heading, rpc)
        self.assertIn('if the flat fee exceeds $1,000.00', rpc)
        skill = (LIB / 'ethics-check-ca/SKILL.md').read_text(encoding='utf-8')
        self.assertNotIn('Rule 1.5(d)(2)', skill)
        self.assertIn('§ 6068(b)', skill)

    def test_virginia_orders_are_distinct_events(self):
        index = ref('va', 'opinions-index')
        rows = re.findall(r'^\| ([\d, ]+) \|', index, re.M)
        self.assertEqual(len(rows), 23)
        self.assertEqual(len({n for row in rows for n in row.split(', ')}), 28)
        self.assertEqual(index.count('Scan link only'), 2)
        text = ref('va', 'opinions-full')
        self.assertEqual(text.count('## LEO '), 21)
        self.assertEqual(text.count('## LEO 1890 · '), 2)
        self.assertIn('April 7, 2020', text)
        self.assertIn('modified version', index)
        for i in range(1, 10):
            self.assertIn(f'Rule 1A:{i}.', ref('va', 'admission-discipline'))

    def test_georgia_court_appendices(self):
        full = ref('ga', 'opinions-full')
        numbers = re.findall(r'^## FAO (\d+-\d+)', full, re.M)
        self.assertEqual(numbers, ['24-1', '22-1', '20-1', '16-2', '13-1'])
        for section in full.split('## FAO ')[1:]:
            self.assertIn('APPENDIX', section.upper())
            self.assertIn('QUESTION', section.upper())
            self.assertIn('SHA-256', section)
        self.assertIn('August 11, 2026', full)
        self.assertEqual(ref('ga', 'admission-rules').count('**PDF page '), 26)

    def test_instruction_regeneration(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-I', '-B', 'tools/build_skillmd.py', tmp, 'ga', 'va'],
                           cwd=ROOT, stdout=subprocess.PIPE, check=True)
            for code in ('ga', 'va'):
                path = Path('ethics-check-' + code) / 'SKILL.md'
                self.assertEqual((Path(tmp) / path).read_bytes(), (LIB / path).read_bytes())

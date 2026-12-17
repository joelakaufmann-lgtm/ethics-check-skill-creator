"""Check the Oregon notice, directory boundaries and Utah's referral-fee warning."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'example-skills'
REFS = LIB / 'ethics-check-or' / 'references'


class WestAdvisories(unittest.TestCase):
    def test_oregon_notice_kept_in_all_osb_files(self):
        files = [path.read_text(encoding='utf-8') for path in REFS.glob('*.md')]
        self.assertGreaterEqual(len(files), 5)
        notices = [text.split('### Oregon State Bar\n\n')[1].split('\n\n---')[0]
                   for text in files]
        self.assertEqual(len(set(notices)), 1)
        for requirement in ('Copyright ©1997-2026', 'informational purposes',
                            'non-commercial purposes', 'must include this copyright notice',
                            'other than the OSB', 'Trademark Notice'):
            self.assertIn(requirement, notices[0])

    def test_oregon_coverage_and_status(self):
        index = (REFS / 'opinions-index.md').read_text(encoding='utf-8')
        full = (REFS / 'opinions-full.md').read_text(encoding='utf-8')
        listed, omitted = index.split('## Archived records')
        entries = re.findall(r'^\| (\d{4}-\d+) \|', listed, re.M)
        pointers = re.findall(r'^\| (\d{4}-\d+) \|', omitted, re.M)
        self.assertEqual(entries, re.findall(r'^## OSB Formal Opinion (\S+)', full, re.M))
        self.assertEqual(len(entries), 194)
        self.assertEqual(sorted(int(key.split('-')[1]) for key in entries + pointers),
                         list(range(1, 210)))
        self.assertEqual(full.count('**PDF page '), 743)
        self.assertEqual(full.count('SHA-256 '), 194)
        self.assertIn('2005-14 | Withdrawn 2026', omitted)
        self.assertEqual(len(pointers), 15)
        self.assertIn('2024-204', entries)
        repaired = full.split('## OSB Formal Opinion 2024-204\n')[1].split('## OSB Formal Opinion')[0]
        page = repaired.split('**PDF page 5**')[1].split('**PDF page 6**')[0]
        self.assertIn('A 2017 ABA Formal Ethics Opinion concluded, “information is', page)
        self.assertNotIn('OSLQLRQ', full)
        self.assertIn('2026-209', entries)
        self.assertIn('2016 Revision', full.split('## OSB Formal Opinion 2005-110\n')[1]
                      .split('## OSB Formal Opinion')[0])

    def test_utah_referral_fee_timing(self):
        text = (LIB / 'ethics-check-ut' / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('printed 25-02', text)
        self.assertIn('Rule 3-5.8 effective November 1, 2026', text)
        self.assertIn('mid-sentence in paragraph (b)', text)

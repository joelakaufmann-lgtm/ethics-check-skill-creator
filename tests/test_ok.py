"""Oklahoma coverage checks using only the distributed example."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
OK = ROOT / 'example-skills' / 'ethics-check-ok'


def read(stem):
    return (OK / 'references' / f'{stem}.md').read_text(encoding='utf-8')


class Oklahoma(unittest.TestCase):
    def test_generated_instructions_and_missing_authority(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-I', '-B', 'tools/build_skillmd.py', tmp, 'ok'],
                           cwd=ROOT, capture_output=True, check=True)
            self.assertEqual((Path(tmp) / OK.name / 'SKILL.md').read_bytes(),
                             (OK / 'SKILL.md').read_bytes())
        self.assertIn('Obtain the complete applicable provisions', (OK / 'SKILL.md').read_text())
        self.assertIn('§6.4', read('disciplinary-procedure'))
        self.assertIn('No procedural text', read('disciplinary-procedure'))

    def test_court_links_and_earmarked_funds(self):
        for stem, count in [('rpc', 59), ('disciplinary-procedure', 98), ('admission-discipline', 17)]:
            ids = re.findall(r'^- \[.*?\]\(https://www\.oscn\.net/.*?CiteID=(\d+)\)$', read(stem), re.M)
            self.assertEqual(len(ids), count)
            self.assertEqual(len(set(ids)), count)
        rules = read('rpc')
        self.assertEqual(re.findall(r'^## Rule 1\.15\(([a-z])\)$', rules, re.M), list('abcdefghijklmno'))
        earmarked = rules.split('## Rule 1.15(f)')[1].split('## Rule 1.15(g)')[0]
        self.assertIn('set off for fees', earmarked)

    def test_board_history_and_later_order(self):
        admission = read('admission-discipline')
        self.assertEqual(admission.count('## RULE '), 16)
        before, historical = admission.split('## Historical Board PDF')
        self.assertIn('CiteID=553817', before)
        self.assertIn('NextGen', before)
        self.assertIn('(date), shall continue', historical)
        self.assertNotIn('NextGen', historical)

    def test_opaques_and_duplicates(self):
        index = read('opinions-index')
        labels = re.findall(r'^- \[([\d-]+)\]\(https://www\.okbar\.org/ethics-opinion-no-\1/\)$', index, re.M)
        expected = {str(i) for i in range(1, 331)} - {'210', '289'}
        self.assertCountEqual(labels, expected | {'37-2', '230-2', '242-2', '276-2'})
        self.assertIn('Identity conflict', index)
        self.assertIn('No full texts', read('opinions-full'))

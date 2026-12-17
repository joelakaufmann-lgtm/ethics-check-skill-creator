"""Offline checks for the Vermont snapshots and their amendment warnings."""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'example-skills' / 'ethics-check-vt'
REF = SKILL / 'references'


class Vermont(unittest.TestCase):
    def test_generated_instructions(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-I', '-B', str(ROOT / 'tools' / 'build_skillmd.py'),
                            tmp, 'vt'], check=True, capture_output=True)
            actual = (Path(tmp) / SKILL.name / 'SKILL.md').read_text()
        self.assertEqual(actual, (SKILL / 'SKILL.md').read_text())
        self.assertIn('Never infer a holding', actual)

    def test_historical_and_amended_rules(self):
        rpc = (REF / 'rpc.md').read_text()
        headings = re.findall(r'^## Rule (\d\.\d+[ABC]?)\. ', rpc, re.M)
        self.assertEqual(len(headings), 63)
        self.assertEqual(len(set(headings)), 63)
        self.assertEqual(re.findall(r'^## Rule (\S+)\. REPEALED', rpc, re.M), ['1.15C', '2.2'])
        self.assertIn('November 14, 2022', rpc)
        self.assertIn('privilege and client prejudice', rpc)
        for rule in ('1.6', '1.15A'):
            historical = rpc.split('## Rule ' + rule + '. ', 1)[1].split('\n## ', 1)[0]
            self.assertIn('[2022 order]', historical)
            self.assertNotIn('change or potential change of employment', historical)

    def test_admission_and_procedure_transitions(self):
        for name, count, changed, date in [
            ('disciplinary-procedure', 28, '12', 'January 2026'),
            ('disciplinary-procedure', 28, '16', 'July 2026'),
            ('admission-discipline', 29, '9', 'January 2027'),
            ('admission-discipline', 29, '13', 'January 2027'),
        ]:
            with self.subTest(name=name, rule=changed):
                data = (REF / (name + '.md')).read_text()
                entries = re.split(r'(?im)^## rule (\d+)\. ', data)
                self.assertEqual(entries[1::2], list(map(str, range(1, count + 1))))
                self.assertIn(date, entries[2 * int(changed)].split('\n\n')[1])

    def test_conflicts_topic_links(self):
        links = (REF / 'opinions-index.md').read_text()
        rows = re.findall(r'^\| (\d\d-\d\d) \| (.*) \|$', links, re.M)
        self.assertEqual(len(rows), 145)
        self.assertEqual(len(dict(rows)), len(rows))
        files = re.findall(r'\((https://www\.vtbar\.org/[^)]+\.pdf)\)', links)
        self.assertEqual(len(set(files)), 172)
        self.assertEqual(Counter(r.count('[PDF ') for _, r in rows), {1: 118, 2: 27})
        self.assertEqual(dict(rows)['98-13'].count('[PDF '), 2)
        self.assertIn('No opinion text bundled', (REF / 'opinions-full.md').read_text())

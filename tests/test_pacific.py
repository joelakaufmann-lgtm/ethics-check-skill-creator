"""Regression checks on the dated Hawaiʻi and Northern Mariana Islands snapshots."""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / 'example-skills'
HI = LIBRARY / 'ethics-check-hi'
MP = LIBRARY / 'ethics-check-mp'


def reference(folder, name):
    return (folder / 'references' / f'{name}.md').read_text(encoding='utf-8')


def rule(text, number):
    return text.split(f'\n## Rule {number}\n', 1)[1].split('\n## Rule ', 1)[0].strip()


class Pacific(unittest.TestCase):
    def test_skill_instructions_rebuild_without_generic_authority_conflicts(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-I', '-B', 'tools/build_skillmd.py', tmp, 'hi', 'mp'],
                           cwd=ROOT, capture_output=True, check=True)
            for folder in (HI, MP):
                self.assertEqual((Path(tmp) / folder.name / 'SKILL.md').read_bytes(),
                                 (folder / 'SKILL.md').read_bytes())
        instructions = (MP / 'SKILL.md').read_text()
        self.assertIn('Rule 3(1)', instructions)
        self.assertNotIn('Flag every ABA reference as interpretive', instructions)
        self.assertIn('Rule 5(d)', instructions)
        self.assertIn('applicable Model Rules 1.6', instructions)

    def test_hawaii_rule_coverage_and_limits(self):
        rpc = reference(HI, 'rpc')
        adm = reference(HI, 'admission-discipline')
        proc = reference(HI, 'disciplinary-procedure')
        numbers = re.findall(r'^## Rule ([\d.]+)$', rpc, re.M)
        self.assertEqual(len(numbers), 57)
        self.assertEqual(len(set(numbers)), 57)
        self.assertNotRegex(rpc + adm + proc, r'(?m)^\s*(?:HRPC|RSCH|RDB)(?:--|—|–)\d')
        self.assertEqual(len(re.findall(r'^## Rule ', adm, re.M)), 25)
        self.assertNotIn('\n## Rule 2\n', adm)
        self.assertEqual(len(re.findall(r'^### 2\.', proc, re.M)), 27)
        self.assertEqual(re.findall(r'^### DB Rule (\d+)$', proc, re.M), list(map(str, range(1, 34))))
        def operative(n):
            return ' '.join(rule(rpc, n).split('COMMENTS:')[0].split())
        self.assertIn('(c) A lawyer shall reveal', operative('1.6'))
        self.assertIn('consent after consultation, confirmed in writing', operative('1.7'))
        self.assertIn('Rule 4 of the Hawaiʻi Rules Governing Trust Accounting', operative('1.15'))
        self.assertIn('Separate trust accounting rules', adm)

    def test_board_index_and_captions(self):
        text = reference(HI, 'opinions-full')
        self.assertEqual(text.count('\n## Formal Opinion No. '), 19)
        self.assertEqual(text.count('[Reviewed OCR]('), 7)
        self.assertIn('## Formal Opinion No. 18 and 22\n', text)
        self.assertEqual(re.findall(r'^\| (\d+) \| Deleted', reference(HI, 'opinions-index'), re.M),
                         ['35', '39', '49'])
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            for folder in LIBRARY.glob('ethics-check-??'):
                if folder == HI:
                    shutil.copytree(folder, work / folder.name)
                else:
                    (work / folder.name).symlink_to(folder, target_is_directory=True)
            cmd = [sys.executable, '-I', 'tools/verify.py', tmp]
            subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True)
            # Keep all headings intact and swap only the source caption.
            copy = work / HI.name / 'references' / 'opinions-full.md'
            copy.write_text(text.replace('FORMAL OPINION NO. 31', 'FORMAL OPINION NO. 35', 1))
            failure = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn('Board PDF captions differ', failure.stdout)

    def test_nmi_conduct_excerpt_and_known_amendment(self):
        proc = reference(MP, 'disciplinary-procedure')
        self.assertEqual(re.findall(r'^## Rule (\d+)$', proc, re.M), list(map(str, range(1, 23))))
        grounds = rule(proc, 3)
        self.assertEqual(grounds, rule(reference(MP, 'rpc'), 3))
        self.assertEqual(re.findall(r'^\((\d+)\)', grounds, re.M), list('123456789'))
        self.assertIn('most recent version of the Model Rules', ' '.join(grounds.split()))
        self.assertIn('Rule 5(d)', rule(proc, 5))
        self.assertNotRegex(rule(proc, 5), r'(?m)^\(d\)')
        reciprocal = ' '.join(rule(proc, 16).split())
        self.assertIn('pending professional disciplinary action', reciprocal)
        self.assertIn('copy of the final adjudication', reciprocal)

    def test_nmi_title_ix_and_separate_scoring_order(self):
        admission = reference(MP, 'admission-discipline')
        title, order = admission.split('## April 2, 2026 order\n')
        self.assertIn('effective August 4, 2025', title)
        self.assertEqual(re.findall(r'^## Rule (\d+)$', title, re.M), list(map(str, range(70, 76))))
        counts = {70: 8, 71: 6, 72: 3, 73: 3, 74: 2, 75: 2}
        for division, count in counts.items():
            self.assertEqual(re.findall(r'^### Rule ([\d-]+)$', rule(title, division), re.M),
                             [f'{division}-{n}' for n in range(1, count + 1)])
        sections = re.split(r'(?m)^### Rule ([\d-]+)\n', title)
        body = {k: ' '.join(v.split()) for k, v in zip(sections[1::2], sections[2::2])}
        self.assertNotIn('(d)', body['71-1'])
        self.assertIn('(2) Local Content Essays.', body['72-1'])
        self.assertIn('26 points', body['72-1'])
        self.assertIn('72-1(d)(2)', title)
        self.assertIn('2025-ADM-0006-RUL', order)
        self.assertIn('71-1(d)(2)', order)
        self.assertIn('615', order)
        self.assertIn('(e) Association with Local Attorney.', body['73-1'])
        self.assertIn('immediate presence of the supervising attorney', body['73-3'])
        self.assertIn('Prior Denial or Pending Complaint', body['74-2'])
        self.assertIn('dignity and civility', body['75-2'])
        self.assertIn('Obtain current forms', title)
        self.assertNotIn('Obtain the Rules of Admission', (MP / 'SKILL.md').read_text())

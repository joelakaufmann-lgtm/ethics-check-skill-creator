"""Offline regression checks for the five December 2026 U.S. additions."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CODES = ('md', 'ok', 'sc', 'vi', 'vt')
REFERENCES = ('rpc', 'admission-discipline', 'disciplinary-procedure',
              'opinions-index', 'opinions-full')
PUBLIC_SERIES = {
    'md': ('public-advisories', ['80-3', '80-23', '81-20']),
    'ok': ('candidate', ['2007 OK JUD ETH 2', '2010 OK JUD ETH 1']),
    'sc': ('state-ethics', ['AO92-008', 'AO92-169', 'AO92-217', 'AO93-002', 'AO93-048']),
    'vi': ('opinions-full', ['77-31']),
    'vt': ('public-advisories', ['JEC 32', 'JEC 30']),
}


def folder(code):
    return ROOT / 'example-skills' / f'ethics-check-{code}'


def reference(code, name):
    return (folder(code) / 'references' / f'{name}.md').read_text(encoding='utf-8')


def conduct_ids(last_numbers, extra):
    """Include reserved and repealed entries. A count alone can hide a substitution."""
    return [f'{chapter}.{number}' for chapter, end in enumerate(last_numbers, start=1)
            for number in range(0 if chapter == 1 else 1, end + 1)] + extra


class NewUSSkills(unittest.TestCase):
    def test_installable_snapshots(self):
        for code in CODES:
            with self.subTest(code=code):
                skill = folder(code)
                self.assertFalse((skill / 'STATUS.md').exists())
                for name in ('LICENSE.md', 'DISCLAIMER.md', 'BUILD-NOTES.md', 'SKILL.md'):
                    self.assertTrue((skill / name).read_text(encoding='utf-8').strip(), name)
                instructions = (skill / 'SKILL.md').read_text(encoding='utf-8')
                self.assertIn(f'name: {skill.name}\n', instructions)
                self.assertIn('complete by category' if code in PUBLIC_SERIES else 'partial',
                              instructions.lower())
                self.assertRegex(instructions, r'(?i)\b(?:verify|check|confirm)\b')
                for name in REFERENCES:
                    self.assertIn(f'{name}.md', instructions)
                    self.assertTrue(reference(code, name).strip(), name)
                # None of these editions includes the actual bar opinion series.
                full = reference(code, 'opinions-full')
                if code == 'vi':
                    self.assertIn('No lawyer ethics advisory opinions from a territorial body', full)
                else:
                    self.assertRegex(full, r'(?i)\bno (?:full |opinion )+texts?\b')
                self.assertNotRegex(full, r'(?im)^## (?:formal |advisory |ethics )?opinion [#\d]')
                if code in PUBLIC_SERIES:
                    name, labels = PUBLIC_SERIES[code]
                    self.assertIn(f'{name}.md', instructions)
                    public = reference(code, name)
                    for label in labels:
                        self.assertIn(label, public)

    def test_instructions_match_jurisdiction_modules(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-I', '-B', 'tools/build_skillmd.py', tmp, *CODES],
                           cwd=ROOT, check=True, stdout=subprocess.PIPE)
            for code in CODES:
                with self.subTest(code=code):
                    skill = folder(code)
                    self.assertEqual((Path(tmp) / skill.name / 'SKILL.md').read_bytes(),
                                     (skill / 'SKILL.md').read_bytes())

    def test_maryland_advance_fee_change_and_unresolved_motion_deadline(self):
        rpc = reference('md', 'rpc')
        for number in ('19-301.6', '19-301.7', '19-301.15'):
            self.assertIn(number, rpc)
        self.assertIn('July 1, 2025', rpc)
        self.assertRegex(rpc, r'(?i)consent[^.\n]{0,60}(?:removed|eliminated|deleted)')
        self.assertIn('rule19_301_15changes.pdf', rpc)
        procedure = reference('md', 'disciplinary-procedure')
        for source in ('19-728', 'ro227th.pdf', 'ro228th_0.pdf', '228therratum.pdf'):
            self.assertIn(source, procedure)
        self.assertIn('or any motion', procedure)
        self.assertRegex(procedure, r'(?i)omits? motions')
        self.assertRegex(procedure, r'(?i)unresolved|discrepancy|inconsistent')

    def test_oklahoma_trust_text_and_locator_identity(self):
        rpc = reference('ok', 'rpc')
        self.assertEqual(re.findall(r'^## Rule 1\.15\(([a-z])\)', rpc, re.M),
                         list('abcdefghijklmno'))
        self.assertIn('specific purpose', rpc.split('## Rule 1.15(f)')[1].split('## ')[0])
        for name, count in (('rpc', 59), ('disciplinary-procedure', 98)):
            ids = re.findall(r'^- \[.*?CiteID=(\d+)', reference('ok', name), re.M)
            self.assertEqual(len(ids), count)
        self.assertIn('CiteID=553817', reference('ok', 'admission-discipline'))
        index = reference('ok', 'opinions-index')
        pairs = re.findall(r'^- \[([\d-]+)\]\(https://www\.okbar\.org/ethics-opinion-no-([\d-]+)/\)$',
                           index, re.M)
        self.assertCountEqual([label for label, _ in pairs],
                              [str(i) for i in range(1, 331) if i not in (210, 289)]
                              + ['37-2', '230-2', '242-2', '276-2'])
        self.assertTrue(all(label == slug for label, slug in pairs))

    def test_south_carolina_nested_rules_and_advisory_opinions(self):
        rpc = reference('sc', 'rpc')
        self.assertCountEqual(re.findall(r'^## Rule 407, .*?RPC ([\d.]+):', rpc, re.M),
                              conduct_ids((19, 4, 9, 5, 7, 5, 5, 5), []))
        self.assertIn('charging lien', rpc.split('RPC 1.15:')[1].split('## ')[0])
        for name, number, count in (('admission-discipline', 417, 6),
                                    ('disciplinary-procedure', 413, 35)):
            ids = re.findall(rf'^## Rule {number}, .*?Rule (\d+):', reference('sc', name), re.M)
            self.assertEqual(ids, list(map(str, range(1, count + 1))))
        index = reference('sc', 'opinions-index')
        self.assertEqual(re.findall(r'^\| (\d+-\d+) \|', index, re.M), ['25-01', '25-02', '26-01'])

    def test_virgin_islands_separate_trust_and_discipline_rules(self):
        rpc = reference('vi', 'rpc')
        self.assertCountEqual(re.findall(r'^## Rule 211\.(\d+\.\d+(?:-\d+)?)', rpc, re.M),
                              conduct_ids((18, 4, 9, 4, 7, 5, 6, 5),
                                          [f'1.15-{i}' for i in range(1, 7)]))
        proc = reference('vi', 'disciplinary-procedure')
        # The court document prints one identifier with a space ("207. 9").
        self.assertEqual(re.findall(r'^## Rule 207\. *(\d+)', proc, re.M), list(map(str, range(1, 30))))
        self.assertRegex(proc, r'(?im)^## Rule 207\.18.*reciprocal discipline')
        self.assertIn('IOLTA', rpc)
        self.assertIn('February 1, 2014', reference('vi', 'admission-discipline'))
        self.assertIn('July 1, 2014', proc)

    def test_vermont_historical_rules_and_separate_future_amendment(self):
        rpc = reference('vt', 'rpc')
        self.assertCountEqual(re.findall(r'^## Rule (\d+\.\d+[A-Z]?)\.', rpc, re.M),
                              conduct_ids((18, 4, 9, 5, 7, 5, 6, 5), ['1.15A', '1.15B', '1.15C']))
        for rule, year in (('1.6', '2022'), ('1.7', '2018'), ('1.15A', '2022')):
            self.assertIn(year, rpc.split(f'## Rule {rule}. ')[1].split('## ')[0])
        admissions = reference('vt', 'admission-discipline')
        self.assertIn('July 1, 2026', admissions)
        self.assertIn('January 1, 2027', admissions)
        self.assertRegex(admissions, r'(?i)future')
        self.assertIn('July 1, 2026', reference('vt', 'disciplinary-procedure'))
        index = reference('vt', 'opinions-index')
        labels = re.findall(r'^\| ([^|]+) \| \[PDF', index, re.M)
        self.assertEqual(len(labels), 145)
        self.assertEqual(len(set(labels)), 145)
        self.assertEqual(len(set(re.findall(r'\[PDF \d+\]\(([^)]+)\)', index))), 172)

"""Keep the opinion supplements, source extracts and skill instructions consistent."""
from collections import Counter
from pathlib import Path
import re
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / 'example-skills'


def read(code, name):
    return (EXAMPLES / ('ethics-check-' + code) / 'references' / (name + '.md')).read_text()


class SeriesCompletion(unittest.TestCase):
    def test_skill_replay_and_routing(self):
        codes = ('in', 'mi', 'ri', 'ar', 'ia', 'ky')
        with TemporaryDirectory() as temp:
            subprocess.run([sys.executable, '-I', str(ROOT / 'tools/build_skillmd.py'),
                            temp, *codes], check=True, capture_output=True)
            for code in codes:
                directory = 'ethics-check-' + code
                skill = (EXAMPLES / directory / 'SKILL.md').read_text()
                self.assertEqual(skill, (Path(temp) / directory / 'SKILL.md').read_text())
                for ref in (EXAMPLES / directory / 'references').glob('*.md'):
                    self.assertIn(ref.name, skill)

    def test_iowa_commission_scope(self):
        text = read('ia', 'commission-regulations')
        self.assertEqual(re.findall(r'^## Rule ([0-9.]+)$', text, re.M),
                         [f'{c}.{n}' for c, total in [(38, 9), (40, 6), (42, 11),
                                                      (43, 8), (44, 15), (49, 5)]
                          for n in range(1, total+1)])
        self.assertIn('Rules 44.16 to 44.20 Reserved.', text)
        self.assertIn('11-30-2026.chapter.44.pdf#page=7', text)

    def test_kentucky_order_is_separate(self):
        order = read('ky', 'future-order-2027')
        self.assertEqual(re.findall(r'^## Order 2026-42 · Effective July 1, 2027 · PDF page (\d+)$',
                                    order, re.M), [str(n) for n in range(1, 208)])
        self.assertIn('SCR 3.06(1.15) Safekeeping property', order)
        self.assertNotIn('SCR 3.06(1.15)', read('ky', 'rpc'))
        skill = (EXAMPLES / 'ethics-check-ky' / 'SKILL.md').read_text()
        self.assertIn('Never apply these amendments to earlier conduct.', skill)

    def test_arkansas_external_opinions(self):
        links = read('ar', 'advisory-leads')
        self.assertEqual(re.findall(r'^\| \[(\d+-\d+)\]\(https://higherlogicdownload', links, re.M),
                         ['92-01', '94-01', '95-01'])
        self.assertNotIn('higherlogicdownload', read('ar', 'opinions-full'))

    def test_commission_index(self):
        index = re.findall(r'^\| (#\d+-\d+) \|', read('in', 'opinions-index'), re.M)
        full = re.findall(r'^## Disciplinary Commission Opinion (#\S+)',
                          read('in', 'opinions-full'), re.M)
        self.assertEqual(len(set(index)), 13)
        self.assertEqual(index, full)
        review = read('in', 'series-review')
        self.assertEqual(set(index), set(re.findall(r'#\d+-\d+', review)))
        self.assertIn('ISBA Opinion 1 of 2020', review)
        self.assertIn('Rule 13.1. Waiver of Educational Requirements', read('in', 'admission-discipline'))

    def test_michigan_scope(self):
        rows = read('mi', 'opinions-index').splitlines()
        index = [row.split('|')[1].strip() for row in rows if re.match(r'^\| [A-Z]+-\d+ \|', row)]
        full = re.findall(r'^## ([A-Z]+-\d+)$', read('mi', 'opinions-full'), re.M)
        self.assertEqual(index, full)
        self.assertEqual(len(set(index)), 396)
        self.assertEqual(Counter(i.split('-')[0] for i in index),
                         {'RI': 345, 'R': 21, 'JI': 28, 'J': 2})
        review = read('mi', 'series-review')
        recent = set(re.findall(r'\[(RI-39\d)\]', review))
        self.assertEqual(recent, {f'RI-{i}' for i in range(391, 397)})
        self.assertEqual(recent.intersection(index), {'RI-395'})
        refined = [row.split('|')[1].strip() for row in rows if 'refined by Ethics Opinion RI-392' in row]
        self.assertEqual(len(refined), 7)
        for number in refined:
            self.assertIn(number, review)
        self.assertEqual(re.findall(r'^\(([A-Z])\) ', read('mi', 'temporary-admission'), re.M),
                         list('ABCDEFGH'))

    def test_rhode_island_distinct_series(self):
        general = re.findall(r'^## General Informational Opinion No\. (\d+)',
                             read('ri', 'opinions-full'), re.M)
        self.assertEqual(general, list('12346789'))
        self.assertIn('No. 5 withdrawn', read('ri', 'opinions-index'))
        text = read('ri', 'numbered-2025-26')
        table = re.findall(r'^\| \[(\d{4}-\d\d)\]\(https://www.courts.ri.gov/Opinions/EAP-\1.pdf\)',
                           text, re.M)
        expected = [f'{year}-{i:02}' for year, count in [(2025, 15), (2026, 14)]
                    for i in range(1, count + 1)]
        self.assertEqual(sorted(table), expected)
        pins = runpy.run_path(str(ROOT / 'tools/build_series.py'))['PANEL']
        self.assertEqual(sorted(pins), expected)
        self.assertIn('| 2025-12-12 | 2025-12-15 |', text)
        opinions = text.split('## Panel Opinion ')[1:]
        self.assertEqual(table, [op.splitlines()[0] for op in opinions])
        for opinion in opinions:
            self.assertGreater(len(opinion), 1000)
            self.assertIn('REASONING', opinion)
        order = read('ri', 'competence-order')
        self.assertIn('Section 1. Article V, Rule 1.1', order)
        self.assertIn('nor carry the force of law', order)
        self.assertIn('Judicial Officers', order)


if __name__ == '__main__':
    unittest.main()

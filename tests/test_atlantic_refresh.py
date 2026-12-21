"""Offline checks for the December 20 Northeast editions and their source boundaries."""
from pathlib import Path
import re
import unittest


LIB = Path(__file__).resolve().parents[1] / 'example-skills'


def read(code, file):
    return (LIB / ('ethics-check-' + code) / file).read_text(encoding='utf-8')


class AtlanticRefresh(unittest.TestCase):
    def test_guidance_and_limits(self):
        for code, name in [('ny', 'client-funds'), ('ct', 'bar-examiners'), ('nj', 'acpe-747')]:
            notes = read(code, 'BUILD-NOTES.md')
            self.assertEqual(notes.count('## U.S. rebuild\n'), 1)
            first_line = notes.split('## U.S. rebuild\n\n')[1].splitlines()[0]
            skill = read(code, 'SKILL.md')
            self.assertIn(first_line, skill)
            self.assertIn(f'`{name}.md`', skill)
            self.assertIn(f'tools/build_atlantic_refresh.py {code} INPUTS', notes)
            self.assertIn('December 20 review', skill)

    def test_iola_and_overdraft_rules(self):
        funds = read('ny', 'references/client-funds.md')
        self.assertEqual(re.findall(r'^### Section 7000\.(\d+) ', funds, re.M),
                         [str(n) for n in range(1, 23)])
        report = funds.split('## [22 NYCRR § 1300.1]')[1]
        self.assertEqual(re.findall(r'^\(([a-h])\) ', report, re.M), list('abcdefgh'))
        self.assertIn('honored [and the banking institution', report)
        self.assertIn('five banking days', report)
        self.assertIn('10 business days', report)
        self.assertIn('shall promptly notify their banking institutions', report)
        self.assertNotIn('Cite as (Casemaker)', report)

    def test_examiners_sequence_and_distinct_effective_dates(self):
        rules = read('ct', 'references/bar-examiners.md')
        panels = re.split(r'^## ARTICLE (\S+) - ', rules, flags=re.M)
        counts = {'I': 5, 'II': 3, 'III': 6, 'IV': 3, 'V': 9, 'V(A)': 9,
                  'VI': 15, 'VII': 6, 'VIII': 3, 'IX': 7, 'X': 3}
        self.assertEqual(panels[1::2], list(counts))
        for name, panel in zip(panels[1::2], panels[2::2]):
            sections = re.findall(r'^### Art\.? ([^- ]+)-(\w+)', panel, re.M)
            numbers = [str(i) for i in range(1, counts[name] + 1)]
            if name == 'VI':
                numbers = ['1A', '1B'] + numbers[1:-1]
            self.assertEqual(sections, [(name, n) for n in numbers])
        self.assertIn('VI-8. CANDOR IN THE ADMISSION PROCESS', rules)
        for marker in ('August 17, 2026', 'January 1, 2027', 'March 1, 2027'):
            self.assertIn(marker, panels[0])

    def test_disputed_funds_comparison_and_liens(self):
        opinions = read('nj', 'references/acpe-747.md')
        for number, length in [('747', 4), ('748', 6)]:
            pages = re.findall(r'^### ACPE ' + number + r' · PDF page (\d+)$', opinions, re.M)
            self.assertEqual(pages, [str(i) for i in range(1, length + 1)])
        rpc = read('nj', 'references/rpc.md').split('## RPC 1.15\n')[1]
        quoted = rpc[rpc.index('(b) Upon receiving'):rpc.index('(d) A lawyer')]
        self.assertIn(' '.join(quoted.split()), opinions.split('## ACPE 748 · Liens', 1)[0])
        self.assertIn('clearly frivolous', opinions)
        self.assertIn('potential liability', opinions.split('## ACPE 748 · Liens', 1)[1])
        self.assertIn('unconfirmed', read('nj', 'SKILL.md'))

    def test_board_and_scanned_petition_page(self):
        board = read('ma', 'references/board-rules.md')
        ids = re.findall(r'^## Section (\d+\.\d+[A-Z]?)', board, re.M)
        self.assertEqual(len(ids), 121)
        self.assertEqual(len(set(ids)), 121)
        self.assertEqual(ids[-1], '5.13')
        self.assertEqual(len(re.findall(r'^## Section .*\[Reserved', board, re.M)), 8)
        self.assertIn('## Section 3.14 Petition for Discipline', board)
        self.assertIn('Set twenty days after such service', board)
        self.assertIn('within 14 days after the date of', board)
        self.assertNotIn('APPENDIX. APPLICATION', board)
        self.assertIn('board-rules.md', read('ma', 'references/disciplinary-procedure.md'))

    def test_statutory_repeal_markers(self):
        chapter = read('nh', 'references/chapter-311.md')
        self.assertEqual(chapter.count('## RSA 311:'), 24)
        self.assertEqual(chapter.count(' Repealed by '), 4)
        self.assertIn('[RSA 311:2-a repealed by 2022, 194:1, effective January 1, 2030.]', chapter)
        self.assertIn('II. [Repealed.]', chapter)
        self.assertIn('III. Each attorney supervising a paraprofessional', chapter)
        self.assertIn('311:13 Lien on Verdict', chapter)

    def test_pa_orders_reconcile_archive_gap(self):
        orders = read('pa', 'references/court-orders.md')
        self.assertEqual(re.findall(r'^## \[No\. (\d+)', orders, re.M),
                         ['272', '267', '266', '235', '206'])
        self.assertIn('Rule 222 is adopted', orders)
        self.assertIn('Rule 222. Commencement and conclusion of judicial service.', orders)
        self.assertIn('effective September 1, 2023, except', orders)
        self.assertIn('May 1, 2024', orders)
        self.assertTrue(orders.rstrip().endswith('in (d)(1).'))
        old = read('pa', 'references/disciplinary-procedure.md')
        self.assertIn('omits Rule 222', old)
        self.assertEqual(old.count('## Rule 403\n'), 2)
        self.assertNotIn('## Rule 222\n', old)

    def test_maryland_statute_boundaries(self):
        law = read('md', 'references/statutes.md')
        numbers = re.findall(r'^## \[§ 10-(\d+)\]\(.*?/10-\1\.pdf\)', law, re.M)
        self.assertEqual(len(set(numbers)), 32)
        self.assertNotIn('[Previous][Next]', law)
        self.assertIn('after July 1, 2030', law)
        self.assertIn('A lawyer who willfully violates', law)
        self.assertIn('A person who willfully violates', law)
        self.assertIn('January 5, 2027', read('md', 'references/admission-discipline.md'))

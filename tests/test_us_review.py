"""Offline source and edition checks. No network or model calls."""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from tools import build_nv, us_review


def read(code, name):
    return (us_review.LIB / f'ethics-check-{code}' / name).read_text(encoding='utf-8')


def reference(code, name='opinions-index'):
    return read(code, f'references/{name}.md')


class ReviewTests(unittest.TestCase):
    def test_all_findings_and_topic_tables(self):
        report = us_review.report()
        self.assertEqual(us_review.REPORT.read_text(encoding='utf-8'), report)
        self.assertEqual(report.count('#december-20-2026-source-review)'), 56)
        self.assertIn('| Rebuild | 1 |', report)
        self.assertIn('| Comparison | 23 |', report)
        self.assertIn('| Publication | 32 |', report)

    def test_generated_instructions_preserve_review(self):
        tools = us_review.ROOT / 'tools'
        codes = sorted(p.stem for p in (tools / 'jurisdictions').glob('??.py'))
        self.assertEqual(len(codes), 51)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-I', tools / 'build_skillmd.py', tmp, *codes],
                           stdout=subprocess.DEVNULL, check=True)
            for code in codes:
                with self.subTest(code=code):
                    output = Path(tmp) / f'ethics-check-{code}' / 'SKILL.md'
                    self.assertEqual(output.read_text(encoding='utf-8'), read(code, 'SKILL.md'))

    def test_rule_variants(self):
        for code, required in {
            'tx': ('Rule 1.05', 'Rule 1.06', 'January 1, 2027'),
            'wy': ('September 21, 2026', 'Rule 1.15](references/rpc.md) · lines '),
            'wa': ('RPC 1.15A through 1.15B',),
            'vi': ('Rule 211.1.15 through 1.15-6',),
            'az': ('External ER 1.6', '[ER 1.7](references/conduct-orders.md)', 'ER 1.15(g) in R-23-0006'),
            'ok': ('External Rule 1.6', 'External Rule 1.7'),
            'mp': ('Incorporation only', 'Rule 5(d)'),
        }.items():
            with self.subTest(code=code):
                review = read(code, 'BUILD-NOTES.md').split(us_review.SECTION)[1]
                for term in required:
                    self.assertIn(term, review)

    def test_opinion_identifiers(self):
        self.assertEqual(set(re.findall(r'^\| #(\d-\d\d) \|', reference('in'), re.M)),
                         set('1-18 2-18 1-20 1-21 1-22 2-22 3-22 1-23 2-23 1-24 2-24 1-25 2-25'.split()))
        numbers = re.findall(r'^\| (\d+) \|', reference('mo'), re.M)
        self.assertEqual(sorted(map(int, numbers)), [115, *range(117, 129)])
        links = re.findall(r'<(https://[^> ]+\.pdf)>', reference('nd'), re.I)
        self.assertEqual((len(links), len(set(links))), (359, 226))

    def test_repeals_and_withdrawal(self):
        rows = re.findall(r'^\| (\d+) \| (.*)$', reference('mn'), re.M)
        self.assertEqual(len(rows), 26)
        self.assertEqual([int(n) for n, row in rows if 'No repeal shown' in row],
                         [1, 8, 13, 17, 19, 20, 22, 23, 24, 25, 26])
        self.assertEqual(sum('[Repealed]' in row for _, row in rows), 15)
        self.assertIn('withdrawn', read('nc', 'BUILD-NOTES.md').split(us_review.SECTION)[1])
        self.assertNotRegex(reference('nc', 'opinions-full'), r'(?im)^#+ .*2026 FEO 2\b')

    def test_nebraska_mismatched_summary(self):
        self.assertIn('foreclosure summary', reference('ne'))
        sections = re.split(r'(?m)^## Opinion ', reference('ne', 'opinions-full'))
        copies = [s.split('\n', 3)[-1].strip() for s in sections if s.split()[0] == '81-1']
        self.assertEqual(len(copies), 2)
        self.assertGreater(len(copies[0]), 200)
        self.assertEqual(copies[0], copies[1])


class NevadaTests(unittest.TestCase):
    def test_signed_orders_and_remote_transition(self):
        notes = read('nv', 'BUILD-NOTES.md')
        for order in build_nv.ORDER.values():
            self.assertIn(build_nv.DOCKET + order[0], notes)
        for date in ['July 23, 2019', 'May 23', 'December 18, 2025', 'January 17–27']:
            self.assertIn(date, notes)
        self.assertIn('January 17–27', read('nv', 'SKILL.md'))
        readme = read('nv', 'README.md')
        self.assertIn('remote-practice.md', readme)
        self.assertNotIn('SCR 49.2 in-house', readme)
        self.assertNotIn('NRPC 8.5 choice of law', read('nv', 'SKILL.md'))
        earlier = reference('nv', 'nrpc').split('\nRule 5.5. ')[1].split('\nRule 5.5A. ')[0]
        self.assertNotIn('public-facing office', earlier)
        supplement = reference('nv', 'remote-practice')
        self.assertIn('For December 2 use the earlier', supplement)
        self.assertIn('From December 3 read both exhibits', supplement)
        self.assertIn('Rule 42.2. Remote practice', supplement)
        self.assertIn('(8) The lawyer is physically located', supplement)
        self.assertIn('consistent with paragraph (b)(8)', supplement)
        self.assertEqual(supplement.count('public-facing office'), 2)
        self.assertIn('(e) Conduct and discipline', supplement)

    def test_reject_unknown_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'rpc.html').write_bytes(b'<p>Different edition</p>')
            with self.assertRaisesRegex(ValueError, 'different source'):
                build_nv.extract(Path(tmp), 'rpc')

    def test_cutoffs_and_parallel_versions(self):
        rpc = reference('nv', 'nrpc')
        scr = reference('nv', 'scr')
        self.assertIn('Amendments Through October 31, 2025', rpc)
        self.assertIn('Amendments Through January 20, 2026', scr)
        self.assertEqual(len(build_nv.HEAD.findall(rpc)), 66)
        counts = Counter(build_nv.HEAD.findall(scr))
        self.assertEqual(len(counts), 160)
        self.assertEqual({k: n for k, n in counts.items() if n > 1}, {'93': 2, '214': 2})
        for number in ['93', '214']:
            heads = [s for s in scr.splitlines() if s.startswith('Rule ' + number + '. ')]
            self.assertIn('through December 30, 2027', heads[0])
            self.assertIn('Effective December 31, 2027', heads[1])
        skill = read('nv', 'SKILL.md')
        for term in ['ADKT 538', 'ADKT 629', 'ADKT 633', 'December 3, 2026',
                     'December 31, 2027', 'withhold a conclusion']:
            self.assertIn(term, skill)

    def test_funds_admission_and_cle(self):
        scr = reference('nv', 'scr')
        funds = scr.split('\nRule 78. ')[1].split('\nRule 79. ')[0]
        self.assertIn('in accordance with SCR 217', funds)
        self.assertIn('inspection upon request', funds)
        self.assertIn('Rule 79. Disclosures by members', scr)
        self.assertIn('Rule 217. Creation and maintenance of interest-bearing trust accounts', scr)
        self.assertIn('Rule 78.5 of these rules', scr)
        self.assertRegex(scr, r'(?s)\n78\.5\.{3,}.{1,150}R\.+ 8/22/19')
        self.assertIn('(h) Employed exclusively as in-house counsel', scr.split('\nRule 49.1. ')[1].split('\nRule 49.2. ')[0])
        self.assertIn('Rule 49.3. Limited practice for law students or graduates', scr)
        self.assertIn('Rule 205. Scope.', scr)
        self.assertIn('Rule 210. Minimum continuing legal education', scr)
        skill = read('nv', 'SKILL.md')
        for term in ['SCR 78(1)(a)', 'SCR 78(1)(b)', 'SCR 217', 'SCR 49.1(1)(h)',
                     'SCR 49.3 for students', 'SCR 205, 210', 'SCR 79 concerns disclosures']:
            self.assertIn(term, skill)

    def test_conduct_and_privilege(self):
        rpc = reference('nv', 'nrpc')
        self.assertIn('(1) Reserved', rpc.split('\nRule 1.5. ')[1].split('\nRule 1.6. ')[0])
        self.assertIn('(d) A lawyer shall reveal', rpc.split('\nRule 1.6. ')[1].split('\nRule 1.7. ')[0])
        funds = rpc.split('\nRule 1.15. ')[1].split('\nRule 1.16. ')[0]
        self.assertEqual(re.findall(r'^\(([a-g])\) ', funds, re.M), list('abcdefg'))
        self.assertIn('Rule 4.4. Respect for Rights of Third Persons', rpc)
        self.assertIn('Paragraph (e)(1) is reserved', read('nv', 'SKILL.md'))
        privilege = reference('nv', 'privilege')
        for term in ['NRS 49.095 ', 'NRS 49.115 ', 'NRS 49.385 ', 'Rule 26. General Provisions',
                     '(3) Trial Preparation: Materials', '(4) Trial Preparation: Experts']:
            self.assertIn(term, privilege)

    def test_issued_series_and_draft(self):
        files = re.findall(r'^## Document \d+: Opinion_(\d+)_(.*)\.pdf$', reference('nv', 'opinions-full'), re.M)
        self.assertEqual([int(n) for n, title in files if title != 'Summary'], list(range(1, 62)))
        self.assertEqual([int(n) for n, title in files if title == 'Summary'], [51, 52])
        self.assertEqual([int(n) for n, title in files if '_Rev' in title], [9, 25, 27, 28, 31, 34])
        self.assertIn('Exclude the draft from issued opinions', read('nv', 'BUILD-NOTES.md'))

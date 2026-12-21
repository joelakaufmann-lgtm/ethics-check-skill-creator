"""Offline checks of the two December 20 Pacific rebuilds."""
from collections import Counter
from pathlib import Path
import re
import tempfile
import unittest

from tools import build_pacific_refresh as builder

LIB = Path(__file__).resolve().parents[1] / 'example-skills'


def read(code, name):
    return (LIB / f'ethics-check-{code}/references/{name}.md').read_text(encoding='utf-8')


class PacificRefresh(unittest.TestCase):
    def test_pinned_input_filenames_and_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'a').write_bytes(b'first')
            (root / 'b').write_bytes(b'second')
            stamp = builder.digest(root, ['a', 'b'])
            self.assertEqual(stamp, builder.digest(root, ['b', 'a']))
            with self.assertRaises(ValueError):
                builder.digest(root, ['a', 'a'])
            (root / 'b').write_bytes(b'different edition')
            self.assertNotEqual(stamp, builder.digest(root, ['a', 'b']))

    def test_california_sources(self):
        text = read('ca', 'rules-of-court-title-9')
        numbers = re.findall(r'^## Rule (9\.[0-9.]+)$', text, re.M)
        self.assertEqual((len(numbers), len(set(numbers))), (50, 50))
        self.assertEqual(text.count('[Judicial Council page]'), 49)
        self.assertIn(builder.CA_ORDER, text)
        self.assertIn(builder.CA_NEW, text)
        self.assertIn('Rule 9.24 adopted effective December 1, 2025.', text)
        self.assertIn('may further require', text.split('## Rule 9.24')[1].split('## Rule 9.30')[0])
        self.assertIn('Rule 9.81 adopted effective August 1, 2026.', text)
        rpc = read('ca', 'rpc')
        self.assertIn('client’s business and the other jurisdiction', rpc)
        self.assertIn('domestic violence restraining', rpc.split('Rule 7.3 Solicitation of Clients')[1])
        self.assertIn('June 1, 2026.', rpc)
        self.assertNotIn('that lawyer i\ns associated', rpc)

    def test_coprac_missing_records(self):
        index = read('ca', 'opinions-index')
        missing = set(re.findall(r'\[(\d{4}-\d+)\]\(https://www.calbar.org/', index))
        ids = re.findall(r'^## CAL_(\d{4}-\d+)', read('ca', 'opinions-full'), re.M)
        self.assertEqual(len(ids), 179)
        self.assertEqual(len(missing), 10)
        self.assertFalse(set(ids) & missing)
        self.assertCountEqual(ids, re.findall(r'^\| \*\*(\d{4}-\d+)\*\*', index, re.M))

    def test_washington_sources_and_dates(self):
        for kind, (name, _, size) in builder.WA_BOOKS.items():
            text = read('wa', name)
            urls = re.findall(r'^Source PDF: (.+)$', text, re.M)
            self.assertEqual((len(urls), len(set(urls))), (size, size))
            self.assertTrue(all(url.startswith(builder.WA + 'pdf/' + kind + '/') for url in urls))
            self.assertEqual(text.count('```text\n'), size)
            self.assertIn('September 1, 2026.', text)
        orders = read('wa', 'orders')
        adopted, comment = orders.split('## Published for comment')
        self.assertEqual(adopted.count(builder.WA_ORDERS), 5)
        self.assertEqual(comment.count(builder.WA_ORDERS), 4)
        self.assertNotIn('1716', adopted)
        self.assertIn('1716', comment)
        self.assertIn('April 30, 2027', comment)
        self.assertIn('shall inquire into and assess', read('wa', 'rpc'))
        self.assertIn('60 days of service', read('wa', 'disciplinary-procedure'))
        discovery = read('wa', 'discovery')
        self.assertIn('(b) Inadvertent Disclosure', discovery)
        self.assertIn('(6) Claims of Privilege', discovery)

    def test_wsba_record_status(self):
        index = read('wa', 'opinions-index')
        rows = [line.split(' | ') for line in index.split('## Master table')[1].split('## Topic')[0].splitlines()
                if line.startswith('| ')][1:]
        ids = [row[0].removeprefix('| ') for row in rows]
        self.assertEqual(len(set(ids)), 1492)
        self.assertCountEqual(ids, re.findall(r'^## WSBA Advisory Op\. (\S+)', read('wa', 'opinions-full'), re.M))
        self.assertEqual(Counter(row[4] for row in rows), {
            'Active': 1231, 'Withdrawn': 258, 'Superseded (per database note)': 1,
            'Active — no text in database': 2})
        self.assertEqual([key for key, row in zip(ids, rows) if 'no text' in row[4]], ['1719', '1845'])
        self.assertEqual([key for key, row in zip(ids, rows) if 'Superseded' in row[4]], ['902'])
        archived = index.split('## Archived records')[1]
        self.assertEqual(len(re.findall(r'^\| ', archived, re.M)) - 1, 57)

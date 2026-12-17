"""Offline checks for the December 16 primary-source and opinion updates."""
import re
import unittest
from pathlib import Path

LIBRARY = Path(__file__).resolve().parents[1] / 'example-skills'


def ref(code, name):
    return (LIBRARY / f'ethics-check-{code}' / 'references' / f'{name}.md').read_text()


class OpinionUpdates(unittest.TestCase):
    def test_west_virginia_captures_each_link_and_page(self):
        index = ref('wv', 'opinions-index')
        full = ref('wv', 'opinions-full')
        rows = re.findall(r'^\| (WV-\d+) \| \[.*\]\((https://[^)]+)\) \| (\d+) \|', index, re.M)
        self.assertEqual([r[0] for r in rows], [f'WV-{i:03}' for i in range(1, 113)])
        self.assertEqual(sum(int(r[2]) for r in rows), 488)
        self.assertEqual(len(set(re.findall(r'SHA-256 `([a-f0-9]{64})`', full))), 112)
        parts = full.split('\n### ')[1:]
        self.assertEqual(len(parts), len(rows))
        for (key, url, count), section in zip(rows, parts):
            self.assertTrue(section.startswith(key + ' — '))
            self.assertIn(f'[Source PDF]({url})', section)
            markers = re.findall(rf'\*\*{key} · PDF p. (\d+)\*\*\n\n```text\n\S', section)
            self.assertEqual(markers, [str(i) for i in range(1, int(count) + 1)])

    def test_west_virginia_cautions_and_public_file(self):
        index = ref('wv', 'opinions-index')
        full = ref('wv', 'opinions-full')
        order = full.split('### WV-012')[1].split('### WV-013')[0]
        self.assertIn('September 24, 2012', index)
        for number in ('90-02', '87-02', '86-2', '85-6', '84-01', '80-3', '78-9', '78-8'):
            self.assertIn(number, index)
            self.assertIn(number, order)
        self.assertIn('ff3854d9d291521e1b724216f8606a8c709698fa31702020937439c1dc50c21b', full)
        self.assertIn('Committee declined', index)

    def test_north_dakota_cross_listings(self):
        index = ref('nd', 'opinions-index')
        rows = re.findall(r'^\| \[(\d+\.\d+)\]\(https://www.sband.org/[^)]+\) \| ([\d-]+) \| <(https://member.sband.org/[^>]+)>', index, re.M)
        self.assertEqual(len(rows), 359)
        self.assertEqual(len({r[2] for r in rows}), 226)
        self.assertEqual({r[0].split('.')[0] for r in rows}, set('12345678'))
        self.assertEqual(len({r[2] for r in rows if r[1] == '15-04'}), 2)

    def test_utah_order_and_partial_coverage(self):
        book = ref('ut', 'admission-discipline')
        pages = re.findall(r'### Standing Order No. 15 · PDF p. (\d+)', book)
        self.assertEqual(pages, [str(n) for n in range(1, 18)])
        self.assertIn('seventh anniversary', book)
        index = ref('ut', 'opinions-index')
        self.assertEqual(index.count('<https://www.utahbar.org/wp-content/uploads/'), 15)
        self.assertIn('first page of 18', index)

    def test_wyoming_applies_the_displayed_redline(self):
        earlier, order = ref('wy', 'admission-discipline').split('# Part 4 · State Bar Rule 10')
        self.assertIn('**Historical text.**', earlier)
        self.assertIn('to be effective January 26, 2026', order)
        self.assertEqual(re.findall(r'^ *\(([a-z]+)\) ', order, re.M), list('abcdefghij'))
        self.assertIn('nonprofit corporations', order)
        self.assertEqual(order.count('### State Bar Rule 10 order · PDF'), 5)

    def test_guam_search_copy(self):
        cle = ref('gu', 'admission-discipline').split('# Guam · Mandatory continuing legal education')[1]
        self.assertEqual(re.findall(r'^Section (\d) - ', cle, re.M), list('123456789'))
        self.assertEqual(cle.count('### CLE · PDF p.'), 6)
        self.assertIn('one-half (½) credit', cle)
        self.assertIn('on or before January 31', cle)
        self.assertNotIn('3 1', cle)

    def test_virgin_islands_unauthorized_practice(self):
        book = ref('vi', 'admission-discipline')
        self.assertEqual(re.findall(r'^## Rule 212\.(\d+)', book, re.M), list(map(str, range(1, 29))))
        self.assertIn('The Board shall not render advisory opinions', book)
        self.assertIn('Permanent file of opinions.', book)
        self.assertIn('These rules shall become effective on January 1, 2015', book)
        self.assertEqual(book.count('**Rule 212 · PDF page '), 12)

    def test_consolidations(self):
        self.assertIn('while in compliance with Supreme Court Rule 55.1', ref('de', 'rpc'))
        self.assertIn('July 1 of the year of the administrative', ref('de', 'disciplinary-procedure'))
        self.assertIn('modest gifts', ref('sd', 'rpc'))
        self.assertIn('Supreme Court Rule 25-06', ref('sd', 'rpc'))


if __name__ == '__main__':
    unittest.main()

"""Preserve the dated Kentucky rule extract and exclude the KBA analysis."""
import importlib.util
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'example-skills/ethics-check-ky'
SPEC = importlib.util.spec_from_file_location(
    'ky_safekeeping', ROOT / 'tools/build_ky_safekeeping.py')
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


class KentuckySafekeeping(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = (FOLDER / 'references/safekeeping.md').read_text(encoding='utf-8')
        cls.paragraphs = re.findall(r'^\([a-e]\) .+$', cls.text.split('## Which version')[0], re.M)

    def test_only_court_rule_is_rebuilt(self):
        self.assertEqual([row[:3] for row in self.paragraphs],
                         ['(a)', '(b)', '(c)', '(d)', '(e)'])
        page = '\n'.join(row[:4] + row[4:].replace(' ', '\n', 4) for row in self.paragraphs)
        blocks = re.findall(r'^\([12ab]\) .+$', self.text.split('## SCR 3.130(5.8)')[1], re.M)
        self.assertEqual([s[:3] for s in blocks], ['(1)', '(a)', '(b)', '(2)'])
        data = dict(version_id='1f4a8824-6e3e-4a71-b180-d8607a9eeaa6', citation='SCR 3.130(5.8)',
                    total_chunks=2, char_count=894, jurisdiction='Kentucky',
                    chunks=['\n'.join(blocks[:2]), '\n'.join(blocks[2:])])
        text = builder.render(builder.extract(page + '\nEmphasis Added.\nExcluded analysis'),
                              builder.services(data))
        with self.assertRaises(ValueError):
            builder.services(dict(data, chunks=data['chunks'][::-1]))
        self.assertEqual(text, self.text)
        self.assertNotIn('Excluded analysis', text)
        self.assertIn('third persons', self.paragraphs[0])
        for row in self.paragraphs[1:3]:
            self.assertNotIn('third person', row)
        self.assertIn('five years after termination', self.paragraphs[0])
        self.assertIn('bank service charges', self.paragraphs[3])
        self.assertIn('as provided in 1.5(f)', self.paragraphs[4])

    def test_no_unreviewed_replacement_or_spillover(self):
        body = '\n'.join(self.paragraphs)
        page = body + '\nEmphasis Added.'
        for bad in [body, 'External commentary\n' + page,
                    page.replace('shall hold', 'may hold'),
                    page.replace('(b)', '(a)'), page.replace(self.paragraphs[4], ''),
                    page.replace('\nEmphasis', '\nExtra material\nEmphasis')]:
            with self.assertRaises(ValueError):
                builder.extract(bad)
        with TemporaryDirectory() as tmp:
            src, dest = Path(tmp) / 'changed.pdf', Path(tmp) / 'stage'
            src.write_bytes(b'%PDF-1.7')
            with self.assertRaises(ValueError):
                builder.main(src, Path(tmp) / '5.8.json', dest)
            self.assertFalse(dest.exists())

    def test_conduct_dates_and_deletion(self):
        for locator in ('200905.pdf#page=62', '200905.pdf#page=75', '201312.pdf#page=9',
                        '201718.pdf#page=10', '202003.pdf#page=4', '202642.pdf#page=51'):
            self.assertIn(locator, self.text)
        self.assertIn('expressly deleted SCR 3.130(2.2)', self.text)
        self.assertIn('July 15, 2009', self.text)
        self.assertIn('July 1, 2027 subject to further order', self.text)
        self.assertIn('April 1, 2022', self.text)
        self.assertIn('March 15, 2024', self.text)
        rpc = (FOLDER / 'references/rpc.md').read_text(encoding='utf-8')
        self.assertNotIn('## SCR 3.130(1.15)', rpc)
        self.assertIn('[separate court rule extract](safekeeping.md)', rpc)
        self.assertIn('[2009 deletion](safekeeping.md)', rpc)
        self.assertIn('A fee may be designated as an advance fee.', rpc)
        self.assertIn('## SCR 3.130(2.4)', rpc)


if __name__ == '__main__':
    unittest.main()

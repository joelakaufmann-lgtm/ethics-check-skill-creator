"""Keep public lawyer and judicial advice separate from the private bar indexes."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1] / 'example-skills'


def ref(code, name='public-advisories'):
    return (ROOT / f'ethics-check-{code}' / 'references' / f'{name}.md').read_text(encoding='utf-8')


class PublicAdvice(unittest.TestCase):
    def test_public_sources(self):
        for code, headings in [('md', ['80-3', '80-23', '81-20']),
                               ('de', ['JEAC 2026-1', 'JEAC 2004-2']),
                               ('vt', ['JEC 32', 'JEC 30'])]:
            with self.subTest(code=code):
                copy = ref(code)
                self.assertEqual(re.findall(r'^## (.*?) · ', copy, re.M), headings)
                self.assertEqual(copy.count('[Official publication]('), len(headings))
                self.assertIn('](public-advisories.md)', ref(code, 'opinions-full'))
                self.assertIn('](opinions-index.md)', copy)
                self.assertNotIn('Docusign Envelope ID', copy)
                self.assertNotIn('Signed by:', copy)

    def test_md_archive(self):
        copy = ref('md')
        self.assertIn('§ 5-303', copy)
        self.assertIn('former Article 40A', copy)
        self.assertEqual(copy.count('Herbert J. Belgrad, Chairman'), 3)
        self.assertIn('61 OAG 567', copy)
        self.assertNotIn('<script', copy)
        self.assertNotIn('window.', copy)

    def test_judicial_limits(self):
        de = ref('de')
        self.assertIn('prima facie', de)
        self.assertIn('December 31, 2027', de)
        self.assertIn('2.11(A)(2)(c)', de)
        vt = ref('vt')
        self.assertIn('no immunity', vt)
        self.assertEqual(vt.count('name redacted in posted version'), 2)
        self.assertEqual(vt.count('**Source page '), 7)
        self.assertEqual(vt.count('Conclusion'), 2)

    def test_locator_boundaries(self):
        nh = ref('nh', 'opinion-locators')
        links = re.findall(r'^\| ([\d/-]+) \| .*?\((https://www\.nhbar\.org/[^)]+)\)', nh, re.M)
        self.assertEqual(len({url for _, url in links}), 162)
        self.assertEqual(len({label for label, _ in links}), 159)
        self.assertIn('](opinion-locators.md)', ref('nh', 'opinions-index'))
        pa = ref('pa', 'opinions-index')
        self.assertEqual(pa.count('www.phila.gov/ethicsboard/Advisory%20Opinions/'), 4)
        self.assertIn('https://www.phila.gov/terms-of-use/', pa)

"""Check the historical advisory, subsequent rule and separate local admission route."""
from pathlib import Path
import re
import runpy
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'example-skills/ethics-check-mp'
BUILD = runpy.run_path(str(ROOT / 'tools/build_mp4.py'))


def read(stem):
    return (SKILL / 'references' / (stem + '.md')).read_text(encoding='utf-8')


class NorthernMarianaAdvisoryTests(unittest.TestCase):
    def test_historical_appointment_and_qualifications(self):
        opinion = read('opinions-full')
        self.assertEqual(['2013-007'], re.findall(r'^## (\d+-\d+) · ', opinion, re.M))
        self.assertEqual([str(i) for i in range(1, 19)],
                         re.findall(r'^### PDF page (\d+)$', opinion, re.M))
        self.assertIn('CNMI Bar Association, which represents', opinion)
        self.assertIn('CNMI and Palau Bar Associations to jointly appoint', opinion)
        self.assertIn('appoint its second attorney member does not comply', opinion)
        self.assertIn('CONCLUSION', opinion)
        self.assertIn('January 1, 2025', opinion)
        index = read('opinions-index')
        self.assertIn('Rule 73-2(b)–(c)', index)
        self.assertIn('Micronesian Legal Services Corporation', read('admission-discipline'))
        self.assertIn('LSC', index)
        self.assertIn('No public Bar opinion series was verified', index)

    def test_separate_license_and_removed_third_party_quotations(self):
        opinion = read('opinions-full')
        self.assertIn('https://creativecommons.org/licenses/by-sa/4.0/', opinion)
        self.assertIn('noncommercial restrictions do not apply', opinion)
        self.assertIn('Rebecca D. Weir and Ronald Flagg', opinion)
        self.assertEqual(8, opinion.count('[Third-party quotation omitted'))
        for phrase in ('It beg[an]', 'My recollection is that all', 'preceded the creation of Legal Service'):
            self.assertNotIn(phrase, opinion)
        with self.assertRaises(ValueError):
            BUILD['exclude_quotes']('modified page', 15)

    def test_later_regulation_is_bounded(self):
        text = read('legal-aid-governance')
        self.assertEqual(list('123456'), re.findall(r'^## §1607\.(\d) ', text, re.M))
        self.assertIn('At least 33% attorneys', text)
        self.assertIn('Attorney members may be selected by the recipient’s governing body', text)
        self.assertIn('professional responsibilities to a client', text)
        self.assertIn('no attorney member shall receive compensation', text)
        self.assertIn('services provided under the recipient’s LSC grant or contract.', text)
        self.assertNotIn('PART 1608', text)
        self.assertNotIn('Recompetition', text)
        self.assertNotIn('VerDate', text)

    def test_changed_inputs_fail_before_extraction(self):
        with TemporaryDirectory() as tmp:
            for file in BUILD['SOURCES']:
                path = Path(tmp) / file
                path.write_bytes(b'changed')
                with self.assertRaisesRegex(ValueError, 'Changed source'):
                    BUILD['source'](path.parent, file)

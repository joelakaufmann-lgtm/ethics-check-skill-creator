"""Keep local rulings separate from statewide guidance and preserve the redactions."""
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]


class IllinoisOpinion(unittest.TestCase):
    def test_transcription(self):
        text = (ROOT / 'example-skills/ethics-check-il/references/opinions-full.md').read_text()
        self.assertEqual(text, runpy.run_path(str(ROOT / 'tools/build_il26.py'))['TEXT'])
        self.assertEqual(text.count('[Redacted]'), 3)
        for item in ('13 A 0006', 'September 18, 2013', 'Chicago Police Custody',
                     'County Code, § 2-579', 'the Board’s determination here is not binding',
                     '¹ The Ethics Ordinance defines', 'Roseann Oliver, Chairperson'):
            self.assertIn(item, text)
        self.assertNotIn('PO As a County employee', text)
        self.assertNotIn('www.isba.org', text)

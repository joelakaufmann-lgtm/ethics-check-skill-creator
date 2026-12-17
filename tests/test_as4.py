"""Keep the American Samoa funding opinion, local authority and reuse terms distinct."""
from hashlib import sha256
from pathlib import Path
import re
import runpy
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
BUILDER = runpy.run_path(str(ROOT / 'tools/build_as4.py'))
SKILL = ROOT / 'example-skills/ethics-check-as'


class AmericanSamoaAdvice(unittest.TestCase):
    def test_complete_text_and_license(self):
        copy = (SKILL / 'references/opinions-full.md').read_text(encoding='utf-8')
        notice, text = copy.split('\n---\n')
        for name in ('TERMS', 'SOURCE', 'LICENSE'):
            self.assertIn(BUILDER[name], notice)
        self.assertIn('Commercial reuse is permitted.', notice)
        license_text = (SKILL / 'LICENSE.md').read_text(encoding='utf-8')
        self.assertIn('references/opinions-full.md', license_text)
        self.assertIn(BUILDER['LICENSE'], license_text)
        self.assertIn('KAUFMANN LAW ETHICS TOOL LICENSE', license_text)
        body, notes = text.split('## Notes')
        self.assertEqual(re.findall(r'\[([0-9]+)\]', body), list('1234567'))
        self.assertEqual(re.findall(r'\[([0-9]+)\]', notes), list('1234567'))
        # Reviewed against the independent raw extraction of all three pages.
        self.assertEqual(sha256(text.strip().encode()).hexdigest(),
                         'a73e920544c6597c2be7305f0ab177c073fe5e5eaa5504714834f737535fa08d')

    def test_territorial_scope(self):
        index = (SKILL / 'references/opinions-index.md').read_text(encoding='utf-8')
        self.assertEqual(index, BUILDER['INDEX'])
        self.assertIn('AO-2014-008](opinions-full.md)', index)
        self.assertIn('EX-2000-1019', index)
        self.assertIn('Oklahoma', index)
        self.assertIn('§ 1626.10(a)(1)', index)
        self.assertIn('HCR 104', index)
        self.assertIn('No locally issued advisory series was verified', index)

    def test_changed_source_fails_before_extraction(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'AO-2014-008.pdf'
            source.write_bytes(b'%PDF replacement')
            stage = Path(directory) / 'stage'
            with self.assertRaisesRegex(ValueError, 'Source changed'):
                BUILDER['build'](source, stage)
            self.assertFalse(stage.exists())


if __name__ == '__main__':
    unittest.main()

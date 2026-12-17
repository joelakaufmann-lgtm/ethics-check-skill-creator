"""Guard advisory scope and reconcile the reviewed issuer links."""
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from build_midwest33 import write_opinions
sys.path.pop(0)


def reference(code, name):
    return (ROOT / 'example-skills' / f'ethics-check-{code}' / 'references' / (name + '.md')).read_text(encoding='utf-8')


class MidwestAdvisories(unittest.TestCase):
    def test_rebuild(self):
        for code in ('ia', 'ms', 'wi', 'ky', 'mo'):
            with self.subTest(code=code), TemporaryDirectory() as out:
                path = Path(out)
                (path / 'rpc.md').write_text(reference(code, 'rpc'), encoding='utf-8')
                write_opinions(code, path)
                self.assertEqual(reference(code, 'opinions-index'), (path / 'opinions-index.md').read_text(encoding='utf-8'))
                if code == 'ia':
                    self.assertEqual(reference(code, 'opinions-full'), (path / 'opinions-full.md').read_text(encoding='utf-8'))
                else:
                    self.assertFalse((path / 'opinions-full.md').exists())

    def test_linked_identifiers_match_both_issuer_directories(self):
        for code, count, digest in [('ky', 385, '68541eeedd69985518b7875ba38493d60fc3c4662777fa1eee9f5592f5d74078'), ('mo', 13, '316cd740406d6c70cacd353c9eeb7b33ba8581596055021be18444f98ebd2588')]:
            text = reference(code, 'opinions-index')
            entries = re.findall(r'^\| ([^ |]+) \| \[Issuer(?: PDF)?\]\((https://[^)]+)\) \|$', text, re.M)
            self.assertEqual(len(entries), count)
            self.assertEqual(len(set(v for _, v in entries)), count)
            pairs = '\n'.join(k + ' ' + v for k, v in sorted(entries))
            self.assertEqual(sha256(pairs.encode()).hexdigest(), digest)

    def test_iowa_historical_scope(self):
        opinion = reference('ia', 'opinions-full')
        self.assertIn('Historical research only', opinion)
        self.assertIn('June 18, 1925', opinion)
        self.assertIn('serious doubts about the propriety', opinion)
        self.assertTrue(opinion.endswith('from doing so.\n'))
        self.assertIn('32:1.11', reference('ia', 'opinions-index'))

    def test_court_reference_indexes(self):
        ms = reference('ms', 'opinions-index')
        self.assertEqual(len(re.findall(r'^\| \d+ \|', ms, re.M)), 33)
        for row in ('80 | 1.7', '80 supplement | 4.3', '91 | 1.5, 5.4'):
            self.assertIn('| ' + row + ' |', ms)
        wi = reference('wi', 'opinions-index')
        for lead in ('E-93-4', 'E-95-4', 'E-01-01'):
            self.assertIn(lead, wi)
            self.assertIn(lead, reference('wi', 'rpc').replace('-\n', '-'))

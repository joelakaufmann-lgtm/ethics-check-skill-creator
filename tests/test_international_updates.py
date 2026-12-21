"""Check the December source additions without calling publishers or reading private files."""
from hashlib import sha256
import json
from pathlib import Path
import unittest

LIB = Path(__file__).resolve().parents[1] / 'example-skills'


class SourceUpdates(unittest.TestCase):
    def test_recorded_file_and_text_digests(self):
        for manifest in LIB.glob('ethics-check-*/BUNDLE.json'):
            for row in json.loads(manifest.read_text())['files']:
                if 'sha256_file' not in row:
                    continue
                path = manifest.parent / row['file']
                with self.subTest(source=path):
                    data = path.read_bytes()
                    self.assertEqual(row['bytes'], len(data))
                    self.assertEqual(row['sha256_file'], sha256(data).hexdigest())
                    if 'sha256_text' in row:
                        self.assertEqual(row['status'], 'bundled')
                        text = data.decode()
                        self.assertIn(row['url'], text)
                        self.assertIn(row['sha256_original'], text)
                        self.assertIn(row['edition'], text)
                        body = text.split('~~~text\n', 1)[1].removesuffix('\n~~~\n')
                        self.assertEqual(row['sha256_text'], sha256(body.encode()).hexdigest())

    def test_uniform_rules_keep_source_terms_and_local_scope(self):
        for name in ('barristers-code', 'uniform-admission', 'uniform-general'):
            texts = []
            for code in ('aus-nsw', 'aus-vic'):
                path = LIB / f'ethics-check-{code}/references/{name}.md'
                text = path.read_text()
                self.assertIn('Based on content from the New South Wales Legislation website', text)
                self.assertIn('https://creativecommons.org/licenses/by/4.0/', text)
                if code == 'aus-vic':
                    self.assertIn('Verify Victorian application', text)
                texts.append(text.split('~~~text\n')[1])
            self.assertEqual(*texts)

    def test_scan_indexes_exclude_private_transcripts(self):
        for path in LIB.glob('ethics-check-*/references/scan-index.md'):
            with self.subTest(guide=path.parent.parent.name):
                data = json.loads((path.parent.parent / 'BUNDLE.json').read_text())
                row = next(r for r in data['files'] if r['file'] == 'references/scan-index.md')
                self.assertEqual(row['status'], 'index-only')
                self.assertEqual(row['category'], 'source-review')
                text = path.read_text()
                self.assertNotIn('--- PDF page ', text)
                self.assertNotIn('outputs/', text)
                self.assertNotIn('/Users/', text)
                for digest in row['sha256_original'].split(' ; '):
                    self.assertRegex(digest, '^[0-9a-f]{64}$')
                    self.assertIn(digest, text)

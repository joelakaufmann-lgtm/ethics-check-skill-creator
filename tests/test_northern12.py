"""Verify the selected public advice independently of the external Bar indexes."""
from pathlib import Path
import re
import runpy
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
BUILD = runpy.run_path(str(ROOT / 'tools/build_northern12.py'))


def read(code, file='references/opinions-full.md'):
    return (ROOT / 'example-skills' / f'ethics-check-{code}' / file).read_text(encoding='utf-8')


class PublicAdviceTests(unittest.TestCase):

    def test_correct_identifiers_and_all_pages(self):
        for code, labels, page_counts in [
                ('ak', ['2019-01', '2004-01'], [2, 3]),
                ('nm', ['18-09', '18-02', '04-02'], [3, 3, 2]),
                ('sd', ['24-01'], [3])]:
            with self.subTest(code=code):
                text = read(code)
                parts = re.split(r'^## (?=\d)', text, flags=re.M)
                self.assertEqual([s.split(' · ')[0] for s in parts[1:]], labels)
                self.assertEqual(text.count('[Original publication]('), len(labels))
                self.assertIn('Bar series](opinions-index.md)', parts[0])
                for body, count in zip(parts[1:], page_counts):
                    self.assertEqual(re.findall(r'^\*\*PDF page (\d+)\*\*', body, re.M),
                                     list(map(str, range(1, count + 1))))
                self.assertIn('Compendium § 313.6(C)(2)', read(code, 'BUILD-NOTES.md'))

    def test_transcripts_match_reviewed_pages_and_reject_different_scans(self):
        with TemporaryDirectory() as tmp:
            for name, pages in BUILD['TRANSCRIPTS'].items():
                label, topic, url, _ = BUILD['SOURCES'][name]
                body = read(name[:2]).split('## ' + label + ' · ' + topic + '\n')[1].split('\n## ')[0]
                self.assertIn(f'[Original publication]({url})', body)
                self.assertEqual([p.strip() for p in re.split(r'\*\*PDF page \d+\*\*', body)[1:]],
                                 list(pages))
                (Path(tmp) / name).write_bytes(b'%PDF-changed')
                with self.assertRaisesRegex(ValueError, 'Changed source'):
                    BUILD['source'](Path(tmp), name)

    def test_scope_and_mixed_statute_numbers(self):
        self.assertIn('requesting judge', read('ak'))
        self.assertIn('identical facts', read('ak'))
        self.assertIn('Chief Justice', read('ak'))
        self.assertIn('may evidence good faith', read('nm'))
        self.assertIn('did not issue, approve or endorse', read('nm'))
        self.assertEqual(5, read('nm').count('[redacted]'))
        text = read('sd')
        self.assertIn('Does SDCL § 7-16-9 prohibit', text)
        self.assertIn('I conclude that SDCL § 7-16-19 prohibits', text)
        self.assertIn('Never promise immunity', text)

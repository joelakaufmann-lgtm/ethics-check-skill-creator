"""Offline checks for recovery of the Maine Board's historical publications."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / 'tools'
REF = ROOT / 'example-skills/ethics-check-me/references'
ARCHIVE = runpy.run_path(str(TOOLS / 'maine_archive.py'))
TABLE = runpy.run_path(str(TOOLS / 'build_me_attachments.py'))


class HistoricalCopies(unittest.TestCase):
    def test_article_boundary_includes_footnotes(self):
        raw = (b'<h1>Opinion #221. Title</h1>Question<hr/><sup>4</sup>Note'
               b'<hr>\n<h2>Enduring Ethics Opinion</h2>')
        self.assertTrue(ARCHIVE['extract'](raw).endswith(b'Note'))
        for changed in (raw + raw, raw.split(b'<hr>')[0], raw.replace(b'#221.', b'#222.')):
            with self.assertRaises(ValueError):
                ARCHIVE['extract'](changed)
        guide = (REF / 'opinion-221.md').read_text()
        for _, stamp, address, _, digest in ARCHIVE['SOURCES']:
            if digest == ARCHIVE['BODY']:
                self.assertIn(f'https://web.archive.org/web/{stamp}/{address}', guide)
        self.assertIn('§ 256(2)', guide)
        self.assertIn('1.11(d)(2)(i)', guide)
        self.assertIn('20240523091453', guide)

    def test_restoration_requires_matching_sources_and_original(self):
        fix = ARCHIVE['recover']
        self.assertEqual({'1': '’'}, fix('X?s', 'X’s', 'X’s'))
        self.assertEqual({}, fix('X?s', 'X’s', 'X—s'))
        self.assertEqual({}, fix('X?s', 'X�s', 'X�s'))
        with self.assertRaises(ValueError):
            fix('X?2', 'X—2', 'X—3')
        patches = {'1': [sha256(b'X?s').hexdigest(), {'1': '’'}]}
        with self.assertRaises(ValueError):
            ARCHIVE['restore'](1, 'Z?s', patches)
        patches['1'][1]['1'] = 's'
        with self.assertRaises(ValueError):
            ARCHIVE['restore'](1, 'X?s', patches)

    def test_every_repair_reverses_to_verified_december_body(self):
        marks = json.loads((TOOLS / 'maine-marks.json').read_text())
        self.assertEqual(186, len(marks))
        self.assertEqual(Counter({'’': 1713, '—': 29, '…': 4}),
                         Counter(v for _, row in marks.values() for v in row.values()))
        text = (REF / 'opinions-full.md').read_text()
        bodies = re.split(r'^## Opinion #\d+ .+\n', text, flags=re.M)[1:]
        for n, (digest, edits) in marks.items():
            section = bodies[int(n)-1].split('Issued by the Professional Ethics Commission\n\n', 1)[1]
            body = section.split('\nEnduring Ethics Opinion note on the opinion page:')[0]
            body = body.strip().removesuffix('---').strip()
            before = list(body)
            for pos, mark in edits.items():
                self.assertEqual(before[int(pos)], mark, n)
                before[int(pos)] = '?'
            original = ''.join(before)
            self.assertEqual(sha256(original.encode()).hexdigest(), digest, n)
            self.assertEqual(ARCHIVE['restore'](n, original, marks), body, n)


class AttachmentLedger(unittest.TestCase):
    def test_published_guide_matches_all_board_links(self):
        rows = TABLE['records']()
        self.assertEqual(55, len(rows))
        self.assertEqual(51, len({r['sha256'] for r in rows[:-1]}))
        self.assertEqual(145, sum({r['sha256']: int(r['pages']) for r in rows}.values()))
        self.assertEqual(55, len({r['id'] for r in rows}))
        guide = TABLE['render'](rows)
        self.assertEqual(guide, (REF / 'opinion-updates.md').read_text())
        self.assertIn(guide.split('\n\n', 1)[1], (ROOT / 'wiki/maine/index.md').read_text())
        self.assertEqual(55, guide.count('attach.php?id='))
        self.assertIn('June 2015', guide)
        self.assertIn('April 2015', guide)
        self.assertIn('four footnotes', guide)
        self.assertIn('Unlabeled link', guide)

    def test_rejects_substitution_and_invalid_pinpoint(self):
        for change in [{'id': '2261243'}, {'row': '221'}, {'check': 'p. 99 · Invalid.'},
                       {'sha256': '0' * 64}]:
            rows = TABLE['records']()
            next(r for r in rows if r['row'] == '86').update(change)
            with self.assertRaises(ValueError):
                TABLE['render'](rows)


if __name__ == '__main__':
    unittest.main()

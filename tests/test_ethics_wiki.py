"""Offline wiki checks. Rendering tests run when Pandoc is available."""
from copy import deepcopy
import json
from pathlib import Path
import re
import shutil
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import ethics_wiki as wiki
sys.path.pop(0)


class EthicsWiki(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notes = wiki.read_notes()
        cls.navigation = wiki.render_indexes(cls.notes)
        cls.pages = {**cls.navigation, **{p: n['body'] for p, n in cls.notes.items()}}

    def test_navigation_and_coverage(self):
        wiki.validate(self.notes, self.pages)
        for path, text in self.navigation.items():
            with self.subTest(path=path):
                self.assertEqual(text, (wiki.WIKI / path).read_text(encoding='utf-8'))
        for note in wiki.listing(self.notes, 'jurisdictions'):
            if note['coverage'] == 'Stub':
                self.assertNotIn('/SKILL.md)', note['body'])

    def test_broken_link_and_orphan(self):
        for path, expected in [('topics/missing.md', 'broken link'),
                               ('topics/orphan.md', 'Unreachable pages')]:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, expected):
                pages = self.pages.copy()
                if 'missing' in path:
                    pages['index.md'] += f'\n[Missing]({path})'
                else:
                    pages[path] = '# Unlisted'
                wiki.validate(self.notes, pages)

    def test_changed_source(self):
        notes = deepcopy(self.notes)
        notes['jurisdictions/hi.md']['sources'][0]['sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'review changed source'):
            wiki.validate(notes, self.pages)

    def test_unlinked_reference(self):
        notes = deepcopy(self.notes)
        page = notes['jurisdictions/nv.md']
        page['body'] = page['body'].replace('references/nrpc.md', 'references/scr.md')
        with self.assertRaisesRegex(ValueError, 'missing direct link to nrpc.md'):
            wiki.validate(notes, {**self.pages, page['path']: page['body']})

    @unittest.skipUnless(shutil.which('pandoc'), 'reader requires Pandoc')
    def test_pages_and_offline_links(self):
        base = wiki.github_root('owner/example', 'a' * 40)
        for root in ('../', base):
            with self.subTest(root=root):
                html = wiki.reader(self.notes, self.pages, root)
                self.assertIn('const sourceRoot=' + json.dumps(root), html)
                payload, _ = json.JSONDecoder().raw_decode(html.split('const pages=', 1)[1])
                self.assertEqual(payload.keys(), self.pages.keys())
                self.assertIn('#/jurisdictions/nv.md', payload['index.md']['html'])
                self.assertIn(root + 'example-skills/ethics-check-nv/SKILL.md',
                              payload['jurisdictions/nv.md']['html'])
                for page in payload.values():
                    for link in re.findall(r'href="([^"]+)"', page['html']):
                        if link.startswith('#/'):
                            self.assertIn(link[2:], payload)
                        else:
                            self.assertTrue(link.startswith((root, 'https://')), link)

    def test_pages_needs_a_commit(self):
        with self.assertRaises(ValueError):
            wiki.github_root('owner/example', 'main')

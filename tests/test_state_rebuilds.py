"""Public evidence checks for the December state rebuilds. No private inputs needed."""
from hashlib import sha256
import json
from pathlib import Path
import re
import tempfile
import unittest
from urllib.parse import urlsplit

from tools import rebuild_us as rebuild

ROOT = Path(__file__).resolve().parents[1]
STATES = set('ak al ar az ca co ct de fl ga hi ia id il in ks ky la ma md me mi mn mo ms mt '
             'nc nd ne nh nj nm nv ny oh ok or pa ri sc sd tn tx ut va vt wa wi wv wy'.split())


def read(code, file):
    return (ROOT / 'example-skills' / f'ethics-check-{code}' / file).read_text(encoding='utf8')


class RebuildTests(unittest.TestCase):
    def test_all_states_in_wiki_and_packages(self):
        register = (ROOT / 'wiki/rebuild/index.md').read_text(encoding='utf8')
        codes = re.findall(r'^\| \[.*?\]\(\.\./jurisdictions/(..)\.md\)', register, re.M)
        self.assertEqual(codes[0], 'nv')
        self.assertCountEqual(codes, STATES)
        for code in STATES:
            with self.subTest(code=code):
                notes = read(code, 'BUILD-NOTES.md')
                marker = '**Rebuild.** ' if code == 'nv' else '## U.S. rebuild\n\n'
                line = notes.split(marker)[1].splitlines()[0]
                if code != 'nv':
                    self.assertIn(line, read(code, 'SKILL.md'))
                line = line.replace('](references/', f'](../../example-skills/ethics-check-{code}/references/')
                page = (ROOT / f'wiki/jurisdictions/{code}.md').read_text(encoding='utf8')
                self.assertIn('## U.S. rebuild\n\n' + line, page)
                self.assertIn(line, register)
                self.assertIn('**Source basis.** ', page)

    def test_manifest_and_text_selections(self):
        info = json.loads((rebuild.TOOLS / 'us-rebuild.json').read_text(encoding='utf8'))
        records = rebuild.records()
        self.assertEqual(len(info), 28)
        self.assertEqual(set(info), {row['code'] for row in records})
        self.assertEqual(len(records), len({(r['code'], r['file']) for r in records}))
        seen = set()
        for code, state in info.items():
            with self.subTest(code=code):
                review = read(code, 'references/source-review.md')
                self.assertIn(state['finding'], review)
                self.assertIn(state['check'], review)
                self.assertIn(state['scope'], review)
                self.assertIn('references/source-review.md', read(code, 'SKILL.md'))
                primary = []
                for r in records:
                    if r['code'] != code:
                        continue
                    path = Path(r['file'])
                    self.assertFalse(path.is_absolute() or '..' in path.parts)
                    self.assertRegex(r['sha256'], '^[0-9a-f]{64}$')
                    self.assertEqual(urlsplit(r['url']).scheme, 'https')
                    if r['role'] in ('primary', 'archive'):
                        primary.append(r['file'] + ' ' + r['sha256'] + '\n')
                        continue
                    self.assertIn(r['url'], review)
                    self.assertIn(r['sha256'], review)
                    if path.stem in rebuild.SECTIONS:
                        seen.add(path.stem)
                        name, start, end = rebuild.SECTIONS[path.stem]
                        selection = review.split('## ' + name + '\n')[1].split('```text\n')[1].split('\n```')[0]
                        self.assertTrue(selection.startswith(start))
                        self.assertGreater(len(selection), 900)
                        self.assertNotIn('\ufffd', selection)
                        if end:
                            self.assertNotIn('\n' + end, selection)
                self.assertTrue(primary)
                self.assertIn(sha256(''.join(primary).encode()).hexdigest(), review)
        self.assertEqual(seen, set(rebuild.SECTIONS))

    def test_changed_inputs_fail_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            src = Path(temp)
            file = src / 'rule.txt'
            file.write_bytes(b'first publication')
            row = dict(code='il', file=file.name, role='primary', sha256=sha256(file.read_bytes()).hexdigest())
            rebuild.verify('il', src, [row])
            for invalid in ([], [row, row], [dict(row, code='ut')], [dict(row, file='absent')]):
                with self.assertRaises(ValueError):
                    rebuild.verify('il', src, invalid)
            file.write_bytes(b'new edition')
            with self.assertRaises(ValueError):
                rebuild.verify('il', src, [row])

    def test_transition_dates_and_known_limits(self):
        future = 'amended Dec. 16, 2026, eff. Jan. 1, 2027'
        self.assertIn(future, read('il', 'references/disciplinary-procedure.md'))
        previous = read('il', 'references/source-review.md')
        self.assertNotIn(future, previous)
        self.assertIn('Rule 756. Registration and Fees', previous)
        self.assertIn('eff. Oct. 1, 2024.', previous)
        self.assertIn('2026-13, 2026-14', read('ri', 'references/opinions-index.md'))
        self.assertIn('(r) “Referral fee”', read('ut', 'references/rpc.md'))
        for code, checks in {
            'id': ('February 1, 2027', 'January 1, 2028'),
            'ne': ('September 3, 2025', 'Waiver of Privileges or Protections'),
            'ok': ('Both professional rules remain external', '§12-2502.'),
            'mi': ('proposals', 'April 1, 2027'),
            'va': ('vacated September 4', 'September 15'),
            'nm': ('December 31, 2026', 'military status'),
            'wv': ('36 months', 'on motion'),
        }.items():
            for term in checks:
                with self.subTest(code=code, term=term):
                    self.assertIn(term, read(code, 'references/source-review.md'))

"""Offline checks for recovery, scaffolding and packaging. Run with unittest discover."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Workflow(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.tmp = Path(scratch.name)

    def run_tool(self, *cmd, success=True, env=None):
        result = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr + result.stdout)
        return result

    def test_scaffold(self):
        source = self.tmp / 'bundle with spaces.md'
        source.write_text('rules\nprocedure\nadmissions\nopinions\n')
        cmd = ['bash', 'scripts/build_ethics_skill.sh', 'ut', source, self.tmp]
        target = self.tmp / 'ethics-check-ut'
        for bad in ('1 2 2 3 3 3 4 4', '1 1 2 2 3 3 4 9', '0 1 2 2 3 3 4 4'):
            self.run_tool(*cmd, *bad.split(), success=False)
            self.assertFalse(target.exists())
        args = '1 1 3 3 2 2 4 4'.split()
        self.run_tool(*cmd, *args)
        self.assertEqual((target / 'references/admission-discipline.md').read_text(), 'admissions\n')
        self.run_tool(sys.executable, 'scripts/package_skill.py', target, self.tmp, success=False)
        (target / 'SKILL.md').write_text('previous')
        self.run_tool(*cmd, *args, success=False)
        self.assertEqual((target / 'SKILL.md').read_text(), 'previous')

    def test_creator_package(self):
        cmd = [sys.executable, 'scripts/package_skill.py', ROOT, self.tmp]
        self.run_tool(*cmd)
        dest = self.tmp / (ROOT.name + '.skill')
        with zipfile.ZipFile(dest) as z:
            self.assertIsNone(z.testzip())
            self.assertIn(f'{ROOT.name}/scripts/package_skill.py', z.namelist())
            self.assertFalse(any('/example-skills/' in n or '/outputs/' in n for n in z.namelist()))
        original = dest.read_bytes()
        self.run_tool(*cmd, success=False)
        self.assertEqual(dest.read_bytes(), original)

    def test_download_recovery(self):
        # Exercise HTTP success, interruption, resume, changed file and a false 200.
        curl = self.tmp / 'curl'
        curl.write_text("""#!/bin/bash
while [[ "$1" != --output ]]; do shift; done
out="$2"
url="${!#}"
body='<html>saved</html>'
code=200
if [[ "$url" == */2 && -z "$RESUME" ]]; then code=429; fi
if [[ "$url" == */4 ]]; then body='<title>Access denied</title>'; fi
echo "$body" > "$out"
printf '%s\\n%s\\ntext/html' "$code" "$url"
""")
        curl.chmod(0o700)
        env = dict(os.environ, PATH=str(self.tmp) + os.pathsep + os.environ['PATH'], RESUME='')
        directory = self.tmp / 'archive'
        cmd = ['bash', 'tools/fetch.sh', directory, 'https://example.invalid/%d', '1', '3', '0.001']
        self.run_tool(*cmd, env=env, success=False)
        self.assertFalse((directory / '_done').exists())
        self.assertFalse((directory / '3.html').exists())
        env['RESUME'] = '1'
        self.run_tool(*cmd, env=env)
        self.assertTrue((directory / '_done').exists())
        records = [json.loads(l) for l in (directory / 'downloads.jsonl').read_text().splitlines()]
        self.assertEqual(records[0]['sha256'], records[2]['sha256'])
        self.assertEqual(records[1]['http'], '429')
        (directory / '2.html').write_text('local changes')
        self.run_tool(*cmd, env=env, success=False)
        self.assertEqual((directory / '2.html').read_text(), 'local changes')
        self.assertFalse((directory / '_done').exists())
        self.run_tool(*cmd[:4], '4', '4', env=env, success=False)
        self.assertFalse((directory / '4.html').exists())

    def test_swapped_opinion(self):
        # A table with the correct row count can still point at the wrong record.
        source = ROOT / 'example-skills'
        for folder in source.glob('ethics-check-??'):
            if folder.name != 'ethics-check-nv':
                (self.tmp / folder.name).symlink_to(folder, target_is_directory=True)
        import shutil
        copy = self.tmp / 'ethics-check-nv'
        shutil.copytree(source / copy.name, copy)
        cmd = [sys.executable, '-I', 'tools/verify.py', self.tmp]
        self.run_tool(*cmd)
        opinions = copy / 'references/opinions-full.md'
        opinions.write_text(opinions.read_text().replace('Opinion_61_', 'Opinion_99_', 1))
        self.run_tool(*cmd, success=False)

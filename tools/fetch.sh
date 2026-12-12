#!/usr/bin/env bash
# Save a sequence of HTML pages after reviewing the publisher's access terms.
# Usage: bash tools/fetch.sh <outdir> <https-url-with-%d> <start> <end> [delay]
set -eu
exec python3 -I - "$@" <<'PY'
import argparse
import datetime
import hashlib
import json
import math
import re
import subprocess
import tempfile
import time
from pathlib import Path

parser = argparse.ArgumentParser(description="Download numbered opinion pages sequentially.")
parser.add_argument('destination', type=Path)
parser.add_argument('url')
parser.add_argument('start', type=int)
parser.add_argument('end', type=int)
parser.add_argument('delay', type=float, nargs='?', default=0.6)
args = parser.parse_args()
if not args.url.startswith('https://') or args.url.count('%d') != 1:
    parser.error('Use a public HTTPS URL with one %d placeholder.')
if args.start < 0 or args.start > args.end or not math.isfinite(args.delay) or args.delay <= 0:
    parser.error('Use a nonnegative ascending range and a positive delay.')
out = args.destination
out.mkdir(exist_ok=True, parents=True)
done = out / '_done'
if done.is_symlink() or (out / 'downloads.jsonl').is_symlink():
    parser.error('Use a download directory without symlinked records.')
done.unlink(missing_ok=True)
failed = False
manifest = out / 'downloads.jsonl'
saved = {}
if manifest.exists():
    for line in manifest.read_text(encoding='utf-8').splitlines():
        record = json.loads(line)
        if record['status'] == 'saved':
            saved[record['file']] = record
with manifest.open('a', encoding='utf-8') as log:
    for i in range(args.start, args.end + 1):
        path = out / f'{i}.html'
        url = args.url.replace('%d', str(i))
        item = dict(file=path.name, requested=url,
                    checked=datetime.datetime.now(datetime.timezone.utc).isoformat())
        stop = False
        if path.is_symlink() or path.exists():
            # An earlier file alone does not establish its source or successful retrieval.
            item['status'] = 'already present, verify separately'
            if path.is_file() and not path.is_symlink():
                item['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
            previous = saved.get(path.name)
            if (previous and previous['requested'] == url and
                    previous['sha256'] == item.get('sha256')):
                item['status'] = 'verified local copy'
            else:
                failed = True
        else:
            with tempfile.TemporaryDirectory(dir=out) as tmp:
                stage = Path(tmp) / 'response'
                result = subprocess.run([
                    'curl', '-q', '--silent', '--show-error', '--globoff', '--location',
                    '--proto', '=https', '--max-redirs', '5', '--max-time', '40',
                    '--user-agent', 'research-client', '--output', str(stage),
                    '--write-out', '%{http_code}\n%{url_effective}\n%{content_type}', url
                ], capture_output=True, text=True)
                code, final, mime = (result.stdout.splitlines() + ['', '', ''])[:3]
                item.update(http=code, final=final, mime=mime, exit_code=result.returncode)
                raw = stage.read_bytes() if stage.exists() else b''
                blocked = re.search(br'<title[^>]*>\s*(?:access denied|forbidden|just a moment|not found|404|request rejected)', raw, re.I)
                if (result.returncode or code != '200' or not raw.strip() or blocked or
                        mime.lower().split(';')[0] not in ('text/html', 'application/xhtml+xml')):
                    item['status'] = 'failed'
                    failed = True
                    stop = bool(blocked) or code in ('401', '403', '429') or bool(result.returncode)
                else:
                    path.hardlink_to(stage)
                    item.update(status='saved', bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        print(json.dumps(item), file=log, flush=True)
        print(i, item['status'], item.get('http', ''))
        if stop:
            break
        if i < args.end and 'http' in item:
            time.sleep(args.delay)
if failed:
    raise SystemExit('Incomplete run. Review downloads.jsonl before using these files.')
done.write_text('done\n')
PY

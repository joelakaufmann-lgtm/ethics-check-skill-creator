"""Write the coverage table and hand-download list for the international text editions.

Usage: python3 -I tools/build_international_reports.py SWARM_RESULT_JSON
The result file is the private record of the collection run. Run from the repository root.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import international  # noqa: E402

CATEGORIES = ['code', 'admission-discipline', 'client-money', 'opinions', 'decisions', 'guidance',
              'privilege-aml', 'ai']
HEAD = ['Conduct code', 'Admission and discipline', 'Client money', 'Opinions', 'Decisions', 'Guidance',
        'Privilege and AML', 'AI']
RANK = {'bundled': 'Text', 'index-only': 'Index', 'status-note': 'Note'}


def one(text):
    return re.sub(r'\s+', ' ', str(text or '')).replace('|', '\\|').strip()


def main():
    result = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    audits = {a['profile']: a for m in result for a in m.get('audits', [])}
    rows, totals = [], dict.fromkeys(RANK.values(), 0)
    for profile in sorted(international.PROFILES.glob('*.md')):
        code = profile.stem
        title = international.read_profile(profile)[0]
        data = json.loads((ROOT / 'example-skills' / f'ethics-check-{code}' / 'BUNDLE.json').read_text(encoding='utf-8'))
        cells = []
        for category in CATEGORIES:
            states = {r.get('status') for r in data['files'] if r.get('category') == category}
            cell = next((label for key, label in RANK.items() if key in states), '—')
            if cell in totals:
                totals[cell] += 1
            cells.append(cell)
        verdict = {'pass': 'Passed', 'pass-with-fixes': 'Passed after fixes', 'fail': 'Failed, since fixed'}.get(
            audits.get(code, {}).get('verdict'), 'Not audited')
        rows.append(f"| [{title}](../example-skills/ethics-check-{code}/BUILD-NOTES.md) | `{code}` | "
                    + ' | '.join(cells) + f" | {len(data.get('gaps') or [])} | {verdict} |")
    coverage = f"""# International text editions: coverage

Collected December 18, 2026 · {len(rows)} guides

**Text** means source text is bundled. **Index** means a list of documents with official links and no text. **Note** means a short status note says what is missing and where it is published. A dash means nothing was written for that category. A profile with several professions shows its best result for each category. Open the build notes for the split by profession and the list of gaps.

Bundled texts are dated copies collected by automated download and converted mechanically. They do not establish the law in force. No publisher permission has been obtained unless a file quotes an open licence. Disciplinary decisions that name individuals are indexed without their text.

| Guide | Code | {' | '.join(HEAD)} | Gaps listed | Automated audit |
|---|---|{'---|' * len(HEAD)}---|---|
""" + '\n'.join(rows) + f"""

Across all guides: {totals['Text']} categories with text, {totals['Index']} with an index only and {totals['Note']} with a status note.

The automated audit compared sentences from the confidentiality, conflict and client-money provisions with the saved originals, checked headings against each table of contents and checked each index against the files on disk. It is not a legal review. See the [hand-download list](international-hand-downloads.md) for sources that refused automated access.
"""
    (ROOT / 'docs' / 'international-coverage.md').write_text(coverage, encoding='utf-8')
    seen, lines = set(), []
    for market in result:
        for item in market.get('hand_downloads', []):
            url = item.get('url', '').strip()
            if not url.startswith('https://') or re.search(r'\s', url) or url in seen:
                continue
            seen.add(url)
            lines.append((item['profile'], f"| `{item['profile']}` | {one(item['instrument'])} | <{url}> | {one(item['reason'])} |"))
    lines.sort()
    hand = f"""# International sources to download by hand

December 18, 2026 · {len(lines)} addresses

These official sources refused automated access during collection or could not be reached. Most showed a bot challenge, a login or a script-only page. The collection did not work around any of them. Open each address in a browser, save the document and add it to the private collection for the next build. The reason column records what the collector saw. It has not been rechecked.

| Guide | Instrument | Address | What happened |
|---|---|---|---|
""" + '\n'.join(line for _, line in lines) + '\n'
    (ROOT / 'docs' / 'international-hand-downloads.md').write_text(hand, encoding='utf-8')
    print(len(rows), 'guides;', len(lines), 'hand downloads;', totals)


if __name__ == '__main__':
    main()

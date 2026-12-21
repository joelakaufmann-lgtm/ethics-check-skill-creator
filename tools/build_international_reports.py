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
    additions, updates, gaps = {}, [], 0
    for profile in sorted(international.PROFILES.glob('*.md')):
        code = profile.stem
        title = international.read_profile(profile)[0]
        data = json.loads((ROOT / 'example-skills' / f'ethics-check-{code}' / 'BUNDLE.json').read_text(encoding='utf-8'))
        gaps += len(data.get('gaps', []))
        if data.get('updated'):
            updates.append(f"| [{title}](../example-skills/ethics-check-{code}/BUILD-NOTES.md) | "
                           f"{one(data['update_note'])} | {len(data['gaps'])} |")
        for record in data['files']:
            if record.get('retrieved') and record.get('sha256_text'):
                additions.setdefault(record['sha256_original'],
                    f"| [{one(record['title'])}](../example-skills/ethics-check-{code}/{record['file']}) "
                    f"| {one(record['edition'])} | [Publisher]({record['url']}) |")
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

Updated December 20, 2026 · {len(rows)} guides · {gaps} open items · [Source update](international-source-update.md)

**Text** means source text is bundled. **Index** means a list of documents with official links and no text. **Note** means a short status note says what is missing and where it is published. A dash means nothing was written for that category. A profile with several professions shows its best result for each category. Open the build notes for the split by profession and the list of gaps.

Bundled texts are dated copies. Confirm each edition and its reuse terms. Some statutory texts have their own exclusions or open licences. Private scans, OCR and source locators do not count as newly bundled texts. Disciplinary decisions that name individuals are indexed without their text.

| Guide | Code | {' | '.join(HEAD)} | Gaps listed | Dec 18 audit |
|---|---|{'---|' * len(HEAD)}---|---|
""" + '\n'.join(rows) + f"""

Across all guides: {totals['Text']} categories with text, {totals['Index']} with an index only and {totals['Note']} with a status note.

The December 18 audit predates the additions listed in the source update. It compared sentences from the confidentiality, conflict and client-money provisions with the saved originals, checked headings against each table of contents and checked each index against the files on disk. It is not a legal review. See the [hand-download list](international-hand-downloads.md) for sources that refused automated access.
"""
    (ROOT / 'docs' / 'international-coverage.md').write_text(coverage, encoding='utf-8')
    update = f"""# International source update · 20 December 2026

The local review updated {len(updates)} of {len(rows)} guides. The collection now has {gaps} open items, down from 528 on December 18. A gap can cover several publications or one edition. Some records stay open because the underlying case files belong in a private collection.

[Coverage by category](international-coverage.md) · [Manual checks](international-hand-downloads.md) · [Permissions and reuse review](../example-skills/INTERNATIONAL-REVIEW.md)

## New texts

{len(additions)} distinct instruments were added. The NSW publication of three Uniform Rules also appears in Victoria. Check Victorian commencement and local variation separately. The New Zealand and NSW captures preserve rendered text, with navigation and display whitespace removed. The two Gazette extracts use official PDF text layers. Source digests, edition dates and attribution travel with each text.

| Instrument and local copy | Edition | Original |
|---|---|---|
""" + '\n'.join(additions.values()) + """

## What remains

1. **Conduct rules.** Ontario still needs an accessible current rulebook. Singapore needs a collection that meets the publisher’s conditions. Verify UAE Gazette 793 and the Arabic commencement wording. Obtain the Scottish solicitor consolidation and check the separate advocate rules.
2. **New markets.** Reconcile amendments to India’s domestic rules and South Africa’s code. Compare the Irish Bar and LSRA instruments separately. Check Korean client funds and the New Zealand Tribunal regulations. The five new guides have 67 open items.
3. **Review the scans.** Local OCR processed 478 pages in 60 PDF downloads across ten guides. Two Yukon URLs supplied the same file, leaving 59 distinct PDFs. Six Korean HWP files were separately converted. The indexes provide retrieval links. Verify any text used against the original, including signatures, numbered paragraphs, tables and non-English passages. Keep named disciplinary files private.
4. **Permissions.** Check the source-specific terms before wider distribution. The NSW copies carry CC BY attribution. The other new legislative files identify statutory provisions for review. These records confer no permission for other publishers’ material. The earlier Hong Kong and other permission issues remain open. No requests were sent in this review.

## Guide changes

| Local record | Result and next check | Open items |
|---|---|---:|
""" + '\n'.join(updates) + '\n'
    (ROOT / 'docs' / 'international-source-update.md').write_text(update, encoding='utf-8')
    seen, lines, recovered = set(), [], []
    for market in result:
        for item in market.get('hand_downloads', []):
            url = item.get('url', '').strip()
            if not url.startswith('https://') or re.search(r'\s', url) or url in seen:
                continue
            seen.add(url)
            code = item['profile']
            # Several legacy links pointed to an obsolete route or an alternate format.
            matched = (
                code == 'aus-nsw' and re.search(r'/(act-1995-025|sl-2015-024[0346])$', url)
                or code == 'nzl' and any(part in url for part in (
                    '/2006/69/', '/2008/0186/', '/2008/214/', '/2008/188/', '/2008/183/',
                    '/2006/1/en/', '/2006/0001/'))
                or code == 'kor' and 'seq=5133' in url
            )
            if matched:
                recovered.append(f"| [{code}](../example-skills/ethics-check-{code}/BUILD-NOTES.md) "
                                 f"| {one(item['instrument'])} | <{url}> |")
                continue
            lines.append((code, f"| `{code}` | {one(item['instrument'])} | <{url}> | {one(item['reason'])} |"))
    lines.sort()
    hand = f"""# International sources to check by hand

Updated December 20, 2026 · {len(lines)} addresses for follow-up · {len(recovered)} addressed separately out of {len(seen)} original addresses

See the [source update](international-source-update.md) before collecting files. The table preserves December 18 observations. Several sites have since opened in a browser. A historical access error may now require only an edition or permission check. Addresses can overlap and a single row may cover several instruments. Follow publisher terms and keep restricted material private.

The NSW Application Act returned a future version. Check an earlier consolidation. New Zealand’s AML/CFT Act is available, but its separate 2026 amendments still need review. Singapore, Ireland and the UAE now have direct rule or Gazette references in their guides.

| Guide | Instrument | Address | December 18 observation |
|---|---|---|---|
""" + '\n'.join(line for _, line in lines) + """

## Recovered through the same or an alternate source

The collection includes the requested subject matter in an available format. Earlier editions and PDF layouts can differ. The Korean volumes were converted privately and are indexed only.

| Updated guide | Original request | Prior address |
|---|---|---|
""" + '\n'.join(sorted(recovered)) + '\n'
    (ROOT / 'docs' / 'international-hand-downloads.md').write_text(hand, encoding='utf-8')
    print(len(rows), 'guides;', len(lines), 'hand downloads;', totals)


if __name__ == '__main__':
    main()

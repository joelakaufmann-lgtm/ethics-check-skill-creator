"""Bring the international wiki notes into line with the text editions. Run from the repository root."""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import international  # noqa: E402

WIKI = ROOT / 'wiki'
LIB = ROOT / 'example-skills'
DAY = '2026-12-18'
OLD = 'The guide includes research instructions and publication leads. It supplies no rulebook or case files.'
MARK = '## Bundled texts'


def digest(resource):
    return hashlib.sha256((WIKI / resource).resolve().read_bytes()).hexdigest()


def plain(text):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)


def sentence(text):
    first = re.split(r'(?<=[.!?])\s', plain(text).strip().replace('\n', ' '), maxsplit=1)[0]
    return first.replace('**', '')


def bundled(code):
    data = json.loads((LIB / f'ethics-check-{code}' / 'BUNDLE.json').read_text(encoding='utf-8'))
    lines = [MARK, '',
             f'Collected {data["built"]}. Each file states its publisher, edition as printed and rights status. '
             'No publisher permission has been obtained unless a file quotes an open licence. '
             'Compare a passage with the official publication before relying on it.', '']
    if data.get('updated'):
        lines[2] = (f"Initial collection {data['built']}. **{data['updated']} update.** {data['update_note']} "
                    "Check the dated publication and its reuse terms before relying on a copy.")
        questions = {
            'are-onshore': 'Article 4 includes a month in Arabic and omits it in English. The portal gives 15 March 2025. Confirm the text in Gazette 793 and any corrections.',
            'aus-nsw': 'The Application Act page returned 25 December 2026 before that date. Confirm the version for the conduct date against the register history and commencement instruments.',
        }
        if code in questions:
            lines.extend(['> **Open question.** ' + questions[code], ''])
    for row in data['files']:
        scope = ' · '.join(international.cell(row[k]) for k in ('category', 'profession') if row.get(k))
        note = ' · status note, no text' if row.get('status') == 'status-note' else ''
        lines.append(f"- [{international.cell(row.get('title'))}](../../example-skills/ethics-check-{code}/{row['file']})"
                     f" · {scope or 'uncategorised'}{note}")
    gaps = len(data.get('gaps') or [])
    lines += ['', f'**Not bundled.** {gaps} items are listed in the '
              f'[build notes](../../example-skills/ethics-check-{code}/BUILD-NOTES.md). '
              'Disciplinary decisions that name individuals are indexed without their text.']
    return '\n'.join(lines)


def refresh_hashes(text):
    def swap(match):
        current = digest(match[2])
        if current == match[4]:
            return match[0]  # an unchanged source keeps its earlier check date
        return f"{match[1]}{match[2]}{match[3]}{current}{match[5]}{DAY}"
    return re.sub(r'(resource: )(\.\./\S+)(\n(?:    .*\n)*?    sha256: )([0-9a-f]{64})(\n    last_checked: )\d{4}-\d{2}-\d{2}',
                  swap, text)


def new_note(code, title, review, scope, roles):
    description = sentence(scope)
    log = international.source_log()
    profile = (international.PROFILES / f'{code}.md').read_text(encoding='utf-8')
    states = Counter(log[u][1] for u in dict.fromkeys(international.LINK.findall(profile)))
    access = ' · '.join(f'{n} {label}' for key, label in
                        [('opened', 'opened'), ('portal', 'portal only'), ('limited', 'access limited'),
                         ('lead', 'unconfirmed')] if (n := states.get(key)))
    skill = f'../../example-skills/ethics-check-{code}'
    start = '\n\n'.join(f'**[{label}]({skill}/references/{key}.md)** — {sentence(body)}'
                        for key, (label, body) in roles.items())
    quoted = json.dumps(description, ensure_ascii=False)
    return f"""---
type: Checklist
title: {json.dumps(title, ensure_ascii=False)}
description: {quoted}
tags: [ethics, international, text-edition, {code}]
generated: {{ by: Claude, at: {DAY}T00:00:00Z }}
sources:
  - id: example-skills-ethics-check-{code}-build-notes
    kind: authorised-local
    resource: ../example-skills/ethics-check-{code}/BUILD-NOTES.md
    title: {json.dumps(title + ' build notes', ensure_ascii=False)}
    pinpoint: Sources, edition and coverage
    sha256: {'0' * 64}
    last_checked: {DAY}
  - id: references-international-{code}
    kind: authorised-local
    resource: ../references/international/{code}.md
    title: {json.dumps(title + ' profile', ensure_ascii=False)}
    pinpoint: Scope and professional references
    sha256: {'0' * 64}
    last_checked: {DAY}
practice_area: professional-responsibility
jurisdiction: {json.dumps(title, ensure_ascii=False)}
document_kind: research-guide
trigger: {quoted}
origin: seeded
code: {code}
coverage: Text edition
source_review: {review}
roles: "{len(roles)}"
lessons: "0"
---

# {title}

[All jurisdictions](index.md) · [Wiki home](../index.md) · [Review queue](../review/index.md)

**Text edition** · [ethics-check-{code}]({skill}/SKILL.md) · [Publication record]({skill}/BUILD-NOTES.md)

{description} [Scope and exclusions](../../references/international/{code}.md)

## Where to start

{start}

## Publication checks

[Access results for {review}]({skill}/BUILD-NOTES.md) — {access}. An opened page may be a directory or an older edition. Verify the original for the date of conduct.

{OLD}

## Compare

[How to read disciplinary decisions](../topics/disciplinary-lessons.md)
"""


def main():
    for profile in sorted(international.PROFILES.glob('*.md')):
        code = profile.stem
        title, review, scope, roles = international.read_profile(profile)
        path = WIKI / 'jurisdictions' / f'{code}.md'
        text = path.read_text(encoding='utf-8') if path.is_file() else new_note(code, title, review, scope, roles)
        lessons = len(re.findall(r'^- \*\*', profile.read_text(encoding='utf-8'), re.M))
        text = re.sub(r'^coverage: .*$', 'coverage: Text edition', text, count=1, flags=re.M)
        text = re.sub(r'^roles: .*$', f'roles: "{len(roles)}"', text, count=1, flags=re.M)
        text = re.sub(r'^lessons: .*$', f'lessons: "{lessons}"', text, count=1, flags=re.M)
        text = text.replace('tags: [ethics, international, source-guide,', 'tags: [ethics, international, text-edition,')
        text = text.replace('\n**Source guide** · ', '\n**Text edition** · ')
        if MARK in text:
            head, rest = text.split(MARK, 1)
            tail = rest[rest.index('\n## '):] if '\n## ' in rest else ''
            text = head + bundled(code) + '\n' + tail
        elif text.count(OLD) == 1:
            text = text.replace(OLD, bundled(code))
        else:
            raise ValueError(f'{code}: no place for the bundled list')
        path.write_text(refresh_hashes(text), encoding='utf-8')
    agents = WIKI / 'AGENTS.md'
    agents.write_text(refresh_hashes(agents.read_text(encoding='utf-8')), encoding='utf-8')


if __name__ == '__main__':
    main()

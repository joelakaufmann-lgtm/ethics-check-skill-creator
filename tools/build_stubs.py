import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stubs_data import J
E = sys.argv[1]; ST = dict((l.split()[1], l.split()[0]) for l in open(sys.argv[2]) if l.strip())
def chk(u):
    c = ST.get(u, '?')
    if c == '200': return f"{u} (responded 2026-12-09)"
    if c == '403': return f"{u} (site refused an automated check on 2026-12-09; confirm by hand)"
    return f"{u} (not confirmed)"
n = 0
for code, name, rules, court, bar, body, note in J:
    d = f'{E}/ethics-check-{code}'; os.makedirs(d, exist_ok=True)
    assert not os.path.exists(f'{d}/SKILL.md')
    quirk = f"\n## Known quirks to check\n\n- {note}\n" if note else ""
    open(f'{d}/STATUS.md', 'w').write(f"""# ethics-check-{code} — {name}

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | {rules} |
| Court site (rules, admission and discipline rules) | {chk(court)} |
| Regulator or bar site | {chk(bar)} |
| Ethics opinions | {body} |
{quirk}
## What a build needs

The five source categories in [`references/source-materials-checklist.md`](../../references/source-materials-checklist.md):

1. Rules of professional conduct, with official comments if the jurisdiction adopted them.
2. Admission, discipline and trust-account rules.
3. Disciplinary procedure rules.
4. Ethics opinions, with each issuing body kept separate.
5. Leading cases (optional).

Before bundling any text, read the publisher's terms of use. Court rules are generally free to reproduce; bar-association opinions often are not. Where redistribution is restricted, ship an index of identifiers and links and say so, as `ethics-check-fl` and `ethics-check-il` do.

Also answer the catch-all questions at the end of [`references/state-specific-notes.md`](../../references/state-specific-notes.md).

## Claim this jurisdiction

Run the base skill (`ethics-check-skill-creator`, the repository root) against official materials, then open a pull request that replaces this file with the finished skill and a `BUILD-NOTES.md`. See [`CONTRIBUTING.md`](../../CONTRIBUTING.md).
""")
    n += 1
print('stubs written', n)

# ethics-check-vt — Vermont

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Vermont Rules of Professional Conduct |
| Court site (rules, admission and discipline rules) | https://www.vermontjudiciary.org/ (responded 2026-12-09) |
| Regulator or bar site | https://www.vtbar.org/ (responded 2026-12-09) |
| Ethics opinions | Vermont Bar Association Professional Responsibility Section (advisory ethics opinions) |

## Known quirks to check

- VBA is a voluntary bar.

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

## Update (2026-12-09 build attempt)

Not built. What was tried and found:

- The Vermont Judiciary's rules page (https://www.vtcourts.gov/attorneys/rules ; `www.vermontjudiciary.org` now redirects to `www.vtcourts.gov`) says "All Vermont court rules are available through LexisNexis" and links to a LexisNexis-hosted site (`advance.lexis.com`). The Judiciary's own site holds only proposed amendments and orders promulgated in the last two years (for example orders amending the Rules of Admission and A.O. 9), not the current consolidated text of the Vermont Rules of Professional Conduct, of the discipline rules or of the admission rules.
- The LexisNexis site is a commercial, script-driven research site; nothing was fetched from it by script (its `robots.txt` address returned 404).
- `https://www.vtcourts.gov/robots.txt` and the site's Website Policies page were read; neither restricts the rule orders. `https://www.vtbar.org/robots.txt` was read (crawl delay 10 seconds); nothing else was fetched from the Vermont Bar Association.
- The Descrybe research connector was tried for the conduct rules ten times over about forty minutes, one call at a time with waits between; every call was refused as rate-limited (HTTP 429), so it is not known whether the connector holds the Vermont rules.

What a build needs: a browser save of the Vermont Rules of Professional Conduct from the LexisNexis-hosted Vermont court rules (reached from https://www.vtcourts.gov/attorneys/rules), or a retry of the research connector when its limit has cleared. The same applies to Administrative Order 9 (the discipline rules named in the Judiciary's promulgated orders) and the Rules of Admission.

## Update (2026-12-10): research connector does not cover Vermont court rules

The Descrybe research connector answered a court-rule search for Vermont with "unsupported coverage" (the jurisdiction and source type are not in its catalog). Nothing was retrieved. This folder stays a stub until the rules are saved by hand from the official publication.

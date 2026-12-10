# ethics-check-ma — Massachusetts

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Massachusetts Rules of Professional Conduct (S.J.C. Rule 3:07) |
| Court site (rules, admission and discipline rules) | https://www.mass.gov/orgs/massachusetts-supreme-judicial-court (site refused an automated check on 2026-12-09; confirm by hand) |
| Regulator or bar site | https://www.massbbo.org/ (responded 2026-12-09) |
| Ethics opinions | Massachusetts Bar Association Committee on Professional Ethics; Boston Bar Association; Board of Bar Overseers materials |

## Known quirks to check

- MBA and BBA are voluntary bars; keep opinion series separate.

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

## Update (2026-12-09): build attempted, not built

What was tried, with the generic client name `Mozilla/5.0 (compatible; research-client)`:

- `https://www.mass.gov/supreme-judicial-court-rules/supreme-judicial-court-rule-307-rules-of-professional-conduct` returned HTTP 403 with a "Not allowed | Mass Gov" page. `https://www.mass.gov/robots.txt` returned the same 403 page, so the site's robots file could not be read.
- `https://www.massbbo.org/s/rules` (Board of Bar Overseers) returned HTTP 200, but the page is a script-only application shell: the saved HTML contains no rule text and no document links. Guessed document addresses on `bbopublic.massbbo.org` returned "not found". The BBO robots file allows crawling.
- The Descrybe research connector (court rules, Massachusetts) was searched twice, once by subject ("Rules of Professional Conduct Rule 1.6 confidentiality") and once by citation ("Mass. S.J.C. R. 3:07"). It returned other Massachusetts court rules (for example S.J.C. Rules 1:03, 1:15, 2:07, 2:22, 2:23, the Guide to Evidence, civil and criminal procedure rules) but nothing from Rule 3:07, Rule 4:01 or Chapter Three or Four of the S.J.C. rules. Two searches do not prove the connector lacks them, but nothing usable was found, and the search was stopped there.

No rule text was written to this folder. To finish this jurisdiction, save by hand in a browser (see `example-skills/DOWNLOADS-NEEDED.md`):

| What | Official address |
|---|---|
| S.J.C. Rule 3:07, Massachusetts Rules of Professional Conduct, with comments (one page per rule, or the print or PDF version if the site offers one) | https://www.mass.gov/supreme-judicial-court-rules/supreme-judicial-court-rule-307-rules-of-professional-conduct |
| S.J.C. Rule 4:01 (Bar Discipline), Rule 4:02, Rule 4:03, and Rules 3:01, 3:03, 3:05 on admission and practice | https://www.mass.gov/supreme-judicial-court-rules |
| Rules of the Board of Bar Overseers | https://www.massbbo.org/s/rules |

Rule numbers other than 3:07 come from general knowledge and the stub above; confirm them on the page. Rule 2:23 ("Appeals in bar discipline cases") was seen through the connector at https://www.mass.gov/supreme-judicial-court-rules/supreme-judicial-court-rule-223-appeals-in-bar-discipline-cases and would belong with the discipline rules.

**Second connector attempt (2026-12-09), still not built:** six more Descrybe searches for Massachusetts found no text of S.J.C. Rule 3:07: (1) "Mass. R. Prof. C. 1.7 Conflict of Interest: Current Clients" (court rules); (2) "Mass. S.J.C. R. 3:07" (all types); (3) the opening words of the confidentiality rule as a phrase (court rules); (4) "Mass. R. Prof. C. 8.4" (court rules); (5) "Supreme Judicial Court Rule 3:07 Rules of Professional Conduct Rule 1.15 safekeeping property trust account IOLTA" (court rules); (6) "Massachusetts Rules of Professional Conduct fees contingent fee ..." (all types). Results were the Guide to Evidence, civil, criminal and appellate procedure rules, Superior Court, Trial Court and bail rules, S.J.C. Rules 1:01, 1:15 and 2:10, General Laws sections and agency regulations; the only trace of the conduct rules was a citation to "Mass. R. Prof. C. 3.4(e)" inside a Guide to Evidence note. The connector reports Massachusetts court rules as a supported collection, but no Chapter Three or Four S.J.C. rule came back in eight searches in total, so the rule set is treated as not held.

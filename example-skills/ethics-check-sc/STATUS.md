# ethics-check-sc — South Carolina

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | South Carolina Rules of Professional Conduct (Rule 407, SCACR) |
| Court site (rules, admission and discipline rules) | https://www.sccourts.org/ (responded 2026-12-09) |
| Regulator or bar site | https://www.scbar.org/ (responded 2026-12-09) |
| Ethics opinions | South Carolina Bar Ethics Advisory Committee |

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

Not built. What was tried:

- The court site's robots file (https://www.sccourts.org/robots.txt) reads, for all clients other than those it names, `Disallow: /` with `Crawl-delay: 120000`. No rule page was downloaded by script.
- The old address https://www.sccourts.org/courtreg/ returned "not found". The site now publishes court rules under https://www.sccourts.org/resources/judicial-community/court-rules/ (seen in the appellate, civil and evidence rule addresses returned by a research connector, for example `.../court-rules/appellate/rule-268/`). The addresses for Rules 407, 413 and 402 were not opened and are not confirmed.
- A legal research connector (Descrybe) was searched three times for the Rules of Professional Conduct. It returned South Carolina appellate, civil and evidence rules but no text of Rule 407, SCACR. One thing it did return, Rule 268, SCACR (citation of authority), gives these citation forms: "Rule ___, RPC, Rule 407, SCACR" and "Rule ___, RLDE, Rule 413, SCACR".
- The South Carolina Legislature's code page (https://www.scstatehouse.gov/code/statmast.php) showed no court rules.
- The South Carolina Bar's site and its ethics advisory opinions were not examined.

Needed to build: browser saves of Rule 407 (Rules of Professional Conduct), Rule 413 (Rules for Lawyer Disciplinary Enforcement) and the admission rules from the court site.

- **Second connector attempt (2026-12-09), still not built.** Four more Descrybe searches found no text of Rule 407, SCACR: (1) "Rule 1.7, RPC, Rule 407, SCACR conflict of interest current clients" (court rules); (2) "Rule 407, SCACR Rules of Professional Conduct" (all types); (3) the opening words of the confidentiality rule with trust-account and misconduct phrases (court rules); (4) "Rule 413, SCACR Rules for Lawyer Disciplinary Enforcement Commission on Lawyer Conduct; Rule 402 admission to practice law; Rule 1.15 safekeeping property" (court rules). Results were SCACR rules numbered in the 100s and 200s (Rules 101, 244, 264, 268), the Rules of Civil Procedure and the Rules of Evidence (the top hits for "Rule 407" and "Rule 402" were the evidence rules of those numbers), plus regulations and one Code section. Rule 101, SCACR, as returned, says Part IV of the appellate court rules governs admission, conduct and discipline of attorneys; no Part IV rule (400 series) came back in seven searches in total, so the rule set is treated as not held.

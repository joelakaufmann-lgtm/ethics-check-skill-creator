# ethics-check-mo — Missouri

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Missouri Rules of Professional Conduct (Supreme Court Rule 4) |
| Court site (rules, admission and discipline rules) | https://www.courts.mo.gov/ (responded 2026-12-09) |
| Regulator or bar site | https://mo-legal-ethics.org/ (responded 2026-12-09) |
| Ethics opinions | Advisory Committee of the Supreme Court of Missouri (formal opinions); Office of Legal Ethics Counsel (informal opinions) |

## Known quirks to check

- Rules cite as Rule 4-1.7 and so on; preserve that form.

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

## Update (2026-12-09)

A build was attempted and is **held out of the library**.

- **What was confirmed.** The Supreme Court of Missouri publishes its rules on the Missouri Courts site, one page per rule: Rule 4 (Rules of Professional Conduct) at https://www.courts.mo.gov/page.jsp?id=198902, Rule 5 (Complaints and Proceedings Thereon) at https://www.courts.mo.gov/page.jsp?id=198973, and Rules 6, 8, 9 and 15 from https://www.courts.mo.gov/page.jsp?id=46. Each part has a "Read/Print All Sections" link. Formal Opinions (Advisory Committee) and Informal Opinions (Legal Ethics Counsel) are at https://mo-legal-ethics.org/formal-opinions-search/ and https://mo-legal-ethics.org/informal-opinions-search/; every page there carries "© Copyright 2025 Office of Legal Ethics Counsel & Advisory Committee of the Supreme Court of Missouri. All Rights Reserved."
- **Why no skill is here.** The robots file of www.courts.mo.gov states in its comment block that access to any Missouri judicial website "by a site data scraper or any similar software intended to discover and extract data from a website through automated, repetitive querying for the purpose of collecting such data is expressly prohibited." The rule pages were saved by script before that sentence was read. The resulting skill was therefore not placed in this folder.
- **Research connector.** The Descrybe connector holds Missouri's Rule 4 as one record per rule, so reading the set would take far more calls than the build procedure allows; it was not used for text.
- **What a build needs.** The rule pages (or the "Read/Print All Sections" pages) saved through a browser. `tools/build_mo.py` and `tools/jurisdictions/mo.py` are ready and expect one saved page per rule, named `p<id>.html`.

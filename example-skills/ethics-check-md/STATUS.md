# ethics-check-md — Maryland

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Maryland Attorneys' Rules of Professional Conduct (Md. Rules, Title 19, Chapter 300) |
| Court site (rules, admission and discipline rules) | https://www.mdcourts.gov/ (site refused an automated check on 2026-12-09; confirm by hand) |
| Regulator or bar site | https://www.msba.org/ (responded 2026-12-09) |
| Ethics opinions | Maryland State Bar Association Committee on Ethics |

## Known quirks to check

- Rules cite as Md. Rule 19-301.1 and so on; preserve that form. MSBA is a voluntary bar.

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

No rule text could be obtained by script from an official source, so this folder remains a stub.

- **Maryland Judiciary sites refuse scripted requests.** `https://www.mdcourts.gov/robots.txt`, `https://www.mdcourts.gov/rules`, `https://www.mdcourts.gov/lawyers/attygrievance`, `https://www.mdcourts.gov/ble` and `https://www.courts.state.md.us/attygrievance/rules` each returned HTTP 403 with a challenge page ("Please enable JS and disable any ad blocker") to the client name `Mozilla/5.0 (compatible; research-client)`.
- **The online Maryland Rules refuse scripted requests.** `https://govt.westlaw.com/mdc/Browse/Home/Maryland/MarylandCodeCourtRules` and `https://govt.westlaw.com/mdc/Index` returned HTTP 403 with a "Just a moment..." script challenge. That the Westlaw-hosted copy is the Judiciary's designated online publication was not confirmed in this build, because the Judiciary's own pages could not be read.
- **Research connector.** One search of the Descrybe connector (court rules, Maryland) for "Md. Rule 19-301.1 Competence" returned court-site documents (standards of conduct for mediators, case-management plans, an administrative order) and no Title 19 rule. The connector does not appear to hold the Maryland Rules, so it was not used.
- **Opinions.** The Maryland State Bar Association is a voluntary bar. Its "Terms & Conditions" page (`https://www.msba.org/terms-and-conditions`, read 2026-12-09) forbids members from reproducing or distributing content accessed with a membership pass and says nothing that permits reuse of ethics opinions; its separate "Copyright" page was not read. Expect a pointer file, not bundled opinions, unless the bar gives permission.

### Needed to build: browser saves

| What | Official address | Why |
|---|---|---|
| Maryland Rules, Title 19, Chapter 300 (Maryland Attorneys' Rules of Professional Conduct, Rules 19-300.1 to 19-308.5), with comments | https://govt.westlaw.com/mdc/Browse/Home/Maryland/MarylandCodeCourtRules (browse to Title 19, Chapter 300), or the rules page at https://www.mdcourts.gov/rules | Both hosts return 403 to scripts |
| Title 19, Chapter 700 (Discipline, Inactive Status, Resignation) and Chapter 400 (Attorney Trust Accounts) | same | same |
| Title 19, Chapters 100 and 200 (State Board of Law Examiners and Character Committees; Admission to the Bar) | same | same |

The title and chapter names in this table are from general knowledge and were **not** confirmed at the source. Save each chapter as a complete web page or PDF into a scratch folder, then write `tools/build_md.py` following `tools/README.md`. Preserve the citation form the official text prints (the stub records it as Md. Rule 19-301.1 style).

**Second connector attempt (2026-12-09), still not built:** four more Descrybe searches for Maryland found no Title 19 rule: (1) "Md. Rule 19-301.7" (court rules); (2) "Maryland Attorneys' Rules of Professional Conduct Rule 19-301.7 Conflict of Interest General Rule ..." (all types); (3) "Maryland Rules Title 19 Attorneys Chapter 300 Rule 19-301.6 confidentiality of information ..." (court rules); (4) "Md. Rule 19-308.4 Misconduct ..." (court rules). The connector's Maryland court-rule collection, as returned, is made of documents posted on mdcourts.gov (circuit and District Court case-management plans, administrative orders, standards of conduct for mediators and other dispute-resolution practitioners); the all-types search added only agency regulations and Code sections. The Maryland Rules themselves, which are published on the Westlaw-hosted site, did not appear in any result (they are only cited inside those documents, for example Rule 19-722 in an administrative order), so the rule set is treated as not held.

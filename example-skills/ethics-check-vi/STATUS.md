# ethics-check-vi — U.S. Virgin Islands

**Status: Not started.** This folder is a placeholder. It contains no rule text, no opinions and no `SKILL.md`, and it cannot be installed as a skill.

## Starting points

The names below come from general knowledge and have **not** been checked against the official publications. Confirm every one of them at the source before building. Only the web addresses were tested, and only for whether the site responds.

| What | Starting point |
|---|---|
| Rules of professional conduct | Virgin Islands Rules of Professional Conduct (V.I. Supreme Court rules) |
| Court site (rules, admission and discipline rules) | https://www.vicourts.org/ (responded 2026-12-09) |
| Regulator or bar site | https://www.vibar.org/ (site refused an automated check on 2026-12-09; confirm by hand) |
| Ethics opinions | Virgin Islands Bar Association; Office of Disciplinary Counsel of the Supreme Court of the Virgin Islands |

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

No current rule text could be obtained by script from the official source, so nothing is bundled.

What was tried, in order:

1. Read the robots files of https://www.vicourts.org/ and https://supreme.vicourts.org/ . Both disallow `/Search/`, `/WebApi/`, `/WebServices/` and `/portal/svc/`.
2. The court's rules pages (https://www.vicourts.org/rules , https://www.vicourts.org/court_rules , https://www.vicourts.org/e-_services/court_rules) are a document library that a script fills in after the page loads. The library's data requests go to `/portal/svc/ContentItemSvc.asmx/`, a path the robots file disallows, so the list of rule documents was not requested. The promulgation-orders page works the same way. The site map lists no rule documents.
3. The only rule document linked directly is on the Attorney Discipline page (https://www.vicourts.org/professional_regulation/office_of_disciplinary_counsel/attorney_discipline): `Supreme_Court_Rule_201_to_208.pdf`, a 75-page file created April 1, 2008. It was read and **not bundled because it is out of date**: in that file Rule 203(d) is "Disbarment on Consent or Resignation in Other Courts" and Rule 203(e) is "Standards for Professional Conduct", while the court's current pages describe Rule 203(d) as establishing the Board on the Unauthorized Practice of Law and Rule 203(e) as the annual attorney registration requirement. The 2008 file's Rule 203(e) adopted the American Bar Association's rules of professional conduct by reference; whether the Supreme Court of the Virgin Islands now publishes its own rules of professional conduct was **not confirmed in this build**.
4. The Descrybe research connector was asked for Virgin Islands court rules and answered that the jurisdiction is not supported.
5. https://www.vibar.org/ was not read (the earlier automated check was refused).

What the court's pages do say (read 2026-12-09): attorney discipline runs through the Supreme Court, the Virgin Islands Bar Association's Ethics and Grievance Committee and the Office of Disciplinary Counsel, "governed by Supreme Court Rule 207"; lawyers are bound by ethical rules "pursuant to Rule 203 of the Rules of the Supreme Court".

Needed to build: someone opens https://www.vicourts.org/rules in a browser and saves the current Rules of the Supreme Court of the Virgin Islands that cover professional conduct, attorney discipline and bar admission (the Rule 200 series), with the date shown for each file.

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

## Update (2026-12-10): read through a browser, still not built

The court's rules library was opened in a browser and the list the page renders was read. The discipline and admission rules were obtained; **the rules of professional conduct were not**, so by the repository's procedure (no conduct rules, no skill) this folder stays a stub. Nothing is bundled.

Robots and terms, read 2026-12-10:

- https://www.vicourts.org/robots.txt : disallows `/Search/`, `/WebApi/`, `/WebServices/`, `/portal/svc/` and three calendar/staff-directory service paths. Document downloads are served from `/common/pages/GetFile.ashx`, which is not disallowed. Those service paths were not called directly; the page's own script filled in the list.
- https://www.vicourts.org/site_policy : the page exists and is empty. The footer reads "© Judiciary of the Virgin Islands". No terms restricting reuse of court rules were found.
- https://www.vibar.org/robots.txt (redirects to https://www.usvibar.org/) : disallows only `/global_inc/` and `/global_engine/`. The site's "Terms of Use" and "Privacy Policy" footer links lead nowhere; the "Legal" link is the software vendor's notice, not the bar's.
- https://www.visupremecourt.org/ (the court's former address) : the browser showed a certificate "Privacy error". It was not bypassed and nothing was read from that host.

What the library at https://www.vicourts.org/rules shows (folder "9. Virgin Islands Supreme Court Rules"; the list shows file sizes but no dates):

| Folder | Items |
|---|---|
| 1. Rules of Judicial Administration | "VI Rules of Judicial Administration" (97.1 KB) |
| 2. Rules Governing the Virgin Islands Bar | "VI Bar Rules" (103 KB); "VISCTR 208 -MCLE (effective 3-31-19)" (180 KB) |
| 3. Rules of Attorney Disciplinary Enforcement | "VI SCt Rules - Atty Discipline" |
| 4. Rules of Mandatory Continuing Education | 2 items (not opened) |
| 5. Rules of Judicial Disciplinary Enforcement | 0 items |
| 6. Rules Governing Appointment of Counsel to Indigent Parties | 1 item (not opened) |
| 8. Rules of the Board on the Unauthorized Practice of Law | 1 item (not opened) |
| 9. Virgin Islands Commission on Access to Justice | 1 item (not opened) |
| 10. Internal Operating Procedures | 1 item (not opened) |

There is no folder numbered 7 and no document for Rule 211 anywhere in the list (both pages of the top-level list were read; the other top-level folders are procedure, evidence, e-filing, oral argument and proposed rules). The library's search box was not used.

Two files were saved from the library (kept outside the repository, not bundled):

| File | What it is | Date evidence | Size |
|---|---|---|---|
| `VI Bar Rules.docx` | "Virgin Islands Supreme Court Rules 201-206, Rules Governing Admission to the Virgin Islands Bar": Rules 201, 202, 202.1-202.5, 203, 204, 205, 206 | No edition date printed. File properties: last modified 2019-02-05. Text mentions bylaws "As Amended Effective January 1, 2015". | 105,907 bytes; about 139,900 characters of text; SHA-256 `958e764b0f6904509a7a1d592642452e9ff9bd819cd4dc6ab55e5e438fd22305` |
| `VI SCt Rules - Atty Discipline.docx` | "Virgin Islands Supreme Court Rule 207, The Virgin Islands Rules of Attorney Disciplinary Enforcement": Rules 207.1 to 207.29 | No edition date printed. File properties: created and last modified 2019-02-05. Rule 207.28: "These Rules shall become effective on July 1, 2014". | 53,271 bytes; about 77,000 characters of text; SHA-256 `e461d9a6c32675e4fd0c24f27aac91f1cc01b06d900742459d375c22a91948b2` |

Whether either file reflects amendments after February 2019 was not checked; no amendment orders were read.

What is now confirmed about the conduct rules, from the text of Rule 203(a) in `VI Bar Rules.docx`: "Supreme Court Rule 211, establishing the Virgin Islands Rules of Professional Conduct, promulgated by order of this Court dated December 23, 2013, and effective February 1, 2014, and, to the extent applicable, the accompanying or related ABA INTERPRETIVE GUIDELINES, COMMENTS, and COMMITTEE COMMENTS, shall govern the conduct of members of the Bar of this Territory". The same file cites "Rule 211.1.7" and "Rule 211.1.0(m)", and refers to "Supreme Court Rules 207, 211, and 212".

Where the text of Rule 211 was looked for and not found:

- The court's library (above): not listed.
- The Virgin Islands Bar Association's page https://www.usvibar.org/page/PracticeTools lists "VISCR 211 - Rules of Professional Conduct" and "Virgin Islands Rules of Professional Conduct" (both dated 2017 on that page), but both are links to `https://www.visupremecourt.org/wfData/files/PromulgationOrderNo20130001Final.pdf`, on the court's former host, which did not load (certificate error).
- The same bar page hosts its own PDF copies, dated May to July 2017, of VISCR 201 to 208 and 212, "Rule 211.1.15-3 Client Trust Account Requirements" (182.51 KB) and a "Virgin Islands Trust Account Handbook" link. None was opened: they are older than the court's 2019 files, and the trust-account rule alone is not the conduct rules.

Needed to build: the current text of Supreme Court Rule 211 (Virgin Islands Rules of Professional Conduct) from the court, for example Promulgation Order No. 2013-0001 and any later amending orders. The court's promulgation-orders page was not opened in this pass. Ethics opinions were not looked for.

# ethics-check-nd — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_nd.py`, `tools/jurisdictions/nd.py`). **Status: Partial.** Conduct rules, discipline rules, sanctions standards and admission rules are on file in full. No ethics opinions.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` | North Dakota Court System, "North Dakota Rules of Professional Conduct", https://www.ndcourts.gov/legal-resources/rules/ndrprofconduct | Preamble, Scope, 60 rules (Rule 1.0 to Rule 9.1), comments and reference notes; 62 pages. Latest "Effective Date" printed: 9/1/2026 |
| `references/disciplinary-procedure.md` | "North Dakota Rules for Lawyer Discipline", https://www.ndcourts.gov/legal-resources/rules/ndrlawyerdiscipl ; "North Dakota Standards for Imposing Lawyer Sanctions", https://www.ndcourts.gov/legal-resources/rules/ndstdsimposinglawyersanctions | 29 discipline rules (latest date 9/1/2026); 12 standards pages (latest date 8/1/2004) |
| `references/admission-discipline.md` | "Admission to Practice Rules", https://www.ndcourts.gov/legal-resources/rules/admissiontopracticer | 22 rules (latest date 11/1/2026) |
| `references/opinions-index.md`, `opinions-full.md` | pointer files | no opinions |

Method: each set's index page was fetched, then every rule page it links, one at a time, with a generic client name. The rule body (`<article class="rule content-item">`) was converted to plain text, one paragraph per block; a `##` marker was added at each page heading. The "Effective Date" line of each page is kept.

## Rights check (2026-12-09)

- `https://www.ndcourts.gov/robots.txt` does not exist (the site answers with its error page), so nothing is disallowed. The site's Disclaimer page says the information "is provided as a convenience to the public" and disclaims warranties; it does not restrict reuse. The rules are court-adopted.
- `https://www.sband.org/robots.txt` was read in full: it disallows `/HigherLogic/` and some community paths, not the public pages. The State Bar Association of North Dakota site carries "Copyright 2026 SBAND. All rights reserved."; its Terms and Conditions page is a set of community rules that grants no reuse right for the association's own material. Ethics opinions were therefore not bundled. In addition, the "Ethics and Opinions" page delivers its lists only through an interactive control, so no list could be read by direct download.

## Known gaps and cautions

1. **No ethics opinions**, not even an index. See `example-skills/DOWNLOADS-NEEDED.md` (a browser save of the SBAND "Ethics and Opinions" lists would allow an index of numbers and links).
2. Not on file: Rules on Limited Practice of Law by Law Students, continuing legal education rules, Code of Judicial Conduct, North Dakota Century Code, case law.
3. The index page of the conduct rules gives some rule titles in a different wording from the rule pages (for example the index reads "Rule 1.18 Duties to Potential Client" and the rule page reads "RULE 1.18 DUTIES TO PROSPECTIVE CLIENT"). The reference file carries the rule pages' own headings.
4. The discipline rules include "RULE 6.7. [Deleted]." as a page; it is counted among the 29.
5. No single edition date exists; each rule has its own effective date. The court's rule-order list was not compared.

## Verification

- Every rule link on each index page was fetched and the page order checked against the list (the build asserts this): 62, 29, 12 and 22 pages.
- 58 of the 62 conduct-rule pages contain a line beginning "Comment"; Rule 9.1 is one sentence.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison against Supreme Court rule orders; no opinion review.

# ethics-check-nm — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_nm.py`, `tools/jurisdictions/nm.py`). **Status: Partial.** Conduct rules, discipline rules and admission rules are on file (rule text and committee commentary, without the publisher's annotations). No ethics advisory opinions.

## Sources

All from NMOneSource.com, the New Mexico Compilation Commission's site, collection "Current New Mexico Rules Annotated" (https://nmonesource.com/nmos/nmra/en/nav_date.do), retrieved 2026-12-09 with `curl`, one request at a time. Each rule set is served as one PDF at `https://nmonesource.com/nmos/nmra/en/<item>/1/document.do`.

| Reference file | Source | PDF created | Contents |
|---|---|---|---|
| `references/rpc.md` | Rule Set 16 - Rules of Professional Conduct, item 5699 | July 7, 2026 | Preamble, scope, 62 rule headings (16-100 to 16-805 NMRA; six headed "Withdrawn"), committee commentary, history notes |
| `references/disciplinary-procedure.md` | Rule Set 17 - Rules Governing Discipline, item 5705 | November 18, 2024 | Preface, 37 rules (17-101 to 17-317 NMRA) |
| `references/admission-discipline.md` | Rule Set 15 - Rules Governing Admission to the Bar, item 5693; Rule Set 17A - Client Protection Fund, item 5723; Rule Set 17B - Unauthorized Practice of Law, item 5749 | December 31, 2025; December 6, 2021; December 5, 2019 | 49 rule headings (nine headed Withdrawn or Recompiled); 19; 9 |

Edition: the collection prints no "current through" date. The "PDF created" dates are the files' own creation dates read with `pdfinfo`; they are not effective dates. Each rule ends with a history note naming the Supreme Court order and effective date; the latest effective date printed in Rule Set 16 is January 1, 2025. The Supreme Court's recent rule orders were not checked.

Method: embedded PDF text via `pdftotext -layout`; `## Rule` markers added; nothing reworded.

## Rights check (2026-12-09)

- nmonesource.com `robots.txt` read first: it bars one named crawler entirely and, for all others, only a list of individual documents in another collection; the rules collection is not restricted. The site sits behind a bot-detection script but served the pages and PDFs to a plain request.
- nmcompcomm.us (the Compilation Commission's own site): `robots.txt` allows the pages read; "Scope of Coverage" and "About Us" carry "© Copyright New Mexico Compilation Commission All Rights Reserved". No terms-of-use page was found on either site.
- Decision: the rules, committee commentary and history notes are the Supreme Court's and are bundled. The blocks headed "ANNOTATIONS" (compiler's notes and case annotations written by the Commission) are **left out** because of that notice: 60 blocks in Rule Set 16, 34 in 17, 30 in 15, 4 in 17A, 3 in 17B, plus the "Table Of Corresponding Rules" at the end of Rule Set 17.
- sbnm.org (State Bar of New Mexico): `robots.txt` does not block the opinion pages. The footer reads "Copyright © 2026 by State Bar of New Mexico". The "Terms Of Use" page returned no terms text to a plain request, so reuse terms could not be read. The ethics advisory opinions are bar-committee work; they were not downloaded. `opinions-index.md` is a pointer.

## Known gaps and cautions

1. **No ethics advisory opinions.** The State Bar's opinions page linked about 275 PDFs on the build date. See the browser-save note reported with this build.
2. **No annotations.** Withdrawn rules (16-202, 16-300, 16-704 to 16-707) appear as a bare heading, because the explanation sat in the annotation. Compiler's notes on amendments are likewise absent.
3. The removal rule is mechanical: an annotation block runs from a line reading "ANNOTATIONS" to the next rule heading or "ARTICLE" line. A rule heading is recognized only when its number is higher than the last one, so that a wrapped citation at the start of a line is not mistaken for a heading.
4. Not on file: Rule Sets 18 (MCLE), 19, 20, 24; statutes; case law.
5. Bare numeric lines are removed as page numbers by the shared cleanup.

## Verification

- Rule headings in each output are unique and in ascending order; Rule Set 16 runs 16-100 to 16-805 with no gap inside any article other than numbers New Mexico does not use; the word "ANNOTATIONS" does not occur in any output file.
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text.
- Not done: comparison of rule headings against a separate table of contents (the PDFs print none); comparison with Supreme Court rule orders.

## Finding opinions · December 16, 2026

[Additional locators](references/opinion-locators.md) · [New Mexico State Bar advisory opinion directory](https://www.sbnm.org/Leadership/Committees/Ethics-Advisory-Committee/Ethics-Advisory-Opinions). 102 distinct identifier and URL pairs with duplicate label and destination checks. Reviewed the public publisher directory in Chrome. The earlier index is retained as a record of the base collection. Only factual identifiers, links or navigation clues are provided. Repeated links, topic headings, dates and withdrawal labels are search leads. Check each underlying PDF and current treatment separately. No opinion texts added.

Rebuild the supplement with `tools/build_west33.py SOURCE NEW_STAGE`. Input `nm.links` SHA-256 `87e5e26369a045b9b349ce7e2a93dd661968a1f124bbac2095f1ce3aa6f87863`.

## December 16, 2026 source check

[New Mexico Ethics Advisory Opinion 2000-1](https://www.sbnm.org/Leadership/Committees/Ethics-Advisory-Committee/Ethics-Advisory-Opinions) — The committee’s index identifies Opinion 2000-1 on credit-card funding of trust retainers. Check who absorbs processor charges, which account faces chargebacks and how the present agreement fits Rule 16-115 NMRA. Verify later guidance and use the publisher’s copy while redistribution terms remain unclear.

## Opinion reuse review

[New Mexico Advisory Opinion 1988-8](https://www.sbnm.org/Portals/NMBAR/AboutUs/committees/Ethics/1988/1988-8.pdf?ver=YacW-lHGVJub8ULH8BUYOw%3D%3D) — The committee examined knowledge in misconduct reporting. Compare the facts supporting knowledge, seriousness and any confidentiality limits with current Rule 16-803 and the operative definitions. The Bar’s Terms page displayed no reuse grant in Chrome.

## Authority and scope review

[New Mexico State Bar advisory opinion directory](https://www.sbnm.org/Leadership/Committees/Ethics-Advisory-Committee/Ethics-Advisory-Opinions) — The 275 PDF links yield 100 printed labels and 97 URLs. The labels 1984-5 and 2001-1 each lead to two addresses. Verify the PDF captions independently before citing. No public reprint grant was located.

## Additional verification · December 16, 2026

The [Commission’s February 2, 2024 minutes, agenda item 5](https://www.sec.nm.gov/wp-content/uploads/2024/03/Meeting-Minutes-for-2024-02-02.pdf) identify 2023-07 and 2024-01. For public outside counsel, verify procurement authority, the selection process and the actual fee arrangement. Compare both final opinions with the law in force on the engagement date, then address fees, conflicts and independence separately under the lawyer rules. The record describes changes before approval, so do not quote an earlier meeting packet as adopted text.

The [Commission’s publication policy](https://www.sec.nm.gov/advisory-opinions/) distinguishes public formal rulings with conditional effect from confidential staff responses. Final texts were unavailable from the linked database in this review. No unverified draft, confidential request, informal response or Bar text is included.

## Advisory opinion review

[New Mexico State Ethics Commission, February 2, 2024 minutes](https://www.sec.nm.gov/wp-content/uploads/2024/03/Meeting-Minutes-for-2024-02-02.pdf) — For contingent-fee contracts check both formal opinions and the procurement law on the engagement date. The minutes record edits before adoption of 2024-01. The meeting packet cannot substitute for the final text. Bar advice remains separate.

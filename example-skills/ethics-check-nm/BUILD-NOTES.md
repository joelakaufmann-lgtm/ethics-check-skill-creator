# ethics-check-nm — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_nm.py`, `tools/jurisdictions/nm.py`). **Status: Complete by category.** Conduct rules, discipline rules and admission rules are on file (rule text and committee commentary, without the publisher's annotations). The December 17 supplement adds three New Mexico judicial ethics committee opinions on private practice by part-time judges. State Bar and State Ethics Commission opinions remain external.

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

1. **No State Bar ethics advisory opinions.** The State Bar's opinions page linked about 275 PDFs on the build date. See the browser-save note reported with this build.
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

## Private practice by part-time judges · December 17, 2026

[Source index and texts](references/opinions-full.md) · Three New Mexico judicial ethics committee opinions on private practice by part-time judges. State Bar and State Ethics Commission opinions remain external.

The Supreme Court Law Library publishes [18-09](https://lawlibrary.nmcourts.gov/wp-content/uploads/sites/34/2024/03/JAO-No.-18-09.pdf), [18-02](https://lawlibrary.nmcourts.gov/wp-content/uploads/sites/34/2024/03/JAO-No.-18-02.pdf) and [04-02](https://lawlibrary.nmcourts.gov/wp-content/uploads/sites/34/2024/03/JAO-No.-04-02.pdf). Compare the public and private websites, prior adjudication and the identity of the lawyer’s clients. Read the current code before using the historical numbering. The 2018 letters are transcriptions checked against all six scan pages. Their disclaimers are reflected in the scope note and redactions are preserved. The 2004 opinion uses the PDF text layer. Verify the printed Cramer docket string at source.

The Administrative Office of the Courts’ [2025 Judicial Ethics Handbook § 2-700, p. 11](https://courteducation.nmcourts.gov/wp-content/uploads/sites/37/2025/06/NM-Ethics-Manual-2025-final-print-version.pdf#page=32) identifies a permanent Supreme Court committee, formal numbered opinions deposited at the court library and potential good-faith evidence in discipline. That limited effect is described in a court handbook. It creates no binding defense. The Supreme Court does not issue, approve or endorse these letters. No handbook text or unofficial draft is reproduced.

For the separate public procurement inquiry, the [2023 annual report, p. 15](https://www.sec.nm.gov/wp-content/uploads/2023/12/2023-12-21-Annual-NMSEC-Report.pdf#page=15) and [November minutes](https://www.sec.nm.gov/wp-content/uploads/2023/11/2023-11-03-Meeting-Minutes.pdf) help locate 2023-07. Read the final opinion and later 2024-01 before relying on either.

**Reuse assessment.** The project treats these specific formally issued legal interpretations as government legal texts under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf), based on the issuing body, assigned function and limited effect explained above. This is a project judgment. No express general license was found. Bar publications, third-party editorial content and website graphics are excluded.

**Replay.** After the base build, use `python3 -I tools/build_northern12.py SOURCE NEW_STAGE` with the public PDFs named and hashed there. Replace only `references/opinions-full.md` from the staged jurisdiction. The earlier Bar locators remain separate.

## Opinion source review

[New Mexico Judicial Advisory Opinion 18-09](https://lawlibrary.nmcourts.gov/wp-content/uploads/sites/34/2024/03/JAO-No.-18-09.pdf) — Compare firm and court biographies, then check 18-02 for pro tempore practice and 04-02 for police clients. Reliance may show good faith. The letters are nonbinding and use rules from their respective dates.

## December 20, 2026 source review

**Publication.** [Order S-1-RCR-2026-00196](https://supremecourt.nmcourts.gov/wp-content/uploads/sites/2/2026/10/Rule-16-804-NMRA.pdf#page=1) — The October 30 approval of Rule 16-804(G) lists December 31, 2026 as its effective date. Check the addition of military status for later conduct. Exclude the new language for December 20. Keep withdrawn 16-202, 16-300 and 16-704 through 16-707 historical.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 16-106 NMRA](references/rpc.md) · line 1115 |
| Current clients | [Rule 16-107 NMRA](references/rpc.md) · line 1427 |
| Safekeeping | [Rule 16-115 NMRA](references/rpc.md) · line 3254 |

Check the applicable edition and later amendments.

## U.S. rebuild

[Order S-1-RCR-2026-00196](https://supremecourt.nmcourts.gov/wp-content/uploads/sites/2/2026/10/Rule-16-804-NMRA.pdf) — Rule 16-804(G) adds military status on December 31, 2026. The October 30 approval date does not control earlier conduct.

Rebuilt the five archived NMOneSource compilations after direct retrieval failed. The court’s approval PDF was retrieved separately. It supplements the archived conduct rule for the stated transition only.

[December 20 comparison and supplementary sources](references/source-review.md) · The selection preserves the bracketed deletion on page 1. Underlining is lost in text extraction. Compare the PDF for insertions and the separate committee commentary. Use the predecessor text in rpc.md to research earlier dates.

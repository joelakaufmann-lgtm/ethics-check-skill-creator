# ethics-check-co — Build Notes

Built 2026-12-09 with `ethics-check-skill-creator` (`tools/build_co.py`, `tools/jurisdictions/co.py`). **Status: Complete by category.** Three Colorado Supreme Court board opinions on lawyers serving as part-time judges. The separate Colorado Bar Association series remains external. Conduct, discipline and admission rules are on file from official sources, but the conduct and discipline rules are a 2023 official volume plus the later court orders, not one consolidated current text. No Colorado Bar Association opinion texts.

## Why the rule text is in two parts

The Colorado Supreme Court's current consolidated rules are published through LexisNexis (the court's Rules of Professional Conduct Standing Committee page links `advance.lexis.com`), which serves a script-only page. The Office of Attorney Regulation Counsel links the Colorado Bar Association's copy at https://www.cobar.org/RulesofProfessionalConduct ; that copy is a set of per-rule LexisNexis printouts with case annotations, printed on different dates (one sampled rule printed May 2025, another February 2026), published by a voluntary bar, so it was not used. The Colorado General Assembly's Office of Legislative Legal Services publishes a "Colorado Court Rules" volume; the newest one found is 2023 (addresses for 2024, 2025 and 2026 returned 404). The build therefore pairs that volume with every later order on the court's adopted-orders list.

## Sources

| Reference file | Source | Contents |
|---|---|---|
| `references/rpc.md` Part 2 | Colorado General Assembly, Office of Legislative Legal Services, "Colorado Court Rules 2023", Appendix 1 to Chapters 18 to 20, https://content.leg.colorado.gov/sites/default/files/images/olls/crs2023-court-rules.pdf | 67 rule headings (Rule 1.0 to Rule 9; 1.15 and 2.2 repealed, 7.4 and 7.5 reserved), Preamble and Scope, comments, source notes |
| `references/rpc.md` Part 1 | Colorado Supreme Court Rule Changes 2023(17), 2024(02), 2024(06), 2024(16), 2024(18), 2025(07), 2025(19), 2025(29), 2026(02), 2026(14), from https://www.coloradojudicial.gov/supreme-court/adopted-proposed-rule-changes?status_rule_change=adopted | Clean version of each order |
| `references/disciplinary-procedure.md` Part 2 | Same 2023 volume, Colorado Rules of Civil Procedure, Chapter 20 | C.R.C.P. 241 to 244, 65 headings |
| `references/disciplinary-procedure.md` Part 1 | Rule Changes 2025(24), 2025(27), 2026(03), same list | Clean version of each order |
| `references/admission-discipline.md` | Office of Attorney Regulation Counsel, "Chapter 18—Rules Governing Admission to the Practice of Law in Colorado", stamped "Updated through Rule Changes 2026(04)", https://www.coloradolegalregulation.com/PDF/BLE/Colorado%20Rules%20of%20Admission%20March%202026.pdf ; Rule Change 2026(15) from the court's list | 46 rule headings; one later order |
| `references/opinions-index.md` | Pointer only | none |

Method: the 2023 volume prints comments and annotations in two columns, so it was extracted with `pdftotext -raw`, which reads column by column and keeps end-of-line hyphens; running heads and page numbers were removed; print line breaks were kept. The volume's "ANNOTATION" blocks (case notes and law-review lists) and the law-review notes under part headings are left out; source notes, editor's notes and comments are kept. Orders and the admission PDF were extracted with `pdftotext -layout`. Each order prints a marked-up version and then a clean version; the builder keeps the second half, found where the first heading recurs. Requests were made one at a time; the regulator's site asks for a ten-second crawl delay, which was observed.

## Rights check (2026-12-09)

- Rules and orders are court-adopted. The 2023 volume is a state legislative publication; `content.leg.colorado.gov/robots.txt` does not disallow the file path. `coloradojudicial.gov/robots.txt` and `coloradolegalregulation.com/robots.txt` do not disallow the files used.
- Case annotations in the 2023 volume were left out as a precaution and to keep the file usable.
- **Association opinions remain external.** The Colorado Bar Association's Formal Ethics Opinions page (https://www.cobar.org/ethicsopinions) permits reproduction by libraries, by practitioners for their own and their firm's use, and for classroom teaching, and states "All other copyright interests are expressly reserved". The site footer reads "Copyright © 2026. Colorado Bar Association" with a "License Agreement" link that leads nowhere. A pointer file is shipped.

## Known gaps and cautions

1. **Not consolidated.** A reader must combine Part 2 with Part 1. Orders mark unchanged portions "[NO CHANGE]". Part 2 headings of amended rules are flagged. Seven conduct rules were amended by two orders each.
2. **The join was checked only against the court's list.** The 2023 volume's notes cite rule changes through 2023(11) (adopted June 15, 2023). The court's adopted list starts at 2023(12). All ten orders headed "Colorado Rules of Professional Conduct" on that list are in Part 1. Whether the 2023 volume already reflects everything before 2023(12) was inferred from its notes, not proved.
3. Rule Change 2023(17) prints the Terminology rule as "Rule 1."; the builder maps it to Rule 1.0.
4. The Colorado Bar Association's page describes its copy as amended "through Rule Change 2026(03), effective January 29, 2026"; the court's list shows 2026(03) as a Chapter 20 order (C.R.C.P. 242.21) and a later conduct-rule order, 2026(14) on Rule 6.5. Not reconciled.
5. **Rule 203.6** appears only in Rule Change 2026(15) ("Amended and Adopted ... October 8, 2026, effective October 12, 2026"). The regulator's March 2026 copy of Chapter 18 has no Rule 203.6. Whether the rule existed before that order was not confirmed.
6. The regulator's rules page links Rule Change 2021(07) as the discipline rules; this build used the 2023 volume instead because it includes amendments through mid-2023.
7. Not on file: Colorado Licensed Legal Paraprofessional Rules of Professional Conduct (Appendix 2) and their orders 2023(16), 2024(19), 2025(28); Chapter 19 unauthorized practice rules; C.R.C.P. 250 and later (Rule Change 2025(14) amended C.R.C.P. 255); statutes; case law. (The forms printed after the comment to Rule 1.5, including the Form Flat Fee Agreement, are kept.)
8. The builder's comment-order check flags Rule 1.7; this is a false alarm caused by two lines of comment text that begin with a bracketed cross-reference. Comment numbers [1] to [35] are in order.
9. Two-column extraction was checked by the comment-number sequence in every rule and by reading samples, not by reading every page.

## Verification

- Conduct rules: 67 headings in the volume's analysis, 67 `## Rule` sections. Discipline: 65 of 65. Admission: 46 of 46 against the PDF's contents.
- Each order: the rule numbers in the marked-up half equal those in the clean half (all 14 orders).
- Every jurisdiction-specific statement in `SKILL.md` was checked against the bundled text by search.
- Not done: comparison with the LexisNexis consolidated text; reading every page by eye.

## Finding opinions · December 16, 2026

[Additional locators](references/opinion-locators.md) · [Colorado Bar Association status directory](https://www.cobar.org/ethicsopinions). 124 formal opinion number entries with dates and status clues, including 12 withdrawal flags. Reviewed the public publisher directory in Chrome. The earlier index is retained as a record of the base collection. Only factual identifiers, links or navigation clues are provided. Repeated links, topic headings, dates and withdrawal labels are search leads. Check each underlying PDF and current treatment separately. No opinion texts added.

Rebuild the supplement with `tools/build_west33.py SOURCE NEW_STAGE`. Input `co.txt` SHA-256 `b852fddb386f9f45998a33276929da9546da7f50846e68eee0b580322896919d`.

## December 16, 2026 source check

[Colorado Bar Formal Opinions 148 and 115](https://www.cobar.org/ethicsopinions) — For a reply-all involving a represented party, locate Opinion 148 and check Rule 4.2 against the actual recipients and any consent. Review status before relying on the directory, which marks Opinion 115 withdrawn on December 13, 2025. The listed reproduction permissions are limited.

## Opinion reuse review

[Colorado Formal Opinions 65 and 66](https://www.cobar.org/ethicsopinions) — The directory marks witness-contact Opinion 65 withdrawn October 10, 2020 and finance-charge Opinion 66 revised October 5, 2016. Check the cited version before relying. Copying permissions for specified library, practitioner and classroom uses do not expressly include general online redistribution.

## Authority and scope review

[Colorado Bar Association status directory](https://www.cobar.org/ethicsopinions) — The first list flags 12 withdrawals. Check 136 alongside the directory’s note on ABA 496. Confirm dates for 151 against the actual PDF. The classroom, practitioner and library copying terms do not expressly authorize public redistribution.

## Additional official texts · December 16, 2026

[Source index and texts](references/opinions-full.md) · Three Colorado Supreme Court board opinions on lawyers serving as part-time judges. The separate Colorado Bar Association series remains external.

[Chief Justice Directive 94-01, amended August 13, 2024, XIII(A)](https://www.coloradojudicial.gov/sites/default/files/2024-08/CJD%2094-01%20Judicial%20Ethics%20Advisory%20Board%20Amended%20August%2013%202024.pdf) assigns evidentiary effect to compliance with a written Board opinion in showing a good-faith effort. Neither the Colorado Commission on Judicial Discipline nor the Supreme Court is bound. The [court directory](https://www.coloradojudicial.gov/judicial-ethics-advisory-board) links the issued texts. The selections concern legal work by dual-role lawyers. They cannot resolve a separate lawyer discipline issue. The limited reuse assessment covers the formally issued government legal texts and their specific legal effect under the [Copyright Office Compendium § 313.6(C)(2)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf). This is a project assessment. Separate bar publications, editorial material and private guidance remain excluded.

Rebuild this supplement separately with `python3 -I tools/build_west26.py SOURCE NEW_STAGE`. Use the pinned PDF editions and Chrome body text captures in the builder. The earlier opinion status notes describe the base collection. Verify against the published source and check subsequent action before quotation or reliance.

## Advisory opinion review

[Colorado Judicial Ethics Advisory Board 2025-02](https://www.coloradojudicial.gov/sites/default/files/2025-07/C.J.E.A.B.%20Ad.%20Op.%202025-02.pdf) — Compare 2025-02 and 2023-01 for prosecutorial work in the same and adjoining districts and 2022-04 for former-client assistance. These opinions apply the judicial code. A written opinion can support good faith. Verify lawyer conflicts independently.

## December 20, 2026 source review

**Publication.** [Rule Change 2025(29)](https://www.coloradojudicial.gov/node/15429) — The court adopted this change December 18, 2025 with effect January 1, 2026. Select amendments by effective date. For client funds read 1.15A–E and Rule Change 2024(18) alongside the historical volume.

| Topic | Local starting line |
|---|---|
| Confidentiality | [Rule 1.6](references/rpc.md) · line 3311 |
| Current clients | [Rule 1.7](references/rpc.md) · line 3792 |
| Safekeeping | [Rule 1.15A through 1.15E](references/rpc.md) · lines 6078, 6248, 6346, 6368, 6435 |

Read subsequent orders ahead of the 2023 volume.

## U.S. rebuild

[Colorado Supreme Court adopted orders](https://www.coloradojudicial.gov/supreme-court/adopted-proposed-rule-changes?status_rule_change=adopted) — Use ten conduct orders with the 2023 volume. Rule Change 2026(16) covers recording proceedings from January 15, 2027. Chapter 18 still uses the archived March compilation plus 2026(15).

On December 20, 2026 the primary builder matched four files byte for byte, including the original association pointer. Fresh inputs included the 2023 court rules and 17 orders. Fourteen orders feed the conduct, discipline and admission references. The [order review](references/order-review.md) also records Chapter 18 change 2026(04), Rule 255 change 2025(14) and the public access change 2026(16). The regulator returned HTTP 403 for Chapter 18, so the December 9 copy was used. The adopted list check covered the first page for later changes. It does not establish a complete join or resolve the commercial consolidation.

The new table links the 67 conduct headings to their starting lines. Check Rule 1.7 against 2025(07) and Rules 1.15A and B against 2024(18). The original opinion pointer covers the Colorado Bar Association. The three later court board opinions concern judicial roles. The three fresh court opinion PDFs reproduced the combined opinion file byte for byte using the separately pinned inputs in `tools/build_west26.py`. The association series remains external.

Run `python3 tools/replay.py ARCHIVE co` with the named inputs under `ARCHIVE/co/src`, then `python3 tools/build_western_refresh.py co ARCHIVE/co/src example-skills/ethics-check-co/references --check`. Keep both the dated adopted list and the archived regulator file for comparisons.
